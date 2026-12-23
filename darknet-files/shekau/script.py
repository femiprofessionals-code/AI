# narration text from the supplied script, with the wording fixes listed in FIX
import re,json,sys
t=open(sys.argv[1]).read().replace('\f','\n\n')
b=t[t.index('COLD OPEN - THE CAMERA'):t.index('[Visual: end card.')]
b=re.sub(r'\[.*?\]','\n\n',b,flags=re.S)
b=re.sub(r'^(COLD OPEN|CHAPTER \d) - (.*)$',lambda m:'\n\n@@'+m[2]+'\n\n',b,flags=re.M)
ch=[]
for p in re.split(r'\n\s*\n',b):
    p=re.sub(r'\s+',' ',p).strip()
    if not p:continue
    if p[:2]=='@@':ch.append([p[2:],[]]);continue
    L=ch[-1][1]
    if L and L[-1][-1] not in '.?!':L[-1]+=' '+p
    else:L.append(p)
FIX=[
("conflict- attributable","conflict-attributable"),("Bakr al- Baghdadi","Bakr al-Baghdadi"),
("That film stays with the girls and their families. This film follows","That video stays with the girls and their families. This video follows"),
("Whether every detail of that account is true is his claim, labelled as such. The political","That account is his claim, and it cannot be independently checked. The political"),
("another video showed girls in captivity, and a spokesman proposed exchanging them for detained fighters.","another video showed girls in captivity, and Shekau proposed exchanging them for detained fighters."),
("Comparisons vary, so treat the image carefully. The human","Comparisons vary. The human"),
("The exact toll remains disputed. Label it that way. A disputed","The exact toll remains disputed. A disputed"),
("Those were the stated reasons in rival accounts. Treat motive claims as attributed, not as a court verdict. The outcome","Those were the stated reasons in rival accounts. They are claims, not a court verdict. The outcome"),
("not independently proven in court. Label it as such. Still,","not independently proven. Still,"),
("What happened next must be told with labels, because","What happened next has to be told account by account, because"),
("The Wall Street Journal first reported the death","The Wall Street Journal reported the death"),
("Say it plainly, with the label intact. Abubakar","So here it is, plainly. Abubakar"),
]
u=[0]*len(FIX)
for c in ch:
    for j,p in enumerate(c[1]):
        for i,(a,z) in enumerate(FIX):
            if a in p:p=p.replace(a,z);u[i]=1
        c[1][j]=p
r=re.sub(r'\s+',' ',t[t.index('REEL 1 - '):t.index('PUBLISHING CHECKLIST')])
R=[m.strip() for m in re.findall(r'Spoken script: (.*?)(?= REEL \d - |$)',r)];assert len(R)==5
RF=[("were still unaccounted for a decade after 2014","were still unaccounted for, a decade after 2014"),("That claim is his account, labelled as such. The","That is his own account. The")]
for a,z in RF:
    assert any(a in x for x in R);R=[x.replace(a,z) for x in R]
assert all(u),[FIX[i][0] for i,x in enumerate(u) if not x]
S={f'ch{i:02d}':dict(title=c[0],paras=c[1]) for i,c in enumerate(ch)}
for i,x in enumerate(R):S[f'reel{i+1}']=dict(title=f'Reel {i+1}',paras=[x])
json.dump(S,open('script.json','w'),indent=1,ensure_ascii=False)
for k,c in S.items():print(k,c['title'],len(c['paras']),len(' '.join(c['paras']).split()))
print(sum(len(' '.join(c['paras']).split()) for k,c in S.items() if k[0]=='c'))
a=' '.join(' '.join(c['paras']) for c in S.values());print(sorted(set(re.findall(r'\S*\d\S*',a))),'film' in re.sub('filmed','',a.lower()),re.findall(r'[^.]*\blabel\w*[^.]*\.',a),re.findall(r"\S*[^\x00-\x7f]\S*",a),re.findall(r'\w+- \w+',a))
