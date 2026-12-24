CH=['Her Nightmare Was Over','Acquitted on All Six Counts','First Woman Oil Minister','The London Luxury Allegations','What the Jury Actually Decided','America: Forfeiture Is Not Conviction','Nigeria: Assets Sold, Suit Still Live','What Is Proven, What Is Not']
CLIP={'4500':'4495','x39789':.86,'x4701':.72,'x144':.12,'x1711':.62,'x1808':.35,'x4533':.8,'x4500':.28,'x4714':.68,'x4708':.3,'x31413':.42,'x221':.75,'x1787':.22,'x242':.15,'x2968':.12,'x4065':.42,'x307':.35,'x241':.7,'x39774':.27,'x4513':.45,'x4607':.55,'x308':.3,'x4547':.45}
MOOD=[(0, 'resolve'), (5, 'lonely'), (8, 'dread'), (12, 'sad'), (17, 'drive'), (25, 'resolve'), (33, 'dread'), (39, 'lonely'), (44, 'drive'), (48, 'drive'), (55, 'dread'), (62, 'quiet'), (66, 'trap'), (72, 'dread'), (80, 'trap'), (88, 'drive'), (92, 'sad'), (94, 'quiet'), (101, 'drive'), (108, 'dread'), (116, 'sad'), (122, 'drive'), (124, 'drive'), (132, 'lonely'), (136, 'dread'), (145, 'trap'), (151, 'dread'), (159, 'quiet'), (165, 'drive'), (172, 'sad'), (174, 'resolve'), (178, 'resolve')]
UK='map{"f":[8,45,2.6],"g":[-0.1,51.5,26],"h":["United Kingdom"],"p":[["Southwark, London",-0.1,51.5,1.1]],"d":2.6}'
NG='map{"f":[8,9,3],"g":[8,9,13],"h":["Nigeria"],"p":[["Abuja",7.49,9.06,0.5],["Lagos",3.38,6.52,0.5]],"d":2.6}'
COL='cols{"t":"Three courts, three questions","x":[["LONDON","Did the prosecution prove bribery?","Not guilty on all counts","#2fbf7a"],["AMERICA","Should this property be forfeited as alleged proceeds?","Resolved by agreement"],["NIGERIA","Were the forfeiture orders fairly obtained?","Still in court"]]}'
PLAN='''
0 4079 word{"t":"Not guilty","z":19}
1 tally{"t":"Southwark Crown Court, 17 June 2026"}
4 4495 word{"t":"Diezani Alison-Madueke","k":"Nigeria's petroleum minister, 2010 to 2015","n":"Acquitted on all counts, 17 June 2026","z":10}
5 4183
6 @UK
7 4240
8 list{"t":"The words in the headlines","x":["Luxury","Yacht","Private jets","Billions in oil money"],"b":"■","n":"Headlines, not findings","k":1.1}
9 4330 144
10 word{"t":"It had not","z":17}
11 4079 doc{"k":"LONDON, 2026","t":"The verdict","x":["Diezani Alison-Madueke: acquitted","Doye Agama: acquitted","Olatimbo Ayinde: acquitted"],"hl":[0,1,2]}
12 4500
13 4360 8737 1808
14 4359
15 4183 4495
16 4168
17 cols{"t":"Keep them apart","x":[["ALLEGED","What someone claims",""],["FORFEITED","What a court took from property",""],["PROVED","What a criminal court decided",""]],"k":0.8}
18 4265
20 @UK 4835 tally{"t":"Six counts","k":0.4}
21 map{"f":[-60,40,1.8],"g":[-90,39,4],"h":["United States of America"],"p":[["United States",-95,39,1.6]],"d":2.6} count{"v":53.1,"dp":1,"pre":"$","u":"MILLION","k":"Recovered in US civil forfeiture cases","n":"Cases against property, not a criminal conviction","d":1.4}
22 @NG 4168
23 @COL
24 4330
25 4079
26 @UK 4169
27 tally{"t":"The charges","k":0.6}
28 word{"t":"Also acquitted","k":"Doye Agama and Olatimbo Ayinde","z":13}
29 4168
30 count{"v":46,"u":"HOURS AND MORE","k":"The jury deliberated for","n":"","d":1.4}
31 4495
32 court{} word{"t":"Cleared","z":18}
33 4240
34 doc{"k":"SPOTLIGHT ON CORRUPTION","t":"What campaigners said","x":["A protracted 13 year investigation","A fraught five month trial","A verdict that could be used to deflect accountability"],"hl":[2]} 4170 4331
35 144
36 word{"t":"A jury acquitted her","z":12}
37 4500
38 4265
39 4183 4495 4079
40 4168
41 4359 4835
42 word{"t":"Beyond reasonable doubt","k":"The criminal standard","z":11}
43 4079
44 4701
45 word{"t":"Acquitted","k":"December 2026","z":17}
46 4330
47 307 144
48 @NG
49 4360 | k:Diezani Alison-Madueke / Minister of Petroleum Resources, 2010 to 2015
50 word{"k":"OPEC, 2014 to 2015","t":"The first woman to preside","z":11}
51 4359 4360
52 4362
53 5024
54 8737 1808
55 4168
56 4359
57 4362
58 4835 241
59 4360
60 39854
61 4183 4065 4181
62 241 4809 4240
63 4168
64 word{"t":"Her denial prevailed","k":"In that London courtroom","z":12}
65 map{"f":[5,20,3],"g":[4,34,4.4],"h":["Nigeria","United Kingdom"],"p":[["Abuja",7.49,9.06,0.6],["London",-0.1,51.5,1.1]],"d":3} 4183
66 4495
67 @NG
68 4079
69 4181 4065
70 cols{"t":"Three countries, three legal tools","x":[["NIGERIA","Forfeiture of assets",""],["UNITED KINGDOM","A bribery prosecution",""],["UNITED STATES","Civil cases against property",""]],"k":1} 4331
71 word{"t":"It never was","z":17}
72 4169
73 word{"t":"Allegations a jury did not accept","k":"Remember, as you listen","z":10}
74 doc{"k":"AUGUST 2023","t":"National Crime Agency","x":["Charged with six bribery offences","Charges are allegations"],"hl":[1]}
75 list{"t":"What was alleged","x":["At least £100,000 in cash","Private jet flights","Use of London properties"],"b":"■","n":"Not proved. She was acquitted.","k":1.2}
76 4079 4183
77 4181 5220 4181 list{"t":"What prosecutors argued","x":["Designer goods","Chauffeur driven cars","School fees","Private jet flights"],"b":"■","n":"Not proved. She was acquitted.","k":0.8}
78 4835 241
79 word{"t":"Gift, or reimbursed expense?","z":11}
80 5225
81 4807 4330
82 4835 court{}
83 5024
84 list{"t":"What can break a chain","x":["A reimbursement record","A diary entry","A message showing it was repaid"],"b":"■","n":"","k":1.2}
85 4835
86 4168
87 word{"t":"The chain did not hold","k":"To the criminal standard","z":12}
88 doc{"k":"2 OCTOBER 2023","t":"Westminster Magistrates Court","x":["First appearance","No plea asked for that day","Her lawyer: she will plead not guilty"],"hl":[2]} 4079
89 @UK
90 word{"k":"17 June 2026","t":"Acquittals all round","z":12}
91 4240 144 4183
92 4495
93 4079
94 4265 4169
95 tally{"t":"What the jury decided","k":0.7} 4168
96 word{"t":"Not guilty","k":"Both co-defendants","z":17}
97 4362
98 4240
99 4835
100 cols{"t":"Separate proceedings","x":[["CRIMINAL TRIAL","Against a person","Beyond reasonable doubt","#2fbf7a"],["CIVIL FORFEITURE","Against property","Often a lower standard"]],"k":1.1}
102 word{"t":"Beyond reasonable doubt","z":11}
103 241 4183 4835
104 4168
105 4170
106 word{"t":"Forfeited is not convicted","n":"And acquitted does not mean every asset returns at once","z":11} 4330
107 4265
108 4701 | c:So why is it not over?
109 4079 4168
110 @COL
112 4181
113 @NG
114 @COL
115 4495
116 4240 4169
117 4835
118 word{"t":"A jury cleared her","z":13}
119 court{}
120 4265
121 4168
122 4835 4079 4079
123 4500
124 map{"f":[-60,40,1.8],"g":[-90,39,4],"h":["United States of America"],"p":[["United States",-95,39,1.6]],"d":2.6}
125 count{"v":144,"pre":"$","u":"MILLION","k":"Civil complaint, July 2017","n":"The amount the US sought. A complaint is an allegation.","d":1.4} 4065 list{"t":"Property named in the complaint","x":["A Manhattan condominium","The yacht Galactica Star"],"b":"■","n":"Assets in a civil case. Not proof of a crime.","k":1.2}
126 4359 4835
127 word{"t":"A complaint is merely an allegation","k":"US Justice Department","z":10}
128 4168
129 4330
130 doc{"k":"MARCH 2023","t":"Two civil cases resolved","x":["About $53.1 million in cash recovered","Plus a promissory note, $16 million principal"],"hl":[0]} 4181
131 list{"t":"$52.88 million, agreed for transfer","x":["$50 million: rural electrification, through the World Bank","About $2.88 million: International Institute for Justice"],"b":"■","n":"January 2025","k":2.4} 241
132 4331
133 8737 1514
134 4500
135 word{"t":"Resolved is not convicted","z":11}
136 4835 4240
137 4168 4330
138 4265
139 241
140 word{"t":"No US criminal verdict against her","z":10}
141 4183
142 4446 4181
143 4835 4169
144 word{"t":"Evidence, or gossip?","z":13}
145 @NG
146 doc{"k":"EFCC POSITION","t":"The Nigerian orders","x":["Final forfeiture orders: 9 July and 10 September 2019","Properties sold under those orders","Orders still in force, says EFCC"],"hl":[2]} 4168
148 4169
149 4168
150 doc{"k":"2023 SUIT, ABUJA","t":"What she is asking","x":["Set aside the forfeiture and auction notice","She says it affects her property rights"],"hl":[0]}
151 list{"t":"What she alleges","x":["She was not given a hearing","Orders obtained by misrepresentation","No conviction justifying forfeiture","The courts lacked jurisdiction"],"b":"■","n":"EFCC disputes this","k":2.2} 4835
152 4079 | k:Her account / Abroad since 2015 for medical treatment, and not served
153 4240
154 doc{"k":"1 JULY 2026","t":"After London","x":["Court lets her file the Southwark judgment","EFCC: the British case does not affect the Nigerian orders"],"hl":[0]}
155 4168
156 word{"k":"Next date","t":"26 January 2027","n":"No judgment as of December 2026","z":13}
157 4495
158 4065 4835
159 4265 4169
160 word{"t":"Charged is not convicted","z":12}
161 @NG
162 4330
163 @COL
164 tally{"t":"London, 17 June 2026","k":0.6}
165 count{"v":53.1,"dp":1,"pre":"$","u":"MILLION","k":"US civil forfeiture","n":"Property cases. Her counsel disputes her involvement.","d":1.2} 4181
166 @NG 4168
167 4359
168 word{"t":"Not convinced beyond reasonable doubt","z":10}
169 4079
170 1514 4362
171 4835 4168 4240
172 count{"v":6,"u":"COUNTS","k":"One number","n":"","d":0.8}
173 word{"t":"All not guilty","z":16}
174 4495
175 word{"t":"Forfeiture is not conviction","n":"And acquittal is not the end of every asset fight","z":11}
176 4065 @NG
177 4330
178 4701 1711
179 144
'''
X=lambda t:t.replace('@UK',UK).replace('@NG',NG).replace('@COL',COL)
PLAN=X(PLAN)
R=lambda mood,plan:dict(mood=mood,plan=X(plan))
REEL=[
R([(0,'resolve'),(4,'dread'),(5,'resolve')],'''
0 4079
1 word{"t":"Diezani Alison-Madueke","k":"Petroleum minister, 2010 to 2015","n":"Acquitted, 17 June 2026","z":11} tally{"k":0.5}
2 word{"t":"Also cleared","k":"Both co-defendants","z":14}
3 4495
4 4330 144
5 word{"t":"Not guilty","z":18}
6 4169
7 4701
8 1711
'''),
R([(0,'drive'),(2,'dread'),(5,'resolve')],'''
0 4168
1 word{"t":"Is not conviction","z":14}
2 list{"t":"Civil cases against property","x":["A yacht","A Manhattan condo"],"b":"■","n":"Alleged proceeds. Not a criminal charge.","k":1.6} 4065
3 count{"v":53.1,"dp":1,"pre":"$","u":"MILLION","k":"Recovered","n":"About $52.88 million agreed for Nigeria","d":1.2} 4181
4 4835 word{"t":"No US criminal charge found","n":"Her counsel disputes her involvement","z":11}
5 cols{"t":"Two different questions","x":[["CRIMINAL","Against a person","Beyond reasonable doubt","#2fbf7a"],["CIVIL","Against property","Often a lower standard"]],"k":1}
6 4330
7 1711
'''),
R([(0,'dread'),(4,'resolve')],'''
0 4183 5220 list{"t":"What was alleged","x":["Designer goods","Private jets","Chauffeur cars","School fees"],"b":"■","n":"Not proved. She was acquitted.","k":0.7}
1 4835
2 5225
3 word{"t":"Not a bribe","z":16}
4 tally{"k":0.4}
5 4079
6 @NG
7 4330
8 1711
'''),
R([(0,'trap'),(3,'dread'),(5,'resolve')],'''
0 4079 4168
1 doc{"k":"EFCC POSITION","t":"The 2019 orders","x":["Final forfeiture, July and September 2019","Properties sold","Orders still stand"],"hl":[2]}
2 4183 word{"t":"Not heard, she says","k":"She is challenging it in Abuja","z":12}
3 4835
4 word{"k":"Next date","t":"26 January 2027","z":14}
5 @NG
6 4330
7 1711
'''),
R([(0,'drive'),(2,'sad'),(5,'resolve')],'''
0 4360 word{"t":"First woman to preside over OPEC","z":11}
1 cols{"t":"Three countries","x":[["NIGERIA","Forfeiture",""],["UNITED KINGDOM","Bribery trial",""],["UNITED STATES","Civil cases",""]],"k":0.8} tally{"k":0.4}
2 4240
3 4495
4 4265
5 word{"t":"Not guilty","z":18}
6 4701
7 1711
''')]
HOOK=['Cleared.<br><i>All six.</i>','Forfeiture is<br><i>not conviction</i>','Luxury claims.<br><i>Not guilty.</i>','Assets sold.<br><i>Still fighting.</i>','First woman<br><i>oil minister</i>']
