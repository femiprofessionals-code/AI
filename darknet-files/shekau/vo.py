import json,re,sys,os,numpy as np,soundfile as sf
import onnxruntime as ort
from kokoro_onnx import Kokoro
o=ort.SessionOptions();o.intra_op_num_threads=1;o.inter_op_num_threads=1
k=Kokoro.from_session(ort.InferenceSession('tts/kokoro.onnx',o,providers=['CPUExecutionProvider']),'tts/voices.bin')
V=.5*k.get_voice_style('bm_daniel')+.5*k.get_voice_style('am_onyx')
L={'Abubakar': 'ˌæbuːbˈækɑː', 'Mohammed': 'məhˈæmɪd', 'Shekau': 'ʃˈɛkaʊ', "Shekau's": 'ʃˈɛkaʊz', 'Boko Haram': 'bˈəʊkəʊ hæɹˈɑːm', 'Chibok': 'tʃˈiːbɒk', 'Sambisa': 'sæmbˈiːsə', 'Maiduguri': 'mˌaɪdˈuːɡəɹi', 'Borno': 'bˈɔːnəʊ', 'Yobe': 'jˈəʊbeɪ', 'Adamawa': 'ˌædəmˈɑːwə', 'Tarmuwa': 'tɑːmˈuːwə', 'Bauchi': 'bˈaʊtʃi', 'Abuja': 'əbˈuːdʒə', 'Kanuri': 'kənˈʊəɹi', 'Hausa': 'hˈaʊsə', 'Mandara': 'mændˈɑːɹə', 'Gwoza': 'ɡwˈəʊzə', 'Baga': 'bˈɑːɡə', 'Dapchi': 'dˈæptʃi', 'ISWAP': 'ˈɪswɒp', 'JAS': 'dʒˌeɪ eɪ ˈɛs', 'ISIS': 'ˈaɪsɪs', 'Yusuf': 'jˈuːsʊf', 'Abu Musab': 'ˈæbuː mˈuːsæb', 'Abu Bakr': 'ˈæbuː bˈækə', 'al-Barnawi': 'æl bɑːnˈɑːwi', 'Al-Barnawi': 'æl bɑːnˈɑːwi', 'al-Baghdadi': 'æl bæɡdˈædi', 'Habib': 'hæbˈiːb', "Jama'atu": 'dʒˌæmɑːˈɑːtuː', 'Ahlis': 'ˈɑːlɪs', 'Sunna': 'sˈʊnə', "Lidda'awati": 'lˌɪdɑːˈɑːwəti', 'wal-Jihad': 'wæl dʒɪhˈɑːd', 'Isa Ali': 'ˈiːsə ˈɑːli', 'Pantami': 'pæntˈɑːmi', 'Bakura': 'bækˈuːɹə', 'Sahalaba': 'sˌɑːhəlˈɑːbə', 'Abu Fatima': 'ˈæbuː fˈætɪmə', 'HumAngle': 'hˈjuːmæŋɡəl', 'Orkar': 'ˈɔːkɑː', 'Reuters': 'ɹˈɔɪtəz', 'Niger': 'niːʒˈeə', 'BBC': 'bˌiː biː sˈiː', 'caliphate': 'kˈælɪfeɪt'}
M='January February March April May June July August September October November December'
rx=re.compile(r'\b('+'|'.join(sorted(L,key=len,reverse=True))+r')\b')
ON='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split();TE='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
n2=lambda n:ON[n] if n<20 else TE[n//10]+('-'+ON[n%10] if n%10 else '')
OR={5:'fifth',7:'seventh',14:'fourteenth',15:'fifteenth',19:'nineteenth',21:'twenty-first',23:'twenty-third',30:'thirtieth'}
def num(w,nx,n3=''):
    n=int(w.replace(',',''))
    if ',' in w:return {1000:'one thousand',2000:'two thousand',35000:'thirty-five thousand',350000:'three hundred and fifty thousand'}[n]
    if re.match(M.replace(' ','|'),nx or ''):return 'the '+OR[n]+' of'
    if n==14 and nx=='to' :return 'the fourteenth'
    if n==276:return 'two hundred and seventy-six'
    if 2000<=n<=2009:return 'two thousand'+(' and '+ON[n-2000] if n>2000 else '')
    if n>1000:return n2(n//100)+' '+n2(n%100)
    return n2(n)
def toks(s):
    w=s.split();out=[]
    for i,x in enumerate(w):
        m=re.match(r'^(\d[\d,]*\d|\d)(\W*)$',x)
        d=re.match(r'^(\d{4})s(\W*)$',x)
        if x.startswith('2000s'):out.append((x,'two thousands'+x[5:]));continue
        if d:out.append((x,n2(int(d[1][:2]))+' '+{50:'fifties',60:'sixties',70:'seventies',80:'eighties',90:'nineties'}[int(d[1][2:])]+d[2]));continue
        out.append((x,num(m[1],w[i+1] if i+1<len(w) else '')+m[2] if m else x))
    return out
def phon(s):
    out='';p=0
    for m in list(rx.finditer(s))+[None]:
        g=s[p:m.start()] if m else s[p:]
        l=re.match(r"\s*('s\b)?[,.;:?!]*",g)[0];body=g[len(l):];out=out.rstrip()+l.strip().replace("'s",'z')+' '
        if body.strip():out+=k.tokenizer.phonemize(body.strip(),'en-gb').strip()+' '
        if m:out+=L[m[0]]+' ';p=m.end()
    return re.sub(r' +([,.;:?!])',r'\1',re.sub(' +',' ',out)).strip()
def say(s,sp):
    x,_=k.create(phon(s),voice=V,speed=sp,is_phonemes=True)
    q=np.where(abs(x)>.012)[0];x=x[max(0,q[0]-600):q[-1]+1400].copy();x[:240]*=np.linspace(0,1,240);x[-240:]*=np.linspace(1,0,240);return x
if __name__=='__main__':
    os.makedirs('vo',exist_ok=True);S=json.load(open('script.json'))
    for n in sys.argv[1:]:
        reel=n[0]=='r';buf=[np.zeros(2400)];t=2400;tl=[]
        for p in S[n]['paras']:
            ss=re.split(r'(?<=[.?!])\s+',p)
            for j,s in enumerate(ss):
                T=toks(s);x=say(' '.join(b for _,b in T),.985 if reel else 1.01);tl.append(dict(a=t/24000,b=(t+len(x))/24000,w=T));last=j==len(ss)-1
                g=.2 if reel else (.6 if last else .28)
                if not reel and last and len(p.split())<16:g=.7
                buf+= [x,np.zeros(int(g*24000))];t+=len(x)+int(g*24000)
        y=np.concatenate(buf);nw=sum(len(s['w']) for s in tl);sf.write(f'vo/{n}.wav',y,24000);json.dump(tl,open(f'vo/{n}.json','w'),ensure_ascii=False)
        print(n,round(len(y)/24000,1),'s',round(nw/len(y)*24000*60),'wpm',flush=True)
