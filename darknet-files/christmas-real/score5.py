# score for real sampled instruments (MuseScore General): piano, solo cello, strings, choir, horns - every bar hangs on a spoken line
import json,subprocess,numpy as np,mido
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.ndimage import maximum_filter1d,uniform_filter1d
SR=48000;D=json.load(open('build/w5.json'));PRE=0;TAIL=3.9;E=round((D['end']+PRE+TAIL)*24)/24;N=round(E*SR)
s=lambda i:D['s'][i][0]+PRE;e=lambda i:D['s'][i][1]+PRE
LIGHT=e(27)+.55
SF='/usr/share/sounds/sf3/MuseScore_General_Full.sf3'
class St:                       # one instrument, one stem
    def __init__(z,prog,gain,pan=0,send=.3):z.ev=[];z.p=prog;z.g=gain;z.pan=pan;z.send=send
    def n(z,m,t,d,v):z.ev+=[(t,1,'on',m,int(np.clip(v,1,127))),(t+d,0,'off',m,0)]
    def cc(z,c,pts):
        for (a,x),(b,y) in zip(pts,pts[1:]):
            for q in np.arange(a,b,.05):u=(q-a)/(b-a);z.ev.append((q,.5,'cc',c,int(np.clip(x+(y-x)*(u*u*(3-2*u)),0,127))))
    def wav(z,name):
        M=mido.MidiFile(ticks_per_beat=960);T=mido.MidiTrack();M.tracks.append(T);T.append(mido.MetaMessage('set_tempo',tempo=1000000));T.append(mido.Message('program_change',program=z.p));l=0
        for t,_,k,a,b in sorted(z.ev,key=lambda x:(x[0],x[1])):
            q=int(max(0,t)*960);d=max(0,q-l);l=max(l,q)
            T.append(mido.Message('note_on' if k=='on' else 'note_off',note=a,velocity=b,time=d) if k!='cc' else mido.Message('control_change',control=a,value=b,time=d))
        M.save(f'build/mu/{name}.mid');subprocess.run(['fluidsynth','-ni','-q','-r',str(SR),'-R','0','-C','0','-g','.8','-F',f'build/mu/{name}.wav',SF,f'build/mu/{name}.mid'],check=True,capture_output=True)
        x=wavfile.read(f'build/mu/{name}.wav')[1].astype(float)/32768;x=np.pad(x,((0,max(0,N-len(x))),(0,0)))[:N];return x*z.g*np.array([1-max(0,z.pan),1+min(0,z.pan)])
pn=St(0,1.0,0,.35);vc=St(42,.95,-.12,.45);st=St(48,.75,0,.5);lo=St(43,.7,.15,.4);ch=St(52,.62,0,.7);hn=St(60,.6,.2,.55);tp=St(47,.8,0,.5)
Dm,Bb,F,C,Gm,A,Fa,Ce=(38,57,62,65),(34,58,62,65),(41,57,60,65),(36,55,60,64),(43,58,62,67),(33,57,61,64),(45,60,65,69),(40,55,60,67)
def arp(c,a,b,v,step=.42,hi=0):  # rolling, human, slightly uneven
    pat=[0,1,2,3,2,1];t=a;i=0;r=np.random.default_rng(int(a*100))
    while t<b-.1:
        m=c[pat[i%6]]+(12 if hi and pat[i%6] else 0);pn.n(m,t+r.uniform(0,.018),step*3.2,v*(1.12 if i%6==0 else .82)+r.uniform(-4,4));t+=step*(1+r.uniform(-.02,.02));i+=1
def pad(c,a,b,lv,low=1):
    for m in c[1:]:st.n(m,a,b-a+.35,78)
    if lv>62:st.n(c[3]+12,a,b-a+.35,66)
    if low:lo.n(c[0] if c[0]>=36 else c[0]+12,a,b-a+.25,72)
def mel(L,oct=0,v=82,inst=None):
    for m,a,b in L:(inst or vc).n(m+oct,a,b-a+.06,v)
