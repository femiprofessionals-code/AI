CH=['The Message That Emptied a Life','$15 Billion in One Complaint','Who Is Chen Zhi','Inside the Compounds','How Pig Butchering Works','The Keys','Arrest, Denial and What Is Not Proven','What Happens to the Money']
# clips that turned out to carry a restricted licence are replaced by our own graphics
CLIP={'4500':'4513','x39789':.86,'x4701':.72,'x144':.12,'x1711':.62,'x1808':.35,'x4533':.8,'x4500':.28,'x4714':.68,'x4708':.3,'x31413':.42,'x221':.75,'x1787':.22,'x242':.15,'x2968':.12,'x4007':.42,'x307':.35,'x241':.7,'x39774':.27,'x4513':.45,'x4607':.55,'45237':'coins','47799':'coins','47798':'coins','45704':'coins','38731':'coins','46992':'coins','30687':'coins','24031':'ledger','47795':'coins','47212':'price','47012':'price','47016':'price','47792':'price'}
MOOD=[(0,'lonely'),(10,'dread'),(17,'sad'),(21,'dread'),(26,'drive'),(34,'drive'),(43,'dread'),(51,'quiet'),(56,'drive'),(64,'trap'),(73,'dread'),(83,'quiet'),(88,'dread'),(95,'dread'),(101,'sad'),(104,'dread'),(115,'drive'),(122,'lonely'),(128,'trap'),(141,'trap'),(153,'dread'),(159,'sad'),(167,'resolve'),(174,'dread'),(180,'quiet'),(185,'drive'),(196,'dread'),(206,'sad'),(222,'drive'),(227,'quiet'),(233,'sad'),(239,'lonely'),(243,'drive'),(246,'resolve'),(254,'resolve')]
PLAN='''
0 144
1 chat{"m":[["me","Sorry, wrong number."],["in","Haha, no problem! 😄"],["in","My lunch today 🍜"],["me","Looks good!"],["in","You seem kind. Where are you from?"]]}
4 39789 31413 4500
5 4701
7 18299 | k:The savings
8 1787 | k:The loan
9 4513 4714
10 4500
11 coins
12 count{"v":15,"pre":"$","suf":"","u":"BILLION","k":"Seized","d":1.2}
13 4168
15 coins ledger
16 5294 1808 3978
17 4533 31413
19 3978 5294
20 4915 app{"from":9000,"to":31000} 4170
21 word{"t":"Chen Zhi","k":"Founder and chairman, Prince Group","n":"Charged in the United States. Not convicted."}
22 doc{"k":"CASE SUMMARY","t":"United States v. Chen Zhi","x":["Status: charged, not convicted in the US","Company: denies wrongdoing"],"hl":[0]}
24 307 221
25 39774 | c:The first friendly hello
26 4330
27 map{"f":[100,20,1.4],"g":[-73.9,40.7,20],"h":["United States of America"],"p":[["Brooklyn, New York",-73.95,40.68,2.2]],"d":3} list{"t":"The charges in Brooklyn","x":["Wire fraud conspiracy","Money laundering conspiracy"],"b":"■","n":"Unsealed 14 October 2025. Charges, not a conviction."}
28 count{"v":127271,"n":"Then worth about $15 billion","k":"Civil forfeiture complaint"}
29 doc{"k":"CASE SUMMARY","t":"Maximum sentence","x":["Up to 40 years","Only if convicted on the US charges"],"hl":[0]}
30 4181
31 map{"f":[105,12.6,14],"g":[109,27,3.4],"h":["Cambodia","China"],"p":[["Phnom Penh",104.92,11.56,0.6],["China",108,34,2]],"d":2.4}
32 coins 4007 4533
33 4330 4701
34 47792
35 47012 | k:14 October 2025 / The value on the day of the complaint
36 5024
37 47798
38 45704
39 47012
40 47016
41 47212 | k:The price moved / The number of coins did not
42 18299 5024
43 307 ledger coins
44 ledger | c:Unhosted
45 4607 4658
46 keys{}
48 4331
49 221
50 ledger | c:The words are the money
51 4332
52 ledger 11 | c:How did they get control?
53 307
54 4526 241
55 4714 4181
56 4330
58 2681
59 count{"v":146,"u":"SANCTIONED","k":"People and entities","n":"US Treasury, October 2025"} 4547
60 4265 4079 | k:London / UK sanctions and frozen property
61 ledger 5024 | k:Huione Group / Accused by the US of laundering scam money
62 map{"f":[30,30,1.1],"g":[35,32,1.25],"h":["United States of America","United Kingdom","Cambodia"],"p":[["Washington",-77,38.9,0.6],["London",-0.1,51.5,1],["Cambodia",105,12.6,1.4]],"d":3}
63 11 | c:An industry
64 4495
65 word{"t":"Chen Zhi","k":"Also known as Vincent","n":"Age 37 when the indictment was unsealed"} 4169
66 count{"v":30,"u":"COUNTRIES","k":"Business in more than","n":"Around 2015: Prince Group is founded","d":1.4} 2034
67 4169
68 4170
69 price
70 918
71 4196 5230 4547
72 4446 4193
73 4168
74 4170 | c:The shield
75 3109 4331
76 2034 4547 4193
77 4495
78 4240 3978 ledger
79 doc{"k":"CASE SUMMARY","t":"What this is","x":["An allegation in an indictment","Not a jury verdict"],"hl":[1]}
80 4181 | k:Not a jury verdict
81 221
83 word{"k":"Prince Group, November 2025","t":"Denied wrongdoing","n":"The company rejects the case against it","z":10}
84 4008 307
85 241
86 4180
87 4495
88 3978
89 5294 | c:These are allegations
90 4240 map{"f":[104,14,8],"g":[106,14.5,6.2],"h":["Cambodia","Myanmar","Laos","Philippines"],"p":[["Myanmar",96,20.5,0.7,-1],["Laos",102.6,19.5,1],["Cambodia",105,12.6,1.3],["Philippines",121.5,15.5,1.6]],"d":4}
91 5294 1808 price
92 doc{"k":"WHAT OFFICIALS ALLEGE","t":"US Treasury, October 2025","x":["Illegal online gambling","Human trafficking for forced labour","Pig butchering, sextortion, torture, investment fraud"],"hl":[1]} 4100 3925
93 307
95 3978
96 3109
97 5294
98 3978
99 1808 1711
100 phones{}
101 1787 4642 doc{"k":"HOW WORKERS SAY IT GOES","t":"The debt trap","x":["Passport taken","Debt for travel and food","Missed target: threats"],"hl":[0]} 3925
102 3925 34365
103 5294 | c:The second set of victims
104 1808
105 4708
106 39774
107 11
108 1787
109 lock{}
110 4701
111 price
112 ledger
114 1808 4915 3978
115 34365
116 1781
117 41642
118 4500
119 4240
120 ledger 4332
121 coins
122 2034
123 word{"k":"The Chinese phrase","t":"Sha zhu pan","n":"Fattening a pig before slaughter"}
124 4513
126 144
127 39789 269
128 269
129 chat{}
130 1711
131 4915
132 43270 39789
133 39774
135 chat{"n":"Anna's friend","m":[["in","How was your day? 🌙"],["me","Long. Mum is not well."],["in","I am so sorry. How is she?"],["in","I am always here for you ❤️"]]}
136 31413
137 269
138 39789
139 1808
140 1781 | c:That is the job
141 1711
143 43270
144 app{"from":2000,"to":9400}
145 1787 price 4610
146 1787
147 app{}
148 31413 5024
149 39789
150 4915
152 308
153 word{"t":"Then comes the lock","z":14}
154 lock{} 4526
155 chat{"n":"Anna's friend","m":[["me","It says I must pay a tax first?"],["in","Pay it quickly or they freeze the account!"],["in","I paid part of it for you ❤️"]]}
157 4700
158 5024 ledger
159 4701
160 41642
161 app{"from":9000,"to":31000}
162 1808
163 18299
164 4513 4714 4708
165 4701
166 1787
167 4330 | c:One lesson
168 269 4915
169 list{"t":"The script","x":["Moves you to a private chat","Builds a bond","Shares a secret investment","Tells you to rush"],"n":"If you see these four steps, stop","k":1.1}
170 39774 | c:Hang up on the script
171 2968 | k:Tell someone you trust first
172 144
173 4079
174 coins
175 4169 242
176 coins keys{}
178 coins
179 ledger 4642
180 4331
181 list{"t":"Three ways in","x":["Get the keys","Move the coins without them","The holder moves them"],"n":"The complaint does not say which"}
182 doc{"k":"CASE SUMMARY","t":"The public complaint","x":["The coins are in United States custody","How they got there: not stated"],"hl":[1]}
183 221 | c:It does not say how
184 307
185 ledger coins | k:LuBian / A bitcoin mining business
186 count{"v":127000,"u":"BITCOIN LEAVE","k":"December 2020","n":"What looked like a theft nobody had announced. Source: Arkham"} ledger
187 coins
188 ledger 221
189 41642 map{"f":[105,35,3],"g":[105,35,3.3],"h":["China"],"p":[["Beijing",116.4,39.9,0.5]],"d":3} | k:November 2025 / A Chinese state agency accuses the US
191 4547 | k:US officials reject it / Not tested in court
192 ledger
193 flow{}
196 4330
197 4181 | k:The case is contested
198 241 | k:March 2026 / Motion to dismiss
199 307 coins
200 doc{"k":"CASE SUMMARY","t":"September 2026 ruling","x":["Nine people who say they were victims","They cannot contest the case directly","Who owns the bitcoin: not decided"],"hl":[1]} 4332
202 coins
203 4180
204 4495 | k:No final forfeiture order / As of December 2026
205 241
206 4533 1787
207 307 4526
208 4547 5024
209 word{"t":"May","z":20}
210 word{"t":"Pending","z":20}
211 4714
212 4533
213 price
214 4332 241
215 4007
216 307
217 price
218 4701
219 4708
220 4007
221 4533 | c:The kitchen table
222 map{"f":[105,12.6,14],"g":[109,27,3.4],"h":["Cambodia","China"],"p":[["Phnom Penh",104.92,11.56,0.6],["Beijing",116.4,39.9,3]],"d":3} 4007 4065
223 4642 307
224 map{"f":[104,6,9],"g":[103.8,1.35,60],"h":["Singapore"],"p":[["Singapore",103.82,1.35,1]],"d":2.5} 4301 5024 | k:Singapore, 30 October 2025 / Six properties, a yacht and 11 cars
225 count{"v":500,"pre":"S$","u":"MILLION","k":"Singapore, March 2026","n":"More than, according to Singapore police","d":1.5}
226 2034 5294
227 map{"f":[105,35,3],"g":[105,35,3.3],"h":["China"],"p":[["Beijing",116.4,39.9,0.5]],"d":3} | k:No public verdict in China / As of December 2026
228 4181
229 word{"t":"Not convicted","k":"In the United States","n":"Prince Group denies wrongdoing"}
231 4330
232 307
233 4708
234 word{"t":"No","z":26}
235 4513 1787 5294
236 241
237 221
238 307
239 4533
240 chat{"m":[["in","Hi Anna, are we still on for lunch?"],["me","Sorry, wrong number."]]}
241 1808
242 app{}
243 ledger coins 4170
244 4547 coins
245 4007 4181 4714
246 count{"v":127271,"u":"BITCOIN","n":"The pile at the centre of the fight"}
247 price
248 coins
249 4330
250 269 39774 4915
251 144 | c:The opening line of a script
252 39789 4446
253 1711
254 11 269
255 31413
'''
R=lambda mood,plan:dict(mood=mood,plan=plan)
REEL=[
R([(0,'lonely'),(3,'dread'),(5,'drive'),(8,'resolve')],'''
0 chat{"m":[["me","Sorry, wrong number."],["in","Haha, no problem! 😄"],["in","My lunch today 🍜"],["in","You seem kind 🙂"]]}
2 39789
3 app{} lock{}
4 4701
5 3978 5294 1808
6 doc{"t":"Status","x":["Prince Group denies wrongdoing","Not convicted in the US"],"hl":[1]}
7 count{"v":127271,"k":"Seized by the US","n":"Worth about $15 billion in October 2025","d":3}
8 39774
9 144
10 1711
'''),
R([(0,'dread'),(2,'drive'),(6,'resolve')],'''
0 45237
1 count{"v":127271,"d":3.4}
2 4330 ledger coins
3 ledger 221
4 4607
5 word{"t":"No reset button","z":14}
6 keys{}
7 241 4714 4181
8 4332
9 1711
'''),
R([(0,'sad'),(2,'dread'),(5,'drive'),(7,'resolve')],'''
0 11
1 4533 app{}
2 3978 5294 1711
3 1808 4240
4 word{"k":"Prince Group","t":"Denies wrongdoing"}
5 map{"f":[105,12.6,12],"g":[109,27,3],"h":["Cambodia","China"],"p":[["Phnom Penh",104.92,11.56,0.6],["China",108,34,2]],"d":2.6}
6 doc{"t":"Status","x":["Prince Group denies wrongdoing","Not convicted in the US"],"hl":[1]}
7 4701
8 144
9 1711
'''),
R([(0,'trap'),(2,'dread'),(5,'drive'),(7,'resolve')],'''
0 app{} lock{}
1 chat{"n":"Anna's friend","m":[["me","It says I must pay a tax first?"],["in","Pay it quickly or they freeze the account!"],["in","I paid part of it for you ❤️"]]}
2 word{"t":"Stop","z":26}
3 lock{}
4 1787 242
5 18299 4701
6 1808 coins
7 2968
8 144
9 1711
'''),
R([(0,'dread'),(3,'drive'),(5,'sad')],'''
0 count{"v":15,"pre":"$","u":"BILLION","k":"Seized","n":"So the victims are paid?","d":1.2}
1 4714
2 241
3 4181 doc{"t":"The forfeiture case","x":["Contested by Chen Zhi, 2026","Nine alleged victims cannot contest it directly","No final order as of December 2026"],"hl":[2]} 307
4 4007 map{"f":[108,25,3],"g":[106,32,3.2],"h":["China"],"p":[["Beijing",116.4,39.9,0.5,-1]],"d":2}
5 word{"t":"A beginning, not an ending","z":14}
6 4513 4708
7 144
8 1711
''')]
HOOK=['Wrong number.<br><i>$15 billion.</i>','127,271<br><i>bitcoin seized</i>','Two victims.<br><i>One phone.</i>','Pay tax<br><i>to withdraw?</i>','Seized.<br><i>Not paid back.</i>']
