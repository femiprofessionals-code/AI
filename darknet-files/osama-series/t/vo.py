import json,re,sys,os,numpy as np,soundfile as sf
import onnxruntime as ort
from kokoro_onnx import Kokoro
o=ort.SessionOptions();o.intra_op_num_threads=1;o.inter_op_num_threads=1
k=Kokoro.from_session(ort.InferenceSession('../tts/kokoro.onnx',o,providers=['CPUExecutionProvider']),'../tts/voices.bin')
V=.5*k.get_voice_style('bm_daniel')+.5*k.get_voice_style('am_onyx')
L={'Osama': 'əʊsˈɑːmə', 'bin Laden': 'bɪn lˈɑːdən', 'bin Ladens': 'bɪn lˈɑːdənz', 'Binladin': 'bɪnlˈɑːdɪn', 'Muhammad': 'muːhˈæməd', 'Jeddah': 'dʒˈɛdə', 'Riyadh': 'ɹiːjˈɑːd', 'Al-Thager': 'æl θˈɑːɡə', 'Abdulaziz': 'ˌæbduːl ɑːzˈiːz', 'Qutb': 'kˈʊtəb', 'Abdullah': 'æbdˈuːlə', 'Azzam': 'ɑːzˈɑːm', 'Najwa': 'nˈædʒwɑː', 'Alia': 'ˈɑːliə', 'Hamida': 'hɑːmˈiːdə', 'Mecca': 'mˈɛkə', 'Medina': 'mɛdˈiːnə', 'Abbottabad': 'əbˈɒtəbˌæd', 'al-Qaeda': 'æl kˈɑːiːdə', 'Al-Qaeda': 'æl kˈɑːiːdə', 'Salem': 'sˈɑːlɛm', 'Sayyid': 'sˈaɪɪd', 'Yemeni': 'jˈɛməni', 'Yemen': 'jˈɛmən', 'Saudi': 'sˈaʊdi', 'Saudis': 'sˈaʊdiz', 'CIA': 'sˌiː aɪ ˈeɪ', 'FBI': 'ˌɛf biː ˈaɪ', 'Azzams': 'ɑːzˈɑːmz', 'Peshawar': 'pɛʃˈɑːwə', 'Maktab al-Khidamat': 'mæktˈæb æl kˌiːdæmˈæt', 'mujahideen': 'mˌuːdʒəhɪdˈiːn', 'Mujahideen': 'mˌuːdʒəhɪdˈiːn', 'Jaji': 'dʒˈɑːdʒi', 'Zawahiri': 'zɑːwˈɑːhɪɹi', 'al-Zawahiri': 'æl zɑːwˈɑːhɪɹi', 'Al-Zawahiri': 'æl zɑːwˈɑːhɪɹi', 'Ayman': 'ˈaɪmən', 'Kabul': 'kˈɑːbʊl', 'Khartoum': 'kɑːtˈuːm', 'Turabi': 'tʊɹˈɑːbi', 'al-Turabi': 'æl tʊɹˈɑːbi', 'Hassan': 'hæsˈɑːn', 'Wadi al-Aqiq': 'wˈɑːdi æl əkˈiːk', 'Erwa': 'ˈɛəwɑː', 'Elfatih': 'ɛlfˈɑːtɪ', 'Mubarak': 'muːbˈæɹək', 'Hosni': 'hˈɒzni', 'Jalalabad': 'dʒəlˈɑːləbˌæd', 'Kandahar': 'kˈændəhˌɑː', 'Omar': 'ˈəʊmɑː', 'Mullah': 'mˈʌlə', 'Mohammed': 'məhˈæmɪd', 'Tarnak': 'tˈɑːnæk', 'Mazar-i-Sharif': 'mæzˈɑːɹ i ʃəɹˈiːf', 'Hazara': 'həzˈɑːɹə', 'Burhanuddin': 'bɜːhɑːnuːdˈiːn', 'Rabbani': 'ɹæbˈɑːni', 'Abdul Rasul': 'ˈæbdʊl ɹæsˈuːl', 'Sayyaf': 'saɪˈɑːf', 'Khalden': 'kˈældən', 'al-Farouk': 'æl fæɹˈuːk', 'Khost': 'kˈəʊst', 'Tora Bora': 'tˈɔːɹə bˈɔːɹə', 'Nairobi': 'naɪɹˈəʊbi', 'Dar es Salaam': 'dˌɑːɹ ɛs səlˈɑːm', 'Aden': 'ˈeɪdən', 'Ramzi': 'ɹˈæmzi', 'Yousef': 'jˈuːsəf', 'Addis Ababa': 'ˈædɪs ˈæbəbə', 'Hamza': 'hˈæmzə', 'Khairiah': 'kaɪɹˈiːə', 'Sabar': 'səbˈɑː', 'Ghanem': 'ɡˈɑːnəm', 'Siham': 'siːhˈæm', 'Amal': 'əmˈɑːl', 'al-Sadah': 'æl sˈɑːdə', 'Khadijah': 'kædˈiːdʒə', 'Sharif': 'ʃəɹˈiːf', 'Iman': 'iːmˈɑːn', 'Khalid': 'kˈɑːlɪd', 'Saad': 'sˈɑːd', 'Ahmed': 'ˈɑːmɛd', 'Ibori': 'ɪbˈɔːɹi', 'Sheikh': 'ʃˈeɪk', 'KSM': 'kˌeɪ ɛs ˈɛm', 'Abu': 'ˈæbuː', 'Zubaydah': 'zuːbˈeɪdə', 'Zayn al-Abidin': 'zˈeɪn æl ˌɑːbɪdˈiːn', 'Husayn': 'huːsˈeɪn', 'Mukhtar': 'mˈʊktɑː', 'al-Kuwaiti': 'æl kuːwˈeɪti', 'Al-Kuwaiti': 'æl kuːwˈeɪti', 'Ibrahim': 'ˈɪbɹəhˌiːm', 'Saeed': 'saɪˈiːd', 'Rawalpindi': 'ɹˌɔːlpˈɪndi', 'Guantanamo': 'ɡwɑːntˈɑːnəmˌəʊ', 'Qatar': 'kˈætɑː', 'Chibok': 'tʃˈiːbɒk', 'Gaddafi': 'ɡədˈæfi', 'Bashir': 'bæʃˈɪə', 'al-Bashir': 'æl bæʃˈɪə', 'Tehran': 'tɛəɹˈɑːn', 'Hellfire': 'hˈɛlfaɪə', 'Coll': 'kˈɒl', 'DNA': 'dˌiː ɛn ˈeɪ', 'USS': 'jˌuː ɛs ˈɛs', 'Kuwait': 'kuːwˈeɪt', 'Sudan': 'suːdˈɑːn', 'Kenya': 'kˈɛnjə', 'Khyber': 'kˈaɪbə'}
M='January February March April May June July August September October November December'
rx=re.compile(r'\b('+'|'.join(sorted(L,key=len,reverse=True))+r')\b')
ON='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split();TE='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
n2=lambda n:ON[n] if n<20 else TE[n//10]+('-'+ON[n%10] if n%10 else '')
OR={1:'first',2:'second',7:'seventh',11:'eleventh',12:'twelfth',14:'fourteenth',18:'eighteenth',25:'twenty-fifth',26:'twenty-sixth',27:'twenty-seventh',31:'thirty-first'}
MX=re.compile(M.replace(' ','|'))
def num(w,nx,pv=''):
    n=int(w.replace(',',''))
    if MX.match(nx or ''):return 'the '+OR[n]+' of'
    if MX.match(pv or '') and n<32:return 'the '+OR[n]
    if n==1267:return 'twelve sixty-seven'
    if 100<n<1000:return ON[n//100]+' hundred and '+n2(n%100)
    if 2000<=n<=2009:return 'two thousand'+(' and '+ON[n-2000] if n>2000 else '')
    if n>1000:return n2(n//100)+' '+n2(n%100)
    return n2(n)
def toks(s):
    w=s.split();out=[]
    for i,x in enumerate(w):
        m=re.match(r'^(\d[\d,]*\d|\d)(\W*)$',x)
        d=re.match(r'^(\d{4})s(\W*)$',x)
        if x.strip('.,')=='9/11':out.append((x,'nine eleven'+x[4:]));continue
        if x.strip('.,')=='03':out.append((x,'three'+x[2:]));continue
        if x=='6:18':out.append((x,'six eighteen'));continue
        if x.startswith('2000s'):out.append((x,'two thousands'+x[5:]));continue
        if d:out.append((x,n2(int(d[1][:2]))+' '+{50:'fifties',60:'sixties',70:'seventies',80:'eighties',90:'nineties'}[int(d[1][2:])]+d[2]));continue
        out.append((x,num(m[1],w[i+1] if i+1<len(w) else '',w[i-1] if i else '')+m[2] if m else x))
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
