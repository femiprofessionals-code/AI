# long-form score, sampled instruments, follows the mood list in rN/plan.py. python3 t/score.py r1 full|reelK
import sys,json,os,re,subprocess,runpy,numpy as np,mido
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,oaconvolve
from scipy.ndimage import uniform_filter1d,maximum_filter1d
SR=48000;r,nm=sys.argv[1:3];W=json.load(open(f'{r}/vo/{nm}.json'));TM=json.load(open(f'{r}/build/{nm}.time.json'));E=TM['end'];N=round(E*SR)
os.makedirs(f'{r}/build/mu',exist_ok=True);SF='/usr/share/sounds/sf3/MuseScore_General_Full.sf3';PL=runpy.run_path(f'{r}/plan.py');MO=PL['MOOD'] if nm=='full' else PL['REEL'][int(nm[4])-1]['mood']
s=lambda i:W[i]['a']-.1
seg=[(0 if k==0 else s(i),(s(MO[k+1][0]) if k+1<len(MO) else E),m) for k,(i,m) in enumerate(MO)]
class St:
    def __init__(z,prog,g,pan,send):z.ev=[];z.p=prog;z.g=g;z.pan=pan;z.send=send
    def n(z,m,t,d,v):z.ev+=[(t,1,'on',int(m),int(np.clip(v,1,127))),(t+d,0,'off',int(m),0)]
    def cc(z,pts):
        for (a,x),(b,y) in zip(pts,pts[1:]):
            for q in np.arange(a,b,.1):z.ev.append((q,.5,'cc',11,int(np.clip(x+(y-x)*(q-a)/(b-a),0,127))))
    def wav(z,k):
        M=mido.MidiFile(ticks_per_beat=960);T=mido.MidiTrack();M.tracks.append(T);T.append(mido.MetaMessage('set_tempo',tempo=1000000));T.append(mido.Message('program_change',program=z.p));l=0
        for t,_,c,a,b in sorted(z.ev,key=lambda x:(x[0],x[1])):
            q=int(max(0,t)*960);d=max(0,q-l);l=max(l,q);T.append(mido.Message('note_on' if c=='on' else 'note_off',note=a,velocity=b,time=d) if c!='cc' else mido.Message('control_change',control=a,value=b,time=d))
        p=f'{r}/build/mu/{nm}_{k}';M.save(p+'.mid');subprocess.run(['fluidsynth','-ni','-q','-r',str(SR),'-R','0','-C','0','-g','.8','-F',p+'.wav',SF,p+'.mid'],check=True,capture_output=True)
        x=wavfile.read(p+'.wav')[1].astype(np.float32)/32768;os.remove(p+'.wav');x=np.pad(x,((0,max(0,N-len(x))),(0,0)))[:N];return x*np.float32(z.g)*np.array([1-max(0,z.pan),1+min(0,z.pan)],np.float32)
