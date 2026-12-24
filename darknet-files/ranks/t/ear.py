# listen to the narration and list sentences that do not come through. ear.py r1 full [part n]
import sys,json,re,os,numpy as np,soundfile as sf,difflib
os.environ['HF_HUB_OFFLINE']='1'
from faster_whisper import WhisperModel
r,nm,k,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);W=json.load(open(f'{r}/vo/{nm}.json'));y,sr=sf.read(f'{r}/vo/{nm}.wav',dtype='float32')
W=W[len(W)*k//n:len(W)*(k+1)//n];a,b=W[0]['a']-.1,W[-1]['b']+.2;x=y[int(a*sr):int(b*sr)];x=np.interp(np.arange(0,len(x),sr/16000),np.arange(len(x)),x).astype(np.float32)
M=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=1);H=[w for s in M.transcribe(x,word_timestamps=True,beam_size=1,condition_on_previous_text=False)[0] for w in s.words]
N=lambda t:re.sub(r'[^a-z ]','',t.lower())
for s in W:
    h=' '.join(w.word.strip() for w in H if s['a']-.15<=a+(w.start+w.end)/2<=s['b']+.2)
    A,B=N(s['s']).split(),N(h).split();q=difflib.SequenceMatcher(None,A,B).ratio()
    if q<.8:print(round(s['a']),round(q,2),'|',s['s'][:110],'=>',h[:110])
