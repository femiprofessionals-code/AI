import json
CH=['The Empty Frame','13 Works, None Back','The Woman Who Froze a Museum','18 March 1990, 81 Minutes','What They Took From the Walls','Why Take a Finial?','The FBI Knows, Nobody Charged','Why the Frames Still Hang']
CLIP={'x39789':.86,'x4701':.72,'x144':.12,'x1711':.62,'x1808':.35,'x307':.35,'x241':.7,'x308':.3}
MOOD=[(0,'lonely'),(9,'sad'),(18,'dread'),(25,'drive'),(29,'drive'),(35,'quiet'),(41,'sad'),(46,'dread'),(53,'quiet'),(61,'lonely'),(67,'dread'),(75,'trap'),(82,'dread'),(92,'trap'),(100,'quiet'),(109,'dread'),(114,'drive'),(119,'lonely'),(127,'trap'),(137,'drive'),(144,'trap'),(154,'quiet'),(161,'drive'),(169,'sad'),(173,'dread'),(178,'trap'),(183,'lonely'),(189,'resolve'),(195,'drive'),(202,'lonely')]
def ph(k,t='',n='',c='',**a):
    d=dict(src='../img/'+k+'.jpg',t=t,n=n,c=c);d.update(a);return 'photo'+json.dumps({x:y for x,y in d.items() if y!=''},ensure_ascii=False)
PD='Public domain, via Wikimedia Commons'
P={'FRAMES':ph('frames',c='FBI, public domain'),'FRAMES2':ph('frames',c='FBI, public domain',p='70% 40%',z0=1.25),
'STORM':ph('storm',c=PD,fit='in'),'STORMZ':ph('storm',c=PD,p='50% 38%',z0=1.15,z1=.16),'STORMT':ph('storm','Christ in the Storm on the Sea of Galilee','Rembrandt, 1633. Missing.',PD,fit='in'),
'CONC':ph('concert',c=PD,fit='in'),'CONCZ':ph('concert',c=PD,p='50% 60%',z0=1.1,z1=.14),'CONCT':ph('concert','The Concert','Johannes Vermeer, about 1664. Missing.',PD,fit='in'),
'LADY':ph('lady','A Lady and Gentleman in Black','Rembrandt, 1633. Missing.',PD,fit='in'),'TORT':ph('tortoni','Chez Tortoni','Edouard Manet. Missing.',PD,fit='in'),'OBEL':ph('obelisk','Landscape with an Obelisk','Govert Flinck, 1638. Missing.',PD,fit='in'),
'ETCH':ph('etching','Self portrait, etching','Rembrandt. Missing.',PD,fit='in'),'PAD':ph('paddock','Leaving the Paddock','Edgar Degas. Missing.',PD,fit='in'),'JOCK':ph('jockeys','Three Mounted Jockeys','Edgar Degas. Missing.',PD,fit='in'),'CORT':ph('cortege','Procession near Florence','Edgar Degas. Missing.',PD,fit='in'),
'SKET':ph('sketches','Police sketches','Drawn from guard descriptions. Not photographs.','FBI, public domain',fit='in'),
'MUS1':ph('gardner1',c='@gardner1'),'MUS2':ph('gardner2',c='@gardner2'),'LOBBY':ph('lobby',c='@lobby'),'ISG':ph('isg','Isabella Stewart Gardner','1840 to 1924','@isg',fit='in'),'SARG':ph('isgsargent',c='John Singer Sargent, 1888',fit='in'),'FEN':ph('fenway',c='@fenway'),
'BOS':'map{"f":[-60,40,1.8],"g":[-71.1,42.34,26],"h":["United States of America"],"p":[["Boston",-71.1,42.34,1.2]],"d":2.6}',
'WALL':'list{"t":"The 13 works","x":["5 oil paintings","5 works by Degas","1 Rembrandt etching","1 Chinese bronze gu","1 Napoleonic eagle finial"],"b":"■","n":"Count used by the museum and the FBI","k":0.9}'}
def X(t):
    import re
    import os
    C=json.load(open('img/credits.json')) if os.path.exists('img/credits.json') else {}
    fr=lambda a,b,n=1:'frame'+json.dumps({'t':a.upper()+(' - '+b if b else ''),'n':n})
    M=dict(FRAMES='frame{"n":2,"z":1.06}',FRAMES2='frame{"z":1.15}',STORM=fr('Christ in the Storm','Rembrandt, 1633'),STORMZ='51492',STORMT=fr('Christ in the Storm on the Sea of Galilee','Rembrandt, 1633'),CONC=fr('The Concert','Vermeer, about 1664'),CONCZ='4330',CONCT=fr('The Concert','Vermeer, about 1664'),LADY=fr('A Lady and Gentleman in Black','Rembrandt, 1633'),TORT=fr('Chez Tortoni','Manet'),OBEL=fr('Landscape with an Obelisk','Flinck, 1638'),ETCH=fr('Self portrait, etching','Rembrandt'),PAD=fr('Leaving the Paddock','Degas'),JOCK=fr('Three Mounted Jockeys','Degas'),CORT=fr('Procession near Florence','Degas'),SKET='duo{}',MUS1='palazzo{}',MUS2='4169',LOBBY='palazzo{"lit":1}',ISG='word{"t":"Isabella Stewart Gardner","n":"1840 to 1924","z":12}',SARG='4644',FEN='palazzo{}')
    for k,v in list(P.items()):
        f=re.search(r'\.\./img/(\w+)\.jpg',v)
        if f and not os.path.exists('img/'+f[1]+'.jpg'):P[k]=M[k]
    t='\n'.join(re.sub(r'(?<!\S)[A-Z][A-Z0-9]{2,6}(?!\S)',lambda m:P.get(m[0],m[0]),l) if '{' not in l else ' '.join(P.get(w,w) for w in re.findall(r'\w+\{.*?\}(?=\s|$)|\S+',l)) for l in t.split('\n'))
    def cr(m):
        c=C.get(m[1],{});a=c.get('author','').split(' (')[0][:44];l=c.get('lic','');return (a+', ' if a else '')+l+', Wikimedia Commons'
    return re.sub(r'@(\w+)',cr,t)
