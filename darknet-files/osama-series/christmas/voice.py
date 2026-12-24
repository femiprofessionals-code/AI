# voice for the Christmas short: per-sentence pace, slow on the chair lines
import sys,json,re,numpy as np,soundfile as sf;sys.path.insert(0,'../t')
import vo
vo.L.update({'PLAC':'plˈæk','PICSS':'pˈɪks','Darknet':'dˈɑːknɛt','Africa':'ˈæfɹɪkə','Pakistan':'pˌɑːkɪstˈɑːn'});vo.rx=re.compile(r'\b('+'|'.join(sorted(vo.L,key=len,reverse=True))+r')\b')
N={'23,872':'twenty-three thousand eight hundred and seventy-two','3,747':'three thousand seven hundred and forty-seven','3,380':'three thousand three hundred and eighty','639':'six hundred and thirty-nine','704':'seven hundred and four','2026':'twenty twenty-six','2025':'twenty twenty-five'}
# sentence | speed | pause after
S=json.load(open('lines.json'));K=float(sys.argv[1]) if len(sys.argv)>1 else 1
buf=[np.zeros(1200)];t=1200;tl=[]
for s,sp,g in S:
    T=[]
    for x in s.split():
        m=re.match(r'^([\d,]*\d)(\W*)$',x);T.append((x,N[m[1]]+m[2] if m else x))
    x=vo.say(' '.join(b for _,b in T),sp*(1 if 'chair' in s or any(x in s for x in('coming home','hero','memorial')) else K));tl.append(dict(a=t/24000,b=(t+len(x))/24000,w=T));print(round(t/24000,2),round(len(x)/24000,2),s)
    buf+=[x,np.zeros(int(g*24000))];t+=len(x)+int(g*24000)
y=np.concatenate(buf);sf.write('vo/reel1.wav',y,24000);json.dump(tl,open('vo/reel1.json','w'));print('TOTAL',len(y)/24000)