E1=[(0,8)]
# 1 the chair: a few lonely piano notes
for m,t,v in((62,.15,50),(69,1.0,46),(65,s(1)-.35,50),(57,s(1)+.2,38),(67,s(1)+1.2,44)):pn.n(m,t,3.2,v)
pn.n(46,s(1)-.35,4,40)
arp(F,s(2),s(4),46);arp(Ce,s(4),e(4)+.3,48)
# 2 not coming home: it stops on one low note
pn.n(43,s(5),4,58);pn.n(55,s(5),4,44);pn.n(62,s(5),4,44);pad(Gm,s(5),s(6),40);lo.n(31+12,s(5),s(6)-s(5),70)
# 3 the ones who wait: the cello sings
arp(Dm,s(6),s(7),44);arp(Bb,s(7),s(8),46);pad(Dm,s(6),s(7),45);pad(Bb,s(7),s(8),50)
h=s(7)-s(6);k=s(8)-s(7)
mel([(57,s(6)-.3,s(6)+h*.35),(62,s(6)+h*.35,s(6)+h*.7),(65,s(6)+h*.7,s(7)),(69,s(7),s(7)+k*.45),(67,s(7)+k*.45,s(7)+k*.62),(65,s(7)+k*.62,s(8)-.1)])
# 4 the counts: low strings breathe, one drum for each country
for i,c in((8,Dm),(9,Bb),(10,Gm)):
    pad(c,s(i),s(i+1),52+4*(i-8));tp.n(38,s(i),2,62+6*(i-8))
    for q in np.arange(s(i),s(i+1)-.5,1.68):lo.n(c[0]+(12 if c[0]<36 else 0),q,1.2,80)
    pn.n(c[3]+12,s(i)+.02,4,46);pn.n(c[1]+12,s(i)+1.6,4,38)
# 5 names: bare piano, then the choir opens
pn.n(69,s(11),3,46);pn.n(65,s(11)+1.0,3,40);pad(A,s(11)+.2,s(12),30,0)
pad(Dm,s(12),s(13),58);arp(Dm,s(12),s(13),48)
for m in(62,65,69):ch.n(m,s(12),s(13)-s(12)+.3,70)
for i,c in((13,Bb),(14,F),(15,C)):
    pad(c,s(i),s(i+1),66+5*(i-13));arp(c,s(i),s(i+1),52+4*(i-13),.36)
    for m in c[1:]:ch.n(m,s(i),s(i+1)-s(i)+.3,72)
mel([(65,s(13),s(14)-.05),(69,s(14),s(15)-.05),(72,s(15),s(15)+.7),(76,s(15)+.7,s(16))],0,92)
mel([(53,s(13),s(14)),(57,s(14),s(15)),(60,s(15),s(16))],0,72,hn);tp.n(36,s(15),2.5,70)
pad(Dm,s(16),e(16)-.9,48);pn.n(62,s(16),3,44);pn.n(65,s(16)+1.3,3,40);pad(Gm,e(16)-.9,s(17),44);pn.n(43,e(16)-.8,4,56);pn.n(58,e(16)-.8,4,44)
mel([(74,s(16),s(16)+1.4),(70,s(16)+1.4,e(16)),(69,e(16),s(17)-.1)],-12,74)
# 6 the promise: it climbs and does not stop climbing
Q=[(17,18,Bb),(18,19,Fa),(19,20,C),(20,22,Dm),(22,23,Bb),(23,24,Fa),(24,25,C),(25,26,Dm)]
T5=[70,72,76,77,74,77,79,81]
for n,(a,b,c) in enumerate(Q):
    A0,B0=s(a),s(b);pad(c,A0,B0,70+5*n);arp(c,A0,B0,54+4*n,.36 if n<4 else .30,n>3)
    for m in c[1:]:ch.n(m,A0,B0-A0+.3,68+5*n)
    tp.n(c[0]+(12 if c[0]<36 else 0),A0,2.5,56+7*n)
    m=T5[n];mel([(m-3 if n%2 else m-2,A0,A0+(B0-A0)*.3),(m,A0+(B0-A0)*.3,B0-.05)],-5 if 0 else 0,96)
    mel([(m-12,A0,B0)],0,70+5*n,hn)
# 7 the chair again: one piano
for m,t,v in((62,s(26),50),(69,s(26)+.8,44),(65,s(27)-.4,48),(57,s(27)+.3,38),(70,s(27)+1.2,40)):pn.n(m,t,3.4,v)
pn.n(46,s(27)-.4,4,42);pad(Bb,s(27),LIGHT,34,0)
# 8 light
L=LIGHT;u=(E-L)
for c,a,b in((Bb,L,L+u*.27),(C,L+u*.27,L+u*.5),(F,L+u*.5,E)):
    pad(c,a,b,110);arp(c,a,b,82,.27,1);tp.n(c[0]+(12 if c[0]<36 else 0),a,3,104)
    for m in c[1:]:ch.n(m,a,b-a+.4,104);hn.n(m-(12 if m>62 else 0),a,b-a+.1,90)
