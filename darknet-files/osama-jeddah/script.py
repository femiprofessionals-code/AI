# narration text from the supplied script, with the wording fixes listed in FIX
import re,json,sys
t=open(sys.argv[1]).read().replace('\f','\n')
b=t[t.index('Before we say his name'):t.index('[END CARD: Related')]
b=re.sub(r'\[CHAPTER CARD: Chapter \d - (.*?)\]',lambda m:'\n\n@@'+re.sub(r'\s+',' ',m[1])+'\n\n',b,flags=re.S)
P=[re.sub(r'\s+',' ',p).strip() for p in re.split(r'\n\s*\n',b)];ch=[['The crane over the holy mosques',[]]]
# page breaks and tight spacing can glue or split paragraphs
for p in P:
    if not p:continue
    if p[:2]=='@@':ch.append([p[2:],[]]);continue
    L=ch[-1][1]
    if L and L[-1][-1] not in '.?!':L[-1]+=' '+p
    else:L.append(p)
FIX=[
("The date most commonly given is 10 March 1957. Label that carefully. The exact","The date most commonly given is 10 March 1957. Treat that with care. The exact"),
("Again, label the number as approximate.","Again, that number is approximate."),
("Label those accounts for what they are.","Take those accounts for what they are."),
("Beyond it, label the uncertainty plainly.","Beyond it, the record is uncertain."),
("Do not present a graduation as settled fact. The record does not settle it.","So a graduation is not settled fact. The record does not settle it."),
("What is widely reported, and what we label as likely rather than proven in every detail, is that","What is widely reported, and likely rather than proven in every detail, is that"),
("Label it exactly like this. It is likely","So here is the careful version. It is likely"),
("Label it unsupported. There is","That claim is unsupported. There is"),
("How he married at seventeen and was photographed smiling in Sweden in 1971.","How he married at seventeen, and why a family photograph from Sweden in 1971 became famous."),
("The most famous image of the young Osama is not from a battlefield. It is a family photograph from Sweden in 1971, when he was about fourteen, on a trip with siblings. He is smiling, in Western clothes, standing with brothers and sisters in front of a car in a Swedish town. The photograph shocks people every time they see it, because it does not match the later image of the man in a cave issuing threats. It looks like what it was. A rich Saudi family on holiday in Europe.","The most famous image linked to the young Osama is not from a battlefield. It is a bin Laden family photograph from Sweden in 1971, when he was about fourteen. Brothers and sisters, smiling, in Western clothes, in front of a car in a Swedish town. Press captions have long pointed to one of the boys as Osama. But his presence has been questioned, so this file calls it reported, not proven. The photograph still shocks people, because it does not match the later image of the man in a cave issuing threats. It looks like what it was. A rich Saudi family on holiday in Europe."),
("The Sweden photograph says freedom. He could","The Sweden photograph says freedom. Whether or not he is in the frame, that was his family's world. He could"),
("The Sweden photograph proves the width of his world.","The Sweden photograph shows the width of his family's world."),
("Married Najwa at seventeen. Photographed with family in Sweden in 1971. Inherited wealth that gave him independent freedom.","Married Najwa at seventeen. Inherited wealth that gave him independent freedom."),
("Not proven. The exact birth date. A completed degree. And the claim","Not proven. The exact birth date. A completed degree. That he is the boy in the Sweden photograph. And the claim"),
]
u=[0]*len(FIX)
for c in ch:
    for j,p in enumerate(c[1]):
        for i,(a,z) in enumerate(FIX):
            if a in p:p=p.replace(a,z);u[i]=1
        c[1][j]=p
assert all(u),[FIX[i][0] for i,x in enumerate(u) if not x]
# split the closing audit into its own section
L=ch[-1][1];k=next(i for i,p in enumerate(L) if p.startswith('But before we leave Jeddah'));ch.append(['What this file proves, and what it does not',L[k:]]);ch[-2][1]=L[:k]
R=["His family helped build the holiest mosques on earth. He had wealth, education, and every door open. He chose mass murder. Remember where this story ends. With office workers who went to work and never came home. With passengers on hijacked planes. With firefighters running up stairs that would not stand. Now go back to the beginning. It is not a cave, and not a battlefield. It is a crane. The family name was written across Saudi Arabia in concrete and scaffolding. The son could have built almost anything. Step by step, he chose to build a murder network instead. Young Osama in Jeddah is File 02. See the whole file.",
"His father came from Yemen as a labourer and became a billionaire trusted by kings. The son inherited the money and the name, and spent both on violence. Saudi Arabia was building itself. Palaces, roads, ports, and above all, the holy cities. Muhammad bin Laden became the builder the royal family trusted. The son would never know his father's early hunger. He would know the houses, the cars, the servants, and the travel. Some heirs build hospitals. Some fund schools. Osama used his freedom to move toward war. Poverty did not make him. Desperation did not make him. Privilege is not an excuse. See the whole file.",
"One of more than fifty children, about seventeenth, and the only child of his mother. Raised in Jeddah after his parents divorced. Rich, connected, and still choosing. He was born in Riyadh in 1957. His mother, Alia, was Syrian. He carried a famous surname, yet he was not the obvious heir, and not raised in his father's main household. Some writers turn that into a wound that explains everything. Be careful. Many children in complicated families harm no one. Context is never justification for murder. He was educated among the elite of the city. He had every chance. The Jeddah years, File 02. See the whole file.",
"In 1967 his father died in a plane crash. Osama was about ten. Grief is real. It never excuses causing grief to thousands of other families. The builder of mosques, the man trusted by kings, was gone in a single accident. The company continued. The money continued. The boy was left rich and fatherless. Freedom, without guidance from the one man whose name he carried. But remember the other families. The ones who still set a place in their hearts for someone who was taken. His victims did not choose their loss. He chose to cause it. Victims first, always. See the whole file.",
"Sweden, 1971. A rich Saudi family, smiling, on holiday in Europe. Press captions say one of these boys is Osama. That has been questioned, so we call it reported, not proven. What is on record is the life waiting for him. Married at seventeen. University in Jeddah. A career in the family company. He was not trapped. The doors were open. He walked past them. When people say he had no choice, they erase the victims twice. Once by the murder itself, and again by pretending the murderer was trapped. Other men from similar backgrounds refused. He did not. Next file: Afghanistan. See the whole file."]
S={f'ch{i:02d}':dict(title=c[0],paras=c[1]) for i,c in enumerate(ch)}
for i,x in enumerate(R):S[f'reel{i+1}']=dict(title=f'Reel {i+1}',paras=[x])
json.dump(S,open('script.json','w'),indent=1,ensure_ascii=False)
for k,c in S.items():print(k,c['title'],len(c['paras']),len(' '.join(c['paras']).split()))
print(sum(len(' '.join(c['paras']).split()) for k,c in S.items() if k[0]=='c'))
a=' '.join(' '.join(c['paras']) for c in S.values());print(sorted(set(re.findall(r'\S*\d\S*',a))),'film' in a.lower(),[w for w in re.findall(r'\blabel\w*[^.]*\.',a)])
