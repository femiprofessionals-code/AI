# one narrator, one speed: whole passages in one breath, only the silences are edited
import sys,json,re,numpy as np,soundfile as sf
import os;sys.path.insert(0,os.path.abspath('../osama-series/t'))
H=os.getcwd();os.chdir('../osama-series/t');import vo;os.chdir(H)
vo.L.update({'Darknet':'dˈɑːknɛt','Africa':'ˈæfɹɪkə','Pakistan':'pˌɑːkɪstˈɑːn'});vo.rx=re.compile(r'\b('+'|'.join(sorted(vo.L,key=len,reverse=True))+r')\b')
S=json.load(open('lines4.json'))   # passages: [[sentence, pause after], ...]
SP=float(sys.argv[1])
def cut(x):
    q=np.where(np.abs(x)>.01)[0];return x[max(0,q[0]-500):q[-1]+1800].copy()
buf=[np.zeros(1200)];t=1200;tl=[]
for P in S:
    x,_=vo.k.create(' '.join(vo.phon(s) for s,_ in P),voice=vo.V,speed=SP,is_phonemes=True);x=cut(x)
    json.dump([],open('/dev/null','w'));tl.append((t,len(x),P));buf+=[x,np.zeros(int(P[-1][1]*24000))];t+=len(x)+int(P[-1][1]*24000)
    # silences inside the passage
    e=np.convolve(np.abs(x),np.ones(480)/480,'same')<.006;r=[];a=None
    for i in range(0,len(e),120):
        if e[i] and a is None:a=i
        if not e[i] and a is not None:
            if i-a>3000:r.append((round(a/24000,2),round(i/24000,2)))
            a=None
    print(round(len(x)/24000,2),[s for s,_ in P],r)
y=np.concatenate(buf);sf.write('build/v4.wav',y,24000);print('TOTAL',len(y)/24000)