I=dict(pn=St(0,1,0,.4),vc=St(42,.95,-.12,.45),st=St(48,.7,0,.5),tr=St(44,.42,.1,.5),lo=St(43,.8,.12,.35),pz=St(45,.8,.2,.4),ch=St(52,.5,0,.7),hn=St(60,.5,.2,.5),tp=St(47,.85,0,.5))
KEY=PL.get('KEY',0);rng=np.random.default_rng(3)
C=dict(Dm=(38,57,62,65),Bb=(34,58,62,65),F=(41,57,60,65),C=(36,55,60,64),Gm=(43,58,62,67),A=(33,57,61,64),Eb=(39,58,63,67),Dn=(38,57,62,64))
PR=dict(lonely=['Dm','Bb','Gm','A'],dread=['Dm','Eb','Dm','Bb'],drive=['Dm','Dm','Bb','Gm'],sad=['Dm','Bb','F','C','Gm','Dm','Bb','A'],resolve=['Bb','F','C','Dm'],quiet=['Dn','Dm'],trap=['Dm','F','Gm','A'])
def low(m):return m if m>=36 else m+12
X=[(0,40)]
for a,b,m in seg:
    n=max(1,round((b-a)/(4.2 if m in('drive','trap') else 5.6)));T=np.linspace(a,b,n+1);P=PR[m];lv=dict(lonely=50,dread=62,drive=74,sad=66,resolve=82,quiet=34,trap=60)[m];X+=[(a+.01,X[-1][1]),(min(a+2,(a+b)/2),lv),(max(a+2.1,b-1.6),lv+14 if m in('drive','dread','resolve') else lv)]
    for k in range(n):
        c=[x+KEY for x in C[P[k%len(P)]]];p,q=T[k],T[k+1];d=q-p
        if m!='quiet' or k%2==0:I['lo'].n(low(c[0]),p,d+.3,70)
        if m in('lonely','quiet'):
            I['st'].n(c[1],p,d+.4,48);I['st'].n(c[2],p,d+.4,44)
            for j,(o,z) in enumerate(((c[2]+12 if k%2 else c[3],.1),(c[1]+12,d*.42),(c[3]+(0 if k%2 else 12),d*.7))):
                if m=='lonely' or j==0:I['pn'].n(o,p+z,3.4,50-6*j+rng.uniform(-4,4))
        if m=='sad':
            for o in c[1:]:I['st'].n(o,p,d+.35,72)
            L=[c[3],c[2]+(12 if k%4==2 else 0),c[1]+12 if k%4==1 else c[3]];
            for j,o in enumerate(L[:2 if k%2 else 3]):I['vc'].n(o,p+d*j/ (2 if k%2 else 3),d/(2 if k%2 else 3)+.08,80)
            t=p;j=0
            while t<q-.2:I['pn'].n(c[[0,2,3,2,1,2][j%6]]+(12 if j%6 else 0),t,1.6,40+6*(j%6==0)+rng.uniform(-3,3));t+=d/12;j+=1
        if m=='dread':
            I['st'].n(c[1],p,d+.3,64);I['st'].n(c[3],p,d+.3,56);I['tr'].n(c[3]+12,p,d+.2,54)
            if k%2==0:I['tp'].n(low(c[0]),p,3,70);I['tp'].n(low(c[0]),p+.42,3,46);I['pn'].n(c[0],p,4,58)
        if m in('drive','trap'):
            st=d/16;g=(0,0,12,0,0,7,0,3) if m=='drive' else (0,7,12,15,12,7,10,7)
            for j in range(16):
                v=(76 if j%8==0 else 60 if j%4==0 else 46)*(1 if m=='drive' else .9);o=low(c[0])+(12 if m=='trap' else 0)+g[j%8]
                if g[j%8] in(3,15) and P[k%len(P)] in('Bb','F','A'):o+=1
                I['pz'].n(o,p+j*st+rng.uniform(0,.008),st*1.5,v)
            I['st'].n(c[2],p,d+.3,58);I['st'].n(c[3],p,d+.3,54)
            if m=='drive':
                I['tp'].n(low(c[0]),p,2,64)
                if k%4==3:I['hn'].n(c[1],p,d,70)
            elif k%2==0:I['pn'].n(c[3]+12,p,3,44);I['pn'].n(c[2]+12,p+d/2,3,38)
        if m=='resolve':
            for o in c[1:]:I['st'].n(o,p,d+.35,80);I['ch'].n(o,p,d+.35,66)
            I['hn'].n(c[2],p,d,74);t=p;j=0
            while t<q-.15:I['pn'].n(c[[0,1,2,3,2,1][j%6]]+(12 if j%6 else 0),t,1.4,52+8*(j%6==0));t+=d/12;j+=1
            I['vc'].n(c[3]+(12 if k%4>1 else 0),p,d*.6,86);I['vc'].n(c[2]+(12 if k%4>1 else 0),p+d*.6,d*.4+.05,80);I['tp'].n(low(c[0]),p,2.4,62)
for c in TM['cards']:   # chapter cards: one deep chord that rings
    for o in(38,50,57,62):I['pn'].n(o+KEY,c+.15,5,70);I['lo'].n(38+KEY,c+.15,3,90)
    I['tp'].n(38+KEY,c+.15,3,96)
