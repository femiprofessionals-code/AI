# lock word times to what is really heard
import re,json
from faster_whisper import WhisperModel
M=eval(re.search(r"WhisperModel\((.*?)\)",open('judge.py').read()).group(0))
S,_=M.transcribe('build/v5.wav',language='en',word_timestamps=True,condition_on_previous_text=False);o=[w for s in S for w in s.words];D=json.load(open('build/w5.json'));n=lambda s:re.sub(r'\W','',s.lower())
c=0;big=0
for x in D['w']:
    a,b=D['s'][x[1]][:2];m=[w for w in o if n(w.word)==n(x[0]) and a-.1<=w.start<=b and abs(w.start-x[2])<.9]
    if m and x[1] not in(16,27):w=min(m,key=lambda w:abs(w.start-x[2]));big=max(big,abs(w.start-x[2]));x[2:]=[round(w.start,3),round(w.end,3)];c+=1
json.dump(D,open('build/w5.json','w'),indent=0);print('aligned',c,'moved up to',round(big,2));print(' '.join(w.word.strip() for w in o))
print([(x[0],x[2]) for x in D['w'] if x[1] in(8,9,10)])
