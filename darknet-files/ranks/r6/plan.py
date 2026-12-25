CH=['Everything They Owned, in a Box','Easter Tuesday: The Vault Opened','Old Men, Old Records','Down the Lift Shaft','Night One','00:21: The Call Nobody Answered','Night Two: 73 Boxes','Wheelie Bins and Missing Millions','Cameras, a Car, a Pub Table','Sentences, Basil, Money Still Missing']
CLIP={'4500':'4513','x39789':.86,'x4701':.72,'x144':.12,'x1711':.62,'x1808':.35,'x307':.35,'x241':.7,'x308':.3,'x4513':.45,'x4607':.55,'x4547':.45,'x1787':.22,'x242':.15,'x2968':.12}
MOOD=[(0,'lonely'),(6,'drive'),(13,'dread'),(18,'trap'),(24,'dread'),(33,'quiet'),(40,'drive'),(46,'sad'),(50,'drive'),(61,'trap'),(67,'dread'),(73,'trap'),(81,'dread'),(85,'drive'),(92,'trap'),(99,'trap'),(104,'dread'),(107,'dread'),(114,'quiet'),(117,'sad'),(123,'drive'),(133,'quiet'),(139,'drive'),(145,'trap'),(153,'sad'),(162,'drive'),(167,'trap'),(171,'dread'),(175,'drive'),(182,'dread'),(190,'quiet'),(199,'trap'),(204,'drive'),(212,'quiet'),(215,'drive'),(220,'sad'),(226,'quiet'),(231,'sad'),(237,'drive'),(243,'lonely'),(248,'resolve')]
LN='map{"f":[8,45,2.6],"g":[-0.1,51.5,26],"h":["United Kingdom"],"p":[["Hatton Garden, London",-0.1,51.5,1.1]],"d":2.6}'
X=lambda t:t.replace('@LN',LN)
PLAN=X('''
0 bench{}
1 4738
2 @LN 5220 bench{}
3 2865
4 2862 5024
5 3458 bins{}
6 holes{} boxes{}
7 count{"v":14,"pre":"£","u":"MILLION, JUST SHORT OF","k":"The court's figure","n":"","d":1.2}
8 word{"k":"The early headlines","t":"£200 million","n":"Speculation. Never the court figure.","z":15}
9 5220
10 boxes{"v":44,"t":"BOXES IN USE"}
11 bench{}
12 2865 2862
13 word{"t":"Not funny","z":18}
14 34365
15 clock{"a":21,"b":21,"still":1,"s":1,"k":"Friday 3 April 2015","u":"THE ALARM CALL"}
16 word{"t":"No police response was deemed to be required","k":"The call was graded","z":9}
17 word{"t":"Nobody came","z":18}
18 4331 bins{}
19 @LN
20 boxes{"v":3,"h":1}
21 4079
22 clock{"a":21,"b":21,"still":1,"s":1,"k":"","u":"NOBODY ANSWERED"}
23 holes{} pub{}
24 word{"k":"The day after Easter","t":"Tuesday 7 April 2015","z":12}
25 4168
26 4169
27 3093
28 1457
29 holes{}
30 boxes{"v":73,"h":1}
31 word{"t":"The vault door was never cracked","z":11}
32 shaft{}
33 @LN shaft{}
34 count{"v":996,"u":"BOXES","k":"Inside the vault","n":"About 500 of them rented","d":1.4} boxes{"v":1,"h":1}
35 count{"v":300,"pre":"£","u":"A YEAR","k":"For a medium box","n":"No need to say what was inside","d":1} 241
36 word{"t":"Privacy","z":19}
37 4835 307
38 bench{"gone":1}
39 4701
40 4240 word{"t":"The Flying Squad","n":"Metropolitan Police","z":14}
41 4331
42 word{"k":"The guess","t":"£200 million","z":16}
43 924
44 3922
45 4835
46 doc{"k":"THE COURT","t":"Value taken","x":["Just short of £14 million"],"hl":[0]} 2862
47 count{"v":4.5,"dp":1,"pre":"£","u":"MILLION, ABOUT A THIRD","k":"Recovered by March 2016","n":"","d":1.2}
48 word{"t":"Two thirds, gone","z":15}
49 bins{}
50 11
51 pub{}
52 cols{"t":"The crew, and their ages in April 2015","x":[["Brian Reader","76",""],["Kenny Collins","70s",""],["Terry Perkins","66",""],["Daniel Jones","60s",""]],"k":0.5}
53 4079
54 2861 2862
55 word{"t":"Kenny Collins","k":"In his seventies too","z":16}
56 4168
57 count{"v":67,"u":"YEARS OLD","k":"Terry Perkins, on the Saturday of the burglary","n":"","d":1}
58 cols{"t":"Also convicted","x":[["Carl Wood","58",""],["William Lincoln","in his 60s",""],["Hugh Doyle","A plumber","Money laundering offence only"]],"k":1.6}
60 4648
61 word{"t":"Basil","k":"The fifth man","n":"Known only by a nickname","z":20} 3922
62 3923
63 5294
64 2248
65 3912
66 pub{}
67 4079 shaft{}
68 4331
69 boxes{"v":2,"h":1} pub{}
70 4240
71 holes{}
72 pub{}
73 doc{"k":"THE JUDGE'S ACCOUNT","t":"The plan","x":["It used inside knowledge of the building"],"hl":[0]}
74 3912 924
75 clock{"a":1200,"b":1220,"s":1,"k":"Thursday 2 April 2015","u":"A WHITE VAN PARKS"} 4331
76 clock{"a":1279,"b":1279,"still":1,"s":1,"k":"","u":"DOORS LOCKED FOR EASTER"}
77 bins{}
78 bins{"t":"WHEELIE BINS"}
79 18299
80 bins{}
81 list{"t":"What stood in the way","x":["Locked doors","An airlock with sliding metal gates","A vault door with combinations","An alarm linked to a monitoring company"],"b":"■","n":"","k":2} boxes{"v":1,"h":1}
82 3093
83 4208
84 5294
85 4196
86 shaft{}
87 4208
88 3093
89 5294
90 3922
91 shaft{} holes{}
92 holes{}
93 holes{"t":" "}
94 3978
95 2248
96 2248
97 3093 4125 34365
98 144 word{"t":"The phone rang. Nobody came.","z":12}
99 11
100 clock{"a":1279,"b":1461,"k":"Thursday night into Good Friday","u":""}
101 41642 242
102 shaft{}
103 5294
104 2248 holes{}
105 34365 word{"t":"The signal got out","z":14}
106 clock{"a":21,"b":21,"still":1,"s":1,"k":"Friday 3 April 2015","u":"CONFIRMED INTRUDER ALARM"} 4610
107 count{"v":3,"u":"HOURS","k":"Already inside for about","n":"","d":0.6}
108 holes{} bins{}
109 doc{"k":"METROPOLITAN POLICE","t":"The call","x":["Recorded","Passed to dispatch","Graded: no response deemed to be required"],"hl":[2]}
110 924 4331
111 4169
112 word{"t":"He saw nothing","z":15}
113 3922
114 word{"t":"The Met apologised","z":14}
115 doc{"k":"METROPOLITAN POLICE","t":"The apology","x":["Normal procedures would have sent police to the scene","That did not happen"],"hl":[1]}
116 4240
117 3672
118 clock{"a":21,"b":21,"still":1,"s":1,"k":"","u":""}
119 @LN 34365 boxes{"v":1,"h":1}
120 word{"t":"And no officer sent","z":14}
121 bench{}
122 bench{"gone":1}
123 word{"t":"And still, night one failed","z":12}
124 holes{} boxes{"v":1,"h":1}
125 4125 holes{}
126 word{"t":"The cabinet would not move","z":13}
127 4835
128 clock{"a":480,"b":485,"k":"Good Friday","u":"THEY DRIVE AWAY"} 3980
129 4331
130 3980
131 4079
132 holes{} bins{}
133 word{"t":"It was over","k":"For Brian Reader","z":16}
134 924
135 court{}
136 court{}
137 4240
138 holes{"t":" "} clock{"a":1200,"b":1441,"k":"Saturday 4 April, into Sunday","u":"THEY COME BACK"}
139 holes{}
140 holes{}
141 boxes{"v":73}
142 bins{}
143 bins{}
144 3093
145 3922
146 boxes{"v":30,"h":1}
147 2862 2865
148 shaft{} bins{}
149 3912
150 holes{}
151 4331
152 bins{"t":"WHO LOOKS TWICE?"}
153 1457 boxes{"v":73,"h":1}
154 2862 18299 4240
155 11
156 2861
157 2865
158 18302
159 5220 2861
160 word{"t":"Two thirds, unaccounted for","z":12}
161 bench{"gone":1} 5024
162 word{"t":"How were they caught?","z":13}
163 34365
164 4331
165 cctv{}
166 cctv{}
167 pub{} wave{"t":"THE RECORDINGS"}
168 3923 word{"t":"A lip reader","z":16}
169 count{"v":18,"u":"DAYS LATER","k":"After one recording","n":"","d":0.8}
170 count{"v":9,"u":"MEN ARRESTED","k":"19 May 2015","n":"","d":0.8} 4240 2862
171 pub{}
172 wave{"t":"THEY ALWAYS TALK"}
173 list{"t":"What makes them talk","x":["Pride","Greed","Blame","Fear that somebody else got more"],"b":"■","n":"","k":0.9}
174 pub{"t":"A PUB TABLE DID IT"}
175 doc{"k":"4 SEPTEMBER 2015","t":"Guilty pleas","x":["Brian Reader","Kenny Collins","Daniel Jones","Terry Perkins"],"hl":[]} court{}
176 court{}
177 doc{"k":"14 JANUARY 2016","t":"The jury","x":["Carl Wood: convicted","William Lincoln: convicted","Hugh Doyle: a money laundering offence","One other defendant: acquitted"],"hl":[3]} court{}
178 1459
179 court{}
180 word{"t":"One man was acquitted","z":13}
181 4168
182 court{"t":"MARCH 2016"}
183 list{"t":"Seven years each","x":["Kenny Collins","Daniel Jones","Terry Perkins","William Lincoln"],"b":"7","n":"","k":0.6}
184 count{"v":6,"u":"YEARS","k":"Carl Wood","n":"","d":0.6}
185 word{"k":"Brian Reader","t":"6 years, 3 months","n":"Sentenced separately because of ill health","z":13} 4168
186 word{"k":"Hugh Doyle","t":"21 months, suspended","n":"Money laundering offence, not the burglary","z":12}
187 court{} 4835
188 word{"t":"What prosecutors claimed","z":13}
189 word{"t":"The judge was not sure","z":13}
190 5024
191 count{"v":27.5,"dp":1,"pre":"£","u":"MILLION","k":"Four men ordered to pay, together","n":"January 2018. Or up to seven more years.","d":1.4} court{}
192 4835 308
193 18302
194 word{"k":"Daniel Jones","t":"More time added","z":14}
195 word{"k":"Kenny Collins","t":"More time added, 2019","z":13}
196 word{"k":"Terry Perkins","t":"Died in prison, February 2018","z":11}
197 word{"k":"Brian Reader","t":"Has since died, aged 84","z":12}
198 bench{"gone":1} 4701
199 word{"t":"And Basil?","z":18}
200 3922
201 3912
202 34365
203 5024
204 map{"f":[8,45,2.6],"g":[-0.1,51.53,30],"h":["United Kingdom"],"p":[["Islington",-0.1,51.54,1]],"d":2.6} word{"k":"Arrested March 2018","t":"Michael Seed, 57","n":"Electronics and alarm specialist","z":13}
205 2862 2865 count{"v":143000,"pre":"£","u":"FOUND IN HIS BEDROOM","k":"About","n":"As reported from the trial","d":1.2}
206 word{"t":"He denied he was Basil","z":13}
207 court{"t":"CONVICTED, MARCH 2019"}
208 count{"v":10,"u":"YEARS","k":"The longest sentence of all","n":"","d":0.8} court{}
209 word{"t":"Cleared","k":"Of a separate 2010 Bond Street burglary","z":17}
210 count{"v":6,"pre":"£","u":"MILLION, ABOUT","k":"Ordered to repay, 2020","n":"","d":0.8}
211 doc{"k":"COURT OF APPEAL, 2021","t":"The order is trimmed","x":["By a little over £300,000"],"hl":[0]}
212 3912
213 court{}
214 shaft{} 34365
215 @LN
216 count{"v":3,"u":"THINGS","k":"","n":"","d":0.4}
217 word{"k":"One","t":"Doors are not enough","n":"Walls, shafts and alarms are one system","z":13}
218 word{"k":"Two","t":"Somebody has to go and look","z":12}
219 clock{"a":21,"b":21,"still":1,"s":1,"k":"","u":""} 4610
220 word{"k":"Three","t":"Boxes do not cry on camera","z":12}
221 bench{}
222 5220
223 4169
224 4168
225 2861 3458 5220
226 4738
227 court{} 4835
228 court{}
229 4168
230 count{"v":10,"u":"YEARS, THE MAXIMUM","k":"For burglary","n":"","d":0.8} court{}
231 bench{"gone":1}
232 4701
233 5220 3458
234 court{}
235 bench{}
236 word{"t":"Both can be true","z":15}
237 4240
238 5294 boxes{"v":1,"h":1}
239 4610
240 bench{}
241 boxes{"v":73,"h":1}
242 word{"t":"Prevention came too late","z":13}
243 clock{"a":21,"b":21,"still":1,"s":1,"k":"","u":"THE CHEAPEST MOMENT"}
244 34365
245 4331 4240 4169
246 holes{}
247 word{"t":"Nobody gave it a try","z":13}
248 4330
249 3912 4331
250 1711
251 34365 pub{}
252 boxes{"v":44,"t":"BOXES IN USE"}
253 bench{}
''')
R=lambda mood,plan:dict(mood=mood,plan=X(plan))
REEL=[
R([(0,'trap'),(4,'dread'),(7,'sad')],'''
0 clock{"a":21,"b":21,"still":1,"s":1,"k":"3 April 2015","u":"GOOD FRIDAY"}
1 34365
2 4610
3 word{"t":"No police response required","k":"The grading","z":12}
4 word{"t":"Nobody came","z":18}
5 holes{} shaft{}
6 4331
7 bins{} boxes{"v":73}
8 count{"v":14,"pre":"£","u":"MILLION","k":"Just short of","n":"","d":1} bench{"gone":1}
'''),
R([(0,'drive'),(2,'trap'),(5,'drive')],'''
0 holes{}
1 boxes{"v":1,"h":1}
2 word{"t":"It would not move","z":15} 2248
3 clock{"a":480,"b":485,"k":"Good Friday","u":"THEY LEAVE"}
4 924 word{"t":"The job is over","k":"Brian Reader, 76","z":14}
5 bins{} holes{} boxes{"v":73}
6 3922
7 holes{"t":" "} shaft{}
'''),
R([(0,'dread'),(3,'sad'),(8,'lonely')],'''
0 word{"k":"The guess","t":"£200 million","z":15}
1 count{"v":14,"pre":"£","u":"MILLION","k":"The court figure, just short of","n":"","d":1}
2 2862
3 boxes{"v":44,"t":"BOXES IN USE"}
4 bench{}
5 bins{}
6 word{"t":"A third recovered","z":14}
7 word{"t":"Two thirds, gone","z":14}
8 4168
9 bench{"gone":1} 3458
'''),
R([(0,'trap'),(5,'drive')],'''
0 boxes{"v":2,"h":1}
1 cctv{}
2 4240
3 pub{} wave{"t":"THE RECORDINGS"}
4 3923
5 count{"v":9,"u":"MEN ARRESTED","k":"19 May 2015","n":"","d":0.8} 4331
6 court{}
7 pub{}
8 2862 4240
'''),
R([(0,'trap'),(3,'dread'),(5,'drive')],'''
0 3922 word{"t":"Basil","z":22}
1 34365
2 2862 2865 count{"v":143000,"pre":"£","u":"FOUND IN HIS BEDROOM","k":"About","n":"","d":1,"z":19}
3 word{"t":"He denied it","z":17}
4 court{}
5 count{"v":10,"u":"YEARS","k":"","n":"","d":0.8}
6 court{} word{"k":"Ordered to repay about","t":"£6 million","n":"Later trimmed slightly on appeal","z":17}
''')]
HOOK=['00:21.<br><i>No police came.</i>','The cabinet<br><i>beat them</i>','£14M gone.<br><i>73 boxes.</i>','They talked.<br><i>Police listened.</i>','Basil:<br><i>10 years</i>']
