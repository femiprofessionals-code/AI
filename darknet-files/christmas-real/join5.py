# build the narration: best take of each passage, never re-timed, only the silences between sentences are shaped
import json,re,sys,numpy as np,soundfile as sf
P=json.load(open('say5.json'));J=json.load(open('build/judge.json'));SR=24000
PICK=json.load(open('pick5.json'))            # passage -> take
# silence after every sentence, in seconds
G=[[1.0,.55,.38,.38,.75],[1.1],[.65,1.15],[.55,.55,.95],[.55,.75],[.5,.5,.75,1.2],[.7,.6,.55,.38,.38,.95],[.6,.6,1.1],[.85,0]]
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
    for (a,b),(c,d) in zip(idx,idx[1:]):
        i,j=int((w[b-1][1]+.10)*SR),int((w[c][2])*SR);q=env[i:j];lo=q.min();z=np.where(q<=max(lo*1.6,.0025))[0]
        cuts.append(i+int(np.median(z)))
    q=np.where(env>.004)[0];cuts.append(min(len(x),q[-1]+int(.12*SR)));cuts[0]=max(0,q[0]-600)
    for n,(a,b) in enumerate(idx):
        y=x[cuts[n]:cuts[n+1]].copy();e=env[cuts[n]:cuts[n+1]];q=np.where(e>.0045)[0];s0=max(0,q[0]-700);s1=min(len(y),q[-1]+2600);y=y[s0:s1]
        y[:300]*=np.linspace(0,1,300);y[-1800:]*=np.linspace(1,0,1800)**1.5
        off=t-(cuts[n]+s0)/SR;S.append([round(t+.03,3),round(t+len(y)/SR-.1,3),ss[n]])
        W+=[[r[0],len(S)-1,round(max(t,r[1]+off),3),round(r[2]+off,3)] for r in w[a:b]]
        g=G[p][n];out+=[y,np.zeros(int(g*SR))];t+=len(y)/SR+int(g*SR)/SR
y=np.concatenate(out);sf.write('build/v5.wav',y/np.abs(y).max()*.9,SR);json.dump(dict(end=t,s=S,w=W),open('build/w5.json','w'),indent=0)
print('TOTAL',round(t,2));[print(i,*s) for i,s in enumerate(S)]
