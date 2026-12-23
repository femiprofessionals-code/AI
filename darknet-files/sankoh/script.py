import re,json
t=open('/tmp/claude-0/s/446340716583/scratchpad/sankoh.txt').read().replace('\f','\n')
b=t[t.index('COLD OPEN - 0:00'):t.index('[END CARD')]
H=re.split(r'\n?(?:COLD OPEN - 0:00|CHAPTER \d) - ((?:[^\n]+)(?:\nhappen)?)\n',b)[1:]
ch=[]
for i in range(0,len(H),2):
    x=re.sub(r'\[VISUAL.*?\]','',H[i+1],flags=re.S)
    P=[re.sub(r'\s+',' ',p).strip() for p in re.split(r'\n\s*\n',x)];q=[]
    for p in [p for p in P if p]:
        if q and q[-1][-1] not in '.?!':q[-1]+=' '+p
        else:q.append(p)
    ch.append([re.sub(r'\s+',' ',H[i]),q])
json.dump(ch,open('raw.json','w'),indent=1)
for c in ch:print(c[0],len(c[1]),len(' '.join(c[1]).split()),'|',c[1][0][:50],'|',c[1][-1][-50:])
print(sum(len(' '.join(c[1]).split()) for c in ch))
r=t[t.index('Reel 1 - The Stone'):]
R=[re.sub(r'\s+',' ',x) for x in re.findall(r'Script: "(.*?)"\s*\n',r,flags=re.S)]
json.dump(R,open('rawreels.json','w'),indent=1);print([len(x.split()) for x in R])
print(sorted(set(re.findall(r'\S*\d\S*',' '.join(' '.join(c[1]) for c in ch)+' '.join(R)))))
RP=[("were convicted of war crimes and crimes against humanity, including terror against civilians, murder, rape, sexual slavery, amputations and the use of child soldiers. They received long prison sentences.","were convicted of war crimes and crimes against humanity. The crimes included terror against civilians, murder, rape, sexual slavery and amputations. Sesay and Kallon were also convicted over the use of child soldiers. Gbao was cleared on that charge. All three received long prison sentences."),
("everything that follows - the diamonds, the peace deals, the courtrooms - only matters","everything that follows, the diamonds, the peace deals, the courtrooms, only matters"),
("What it becomes - a ring, a rifle, a ransom - is decided","What it becomes, a ring, a rifle, a ransom, is decided")]
u=[0]*len(RP)
for c in ch:
    for j,p in enumerate(c[1]):
        for i,(a,z) in enumerate(RP):
            if a in p:p=p.replace(a,z);u[i]=1
        c[1][j]=p.replace('Lome','Lomé')
assert all(u),u
a="hands hacked off, women rounded up, and thousands of children abducted as the rebels retreated. The United Nations counted"
assert a in R[2]
R[2]=R[2].replace(a,"hands hacked off, women rounded up, and thousands abducted, mostly children and young women. The United Nations reported")
S={f'ch{i:02d}':dict(title=c[0],paras=c[1]) for i,c in enumerate(ch)}
for i,x in enumerate(R):S[f'reel{i+1}']=dict(title=f'Reel {i+1}',paras=[x.replace('Lome','Lomé')])
json.dump(S,open('script.json','w'),indent=1,ensure_ascii=False)
