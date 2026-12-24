# score every take: are the words right, how fast, how alive is the pitch
import glob,re,json,sys,numpy as np,parselmouth
from faster_whisper import WhisperModel
P=json.load(open('say5.json'));m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4)
n=lambda s:re.sub(r"[^a-z' ]",' ',s.lower().replace('-',' ').replace('dark net','darknet').replace('24,000','twenty four thousand').replace('7,000','seven thousand').replace('1,300','thirteen hundred')).split()
def wer(a,b):
    d=np.arange(len(b)+1)
    for i,x in enumerate(a,1):
        p=d.copy();d[0]=i
        for j,y in enumerate(b,1):d[j]=min(p[j]+1,d[j-1]+1,p[j-1]+(x!=y))
    return int(d[-1])
try:R=json.load(open('build/judge.json'))
except:R={}
for f in sorted(glob.glob('build/tk/*.wav')):
    k=f.split('/')[-1][:-4];p=int(k.split('_')[0])
    if k in R or p>=len(P) or '0.65' in k:continue
    s,_=m.transcribe(f,word_timestamps=True,beam_size=5,language='en');w=[x for q in s for x in q.words];t=' '.join(x.word.strip() for x in w)
    sp=sum(min(x.end-x.start,.8) for x in w);so=parselmouth.Sound(f);F=so.to_pitch(None,70,320).selected_array['frequency'];F=F[F>0]
    gaps=[round(b.start-a.end,2) for a,b in zip(w,w[1:]) if b.start-a.end>.25]
    R[k]=dict(err=wer(n(P[p]),n(t)),rate=round(len(w)/max(sp,.1),2),f0=round(float(np.median(F))),var=round(float(12*np.std(np.log2(F))),2),dur=round(so.duration,2),gaps=gaps,text=t,w=[[x.word.strip(),round(x.start,2),round(x.end,2)] for x in w])
    print(k,R[k]['err'],'rate',R[k]['rate'],'f0',R[k]['f0'],'var',R[k]['var'],R[k]['dur'],gaps,t[:200],flush=True)
json.dump(R,open('build/judge.json','w'))
