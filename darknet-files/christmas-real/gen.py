# expressive narration: python gen.py passage exaggeration cfg seed...
import sys,json,torch,torchaudio,time
torch.set_num_threads(2)
from chatterbox.tts import ChatterboxTTS
t=time.time();m=ChatterboxTTS.from_pretrained('cpu');print('load',time.time()-t,flush=True)
P=json.load(open('say5.json'));ex=float(sys.argv[2]);cf=float(sys.argv[3])
for p in (range(len(P)) if sys.argv[1]=='all' else map(int,sys.argv[1].split(','))):
    for s in sys.argv[4:]:
        t=time.time();torch.manual_seed(int(s)*100+p);w=m.generate(P[p],audio_prompt_path='build/ref.wav',exaggeration=ex,cfg_weight=cf,temperature=.7)
        torchaudio.save(f'build/tk/{p}_{ex}_{cf}_{s}.wav',w,m.sr);print(p,s,round(w.shape[1]/m.sr,2),'s in',round(time.time()-t),flush=True)
