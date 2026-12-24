# listen to single sentences closely: ear1.py r2 full 444 927 ... (start seconds)
import sys,json,os,numpy as np,soundfile as sf
os.environ['HF_HUB_OFFLINE']='1'
from faster_whisper import WhisperModel
r,nm=sys.argv[1:3];W=json.load(open(f'{r}/vo/{nm}.json'));y,sr=sf.read(f'{r}/vo/{nm}.wav',dtype='float32');M=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=2)
for t in map(float,sys.argv[3:]):
    i=min(range(len(W)),key=lambda i:abs(W[i]['a']-t));s=W[i];x=y[int((s['a']-.3)*sr):int((s['b']+.3)*sr)];x=np.interp(np.arange(0,len(x),sr/16000),np.arange(len(x)),x).astype(np.float32);print(i,s['s'][:90],'=>',' '.join(q.text for q in M.transcribe(x,beam_size=5)[0]),round(s['b']-s['a'],2),round(float(np.abs(x).max()),2))
