# orchestral score that climbs from one piano to full brass, drums and choir, then mixes with the voice
import json,subprocess,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d,uniform_filter1d
SR=48000;W=json.load(open('vo/reel1.w.json'));PRE=.25;TAIL=2.75;E=round((W['end']+PRE+TAIL)*24)/24;N=round(E*SR)
s=lambda i:W['s'][i][0]+PRE
def w(i,t):return [x for x in W['w'] if x[1]==i and t in x[0]][0][2]+PRE
rng=np.random.default_rng(7);dry=np.zeros((N+SR*8,2));wet=np.zeros_like(dry)
hz=lambda m:440*2**((m-69)/12);T=lambda d:np.arange(int(d*SR))/SR
def filt(x,lo,hi):
    if lo:x=sosfilt(butter(2,lo,'high',fs=SR,output='sos'),x)
    return sosfilt(butter(2,hi,'low',fs=SR,output='sos'),x) if hi else x
def put(x,t,g=1,pan=0,send=.4):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,len(dry)-i)]
    if len(x):
        q=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*g;dry[i:i+len(x)]+=q;wet[i:i+len(x)]+=q*send
def tone(f,q,n,p=1.0,vib=.004,vr=5.3):
    ph=2*np.pi*np.cumsum(f*(1+vib*np.sin(2*np.pi*vr*q+rng.uniform(0,6))*np.clip(q/.5,0,1)))/SR;a=rng.uniform(0,6,n+1);return sum(np.sin(ph*k+a[k])/k**p for k in range(1,n+1) if f*k<9000)
def env(q,d,a,r):return np.clip(q/a,0,1)**1.3*np.clip((d-q)/r,0,1)
def strings(ms,a,b,g,cut=1600,at=.9):
    d=b-a+1.2;q=T(d)
    for m in ms:
        for j in range(4):put(filt(tone(hz(m+rng.uniform(-.09,.09)),q,14,1.05),60,cut)*env(q,d,at,1.2),a-.1+rng.uniform(0,.04),g*.12,(-.7,-.25,.25,.7)[j],.6)
def horns(m,a,d,g):
    q=T(d+.35)
    for j in range(3):
        x=tone(hz(m+rng.uniform(-.05,.05)),q,10,1.15,.003,4.8);b=np.clip(q/.16,0,1);x=filt(x,80,900)*(1-.55*b)+filt(x,80,1900)*.75*b;put(np.tanh(x*.8)*env(q,d+.35,.07,.35),a+rng.uniform(0,.02),g*.3,(-.3,0,.3)[j],.6)
def choir(ms,a,b,g):
    d=b-a+1.4;q=T(d)
    for m in ms:
        for j in range(3):
            x=tone(hz(m+rng.uniform(-.1,.1)),q,16,.8,.007,5.1);x=sum(filt(x,f*.85,f*1.18)*k for f,k in((620,1),(1080,.6),(2550,.16)));put(x*env(q,d,.8,1.4),a-.1,g*.3,(-.6,0,.6)[j],.9)
def piano(m,t,g):
    q=T(4.5);put(sum(np.sin(2*np.pi*hz(m)*k*q*(1+.0004*k*k))/k**1.7*np.exp(-q*(.8+.45*k)) for k in range(1,9))*np.clip(q/.004,0,1),t,g,(m%7-3)*.1,.8)
def timp(m,t,g):
    q=T(1.8);f=hz(m)*(1+.12*np.exp(-q*30));ph=2*np.pi*np.cumsum(f)/SR;put((np.sin(ph)+.45*np.sin(1.5*ph)*np.exp(-q*3)+.2*np.sin(1.98*ph)*np.exp(-q*5))*np.exp(-q*2.6)+filt(rng.normal(size=len(q)),80,900)*np.exp(-q*45)*.7,t,g,.1,.5)
def taiko(t,g):
    q=T(2.4);ph=2*np.pi*np.cumsum(44+58*np.exp(-q*22))/SR;put(np.tanh(1.7*np.sin(ph))*np.exp(-q*2.9)+filt(rng.normal(size=len(q)),60,1400)*np.exp(-q*24)*.6,t,g,0,.5)
def cym(t,d,g):
    q=T(d+3);r=np.where(q<d,(q/d)**2.6,np.exp(-(q-d)*1.5));put(filt(rng.normal(size=len(q)),3200,11000)*r,t-d,g,.2,.5)
def ost(ms,a,b,g,bpm=92):
    t=a;i=0
    while t<b-.05:
        q=T(.22);m=ms[i%len(ms)];put(filt(tone(hz(m),q,12,.95,0),120,2600)*np.exp(-q*13)*np.clip(q/.005,0,1),t,g*(1.35 if i%4==0 else .85)*min(1,.35+(t-a)/4),(-.45,.45)[i%2],.45);t+=15/bpm*1.0;i+=1
D3=50
# 1. the table: one piano, thin strings
for k,(t,ms) in enumerate([(.1,(62,57)),(1.7,(65,)),(2.9,(64,57)),(4.5,(69,)),(5.6,(67,58)),(6.7,(65,))]):
    for m in ms:piano(m,t,.2)
strings((50,57,65),0,3.9,.35,900);strings((46,53,62),3.9,s(5),.42,900)
taiko(w(5,'home'),.34);piano(38,w(5,'home'),.3);strings((43,50,58),s(5),s(6),.4,800)
# 2. the counts: a pulse that climbs one step per country
for a,b,ch,o,g in((s(6),s(7),(38,45,53),(62,57,65,57),.5),(s(7),s(8),(41,48,57),(65,60,69,60),.6),(s(8),s(9),(43,50,58),(67,62,70,62),.7)):
    strings(ch,a,b,g,1200,.4);ost(o,a,b,.05+g*.09);
    for t in np.arange(a,b-.2,60/92*2):timp(ch[0],t,.16+g*.14)
