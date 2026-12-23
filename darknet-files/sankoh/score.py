import sys,json,subprocess,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000;name=sys.argv[1];M=json.load(open(f'build/{name}.meta.json'));N=round(M['n']/30*SR);E=N/SR
rng=np.random.default_rng(sum(map(ord,name)));dry=np.zeros((N+SR*8,2));wet=np.zeros((N+SR*8,2))
KEY={'0':0,'1':-2,'2':0,'3':2,'4':-1,'5':-2,'6':1,'7':0,'8':-3,'9':0}[name[-1]]
hz=lambda m:440*2**((m-69)/12);T=lambda d:np.arange(int(d*SR))/SR
def filt(x,lo,hi):
    if lo:x=sosfilt(butter(2,lo,'high',fs=SR,output='sos'),x)
    return sosfilt(butter(2,hi,'low',fs=SR,output='sos'),x) if hi else x
def put(x,t,g=1,pan=0,send=.25):
    i=int(t*SR);
    if i<0:x=x[-i:];i=0
    x=x[:max(0,len(dry)-i)]
    if not len(x):return
    s=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*g*1.3;dry[i:i+len(x)]+=s;wet[i:i+len(x)]+=s*send
def saw(f,q,n=12):return sum(np.sin(2*np.pi*f*k*q+k)/k for k in range(1,n+1))*.55
def env(q,d,a,r):return np.clip(q/a,0,1)*np.clip((d-q)/r,0,1)
def pad(ms,a,b,g,cut):
    d=b-a+1.6;q=T(d);e=env(q,d,1.4,1.6)
    for m in ms:
        for det,p in((-.07,-.6),(.0,0),(.07,.6)):put(filt(saw(hz(m+det),q,9),50,cut)*e*(1+.15*np.sin(q*.9+m)),a-.4,g*.42,p,.5)
def sub(m,a,b,g):
    d=b-a+.8;q=T(d);put(np.sin(2*np.pi*hz(m)*q)*env(q,d,.8,.8),a-.2,g,0,0)
def bass(m,t,d,g):
    q=T(d);put(filt(np.tanh(1.5*saw(hz(m),q,8)),35,420)*np.exp(-q*7)*np.clip(q/.004,0,1),t,g,0,.08)
def tick(t,g,p=0):
    q=T(.05);put(filt(rng.normal(size=len(q)),5000,None)*np.exp(-q*120),t,g,p,.15)
def drum(t,f,g,p=0):
    q=T(.6);put(np.sin(2*np.pi*(f*q+f*.5*(1-np.exp(-q*28))/28))*np.exp(-q*8)+filt(rng.normal(size=len(q)),300,2400)*np.exp(-q*60)*.25,t,g,p,.35)
def piano(m,t,g):
    q=T(4);x=sum(np.sin(2*np.pi*hz(m)*k*q*(1+.0004*k*k))/k**1.6*np.exp(-q*(.9+.5*k)) for k in range(1,8));put(x*np.clip(q/.003,0,1),t,g,(m%7-3)*.12,.7)
def heart(t,g):
    for dt,k in((0,1),(.27,.7)):
        q=T(.35);put(np.sin(2*np.pi*48*q)*np.exp(-q*14),t+dt,g*k,0,.05)
def boom(t,g):
    q=T(2.6);f=34+52*np.exp(-q*9);put(np.tanh(1.6*np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-q*2.1)+filt(rng.normal(size=len(q)),40,500)*np.exp(-q*9)*.5,t,g,0,.35)
def stamp(t,g):
    q=T(.3);put(filt(rng.normal(size=len(q)),120,2600)*np.exp(-q*34)+np.sin(2*np.pi*88*q)*np.exp(-q*22),t,g,0,.3)
def brass(ms,t,d,g):
    q=T(d)
    for m in ms:
        for det,p in((-.06,-.4),(.06,.4)):put(filt(saw(hz(m+det),q,14),60,1100)*env(q,d,.05,.8)*np.exp(-q*.8),t,g,p,.5)
def whoosh(t,g,d=.55):
    q=T(d);x=rng.normal(size=len(q));w=np.sin(np.pi*q/d)**2;put((filt(x,300,1400)*(1-q/d)+filt(x,900,4200)*(q/d))*w,t-d*.6,g,rng.uniform(-.4,.4),.35)
def riser(t,d,g):
    q=T(d);put(filt(rng.normal(size=len(q)),500,5000)*(q/d)**3,t,g,0,.3)
def clank(t,g):
    q=T(1.4);put(sum(np.sin(2*np.pi*f*q)*np.exp(-q*k) for f,k in((412,4),(987,6),(1530,8),(2311,11))),t,g*.4,.2,.6)
def shutter(t,g):
    for dt in(0,.09):
        q=T(.05);put(filt(rng.normal(size=len(q)),1500,7000)*np.exp(-q*70),t+dt,g,0,.1)
def shot(t,g):
    q=T(1.2);put(filt(rng.normal(size=len(q)),70,1300)*np.exp(-q*8),t,g,.4,.8)