PLAN=X('''
0 LOBBY FRAMES
1 frame{"n":2}
2 frame{}
3 FRAMES
4 STORMZ
5 STORM
6 CONCT frame{}
7 4267
8 FRAMES2
9 FEN palazzo{}
10 4240
11 STORMZ
12 3925 5197
13 CONCZ
14 MUS1
15 FRAMES
17 frame{"z":1.1}
18 count{"v":0,"u":"RECOVERED","k":"Thirteen works stolen","n":"","d":0.4}
19 BOS SKET MUS2 WALL
20 word{"t":"The largest art theft in history","k":"According to the FBI and the museum","z":11} MUS1
21 word{"t":"No one charged","z":15}
22 list{"t":"Still missing","x":["Vermeer","Rembrandt","Manet","Degas","Flinck"],"b":"■","n":"","k":0.6}
23 count{"v":10,"pre":"$","u":"MILLION","k":"Reward, up to","n":"Offered by the museum","d":1}
24 FRAMES SARG
25 clock{"a":84,"b":165,"k":"18 March 1990","u":"81 MINUTES INSIDE"} MUS2 doc{"k":"9 MAY 1921","t":"The will","x":["Nothing in the galleries may change"],"hl":[0]}
26 doc{"k":"2013","t":"What the FBI said","x":["It knew who was responsible","Named: nobody","Charged: nobody","Recovered: nothing"],"hl":[3]}
27 4330
28 SKET 4835
29 count{"v":13,"u":"WORKS","k":"","n":"","d":0.7}
30 WALL
31 count{"v":500,"pre":"$","u":"MILLION AND MORE","k":"Value used by the FBI and the museum","n":"","d":1.4} CONCZ
32 STORM 4330
33 word{"t":"Priceless","z":18} CONCZ
34 CONC
35 list{"t":"The reward","x":["Up to $10 million for all 13, in good condition","A share for each single work","$100,000 more for the eagle finial"],"b":"■","n":"Run by the museum, not the FBI","k":2.4} MUS1
36 word{"t":"The museum runs it","z":13}
37 MUS2 144
38 1711
39 word{"t":"Not all or nothing","z":13}
40 PAD
41 frame{"n":2}
42 count{"v":36,"u":"YEARS","k":"Nothing has come home","n":"","d":1} 4181 11
43 map{"f":[-71,42,6],"g":[-40,42,1.3],"h":["United States of America"],"p":[["Boston",-71.1,42.34,1.2]],"d":4}
44 3978
45 5294 4196 3925
46 word{"t":"No charges","z":17}
47 4835 241 4168
48 307
49 MUS1
50 4169
51 word{"t":"Considered, not guaranteed","k":"Immunity","z":11}
52 144
53 ISG
54 SARG MUS2 FEN
55 LOBBY FEN
56 ISG
57 doc{"k":"9 MAY 1921","t":"The will of Isabella Stewart Gardner","x":["Building and collection held in trust","No change to the arrangement of the galleries"],"hl":[1]} 241
58 doc{"k":"IF THE TRUSTEES CHANGED IT","t":"The penalty","x":["Everything passes to Harvard","Sold in Paris","The museum dissolved"],"hl":[1]}
59 SARG
60 FEN
61 5197 STORM
62 FRAMES
63 LOBBY
64 count{"v":1994,"u":"THE FRAMES GO BACK UP","k":"","n":"","d":0.1,"y":1} frame{"n":2}
65 word{"t":"Only the missing painting can hang here","z":11} frame{}
66 palazzo{"lit":1}
67 MUS1
68 SARG
69 SKET
70 3978 924
71 4835
72 4644 4240
73 frame{"n":2,"z":1.1}
74 word{"t":"81 minutes","z":18}
75 4331 3978
76 clock{"a":70,"b":84,"k":"Sunday 18 March 1990","u":"BOSTON"}
77 4332 BOS MUS2
78 4331
79 word{"t":"Let nobody in at night","k":"Museum policy","z":13}
80 5294 924
81 MUS2
82 word{"k":"The men said the guards","t":"looked like suspects","z":12} 3109 3925
83 LOBBY TORT
84 clock{"a":84,"b":165,"k":"Motion sensors recorded about","u":"81 MINUTES"}
85 clock{"a":165,"b":165,"still":1,"k":"They left at about","u":""}
86 4331
87 cctv{} 3923
88 3925
89 word{"t":"No clear video","z":15}
90 3923
91 SKET
92 FEN
93 FRAMES2
94 STORM LADY
95 PAD ETCH
96 cols{"t":"Two opposite theories","x":[["GRABBED TO ORDER","Someone gave them a list",""],["BARGAINING CHIPS","Lesser works to trade with later",""]],"k":0.9}
97 CONCZ JOCK
98 word{"t":"Only theories","z":15}
99 WALL
100 4267 FRAMES
101 CONCT
102 STORMT STORMZ
103 LADY
104 OBEL
105 TORT
106 PAD JOCK CORT
107 ETCH
108 word{"t":"A bronze gu, and an eagle finial","k":"And two bronzes","z":11}
109 5197 STORMZ
110 3925
111 2846 5893 STORM
112 FRAMES
113 5893
114 MUS1 list{"t":"The museum wants","x":["Recovery","Not revenge"],"b":"■","n":"","k":1}
115 4196 4701 144
116 count{"v":10,"pre":"$","u":"MILLION","k":"Shared out, work by work","n":"Plus $100,000 for the finial","d":1.2}
117 4240 3978
118 4330 11
119 frame{}
120 FRAMES2
121 palazzo{}
122 LOBBY
123 frame{"n":2}
124 FEN MUS1
125 FRAMES
126 palazzo{"lit":1}
127 3925
128 word{"t":"An eagle finial","n":"From the top of a Napoleonic flagpole","z":14}
129 count{"v":100000,"pre":"$","u":"FOR THE FINIAL ALONE","k":"","n":"","d":1.2} CONC
130 word{"t":"A Chinese gu","n":"An ancient ritual vessel, in bronze","z":14}
131 word{"t":"Why take those?","z":16}
132 4644 4835
133 list{"t":"Maybe","x":["They were given a list","They grabbed shiny things on the way out","They wanted something to bargain with","One of them had a buyer for bronzes"],"b":"?","n":"Theories, not findings","k":3}
137 word{"t":"We do not know","z":15}
138 FEN
139 4331 SKET
140 3978 STORMZ
141 word{"t":"You cannot sell it","z":14}
142 CONC
143 CONCZ 4267
144 frame{"z":1.15}
145 4196
146 5230
147 144 241
148 4644 1793
149 4331 11 4332
150 doc{"k":"2013, IN SUMMARIES","t":"What the FBI has said","x":["It identified the thieves","The art moved through criminal networks"],"hl":[1]} 4240
151 4644 4330 word{"t":"Believes","k":"A former agent names men he believes were involved","z":17}
153 4835
154 word{"t":"A suspect is only a suspect","z":12}
155 4331 3978
156 4644
157 word{"t":"None has been charged","z":13}
158 3458
159 4169
160 2846 144
161 4330 doc{"k":"FBI, 2013","t":"The announcement","x":["Knows who was responsible","Declines to name them"],"hl":[1]}
162 4331 4181 11
163 4168
164 cols{"t":"The FBI position","x":[["WE KNOW","",""],["WE WILL NOT SAY","",""],["NOTHING BACK","",""]],"k":0.7}
165 4835
166 4169 4168
167 144 242
168 1711
169 4267 FRAMES
170 word{"t":"Know, but not tell","z":14}
171 4240
172 frame{"z":1.1}
173 4331
174 4644 3978 4196
175 11 4240 4835
176 4169
177 2846 3458
178 word{"t":"What do they really have?","z":13}
179 4330
180 SKET 4331 STORMZ
181 word{"t":"A story is not a painting","z":13}
182 FRAMES frame{"z":1.2}
183 LOBBY FRAMES
184 SARG FEN
185 clock{"a":84,"b":165,"k":"","u":"81 MINUTES"}
186 frame{"n":2}
187 list{"t":"Still on offer","x":["Up to $10 million, shared across 13 works","$100,000 more for the finial"],"b":"■","n":"","k":2} MUS1 palazzo{}
188 palazzo{"lit":1} FRAMES2
189 144 4701
190 MUS2
191 1711
192 word{"k":"If you ever see one","t":"Do not move it. Do not clean it.","z":11}
193 word{"t":"Photograph it. Make the call.","z":12}
194 STORM
195 count{"v":13,"u":"WORKS","k":"One number","n":"","d":0.8}
196 WALL
197 frame{}
198 FRAMES 4330
199 4331 4240
200 4330
201 1711 CONCZ
202 STORMZ
203 frame{"z":1.1}
''')
R=lambda mood,plan:dict(mood=mood,plan=X(plan))
REEL=[
R([(0,'lonely'),(4,'dread'),(7,'resolve')],'''
0 frame{}
1 FRAMES
2 CONC
3 STORM
4 SKET count{"v":500,"pre":"$","u":"MILLION","k":"Thirteen works, more than","n":"","d":1}
5 MUS1
6 word{"t":"No one charged","z":15}
7 FRAMES2
8 frame{"n":2}
9 frame{"z":1.1}
10 STORMZ
11 1711
'''),
R([(0,'trap'),(4,'dread'),(8,'resolve')],'''
0 4331
1 SKET 4332
2 word{"t":"Let nobody in","k":"The rule","z":15}
3 924 5294
4 clock{"a":84,"b":165,"k":"","u":"81 MINUTES"}
5 MUS1
6 count{"v":13,"u":"WORKS GONE","k":"","n":"","d":0.6}
7 frame{"n":2}
8 word{"t":"A uniform is not proof","z":14}
9 144
10 STORM
11 1711
'''),
R([(0,'dread'),(4,'quiet'),(6,'lonely')],'''
0 4330 word{"t":"Named: nobody","k":"FBI, 2013","z":14}
1 4331
2 frame{}
3 STORMZ
4 SKET
5 count{"v":10,"pre":"$","u":"MILLION","k":"Up to","n":"Plus $100,000 for the finial","d":1.2}
6 FRAMES
7 CONC
8 4240
9 1711
'''),
R([(0,'trap'),(3,'dread'),(7,'resolve')],'''
0 STORM CONC word{"t":"A gu, and a finial","z":14}
1 word{"t":"Why?","z":20}
2 list{"t":"Three theories","x":["A list to fill","Something to bargain with","Shiny objects"],"b":"?","n":"","k":0.8}
3 4331
4 SKET
5 STORMZ
6 count{"v":100000,"pre":"$","u":"FOR THE FINIAL","k":"","n":"","d":1.2,"z":19}
7 3925
8 FRAMES
9 1711
'''),
R([(0,'drive'),(3,'quiet'),(5,'resolve')],'''
0 word{"t":"Not all or nothing","z":14}
1 count{"v":10,"pre":"$","u":"MILLION","k":"Up to","n":"A share for each single work","d":1.2} CONC STORM
2 MUS1
3 list{"t":"If you find one","x":["Do not move it","Do not clean it"],"b":"■","n":"","k":1}
4 144
5 frame{} FRAMES
6 PAD
7 1711
''')]
HOOK=['Empty frames.<br><i>$500M gone.</i>','Fake police.<br><i>Real heist.</i>','FBI knows.<br><i>Nothing back.</i>','Why take<br><i>this?</i>','$10 million<br><i>reward</i>']
