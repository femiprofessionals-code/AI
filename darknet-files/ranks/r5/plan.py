CH=['The Families Who Waited','One Balcony','The Doctor Who Chose Murder','1998: Nairobi and Dar es Salaam','2000: USS Cole, Then 2001','The Successor','Kabul Again: The Family Move','Pattern of Life','The Model, the Approval, the Morning','What Justice Did and Did Not Do']
CLIP={'4500':'4513','x39789':.86,'x4701':.72,'x144':.12,'x1711':.62,'x1808':.35,'x307':.35,'x241':.7,'x308':.3,'x4513':.45,'x4607':.55,'x4547':.45,'x1787':.22,'x242':.15,'x2968':.12}
MOOD=[(0,'lonely'),(11,'sad'),(17,'lonely'),(27,'dread'),(36,'drive'),(41,'trap'),(47,'dread'),(54,'drive'),(62,'quiet'),(74,'dread'),(79,'trap'),(89,'drive'),(96,'sad'),(102,'lonely'),(110,'sad'),(119,'dread'),(124,'trap'),(132,'drive'),(141,'quiet'),(151,'dread'),(159,'trap'),(172,'drive'),(178,'trap'),(188,'quiet'),(190,'dread'),(198,'trap'),(207,'drive'),(218,'sad'),(225,'resolve'),(234,'quiet'),(242,'dread'),(248,'sad'),(259,'drive'),(266,'lonely'),(274,'resolve')]
EA='map{"f":[36,-3,3],"g":[37,-4,11],"h":["Kenya","Tanzania"],"p":[["Nairobi",36.8,-1.3,0.8],["Dar es Salaam",39.2,-6.8,0.8]],"d":2.6}'
KB='map{"f":[60,34,3],"g":[69.2,34.5,13],"h":["Afghanistan"],"p":[["Kabul",69.2,34.5,0.6]],"d":2.6}'
YE='map{"f":[45,20,3],"g":[45,13,11],"h":["Yemen"],"p":[["Aden",45,12.8,0.6]],"d":2.6}'
X=lambda t:t.replace('@EA',EA).replace('@KB',KB).replace('@YE',YE)
R=lambda mood,plan:dict(mood=mood,plan=X(plan))
PLAN=X('''
0 3458 3453
1 @EA doc{"k":"7 AUGUST 1998","t":"Two truck bombs","x":["Outside the US embassy in Nairobi, Kenya","Outside the US embassy in Dar es Salaam, Tanzania"],"hl":[]}
2 dots{"v":224,"t":"people killed"}
3 count{"v":4500,"suf":"+","u":"WOUNDED","k":"","n":"","d":1.2}
4 3461
5 list{"t":"Who they were","x":["Office workers","Drivers and guards","Cleaners","People walking past"],"b":"■","n":"","k":1.5} 8737
6 word{"t":"Twelve were Americans","z":13}
7 @EA
8 2681
9 word{"t":"It was not a backdrop","z":13}
10 3059 3438
11 @YE ship{"t":"USS COLE, 12 OCTOBER 2000"}
12 dots{"v":17,"t":"sailors killed"}
13 3453
14 44370
15 939
16 ship{}
17 4330 word{"t":"11 September 2001","z":14}
18 dots{"v":2977,"l":"Nearly 3,000","t":"people killed"}
19 918
20 4331
21 4065
22 144
23 41731 42237
24 3461
25 3458
26 42148
27 924 doc{"k":"CASE SUMMARY","t":"Ayman al-Zawahiri","x":["Indicted in the US for an alleged role in the 1998 bombings","Never tried"],"hl":[1]}
28 word{"t":"Ayman al-Zawahiri","k":"1951 to 2022","z":14}
29 list{"t":"Who he was","x":["An Egyptian physician","A founder of Egyptian Islamic Jihad","Bin Laden's deputy, then his successor"],"b":"■","n":"","k":2}
32 count{"v":25,"pre":"$","u":"MILLION","k":"Reward, up to","n":"US State Department, Rewards for Justice","d":1.4} 5024
33 1793
34 count{"v":25,"pre":"$","u":"MILLION","k":"","n":"","d":0.5}
35 4193
36 word{"t":"So how did it end?","z":13}
37 1183
38 1944
39 court{}
40 balcony{}
41 balcony{"t":"SUNDAY 31 JULY 2022"}
42 clock{"a":370,"b":378,"k":"Kabul","u":"IN THE MORNING"}
43 above{} balcony{"mark":1}
44 pattern{"t":"HE HAD DONE IT BEFORE"}
45 word{"t":"That was the problem","z":13}
46 pattern{} above{}
47 above{"z":0.9} word{"t":"Two Hellfire missiles","k":"From an unmanned aircraft","z":12}
48 balcony{}
49 word{"t":"The only person killed","k":"According to US officials","z":12}
50 balcony{}
51 word{"t":"Not harmed","k":"The family inside","z":15}
52 @KB
53 doc{"k":"1 AUGUST 2022","t":"President Joe Biden","x":["Justice has been delivered","This terrorist leader is no more"],"hl":[0]} 4331
54 above{"z":0.6}
55 balcony{"mark":1} above{}
56 @KB 11
57 word{"t":"A small thing","z":16}
58 1183
59 word{"t":"A routine","z":18}
60 balcony{}
61 pattern{} 3458 2681
62 map{"f":[30,27,3],"g":[31,29,11],"h":["Egypt"],"p":[["Cairo",31.2,30,0.7]],"d":2.6}
63 4644
64 4644
65 word{"t":"A man with choices","z":14}
66 4644
67 4513
68 3925 3923
69 word{"t":"No speeches here","z":15}
70 1793
71 3461
72 doc{"k":"THE RECORD","t":"What is known","x":["Helped found Egyptian Islamic Jihad","Imprisoned in Egypt in the 1980s","Later left Egypt"],"hl":[]}
74 5294 3978 1997
75 map{"f":[45,25,2],"g":[48,25,3.2],"h":["Egypt","Sudan","Afghanistan"],"p":[["Egypt",30,27,1.5],["Sudan",30,15,1.5],["Afghanistan",66,34,1.5]],"d":2.8}
76 word{"t":"Not a foot soldier","z":14}
77 924
78 3925
79 3923
80 924 151
81 list{"t":"What planners do","x":["They recruit","They approve","They move money, men and messages"],"b":"■","n":"","k":1}
84 1997
85 11
86 word{"t":"Distance is part of the crime","z":11}
87 4331
88 1183 3980
89 4835
90 doc{"k":"UNITED STATES, INDICTMENT","t":"Ayman al-Zawahiri","x":["Alleged role in the embassy bombings","Nairobi and Dar es Salaam, 7 August 1998"],"hl":[0]} court{}
91 doc{"k":"FBI MOST WANTED PAGE","t":"What it says","x":["Indicted for his alleged role","Reward: up to $25 million","Armed and dangerous"],"hl":[1],"r":1.2}
93 count{"v":25,"pre":"$","u":"MILLION","k":"Rewards for Justice","n":"","d":1}
94 1793
95 word{"t":"Alleged","k":"No court ever tested the charge","z":18} court{}
96 court{}
97 42148 3458
98 4168
99 1793
100 4183
101 word{"t":"A missile cannot cross-examine","z":11}
102 @EA
103 dots{"v":224,"t":"people, two cities"}
104 dots{"v":224,"t":"A hall full of empty chairs"}
105 41718 4700
106 41739
107 1514
108 4644 924
109 word{"t":"Will he ever be caught?","z":13}
110 44370
111 dots{"v":17,"t":"sailors"}
112 ship{}
113 doc{"k":"PRESIDENT BIDEN, 2022","t":"The official US position","x":["A mastermind, or a key role, in attacks","Including USS Cole and the embassy bombings"],"hl":[]} 4331
114 word{"t":"A statement, not a verdict","z":12}
115 4835
116 4168
117 court{}
118 cols{"t":"Three different things","x":[["SAID","By officials",""],["CHARGED","By prosecutors",""],["PROVED","By a court","Never tested"]],"k":0.8}
119 4330
120 11
121 4835 4240
122 4331
123 map{"f":[45,30,2],"g":[55,33,2.6],"h":["Afghanistan","Iraq"],"p":[["Iraq",44,33,1.6],["Afghanistan",66,34,1.6]],"d":3} 4193 list{"t":"Twenty years of","x":["Special forces","Drones","Informants","Intercepted messages"],"b":"■","n":"","k":0.8}
124 word{"t":"And still, he survived","z":13}
125 3978
126 3923
127 map{"f":[70,33,3],"g":[73,33,12],"h":["Pakistan"],"p":[["Abbottabad",73.2,34.15,0.6]],"d":2.6}
128 list{"t":"The pattern","x":["A compound","A courier","A small detail that did not fit"],"b":"■","n":"","k":1.2}
132 word{"k":"June 2011","t":"The deputy steps up","z":13} 924
134 count{"v":25,"pre":"$","u":"MILLION","k":"Still unclaimed","n":"","d":0.8}
136 3672
137 word{"t":"How do you stay hidden?","z":13}
138 5294
139 151
140 1183 3978 1944
141 4332
142 4330
143 4331
144 1793
145 144 3925
146 242 word{"t":"Proof of life","z":15}
147 doc{"k":"APRIL 2022","t":"A new video","x":["Dispels rumours that he is dead"],"hl":[0]} 1808
148 3925
149 924
150 11
151 4065 @KB
152 @KB
153 word{"k":"August 2021","t":"The Taliban take Kabul","z":12}
154 4065
155 4193 1183 3980
156 doc{"k":"WITHDRAWAL AGREEMENT","t":"The promise","x":["The Taliban will not allow al-Qaeda sanctuary in Afghanistan"],"hl":[0]}
157 word{"t":"That was the promise","z":13}
158 balcony{}
159 @KB above{"z":0.8}
160 4331
161 1183
162 11
163 word{"t":"Sherpur","k":"Downtown Kabul","z":20}
164 above{"z":0.7} 4183
165 above{} doc{"k":"REPORTED BY NEWS OUTLETS","t":"The house in Sherpur","x":["Said to be owned by a top aide to Sirajuddin Haqqani"],"hl":[0]}
166 cols{"t":"Claims against claims","x":[["THE TALIBAN","Confirmed a strike, did not mention him","Denied harbouring him"],["US OFFICIALS","Say senior Taliban figures knew","He was there"]],"k":3}
169 4168
170 above{"z":1.6}
171 @KB
172 242 1808
173 4835 242
174 4240
175 doc{"k":"2022, US OFFICIALS","t":"The safe house","x":["His wife, daughter and her children move in","A safe house in Kabul"],"hl":[1]} above{}
176 4183
177 word{"t":"Who else was inside?","z":13}
178 3923
179 11
180 4331 3978
181 word{"t":"The family was the thread","z":12}
182 4644
183 word{"t":"The family tree","k":"Saddam's sons","z":14}
184 word{"t":"The blue car","k":"Zarqawi","z":15}
185 balcony{}
186 word{"t":"Not the target","k":"The family","z":15}
187 4835 4168
188 924
189 3977 3980
190 balcony{} 4196
191 4196
192 list{"t":"His life in Sherpur","x":["71 years old","Leader of al-Qaeda","Living indoors"],"b":"■","n":"","k":1}
194 5294 above{} 4331
195 4027
196 4332
197 balcony{"mark":1}
198 pattern{"t":"PATTERN OF LIFE"}
199 4183
200 11
201 924
202 4196
203 pattern{} balcony{}
204 word{"t":"Two jobs at once","z":14}
205 242
206 balcony{"mark":1}
207 cols{"t":"Keep them apart","x":[["CONFIRMED","By officials",""],["REPORTED","By journalists, inferred",""]],"k":1.2}
208 clock{"a":370,"b":378,"k":"31 July 2022","u":"TWO HELLFIRE MISSILES"} balcony{}
209 doc{"k":"CONFIRMED BY US OFFICIALS","t":"The decision","x":["President Biden briefed","A model of the house used in discussions","He asked about the risk to civilians","Final approval on 25 July"],"hl":[3]} 4835 above{}
210 balcony{"mark":1} 
211 cols{"t":"The R9X variant","x":[["REPORTED","No explosive warhead, blades that open before impact",""],["OFFICIALLY CONFIRMED","The exact variant","Never"]],"k":2.5} 4183
212 word{"t":"Never officially confirmed","z":12}
213 word{"t":"Reported, not proved","z":13}
214 4168
215 word{"t":"One man dead","z":15}
216 word{"t":"Family unharmed","z":15}
217 balcony{}
218 3059
219 doc{"k":"KABUL, AUGUST 2021","t":"The earlier mistake","x":["A US drone strike killed ten civilians, including children","Officials first said they hit a terrorist target"],"hl":[0]} 3461 41744
220 3453
221 3438
222 above{} balcony{} 4196
223 4835 242
224 4193 above{"z":0.8} 4331
225 4330
226 word{"t":"No matter how long it takes","k":"President Biden, 1 August 2022","z":11}
227 4331
228 4181 11
229 4240 3461
230 3059
231 count{"v":21,"u":"YEARS","k":"After September 2001","n":"","d":0.8}
232 count{"v":24,"u":"YEARS","k":"After Nairobi and Dar es Salaam","n":"","d":0.8}
233 word{"t":"The deputy was gone","z":13}
234 4331
235 4701
236 word{"t":"Did it end al-Qaeda?","z":13}
237 word{"t":"No","z":26}
238 924 151
239 4835
240 4240
241 3461
242 word{"t":"Was the promise broken?","z":13}
243 cols{"t":"Two answers","x":[["UNITED STATES","Hosting him violated the agreement",""],["THE TALIBAN","Denied knowledge",""]],"k":2}
245 @KB
246 above{} balcony{} count{"v":25,"pre":"$","u":"MILLION","k":"The man in that house","n":"","d":0.8}
247 4183
248 word{"t":"Did it deliver justice?","z":13}
249 court{}
250 4168
251 3458 court{} 41739
252 3059
253 1793
254 list{"t":"What the families never got","x":["An apology","An account of who ordered what","The names of the dead, read to his face"],"b":"■","n":"","k":1.9}
257 balcony{}
258 3672 court{}
259 4644 924
260 word{"t":"Big men fall by small things","z":11}
261 924
262 above{}
263 pattern{"t":"A HABIT BECOMES A TIMETABLE"}
264 11 3978
265 balcony{"mark":1} pattern{}
266 3461
267 dots{"v":224,"t":"East Africa"}
268 dots{"v":17,"t":"USS Cole"}
269 dots{"v":2977,"l":"Nearly 3,000","t":"11 September 2001"}
270 41739 42148 3438
271 balcony{}
272 3458
273 5294 1183 44370
274 939
275 3453
276 1944 1183 4168
277 1711
278 3059
279 3458
''')
REEL=[
R([(0,'dread'),(4,'trap'),(6,'dread'),(8,'resolve')],'''
0 4331 3978
1 count{"v":25,"pre":"$","u":"MILLION","k":"Reward, up to","n":"","d":1}
2 @KB above{"z":0.8}
3 above{}
4 balcony{}
5 pattern{}
6 clock{"a":370,"b":378,"k":"31 July 2022","u":"KABUL"} balcony{"mark":1}
7 word{"t":"Family not harmed","z":14}
8 pattern{"t":"ONE ROUTINE"}
'''),
R([(0,'lonely'),(5,'dread'),(8,'sad')],'''
0 3458
1 @EA
2 dots{"v":224,"t":"people killed"}
3 count{"v":4500,"suf":"+","u":"WOUNDED","k":"","n":"","d":1}
4 8737 3059
5 doc{"k":"US INDICTMENT","t":"Ayman al-Zawahiri","x":["Alleged role in the bombings","Never tried"],"hl":[1]}
6 court{}
7 balcony{}
8 4183
9 3461 dots{"v":224,"t":"No trial. No answer."}
'''),
R([(0,'trap'),(4,'dread'),(8,'resolve')],'''
0 242 4240
1 @KB above{}
2 11
3 word{"t":"Not enough","z":17}
4 4183 above{"z":1.6}
5 924
6 word{"t":"The family was the thread","z":13}
7 4196
8 balcony{}
9 pattern{}
'''),
R([(0,'dread'),(3,'trap'),(5,'resolve')],'''
0 above{}
1 clock{"a":370,"b":378,"k":"31 July 2022","u":"KABUL"} balcony{"mark":1}
2 word{"t":"Not harmed","k":"The family inside","z":17}
3 above{"z":1} balcony{}
4 cols{"t":"The blade variant","x":[["REPORTED","By journalists",""],["OFFICIALLY CONFIRMED","","Never"]],"k":1}
5 4168
6 word{"t":"One man dead","z":16}
7 924
8 balcony{}
'''),
R([(0,'drive'),(3,'dread'),(5,'trap')],'''
0 1183
1 @KB above{"z":0.8}
2 above{}
3 doc{"k":"WITHDRAWAL AGREEMENT","t":"The promise","x":["No sanctuary for al-Qaeda"],"hl":[0]}
4 word{"t":"The Taliban denied it","z":13}
5 above{"z":1.7}
6 count{"v":25,"pre":"$","u":"MILLION","k":"","n":"","d":0.8} balcony{} pattern{}
''')]
HOOK=['One balcony.<br><i>21 years.</i>','224 dead.<br><i>Remember them.</i>','His family moved.<br><i>They followed.</i>','One man dead.<br><i>Family safe.</i>','He hid in<br><i>the capital</i>']