X.append((E,30))
X=sorted(X)
for k in('st','lo','vc','tr','ch','hn'):I[k].cc(X)
q=np.arange(int(2.8*SR))/SR;ir=np.stack([sosfilt(butter(2,(170,5200),'band',fs=SR,output='sos'),rng.normal(size=len(q))*np.exp(-q*2.3)) for _ in(0,1)],1);ir[:int(.018*SR)]=0;ir=(ir/np.sqrt((ir**2).sum(0))).astype(np.float32)
mus=np.zeros((N,2),np.float32)
for k,z in I.items():
    if not z.ev:continue
    x=z.wav(k)
    for c in(0,1):mus[:,c]+=x[:,c]+z.send*oaconvolve(x[:,c],ir[:,c])[:N].astype(np.float32)
raw=subprocess.run(['ffmpeg','-v','error','-i',f'{r}/vo/{nm}.wav','-af','highpass=70,equalizer=f=160:t=q:w=1:g=1.8,equalizer=f=3400:t=q:w=1.2:g=1.6,acompressor=threshold=-22dB:ratio=2:attack=12:release=180:makeup=1.4,aresample=48000','-ac','1','-f','f32le','-'],capture_output=True).stdout
v=np.frombuffer(raw,np.float32);V=np.zeros(N,np.float32);n=min(N,len(v));V[:n]=v[:n];sp=uniform_filter1d(np.abs(V),9600);ac=sp>.12*sp.max();g=.135/np.sqrt((V[ac]**2).mean());V=V*g+oaconvolve(V,ir[:int(.8*SR)].mean(1))[:N].astype(np.float32)*g*.02
duck=uniform_filter1d(1-.62*np.clip(sp/(.35*sp.max()),0,1),14000)
# even out the bed so no chapter shouts, then sit it well under the voice
lv=np.sqrt(uniform_filter1d((mus**2).mean(1),SR*6)+1e-9);mus*=(np.clip(.05/lv,.3,3)**.7)[:,None];mus*=.062/np.sqrt((mus**2).mean())
fx=np.zeros((N,2),np.float32)
def put(x,t,g):
    i=max(0,int(t*SR));x=x[:max(0,N-i)];fx[i:i+len(x)]+=(x*g)[:,None]
def boom(t,g):q=np.arange(int(2.6*SR))/SR;f=34+50*np.exp(-q*9);put(np.tanh(1.5*np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-q*2.2),t,g)
def whoosh(t,g,d=.8):
    q=np.arange(int(d*SR))/SR;x=rng.normal(size=len(q));put(sosfilt(butter(2,(300,3800),'band',fs=SR,output='sos'),x)*np.sin(np.pi*q/d)**2,t-d*.6,g)
for t in TM['cards']:boom(t+.15,.34);whoosh(t+.1,.12)
for t in TM.get('hits',[]):boom(t+.1,.2)
for t in TM.get('pings',[]):q=np.arange(int(.5*SR))/SR;put((np.sin(2*np.pi*880*q)+.5*np.sin(2*np.pi*1318*q))*np.exp(-q*11)*np.clip(q/.004,0,1),t,.045)
mix=mus*duck[:,None]+V[:,None]+fx;k=int(2.5*SR) if nm=='full' else int(.6*SR);mix[-k:]*=np.linspace(1,0,k)[:,None]
def lufs(x):
    p=f'{r}/build/{nm}.m.wav';wavfile.write(p,SR,x.astype(np.float32));o=subprocess.run(['ffmpeg','-i',p,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
def lim(x):
    p=maximum_filter1d(np.abs(x).max(1),960);g=np.minimum(1,.82/np.maximum(p,1e-6));return x*uniform_filter1d(g,480)[:,None]
for _ in(0,1):mix=lim(mix*10**((-15.4-lufs(mix))/20))
ld=lufs(mix);wavfile.write(f'{r}/build/{nm}.mix.wav',SR,(np.clip(mix,-1,1)*32767).astype(np.int16));os.remove(f'{r}/build/{nm}.m.wav')
u=np.sqrt(((mus*duck[:,None])[ac]**2).mean());print(nm,'LUFS',ld,'voice over music dB',round(20*np.log10(.135/u),1),flush=True)
