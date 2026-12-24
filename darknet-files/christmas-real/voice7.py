# the approved narrator ("Keep this voice"): every sentence recorded whole, all at one matched pace, silences by hand
import sys,json,re,os,numpy as np,soundfile as sf
sys.path.insert(0,os.path.abspath('../osama-series/t'));H=os.getcwd();os.chdir('../osama-series/t');import vo;os.chdir(H)
vo.L.update({'chair':'tʃˈɛː','grieve':'ɡɹˈiːv',"they're":'ðɛː','Darknet':'dˈɑːknɛt','Africa':'ˈæfɹɪkə','Pakistan':'pˌɑːkɪstˈɑːn'});vo.rx=re.compile(r'\b('+'|'.join(sorted(vo.L,key=len,reverse=True))+r')\b')
SR=24000;PACE=4.7   # syllables a second, everywhere
# sentence | pause after; a second part after "|" follows a held breath
S=[["Look at that chair.",.95],["Somebody should be sitting there this Christmas.",.55],["Eating.",.36],["Laughing.",.36],["Arguing over the last piece of meat.",.75],["But they're not coming home.",1.05],
["Somewhere, a mother still cooks too much food.",.6],["Somebody still waits by the window.",1.0],
["Across Africa, in one year, nearly twenty-four thousand people were killed in militant violence.",.6],["In Nigeria, more than seven thousand, killed or taken away.",.6],["In Pakistan, more than thirteen hundred killed.",.95],
["But families don't grieve numbers.",.5],["They grieve names.",.75],["A mother.",.6],["A father.",.6],["Somebody's hero.",.75],["A child who left for school,|.6|and never came back.",1.1],
["They deserve more than a number.",.6],["We want to tell their story.",.6],["One hour, here on Darknet Files.",.55],["No blood.",.35],["No show.",.35],["Just their names.",.9],["Should we make it?",.6],["Write, remember.|.22|Then, their name.",.7],["Let one family know, we haven't forgotten.",1.0],["Christmas is here.",.85],["And that chair,|.85|is still empty.",0]]
def syl(x):
    n=0
    for w in re.findall(r"[a-z']+",x.lower()):
        c=len(re.findall('[aeiouy]+',w));c-=w.endswith('e') and not w.endswith('le') and c>1;n+=max(1,c)
    return n
def say(s):
    fix=.88 if s=='They grieve names.' else 0;sp=fix or .94   # that speed says 'grieve' most clearly
    for _ in range(3):
        x=vo.say(s,sp);v=len(x)-2000
        # commas breathe, so count only the voiced part
        e=np.convolve(np.abs(x),np.ones(480)/480,'same')>.006;r=syl(s)/(e.sum()/SR);f=np.clip((PACE*(1 if syl(s)>4 else .82)/r)**.8,.8,1.25);n=float(np.clip(sp*f,.90,1.04))
        if fix or abs(n-sp)<.01:break
        sp=n
    v=x[np.abs(x)>.02];return x*(.12/np.sqrt((v**2).mean())),sp,r
out=[np.zeros(int(.35*SR))];t=int(.35*SR);SS=[];W=[];R=[]
for i,(s,g) in enumerate(S):
    q=s.split('|');a0=t;txt=[]
    for j,z in enumerate(q):
        if j%2:n=int(float(z)*SR);out.append(np.zeros(n));t+=n;continue
        x,sp,r=say(z);wd=z.replace('Darknet','Dark Net').split();c=np.cumsum([0]+[len(w)+1 for w in wd]);c=c/c[-1]
        W+=[[w,i,round((t+c[k]*len(x))/SR,3),round((t+c[k+1]*len(x))/SR,3)] for k,w in enumerate(wd)];out.append(x);t+=len(x);R.append((round(r,2),round(sp,2),z))
    SS.append([round(a0/SR+.02,3),round(t/SR-.05,3),s]);n=int(g*.75*SR);out.append(np.zeros(n));t+=n
y=np.concatenate(out);sf.write('build/v5.wav',y/np.abs(y).max()*.9,SR);json.dump(dict(end=t/SR,s=SS,w=W),open('build/w5.json','w'),indent=0)
for r in R:print(*r)
L=np.array([r[0] for r in R if syl(r[2])>4]);print('TOTAL',round(t/SR,2),'pace',L.mean().round(2),'spread',(L.std()/L.mean()).round(3))
