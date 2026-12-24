CH=['The Only Real Person on the Call','15 Transfers, HK$200 Million','Who Is Arup','The Message He Did Not Trust','The Call That Removed His Doubt','How You Build a Fake Colleague','One Callback','No Arrests Announced, Lesson Left']
CLIP={'4500':'4513','x39789':.86,'x4701':.72,'x144':.12,'x1711':.62,'x1808':.35,'x4533':.8,'x4500':.28,'x4714':.68,'x4708':.3,'x31413':.42,'x221':.75,'x1787':.22,'x242':.15,'x2968':.12,'x4007':.42,'x307':.35,'x241':.7,'x39774':.27,'x4513':.45,'x4607':.55,'x308':.3,'x4547':.45}
KEY=-2
MOOD=[(0,'lonely'),(9,'dread'),(16,'sad'),(20,'trap'),(25,'drive'),(31,'drive'),(42,'dread'),(50,'sad'),(55,'trap'),(59,'dread'),(71,'trap'),(79,'dread'),(92,'drive'),(105,'dread'),(112,'quiet'),(123,'drive'),(135,'dread'),(142,'trap'),(146,'dread'),(157,'trap'),(163,'dread'),(171,'lonely'),(178,'resolve'),(186,'resolve'),(197,'trap'),(206,'quiet'),(213,'resolve'),(217,'sad'),(220,'resolve'),(224,'resolve')]
IN='chat{"n":"Chief Financial Officer (UK)","m":[["in","I need your help with something."],["in","It is a secret transaction. Please do not discuss it with anyone."],["in","Can you join a video call?"]]}'
PLAN='''
0 4495 914
1 221
2 grid{}
5 grid{"still":1}
6 1808 308
9 transfers{}
10 4701
11 word{"t":"There was no meeting","z":13}
13 grid{"fake":1,"at":0.6,"still":1}
15 count{"v":200,"pre":"HK$","u":"MILLION","k":"Gone","n":"About $25.6 million, to five bank accounts","d":1.6}
16 39854 word{"t":"A victim, accused of nothing","k":"The finance worker","n":"Never publicly identified, and not identified here","z":9}
17 918
18 4701
20 @IN
21 word{"t":"His instinct was right","z":12}
22 grid{}
24 221 4330
25 4495
26 map{"f":[60,40,1.6],"g":[114.17,22.32,26],"h":["China"],"p":[["Hong Kong",114.17,22.32,1.8]],"d":3} transfers{}
27 4240 4331 | k:Hong Kong police, February 2024 / The company was not named
28 doc{"k":"ARUP, MAY 2024","t":"What the company confirmed","x":["Fake voices and images were used","Police were told in January","Internal systems were not compromised"],"hl":[2]} 4265
29 doc{"t":"Status, December 2026","x":["Arrests: none found in public reports","Money recovered: none found in public reports"],"hl":[0]}
30 39854 144
31 transfers{}
33 1808
34 1781 5024
35 307 2968 4547
36 ledger
37 308 1808
38 count{"v":5,"u":"BANK ACCOUNTS","k":"One loss, split between","n":"","d":1}
39 11 ledger
40 4079 39854
41 4240
42 4265 | k:Arup, May 2024
43 grid{"fake":1,"at":0.4,"still":1}
44 41642 41642 | k:Internal systems / Not compromised
45 918
46 4170 word{"t":"Our people were targeted","z":11}
47 41642 4607
48 4603
49 word{"t":"A failure of proof","z":13}
50 count{"v":25.6,"pre":"$","u":"MILLION","k":"HK$200 million, or about","n":"Often rounded to $25 million in headlines","d":1.4,"dp":1}
52 4533 5024
53 4168
54 39854 4701
55 4168 4495
56 4265 doc{"k":"THE FIRM","t":"Arup","x":["Design and engineering, based in London","About 18,500 employees","34 offices","Work includes the Sydney Opera House"],"hl":[1]}
57 4170
58 4547 4181 221
59 word{"t":"The raw ingredient","k":"Public video","z":12}
60 221 | k:Built from public video and audio / According to Hong Kong police
61 4330
62 4547 grid{"fake":1,"still":1}
63 wave{}
64 41642
65 grid{"still":1,"x":[["Chief Financial Officer",""]],"one":1}
66 list{"t":"What Arup said it was facing","x":["Invoice fraud","Phishing","WhatsApp voice spoofing","Deepfakes"],"b":"■","n":"Rob Greig, Arup chief information officer","k":1.6}
67 price{"up":1}
69 4331
70 4332 4240
71 1787
72 308
73 grid{}
74 4547
75 4180
76 144
77 grid{"still":1} 4607
78 41642
79 4240 | k:January 2024
80 144
81 @IN
82 word{"t":"Secret","z":20}
83 4607 242
84 307
85 4714 doc{"k":"STOP SIGNS","t":"A request that is","x":["Secret","Urgent","Outside normal approval"],"hl":[0,1,2]}
86 word{"t":"He suspected phishing","z":12}
87 4701 39854
88 2968
89 word{"t":"He doubted","z":16}
90 4330
91 41642 1808
92 242
93 221
94 chat{"n":"Chief Financial Officer (UK)","m":[["me","Is this real?"],["in","Join a video call. See us. Hear us."]]}
95 grid{"still":1}
98 221
99 144
100 wave{}
101 grid{"still":1}
102 221 4547
103 4180 4181
104 4331 914
105 4330 grid{}
106 grid{"fake":1,"at":0.3,"still":1}
107 doc{"k":"REPORTED","t":"What police described","x":["The videos were made in advance","No real conversation with him","Orders continued by instant message"],"hl":[1]} 1787
108 4603
109 grid{"fake":1,"still":1}
110 4547 144
111 word{"t":"Theatre, not magic","z":13}
112 4495 | c:Picture the call
113 grid{}
114 grid{"still":1}
119 word{"t":"Nobody asked a hard question","z":10}
120 grid{"still":1}
121 4547
122 grid{"still":1}
123 1808 1781
124 transfers{}
127 308 39854
128 242
129 ledger
130 word{"t":"Is this right?","z":15}
131 grid{"still":1,"x":[["Chief Financial Officer",""]],"one":1} 221
132 4330
133 4607
134 4079 4240 39854
135 144 4701
136 word{"t":"Done earlier, it saves everything","z":9}
137 4701
138 doc{"k":"TIMELINE, 2024","t":"How it became public","x":["January: Arup tells Hong Kong police","February: police describe the case, no name","May: Arup confirms it was the victim"],"hl":[2]} 4331
139 4079
140 4332
141 914 918
142 41642 | k:No computer was hacked / In Arup's own words
143 word{"t":"None of our internal systems were compromised","k":"Arup, May 2024","z":8}
144 4607 4603
145 41642 4168 1808
146 4603 | c:How do you build a fake colleague?
147 221
148 4547 221
149 mesh{}
150 mesh{"b":1}
151 308 grid{"still":1}
152 word{"t":"How hard is it?","z":14}
153 4265 | k:Rob Greig / Arup chief information officer
154 count{"v":45,"u":"MINUTES","k":"To deepfake himself, with free software","n":"Rob Greig, to the World Economic Forum","d":1.4}
155 4079
156 41642 transfers{}
157 grid{}
158 grid{"still":1,"x":[["Chief Financial Officer",""]],"one":1}
159 grid{"still":1}
160 221 4547
161 1787 144
162 242 1711
163 4330 4714
164 914
165 4180
166 11
167 map{"f":[40,25,1.15],"g":[45,25,1.25],"h":["Nigeria","United Kingdom","China","United States of America"],"p":[["Lagos",3.4,6.5,0.6],["London",-0.1,51.5,1.1],["Hong Kong",114.17,22.32,1.6],["Houston",-95.4,29.8,2.1]],"d":3} 4607
168 4330
169 word{"t":"One habit","z":17}
170 4701
171 4500
172 mesh{}
173 wave{}
174 list{"t":"What you can still trust","x":["A channel you control","A number you already had","A second person who must approve","A code word agreed in person"],"n":"","k":1.5}
175 307
176 4547
177 5024
178 1711
179 word{"t":"A callback","z":18}
180 144
181 1787
182 2968 269
183 count{"v":60,"u":"SECONDS","k":"The whole defence","n":"","d":1}
185 1711 | c:It is a habit
186 4181 | c:The habit
187 list{"t":"Stop the thread if it asks for","x":["Money","Secrecy","Urgency"],"b":"■","n":"Text, voice note or video call","k":1.1}
188 144 1787 | k:Do not use their link or number
189 269 4169 2968 | k:Call back on a number you already had
190 307 241 | k:Two approvers / Not on the same call
191 4714 1711 | k:A code word / Agreed in person
192 4330
193 39854 1808
194 2968 269
195 4547
196 144 word{"t":"The rush is your answer","z":11}
197 4265 doc{"k":"REPORTED BY CNN","t":"Arup's warning to its people","x":["These attacks are more frequent, and more sophisticated","Everyone has a duty to stay alert"],"hl":[1]}
198 39854
199 918
200 4533 308
201 wave{} 1787
202 grid{"still":1}
203 5024
204 144
205 1711 | k:The same callback
206 4495
207 doc{"k":"ARUP, MAY 2024","t":"Where the case stands","x":["Fraud confirmed","Systems and operations not affected","Under investigation at that time"],"hl":[2]} 4168
208 4240
209 word{"k":"As of December 2026","t":"No arrest found in public reports","n":"No public report that the money came back","z":9}
210 307
211 4331
212 4330
213 4181
214 914 grid{"still":1}
215 4714 269
216 39854 144 2968
217 grid{"fake":1,"still":1}
218 39854
219 grid{"fake":1,"at":0.2,"still":1}
220 221 144
221 word{"t":"Hang up","z":19}
222 269 2968
223 4547
224 1711 4330
225 4495
226 307 1808
227 count{"v":60,"u":"SECONDS","k":"One habit","n":"","d":1}
'''.replace('@IN',IN)
R=lambda mood,plan:dict(mood=mood,plan=plan.replace('@IN',IN))
REEL=[
R([(0,'dread'),(4,'drive'),(8,'resolve')],'''
0 grid{}
2 transfers{}
3 144
4 word{"t":"There was no meeting","z":13}
5 grid{"fake":1,"at":0.5,"still":1}
7 4265 41642
8 221
9 2968
10 1711
11 269
'''),
R([(0,'lonely'),(3,'dread'),(7,'resolve')],'''
0 39854
1 @IN
2 word{"t":"His instinct was right","z":13}
3 grid{} 4701
4 grid{"fake":1,"at":0.2,"still":1}
6 mesh{}
7 144 2968
8 4330
9 1711
'''),
R([(0,'dread'),(5,'drive'),(7,'resolve')],'''
0 4265
1 grid{"fake":1,"still":1}
2 41642
3 4603
4 39854 grid{"still":1}
5 transfers{}
6 41642 5024
7 list{"t":"The defence","x":["Two approvers","A callback rule","No secret payments without normal checks"],"n":"","k":1.1}
9 4495
10 1711
'''),
R([(0,'dread'),(4,'drive'),(8,'resolve')],'''
0 grid{"still":1,"x":[["Chief Financial Officer",""]],"one":1}
1 221
2 4547 4181
3 mesh{}
4 mesh{"b":1}
5 grid{"fake":1,"still":1}
6 word{"t":"Procedure is proof","z":13}
7 4607
8 307
9 2968
10 1711
11 269
'''),
R([(0,'drive'),(4,'dread'),(7,'resolve')],'''
0 transfers{}
1 @IN
2 144
3 2968 269
4 4547
5 39854
6 count{"v":60,"u":"SECONDS","k":"","n":"","d":0.8}
7 4330
8 4265
9 1711
''')]
HOOK=['Only he<br><i>was real</i>','He doubted<br><i>first</i>','No hack.<br><i>$25M gone.</i>','Built from<br><i>public video</i>','Call back.<br><i>Save millions.</i>']