mel([(77,L,L+u*.27),(79,L+u*.27,L+u*.5),(81,L+u*.5,E)],0,112)
# swells: expression follows the story
X=[(0,30),(s(5),52),(s(6),50),(s(8),62),(s(11)-.3,74),(s(11)+.1,34),(s(12),62),(s(15),92),(s(16)-.1,100),(s(16)+.3,56),(s(17),62),(s(19),82),(s(22),92),(s(24),108),(s(26)-.7,116),(s(26)-.05,40),(LIGHT-.05,40),(LIGHT+.35,118),(E-1.2,124),(E,90)]
for z in(st,lo,ch,vc,hn):z.cc(11,X)
rng=np.random.default_rng(5);q=np.arange(int(3.2*SR))/SR;ir=np.stack([sosfilt(butter(2,(170,5200),'band',fs=SR,output='sos'),rng.normal(size=len(q))*np.exp(-q*2.1)) for _ in(0,1)],1);ir[:int(.018*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
mus=np.zeros((N,2))
for nme,z in dict(pn=pn,vc=vc,st=st,lo=lo,ch=ch,hn=hn,tp=tp).items():
    x=z.wav(nme);mus+=x+z.send*np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
raw=subprocess.run(['ffmpeg','-v','error','-i','build/v5.wav','-af','highpass=70,equalizer=f=160:t=q:w=1:g=1.8,equalizer=f=3400:t=q:w=1.2:g=1.6,deesser=i=0.08,acompressor=threshold=-22dB:ratio=2:attack=12:release=180:makeup=1.4,aresample=48000','-ac','1','-f','f32le','-'],capture_output=True).stdout
v=np.frombuffer(raw,np.float32).astype(float);V=np.zeros(N);n=min(N,len(v));V[:n]=v[:n];room=fftconvolve(V,ir[:int(.9*SR)].mean(1))[:N]
sp=fftconvolve(np.abs(V),np.ones(9600)/9600,'same');ac=sp>.12*sp.max();k=.12/np.sqrt((V[ac]**2).mean());V=V*k+room*k*.05
duck=uniform_filter1d(1-.52*np.clip(sp/(.35*sp.max()),0,1),12000)
mus*=.135/np.sqrt((mus[int(s(17)*SR):int(s(26)*SR)]**2).mean());lev=[(0,11),(s(5)-.5,8),(s(5)-.3,3),(s(6),5.5),(s(8),7.5),(s(11),8),(s(12),5),(s(13)-.3,1),(s(16),2.5),(s(17),2),(s(20),-.5),(s(23),-3.5),(s(24)-.3,-7),(s(25)-.3,-7),(s(25)+.2,-3.5),(s(26)-.3,-3.5),(s(26)+.1,3),(LIGHT-.1,2),(LIGHT+.1,-1.6),(E,-1.6)]
mus*=10**(np.interp(np.arange(N)/SR,*zip(*lev))/20)[:,None];mus*=np.clip((E-np.arange(N)/SR)/1.2,0,1)[:,None]
# life at the table: a real dining room swells under the family, then is gone in a breath when they are not coming home
fxr=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','20','-t','16','-i','build/fx/rest.ogg','-af','highpass=120,lowpass=9000','-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
fxr/=np.sqrt((fxr**2).mean());cut=s(5)-.42;tt=np.arange(N)/SR;fx=np.zeros((N,2));a0=int((s(1)-.3)*SR);b0=int((cut+.3)*SR);fx[a0:b0]=fxr[:b0-a0]
fx*=(np.interp(tt,[s(1)-.3,s(2)-.3,s(2)+.3,s(4),cut,cut+.28],[0,.010,.034,.046,.052,0]))[:,None]
# winter wind behind the window and the empty chair
wn=np.stack([sosfilt(butter(2,(180,700),'band',fs=SR,output='sos'),rng.normal(size=N)) for _ in(0,1)],1);wn/=np.sqrt((wn**2).mean());gust=1+.45*np.sin(tt*1.1)+.3*np.sin(tt*2.7+1)
fx+=wn*(gust*np.interp(tt,[0,.8,s(1),s(2)-.3,s(5),s(5)+.8,s(6)+.4,s(7)-.3,s(8)-.5,s(8)+.6,s(26)+.3,s(27),LIGHT-.1,LIGHT+.4],[.009,.009,.007,0,0,.007,.004,.013,.013,0,0,.010,.010,0]))[:,None]
print('table sound',round(20*np.log10(np.sqrt((fx[int(s(2)*SR):int(s(4)*SR)]**2).mean())),1))
mx=mus*duck[:,None]+V[:,None]+fx;c=10**(-1.8/20);g=c/np.maximum(maximum_filter1d(np.abs(mx).max(1),481),c);mx*=uniform_filter1d(g,481)[:,None]
wavfile.write('out/mix5.wav',SR,(np.clip(mx,-c,c)*32767).astype(np.int16));json.dump(dict(E=E,f=LIGHT),open('build/time.json','w'))
r=lambda x,a,b:round(20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9),1)
for nm,a,b in(('chair',0,5),('wait',6,8),('counts',8,11),('names',11,13),('hero',13,16),('promise',17,23),('ask',23,26),('chair2',26,27)):a=s(a) if a else 0;b=s(b);print(nm,round(a,1),'music',r(mus*duck[:,None],a,b),'voice',r(V,a,b))
print('light',round(LIGHT,2),r(mus,LIGHT,E),'E',E)