for i,t in((6,'23,872'),(7,'3,747'),(7,'3,380'),(8,'639'),(8,'704')):taiko(w(i,t),.4)
# 3. numbers fall away: near silence, choir breathes in on "names"
piano(57,s(9),.2);piano(53,s(10),.18);strings((45,52,61),s(10),s(12),.35,900);choir((57,61,64),s(11),s(12)+.3,.35);piano(69,w(11,'names'),.24)
# 4. mother, father, somebody's hero: the horn theme enters
strings((50,57,62,65),s(12),s(14),.5,1500);piano(62,s(12),.22);piano(65,s(13),.22)
hero=w(14,'hero');cym(hero,1.3,.055);taiko(hero,.55);timp(38,hero,.4)
for m,t,d in((62,s(14),.5),(65,s(14)+.45,.45),(69,hero,1.7)):horns(m,t,d,.5)
strings((46,53,62,65,74),hero,s(15)+1.6,.75,2400,.25);choir((62,65,70),hero,s(15)+1.4,.5)
# 5. the child: it drops to strings, then a low hit
strings((55,62,70),s(15)+1.4,w(15,'and'),.45,1400);piano(74,w(15,'church'),.16);piano(72,w(15,'school'),.16);piano(70,w(15,'work'),.16)
taiko(w(15,'back'),.42);strings((45,52,61,64),w(15,'and'),s(16),.6,1700,.4)
# 6. the memorial: full orchestra, D minor to D major by the end
cym(s(16),1.0,.07);p=s(16);b=s(23);L=[(46,53,58,62,70),(41,53,57,60,69),(48,52,60,64,72),(50,57,62,65,74)]
n=4;st=(b-p)/n
for k in range(n):
    a=p+k*st;c=L[k];strings(c,a,a+st,.85+k*.06,2600,.25);choir(c[2:],a,a+st,.5+k*.08);ost((c[2]+12,c[1]+12,c[3]+12,c[1]+12),a,a+st,.13+k*.012);taiko(a,.5+k*.05)
    for j in range(4):timp(c[0]-(12 if c[0]>46 else 0),a+j*st/4,.24+.05*(j==0))
TH=[(62,0,.5),(65,.5,.5),(70,1,1.4),(69,2.5,.5),(65,3,.9),(67,4,1),(72,5,.9),(76,6,1),(74,7,1)]
u=(b-p)/8
for m,t,d in TH:horns(m,p+t*u,d*u,.55);horns(m-12,p+t*u,d*u,.32)
# 7. back to the chair: a breath, one piano
for m,t in((69,s(23)),(65,s(23)+.75),(62,s(24)),(57,s(24)+.9)):piano(m,t,.26)
strings((50,57,65),s(23),W['s'][24][1]+PRE,.38,1000)
# 8. the light falls: D major, everything
f=W['s'][24][1]+PRE+.12;cym(f,1.1,.09);taiko(f,.75);timp(38,f,.6)
strings((38,50,57,62,66,74,78),f,E,.9,3000,.12);choir((62,66,69,74),f,E,.75)
for m in(50,57,62,66,69):horns(m,f,E-f,.36)
for t in(.55,1.1,1.38,1.65):timp(38,f+t,.35)
json.dump(dict(E=E,f=f),open('build/time.json','w'))
q=T(3.4);ir=np.stack([filt(rng.normal(size=len(q)),160,5200)*np.exp(-q*1.9) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
mus=dry[:N]+.75*np.stack([fftconvolve(wet[:,c],ir[:,c])[:N] for c in(0,1)],1)
raw=subprocess.run(['ffmpeg','-v','error','-i','vo/reel1.wav','-af','highpass=65,equalizer=f=170:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1.2:g=1.4,acompressor=threshold=-24dB:ratio=2.4:attack=8:release=140:makeup=1.6,aecho=0.9:0.5:23|41:0.07|0.05,aresample=48000','-ac','1','-f','f32le','-'],capture_output=True).stdout
v=np.frombuffer(raw,np.float32).astype(float);V=np.zeros(N);i=int(PRE*SR);v=v[:N-i];V[i:i+len(v)]=v
sp=fftconvolve(np.abs(V),np.ones(9600)/9600,'same');ac=sp>.12*sp.max();V*=.115/np.sqrt((V[ac]**2).mean())
duck=uniform_filter1d(1-.5*np.clip(sp/(.35*sp.max()),0,1),9600)
mus*=.125/np.sqrt((mus[int(s(16)*SR):int(s(23)*SR)]**2).mean());mus*=np.clip((E-np.arange(N)/SR)/.7,0,1)[:,None]
mx=mus*duck[:,None]+V[:,None];g=10**(-1.8/20)/np.maximum(maximum_filter1d(np.abs(mx).max(1),481),10**(-1.8/20));mx*=uniform_filter1d(g,481)[:,None]
c=10**(-1.8/20);wavfile.write('out/mix.wav',SR,(np.clip(mx,-c,c)*32767).astype(np.int16))
r=lambda x,a,b:20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9)
for n,a,b in(('table',0,s(5)),('counts',s(6),s(9)),('names',s(9),s(12)),('hero',s(14),s(15)),('memorial',s(16),s(23)),('chair',s(23),f),('light',f,E)):print(n,round(a,1),'music',round(r(mus*duck[:,None],a,b),1),'voice',round(r(V,a,b),1))
print('E',E,'light',f)