CH={'dark':[[26,38,45,50],[26,38,45,51]],'tense':[[38,45,50,51],[36,43,50,51]],'sad':[[38,45,53,57],[34,41,50,57],[36,43,48,55],[33,45,49,52]],'hope':[[41,48,53,57],[36,48,52,55],[38,45,50,57],[34,46,50,53]]}
DEF=[[38,45,50,53],[34,46,50,53],[41,48,53,57],[36,43,48,51]];mood=[m[:] for m in M['mood']];pre=M['pre']
seg=[];
for i,(t,m) in enumerate(mood):seg.append((0 if i==0 else t+pre,mood[i+1][0]+pre if i+1<len(mood) else E,m))
for a,b,m in seg:
    n=max(1,round((b-a)/5));e=np.linspace(a,b,n+1);cs=CH.get(m,DEF)
    for k in range(n):
        c=[x+KEY for x in cs[k%len(cs)]];pad(c,e[k],e[k+1],.05 if m in('dark','sad') else .038,{'dark':600,'sad':900,'hope':1300}.get(m,850));sub(c[0] if c[0]>30 else c[0]+12,e[k],e[k+1],.06)
        if m in('sad','hope'):
            for j,o in enumerate((c[2]+12,c[3]+12,c[1]+24)[:2 if m=='sad' else 3]):piano(o,e[k]+.35+j*1.3,.12)
        if m=='dark':heart(e[k]+.5,.3);heart(e[k]+2.3,.26)
    if m in('tense','pulse','groove','drive','march'):
        B=60/{'tense':84,'pulse':96,'groove':92,'drive':104,'march':88}[m];t=a+.05;i=0;R=[26,29,34,33] if m!='tense' else [26,27]
        while t<b-.15:
            f=min(1,.45+(t-a)/5,.4+(b-t)/1.5);r=R[i//16%len(R)]+KEY+12
            if m=='groove':
                if i%8 in(0,3,6):bass(r,t,.5,.34*f);drum(t,58,.3*f if i%8!=3 else .16*f)
                if i%8 in(2,7):drum(t,168,.07*f,.4)
                if i%16 in(4,12):stamp(t,.05*f)
            elif m=='march':
                if i%8 in(0,4):drum(t,52,.34*f)
                q=T(.09)
                if i%8 in(2,3,5,6,7):put(filt(rng.normal(size=len(q)),900,5200)*np.exp(-q*42),t,.07*f*(1.4 if i%4==2 else 1),.15,.3)
            else:
                bass(r+(12 if i%8 in(3,6) else 0),t,.24,(.2 if m=='tense' else .28)*f)
                if m=='drive' and i%4==0:drum(t,56,.32*f)
                if m=='drive' and i%8==4:stamp(t,.08*f)
                if m=='pulse' and i%8==0:drum(t,50,.24*f)
            tick(t,(.05,.02)[i%2]*f,.35);t+=B/2;i+=1
for i,s in enumerate(M['shots']):
    if i:whoosh(s['t'],.1)
    if s['fx']=='flash':boom(s['t'],.25)
    for t,k in s['hits']:
        if k=='slam':boom(t,.42);stamp(t,.24);brass([x+KEY for x in DEF[i%4][:3]],t,1.3,.05)
        if k=='boom':riser(max(0,t-1.1),min(1.1,t),.1);boom(t,.55)
        if k=='stamp':stamp(t,.5);boom(t,.25)
        if k=='shutter':shutter(t,.4)
        if k=='clank':clank(t,.28)
        if k=='shot':shot(t,.2)
        if k=='piano':piano(50+KEY,t,.2);piano(62+KEY,t+.02,.12)
q=T(2.8);ir=np.stack([filt(rng.normal(size=len(q)),180,4200)*np.exp(-q*2.4) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
W=np.stack([fftconvolve(wet[:,c],ir[:,c])[:N] for c in(0,1)],1);mus=dry[:N]+W*.8
# voice: cleaned, lightly compressed, set to a fixed loudness
raw=subprocess.run(['ffmpeg','-v','error','-i',f'vo/{name}.wav','-af','highpass=65,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3400:t=q:w=1.2:g=1.8,acompressor=threshold=-24dB:ratio=2.6:attack=8:release=140:makeup=1.6,aresample=48000','-ac','1','-f','f32le','-'],capture_output=True).stdout
v=np.frombuffer(raw,np.float32).astype(float)
def lufs(x):
    k=sosfilt(butter(2,60,'high',fs=SR,output='sos'),x);k=k+.58*sosfilt(butter(2,1700,'high',fs=SR,output='sos'),k);h=SR//10;p=np.convolve(k**2,np.ones(4*h)/(4*h),'same')[::h];p=p[p>1e-7];p=p[p>p.mean()*.1];return -.691+10*np.log10(p.mean()*2)
v*=10**((-16.6-lufs(v))/20);V=np.zeros(N);i=int(pre*SR);v=v[:N-i];V[i:i+len(v)]=v
# music sits low and dips further under speech
envv=np.convolve(np.abs(V),np.ones(9600)/9600,'same');duck=1-.73*np.clip(envv/.05,0,1);duck=np.convolve(duck,np.ones(7200)/7200,'same')
loud=np.sqrt(np.mean(mus**2));mus*=10**(-22.5/20)/loud
mus*=np.clip(np.arange(N)/SR/.3,0,1)[:,None]*np.clip((E-np.arange(N)/SR)/(.25 if name[0]=='r' else .5),0,1)[:,None]
mix=mus*duck[:,None]+V[:,None]
# look-ahead limiter at -1.6 dBFS
pk=np.abs(mix).max(1);ce=10**(-1.8/20)
from scipy.ndimage import maximum_filter1d,uniform_filter1d
g=np.minimum(1,ce/np.maximum(maximum_filter1d(pk,481),1e-9));g=uniform_filter1d(g,241);mix*=g[:,None]
mix=np.clip(mix,-ce,ce);wavfile.write(f'out/{name}.wav',SR,(mix*32767).astype(np.int16))
m=mus*duck[:,None];sp=envv>.03;print(name,round(E,2),'voice/music dB under speech',round(20*np.log10(np.sqrt((V[sp]**2).mean())/np.sqrt((m[sp]**2).mean())),1),'min limiter',round(20*np.log10(g.min()),1))
