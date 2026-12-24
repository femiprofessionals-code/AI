# what does a listener hear? transcribe voice alone and the mix, and time every caption against the sound
import sys,re,json
from faster_whisper import WhisperModel
M=eval(re.search(r"WhisperModel\((.*?)\)",open('judge.py').read()).group(0))
S,_=M.transcribe(sys.argv[1],language='en',word_timestamps=True,condition_on_previous_text=False);o=[w for s in S for w in s.words]
W=json.load(open('build/w5.json'))['w'];n=lambda s:re.sub(r'\W','',s.lower());d=[]
for w,i,a,b in W:
    c=[x for x in o if n(x.word)==n(w) and abs(x.start-a)<.6]
    if c:d.append(min(abs(x.start-a) for x in c))
print(sys.argv[1],'|',' '.join(w.word.strip() for w in o)[-330:],'| matched',len(d),'/',len(W),'worst offset',round(max(d),2))
print([(x.word,round(x.start,2)) for x in o][-6:],[(x[0],x[2]) for x in W][-6:])
print('offsets over .3:',[(w,a) for w,i,a,b in W for c in [[abs(x.start-a) for x in o if n(x.word)==n(w) and abs(x.start-a)<.7]] if c and min(c)>.3])
