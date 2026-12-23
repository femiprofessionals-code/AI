# word timings by forced alignment, sentence by sentence
import json,sys,re,numpy as np,soundfile as sf
from scipy.signal import resample_poly
import pocketsphinx as ps, os
import vo
MD=ps.get_model_path()
D=ps.Decoder(hmm=MD+'/en-us/en-us',dict=MD+'/en-us/cmudict-en-us.dict',lm=None,loglevel='FATAL')
I=[('dʒ','JH'),('tʃ','CH'),('eɪ','EY'),('aɪ','AY'),('ɔɪ','OY'),('aʊ','AW'),('əʊ','OW'),('oʊ','OW'),('iə','IH AH'),('ɪə','IH AH'),('eə','EH'),('ʊə','UH AH'),('ɑː','AA'),('ɔː','AO'),('ɜː','ER'),('iː','IY'),('uː','UW'),('ɑ','AA'),('ɒ','AA'),('ɔ','AO'),('æ','AE'),('ʌ','AH'),('ə','AH'),('ɐ','AH'),('ɚ','ER'),('ɛ','EH'),('e','EH'),('ɪ','IH'),('i','IY'),('ʊ','UH'),('u','UW'),('a','AE'),('θ','TH'),('ð','DH'),('ʃ','SH'),('ʒ','ZH'),('ŋ','NG'),('ɹ','R'),('r','R'),('ɡ','G'),('g','G'),('j','Y'),('ɾ','T'),('ʔ','T'),('x','K')]+[(c,c.upper()) for c in 'bdfklmnpstvwz']+[('h','HH')]
def arpa(ip):
    o=[];i=0;ip=re.sub(r'[ˈˌ]','',ip)
    while i<len(ip):
        for a,b in I:
            if ip.startswith(a,i):o.append(b);i+=len(a);break
        else:i+=1
    return ' '.join(o)
seen={}
def key(w):
    c=re.sub(r"[^a-zé']","",w.lower()).strip("'")
    if not c:return None
    if c in seen:return seen[c]
    base=c[:-2] if c.endswith("'s") else c
    cap=[v for k,v in vo.L.items() if k.lower()==base]
    if not cap and D.lookup_word(c):seen[c]=c;return c
    ph=arpa((cap[0]+('z' if base!=c else '')) if cap else vo.k.tokenizer.phonemize(c,'en-gb'))
    n='zz'+re.sub("[^a-z]","",c);D.add_word(n,ph,True);seen[c]=n;return n
def run(n):
    S=json.load(open(f'vo/{n}.json'));x,_=sf.read(f'vo/{n}.wav');bad=0;W=[]
    for si,s in enumerate(S):
        a=x[max(0,int(s['a']*24000)-1200):int(s['b']*24000)+1200];off=max(0,s['a']-.05)
        y=(np.clip(resample_poly(a,2,3),-1,1)*32000).astype('<i2').tobytes()
        parts=[];keys=[]
        for i,(d,sp) in enumerate(s['w']):
            for t in re.split(r'[\s\-]+',sp):
                q=key(t)
                if q:parts.append(i);keys.append(q)
        try:
            D.set_align_text(' '.join(keys));D.start_utt();D.process_raw(y,full_utt=True);D.end_utt()
            sg=[g for g in D.seg() if not g.word.startswith(('<','['))];assert len(sg)==len(keys)
            T={}
            for g,i in zip(sg,parts):
                u,v=off+g.start_frame/100,off+(g.end_frame+1)/100;T[i]=(min(u,T[i][0]) if i in T else u,v)
        except Exception as e:
            bad+=1;L=np.cumsum([0]+[len(b)+1 for _,b in s['w']]);L=L/L[-1]*(s['b']-s['a'])+s['a'];T={i:(L[i],L[i+1]) for i in range(len(s['w']))}
        for i,(d,sp) in enumerate(s['w']):
            u,v=T.get(i,(None,None));
            if u is None:u=v=W[-1][3] if W else s['a']
            W.append([d,si,round(float(u),3),round(float(v),3)])
    json.dump(dict(end=len(x)/24000,s=[[round(q['a'],3),round(q['b'],3)] for q in S],w=W),open(f'vo/{n}.w.json','w'),ensure_ascii=False)
    print(n,'sentences',len(S),'fallback',bad)
for n in sys.argv[1:]:run(n)
