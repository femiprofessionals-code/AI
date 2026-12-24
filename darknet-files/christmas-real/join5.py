# build the narration: best take of each passage, never re-timed, only the silences between sentences are shaped
import json,re,sys,numpy as np,soundfile as sf
P=json.load(open('say5.json'));J=json.load(open('build/judge.json'));SR=24000
PICK=json.load(open('pick5.json'))            # passage -> take
HOLD={5:('and',.45),8:('is',.62)}   # passage -> (word, extra seconds of silence before it)
# silence after every sentence, in seconds
G=[[1.0,.55,.38,.38,.75],[1.1],[.65,1.15],[.55,.55,.95],[.55,.75],[.85,.8,.9,1.2],[.7,.6,.55,.38,.38,.95],[.6,.6,1.1],[.85,0]]
import subprocess
def syl(x):
    n=0
    for w in re.findall(r"[a-z']+",x.lower()):
        c=len(re.findall('[aeiouy]+',w));c-=w.endswith('e') and not w.endswith('le') and c>1;n+=max(1,c)
    return n
def ease(y,f):  # gentle, pitch-true: never more than about a tenth
    if abs(f-1)<.02:return y
    r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'rubberband=tempo={f}:formant=preserved:pitchq=quality:transients=smooth:window=long','-f','f32le','-ar',str(SR),'-'],input=y.astype(np.float32).tobytes(),capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).astype(float)
raw=[];med=[]
for p in range(len(P)):
    x,_=sf.read(f"build/tk/{PICK[str(p)]}.wav");raw.append(x);v=x[np.abs(x)>.02];med.append(np.sqrt((v**2).mean()))
out=[np.zeros(int(.35*SR))];t=.35;S=[];W=[]
norm=lambda s:len(re.findall(r"[A-Za-z0-9',\-]+",s))
for p,x in enumerate(raw):
    x=x/med[p]*.13;w=J[PICK[str(p)]]['w'];ss=re.split(r'(?<=[.?!])\s+',P[p]);
    if p==0:ss=['Look at that chair...']+re.split(r'(?<=[.?!])\s+',P[0].split('... ',1)[1])
    if p==5:ss=['A mother.','A father.',"Somebody's hero.",'A child who left for school... and never came back.']
    if p==8:ss=['Christmas is here.','And that chair... is still empty.']
    # sentence ends are where the recognised words carry end marks; fall back on word counts
    k=0;idx=[]
    for s in ss:
        n=len(s.split());idx.append((k,k+n));k+=n
    assert k==len(w),(p,k,len(w),J[PICK[str(p)]]['text'])
    env=np.convolve(np.abs(x),np.ones(240)/240,'same')
    cuts=[0]
    # a held breath inside a sentence: stretch the quiet that is already there, never cut into a word
    if p in HOLD:
        word,hold=HOLD[p];z=[q for q in w if q[0].strip('.,').lower()==word][-1]
        lo_,hi_=int((z[1]-.12)*SR),int((z[1]+.5)*SR);qz=np.r_[0,env[lo_:hi_]<.012,0];d=np.diff(qz.astype(int));A=np.where(d==1)[0];B=np.where(d==-1)[0];n_=int((B-A).argmax());c_=lo_+int((A[n_]+B[n_])//2)
        print('hold before',word,'natural quiet',round((B[n_]-A[n_])/SR,2),'at',round(c_/SR,2),'word mark',z[1])
        g_=int(hold*SR);x=np.r_[x[:c_],np.zeros(g_),x[c_:]];env=np.r_[env[:c_],np.zeros(g_),env[c_:]];b_=(lo_+B[n_])/SR
        w=[[q[0],q[1],min(q[2],(lo_+A[n_])/SR)] if q[1]<z[1] else [q[0],max(q[1],b_)+hold if q is z else q[1]+hold,q[2]+hold] for q in w]
    for (a,b),(c,d) in zip(idx,idx[1:]):
        i,j=int((w[b-1][1]+.10)*SR),int((w[c][2])*SR);q=env[i:j];lo=q.min();z=np.where(q<=max(lo*1.6,.0025))[0]
        cuts.append(i+int(np.median(z)))
    q=np.where(env>.004)[0];cuts.append(min(len(x),q[-1]+int(.12*SR)));cuts[0]=max(0,q[0]-600)
    for n,(a,b) in enumerate(idx):
        y=x[cuts[n]:cuts[n+1]].copy();e=env[cuts[n]:cuts[n+1]];q=np.where(e>.0045)[0];s0=max(0,q[0]-700);s1=min(len(y),q[-1]+2600);y=y[s0:s1]
        y[:300]*=np.linspace(0,1,300);y[-1800:]*=np.linspace(1,0,1800)**1.5
        r0=syl(ss[n])/(len(y)/SR-.13-(HOLD[p][1] if p in HOLD and n==len(ss)-1 else 0));f=float(np.clip((4.7/r0)**.65,.87,1.05)) if len(ss[n].split())>3 else 1;L0=len(y);y=ease(y,f);k0=len(y)/L0
        S.append([round(t+.03,3),round(t+len(y)/SR-.1,3),ss[n]])
        o0=(cuts[n]+s0)/SR;W+=[[r[0],len(S)-1,round(max(t,t+(r[1]-o0)*k0),3),round(t+(r[2]-o0)*k0,3)] for r in w[a:b]]
        g=G[p][n]*.78;out+=[y,np.zeros(int(g*SR))];t+=len(y)/SR+int(g*SR)/SR
y=np.concatenate(out);sf.write('build/v5.wav',y/np.abs(y).max()*.9,SR);json.dump(dict(end=t,s=S,w=W),open('build/w5.json','w'),indent=0)
print('TOTAL',round(t,2));[print(i,*s) for i,s in enumerate(S)]
