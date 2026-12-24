# narration in the approved voice. Sentences recorded whole; long ones steered to one pace.
# python3 t/voice.py r1 full|reel1..5   -> r1/vo/NAME.wav + .json (sentences with chapter, paragraph, words)
import sys,json,re,os,hashlib,numpy as np,soundfile as sf
from concurrent.futures import ProcessPoolExecutor as Pool
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));O=A+'/../osama-series/t';SR=24000
ON='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split();TE='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def n2(n):return ON[n] if n<20 else TE[n//10]+('-'+ON[n%10] if n%10 else '')
def n3(n):return n2(n) if n<100 else ON[n//100]+' hundred'+(' and '+n2(n%100) if n%100 else '')
def num(n):
    if n<1000:return n3(n)
    if n<10**6:a,b=divmod(n,1000);return n3(a)+' thousand'+((' and ' if b<100 else ' ')+n3(b) if b else '')
    a,b=divmod(n,10**6);return n3(a)+' million'+(' '+num(b) if b else '')
def year(y):return ('two thousand'+(' and '+ON[y%100] if y%100 else '')) if 2000<=y<=2009 else n2(y//100)+' '+(n2(y%100) if y%100>9 else 'hundred' if y%100==0 else 'oh '+ON[y%100])
MO=dict(Jan='January',Feb='February',Mar='March',Apr='April',Jun='June',Jul='July',Aug='August',Sept='September',Sep='September',Oct='October',Nov='November',Dec='December');ML='January February March April May June July August September October November December'.split()
def ordn(n):
    w=n2(n);irr=dict(one='first',two='second',three='third',five='fifth',eight='eighth',nine='ninth',twelve='twelfth');h,_,l=w.rpartition('-');l=irr.get(l) or (l[:-1]+'ieth' if l.endswith('y') else l+'th');return (h+'-' if h else '')+l
def speak(s):
    s=re.sub(r'\b('+'|'.join(MO)+r')\b(?=[ .,?]|$)',lambda m:MO[m[1]],s);mm='|'.join(ML)
    s=re.sub(r'\b(\d{1,2}) ('+mm+r')\b',lambda m:'the '+ordn(int(m[1]))+' of '+m[2],s)
    s=re.sub(r'\bon the\b the','on the',s);cur=lambda q:dict([('$','dollars'),('S$','Singapore dollars'),('£','pounds'),('₦','naira'),('€','euros'),('HK$','Hong Kong dollars')])[q]
    s=re.sub(r'(HK\$|S\$|\$|£|₦|€)([\d,]+)(\.\d+)?( (?:million|billion|trillion))?',lambda m:num(int(m[2].replace(',','')))+(' point '+' '.join(ON[int(c)] for c in m[3][1:]) if m[3] else '')+(m[4] or '')+' '+cur(m[1]),s)
    s=re.sub(r'\b(1[89]\d\d|20\d\d)\b',lambda m:year(int(m[1])),s)
    s=re.sub(r'\b(\d[\d,]*\d|\d)\.(\d+)\b',lambda m:num(int(m[1].replace(',','')))+' point '+' '.join(ON[int(c)] for c in m[2]),s)
    s=re.sub(r'\d[\d,]*\d|\d',lambda m:num(int(m[0].replace(',',''))),s)
    return s.replace('EFCC','E-F-C-C').replace('%',' percent').replace(' US ',' U.S. ').replace('US$','')
LEX=json.load(open(A+'/t/lex.json'))
_v=None
def init():
    global _v
    sys.path.insert(0,O);h=os.getcwd();os.chdir(O);import vo;os.chdir(h);vo.L.update(LEX);vo.rx=re.compile(r'\b('+'|'.join(sorted(map(re.escape,vo.L),key=len,reverse=True))+r')\b');_v=vo
def syl(x):
    n=0
    for w in re.findall(r"[a-z']+",x.lower()):
        c=len(re.findall('[aeiouy]+',w));c-=w.endswith('e') and not w.endswith('le') and c>1;n+=max(1,c)
    return n
def one(a):
    s,pace=a;t=speak(s);k=A+'/build/vc/'+hashlib.md5((t+str(pace)+json.dumps(LEX,sort_keys=True)).encode()).hexdigest()+'.npy'
    if os.path.exists(k):return np.load(k)
    sp=.98
    for i in range(2):
        x=_v.say(t,sp);e=np.convolve(np.abs(x),np.ones(480)/480,'same')>.006;n=syl(t)
        if n<7 or i:break
        q=float(np.clip(sp*(pace*(e.sum()/SR)/n)**.8,.92,1.08))
        if abs(q-sp)<.015:break
        sp=q
    v=x[np.abs(x)>.02];x=x*(.12/np.sqrt((v**2).mean()));np.save(k,x.astype(np.float32));return x
def sents(p):return [s for s in re.split(r'(?<=[.?!])\s+(?=[A-Z0-9$£₦"“])',p) if s]
if __name__=='__main__':
    os.makedirs(A+'/build/vc',exist_ok=True);r=sys.argv[1];D=json.load(open(f'{r}/script.json'));os.makedirs(f'{r}/vo',exist_ok=True)
    with Pool(4,initializer=init) as P:
        for nm in sys.argv[2:]:
            full=nm=='full';J=[]
            for c,ch in enumerate(D['ch'] if full else [dict(p=[D['reels'][int(nm[4])-1]['script']])]):
                for pi,p in enumerate(ch['p']):
                    q=sents(p);J+=[[c,pi,s,i==len(q)-1,i==len(q)-1 and pi==len(ch['p'])-1] for i,s in enumerate(q)]
            X=list(P.map(one,[(j[2],4.9 if full else 5.1) for j in J],chunksize=2));out=[np.zeros(int((.6 if full else .15)*SR))];t=len(out[0]);tl=[];pc=-1
            for j,x in zip(J,X):
                if full and j[0]!=pc and pc>=0:g=int(2.6*SR);out.append(np.zeros(g));t+=g   # chapter card
                pc=j[0];w=j[2].split();sw=[max(2,len(speak(z)))+(4 if z[-1] in ',;' else 1) for z in w];c=np.cumsum([0]+sw)/sum(sw);d=len(x)/SR
                tl.append(dict(c=j[0],p=j[1],s=j[2],a=round(t/SR,3),b=round(t/SR+d,3),w=[[z,round(t/SR+c[k]*d,3)] for k,z in enumerate(w)]))
                g=int(SR*((.85 if j[3] else .42 if len(w)<5 else .34) if full else .22));out+=[x,np.zeros(g)];t+=len(x)+g
            y=np.concatenate(out);sf.write(f'{r}/vo/{nm}.wav',y/np.abs(y).max()*.9,SR);json.dump(tl,open(f'{r}/vo/{nm}.json','w'),ensure_ascii=False,indent=0)
            print(nm,len(tl),'sentences',round(t/SR/60,2),'min',round(sum(len(q['w']) for q in tl)/(t/SR/60)),'wpm',flush=True)
