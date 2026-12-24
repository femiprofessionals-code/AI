CH=['The Depositor and the Shareholder','8 October 2010: Six Months, ₦191.4bn','Building Oceanic','The Boom Years and the Bad Loans','Five Bank Chiefs in One Day','The EFCC Charges','The Plea Bargain','94 Properties, 100 Companies','Hospital, Prison, Freedom','Restitution or Soft Justice']
CLIP={'4500':'4513','x39789':.86,'x4701':.72,'x144':.12,'x1711':.62,'x1808':.35,'x307':.35,'x241':.7,'x308':.3,'x4513':.45,'x4607':.55,'x4547':.45,'x1787':.22,'x242':.15,'x2968':.12}
MOOD=[(0,'lonely'),(6,'drive'),(13,'dread'),(18,'drive'),(23,'trap'),(30,'quiet'),(35,'quiet'),(43,'dread'),(50,'drive'),(56,'drive'),(65,'dread'),(71,'sad'),(77,'quiet'),(79,'trap'),(87,'drive'),(95,'quiet'),(98,'trap'),(104,'drive'),(110,'dread'),(117,'drive'),(127,'quiet'),(132,'sad'),(139,'dread'),(147,'sad'),(149,'trap'),(156,'drive'),(164,'quiet'),(167,'drive'),(175,'dread'),(182,'quiet'),(191,'sad'),(196,'drive'),(198,'quiet'),(206,'dread'),(209,'drive'),(214,'sad'),(217,'quiet'),(222,'resolve')]
NG='map{"f":[8,15,2.6],"g":[7,8.5,9],"h":["Nigeria"],"p":[["Lagos",3.4,6.5,0.9]],"d":2.6}'
WD='map{"f":[0,20,1.4],"g":[-5,25,1.7],"h":["Nigeria","United States of America","United Arab Emirates"],"p":[["Nigeria",7,8.5,1.6],["Dubai",55.2,25.1,1.6],["United States",-95,38,1.6]],"d":3}'
X=lambda t:t.replace('@NG',NG).replace('@WD',WD)
PLAN=X('''
0 bank{"name":"BANK","q":12}
1 @NG 18299
2 4738 price{"up":1}
3 1711 4240
4 241
5 word{"t":"Ordinary people pay first","z":13}
6 court{"t":"LAGOS, 8 OCTOBER 2010"} doc{"k":"FEDERAL HIGH COURT, LAGOS","t":"Cecilia Ibru","x":["Former chief executive, Oceanic Bank","Convicted on three counts"],"hl":[1]}
7 307 doc{"k":"SETTLEMENT AGREEMENT","t":"Guilty plea","x":["With the Economic and Financial Crimes Commission"],"hl":[0]}
8 list{"t":"The sentence","x":["Six months","Six months","Six months"],"b":"■","n":"All three run at the same time","k":0.7}
9 count{"v":6,"u":"MONTHS IN TOTAL","k":"","n":"","d":0.6}
10 count{"v":191.4,"dp":1,"pre":"₦","u":"BILLION","k":"Assets forfeited, valued by the Central Bank","n":"","d":1.4}
11 tiles{"v":94,"t":"PROPERTIES"} @WD
12 count{"v":100,"u":"COMPANIES","k":"Shares held in","n":"","d":0.8}
13 word{"t":"Read them together","z":14}
14 count{"v":191.4,"dp":1,"pre":"₦","u":"BILLION GIVEN BACK","k":"","n":"","d":0.7}
15 count{"v":6,"u":"MONTHS","k":"The sentence","n":"","d":0.5}
16 18302 4835
17 court{} 4738
18 4331
19 word{"t":"One bank chief","z":15}
20 word{"t":"One plea","z":18}
21 word{"t":"₦191.4 billion","z":17}
22 bank{"name":"OCEANIC","q":0} 4168 price{} doc{"k":"8 OCTOBER 2010","t":"The bargain","x":["Three guilty pleas","Six months","₦191.4bn in assets"],"hl":[2]}
23 word{"t":"What did she admit?","z":14}
24 court{}
25 doc{"k":"CENTRAL BANK OF NIGERIA, PRESS RELEASE","t":"Three counts","x":["Loans and advances without proper procedure","Mismanaging depositors' funds"],"hl":[]} 308
26 list{"t":"The counts, in court reports","x":["Loans beyond her credit limit","False account statements","Loans without adequate collateral"],"b":"■","n":"","k":2.4}
27 cols{"t":"Eighteen months on paper","x":[["COUNT ONE","6 months",""],["COUNT TWO","6 months",""],["COUNT THREE","6 months","Served together"]],"k":0.8}
28 4835 word{"t":"AMCON","k":"The assets go to","n":"Asset Management Corporation of Nigeria","z":20}
29 count{"v":100,"pre":"₦","u":"BILLION TO RETURN","k":"Injected into Oceanic by the Central Bank","n":"","d":1} 18299
30 4027
31 bank{"name":"OCEANIC","q":0}
32 word{"t":"Rewind","z":20}
33 4495
34 4181 4168
35 word{"k":"Cecilia Emuakpo Ibru","t":"Born 22 March 1946","z":12}
36 word{"k":"General manager","t":"Oceanic Bank, 1990","z":13}
37 4835 4547 4809
38 bank{"name":"OCEANIC","q":3}
39 11
40 4240
41 list{"t":"The honours","x":["International boards","A United Nations trusteeship","National honours"],"b":"■","n":"","k":1.6} 4809 4330
42 4168 bank{"name":"OCEANIC","q":0}
43 word{"t":"Hold both pictures","z":14}
44 word{"t":"The honours were real","z":13}
45 word{"t":"So were the bad loans","z":13}
46 4644
47 4027
48 4547 4809 924 308
49 4533
50 @NG
51 price{} 4359
52 list{"t":"What banks lent against","x":["Shares","Oil","Real estate","Connected borrowers"],"b":"■","n":"","k":1} 4360
53 price{}
54 18302 word{"t":"Into air","z":18}
55 4533 doc{"k":"EVERGREENING","t":"How a bad loan hides","x":["An old loan goes bad","A new loan pays the old one","The accounts look healthy"],"hl":[2]}
56 word{"k":"June 2009","t":"A new Central Bank governor","n":"Sanusi Lamido Sanusi","z":12}
57 4533
58 word{"k":"Friday","t":"14 August 2009","z":16} 4835
59 cols{"t":"Removed in one day","x":[["Oceanic Bank","Cecilia Ibru",""]],"k":0.2}
60 cols{"t":"Removed in one day","x":[["Intercontinental Bank","Erastus Akingbola",""]],"k":0.2}
61 cols{"t":"Removed in one day","x":[["Union Bank","Bartholomew Ebong",""]],"k":0.2}
62 cols{"t":"Removed in one day","x":[["Afribank","Sebastian Adigwe",""]],"k":0.2}
63 cols{"t":"Removed in one day","x":[["Finbank","Okey Nwosu",""]],"k":0.2}
64 count{"v":400,"pre":"₦","u":"BILLION","k":"Emergency capital, about","n":"For the five banks","d":1.2} 18299
65 word{"k":"October 2009","t":"Three more removed","z":13}
66 count{"v":620,"pre":"₦","u":"BILLION","k":"Total liquidity support","n":"","d":1.2} 4807 4169
67 4809
68 list{"t":"The reasons he gave","x":["Too many bad loans","Poor corporate governance","Lax credit administration","Weak risk management"],"b":"■","n":"","k":1.6}
69 18302
70 word{"t":"Technically insolvent","k":"One of the five","z":13}
71 bank{"q":13} 4714
72 5024
73 18299 4738
74 4331
75 241 4240
76 307
77 court{}
78 5024 4027
79 bank{"name":"OCEANIC","q":0}
80 count{"v":70,"suf":"%","u":"OF BAD LOANS","k":"Tied to her family and associates","n":"According to a Lagos Business School case summary","d":1.4} 4809
81 word{"t":"What the summary says","n":"Lagos Business School case repository","z":13}
82 word{"t":"Connected lending","z":15}
83 924
84 5294
85 308
86 18302 11 1514
87 4240
88 court{"t":"LAGOS"}
89 4533 doc{"k":"THE CHARGE SHEET","t":"As it was amended","x":["23 counts","25 counts","27 counts"],"hl":[]}
90 doc{"k":"THE CHARGES","t":"Alleged","x":["Bank and securities fraud","Mismanagement","Reckless credit","Share price manipulation"],"hl":[]}
91 word{"t":"She denied wrongdoing","z":13}
92 court{}
93 count{"v":400,"pre":"₦","u":"BILLION","k":"The bailout, first stage","n":"About","d":1}
94 doc{"k":"ONE WIDELY REPORTED EXAMPLE","t":"The allegation","x":["₦16 billion in credit to one company","Beyond her approval limit"],"hl":[0]} 18299
95 word{"t":"Allegation","k":"At that stage","z":18}
96 word{"t":"Not yet a plea","z":15}
97 word{"t":"Not yet a conviction","z":14}
98 3672
99 court{}
100 4240
101 4513
102 4644
103 11 5294
104 4835
105 4547
106 doc{"k":"THE EFCC ACT","t":"Plea bargaining","x":["The accused gives up assets or cooperates","The charge or the sentence is reduced"],"hl":[0,1]} 307
107 word{"t":"A discount for the rich","k":"Critics say","z":13}
108 word{"t":"Recovery over theatre","k":"Supporters say","z":13}
109 court{}
110 241
111 4547
112 doc{"k":"THE AGREEMENT","t":"Guilty to three","x":["Count 14","Count 15","Count 17"],"hl":[0,1,2]}
113 word{"t":"Loans beyond credit limit","z":12}
114 word{"t":"False accounts","z":16}
115 word{"t":"Loans without collateral","z":12}
116 cols{"t":"The exchange","x":[["SHE GETS","Other counts dropped","Six months"],["THE STATE GETS","Her assets","No trial"]],"k":2} 307
117 court{"t":"8 OCTOBER 2010"}
118 court{}
119 word{"t":"The list is the story","z":13}
120 tiles{"v":94,"t":"PROPERTIES"} @WD
121 cols{"t":"Shares in 100 companies","x":[["LISTED","80",""],["UNLISTED","20",""]],"k":1.4} price{"up":1}
122 count{"v":191.4,"dp":1,"pre":"₦","u":"BILLION","k":"About $1.2 billion at the time","n":"Valued by the Central Bank of Nigeria","d":1.4}
123 count{"v":199,"u":"ASSETS","k":"By some summaries","n":"","d":1}
124 4533
125 11
126 word{"t":"One of the largest recoveries in Nigerian history","z":9}
127 word{"t":"Where did it go?","z":15}
128 flow7{}
129 bank{"name":"OCEANIC","q":0}
130 word{"k":"2011","t":"Absorbed into Ecobank Nigeria","z":12}
131 4168
132 bank{"name":"","c":"#3b434c","q":0}
133 4714 4807
134 price{}
135 144
136 word{"t":"That difference matters","z":13}
137 18299
138 4738 price{} 4701
139 word{"t":"Then came the hospital","z":13}
140 count{"v":6,"u":"MONTHS","k":"Served where?","n":"","d":0.6}
141 doc{"k":"AS REPORTED BY NEWS OUTLETS","t":"The judge's order","x":["Taken to Reddington Hospital, Victoria Island"],"hl":[0]} 3109
142 3109
143 court{}
144 doc{"k":"LAGOS BUSINESS SCHOOL SUMMARY","t":"The jail term","x":["Spent in hospital until she was released"],"hl":[0]} 3109
145 4196
146 word{"t":"As reported","z":17}
147 5294
148 4738 4331
149 word{"t":"The road not taken","z":14}
150 count{"v":13,"u":"YEARS","k":"Ten to","n":"Possible after a full trial, case summaries suggest","d":1} court{}
151 307
152 3672 1514
153 court{} 4809
154 cols{"t":"Which would you choose?","x":[["MONEY BACK","Now",""],["FEAR","Later",""]],"k":1}
155 4027
156 4644
157 doc{"k":"2015, AMCON IN COURT","t":"Her suit to regain assets","x":["AMCON asks the judge to dismiss it"],"hl":[0]} court{}
158 word{"k":"Also 2015","t":"A Senate inquiry","n":"Into claims that some assets were reacquired","z":13} 4809
159 word{"t":"Claims, not a conviction","z":13}
160 307
161 list{"t":"After the order","x":["Value it","Sell it","Hand over the money","Keep the records"],"b":"■","n":"","k":1}
162 doc{"k":"A LATER CASE STUDY","t":"Alleged","x":["Only part of some sale proceeds reached AMCON"],"hl":[0]}
163 word{"t":"An allegation","z":16}
164 11
165 court{}
166 4533 4835
167 word{"t":"What is connected lending?","z":12}
168 bank{"q":4}
169 18299 4533
170 5294
171 241
172 11 4533
173 4513
174 924 307
175 word{"t":"A hole","k":"In the bank","z":19}
176 4330
177 bank{"q":12}
178 price{}
179 4533
180 3672
181 4809 18302
182 307
183 4644
184 court{}
185 cols{"t":"The trade","x":[["THE ACCUSED GIVES","A guilty plea","Assets"],["PROSECUTORS GIVE","Fewer counts","A shorter sentence"]],"k":2}
186 court{}
187 word{"t":"The case for it","z":15}
188 3672
189 4513
190 18299 3672
191 word{"t":"The case against it","z":15}
192 11
193 5294
194 tiles{"v":94,"t":"PROPERTIES"}
195 word{"t":"A price list for freedom","z":13}
196 list{"t":"What the state must publish","x":["The assets","The valuations","The sales","Where the money went"],"b":"■","n":"","k":1.6} 4835
197 924 4547
198 word{"t":"And AMCON?","z":18}
199 word{"k":"Created 2010","t":"The bad bank","z":17}
200 flow8{} 18302
201 2034
202 4240
203 2034 1514
204 tiles{"v":94} 18299
205 4027
206 court{}
207 144
208 4644
209 court{}
210 list{"t":"The admitted record","x":["Loans beyond her limit","False accounts","Loans without adequate collateral"],"b":"■","n":"","k":1.8}
211 tiles{"v":94,"t":"PROPERTIES"} count{"v":191.4,"dp":1,"pre":"₦","u":"BILLION","k":"Central Bank valuation","n":"","d":1}
212 count{"v":6,"u":"MONTHS","k":"Much of it in hospital, by reported accounts","n":"","d":0.7}
213 bank{"name":"OCEANIC","q":0} 18302
214 word{"t":"Depositors were protected","z":13}
215 4714
216 4240
217 bank{"name":"","c":"#3b434c","q":0} 4169
218 4495
219 4240
220 18302
221 word{"t":"All three can be true","z":13}
222 4330
223 18302 11
224 1711
225 bank{"q":12}
226 5024 18299 4738
''')
PLAN=PLAN.replace('flow7{}','flow{"x":[["94 PROPERTIES","Nigeria, Dubai, United States",""],["AMCON","The bad bank takes them",""],["OCEANIC","Money to rebuild the bank",""],["THE PUBLIC","Support to be repaid",""]]}').replace('flow8{}','flow{"x":[["BAD LOANS","Bought from rescued banks",""],["AMCON","Pays with government-guaranteed bonds",""],["RECOVERY","Tries to collect what it can",""]]}')
R=lambda mood,plan:dict(mood=mood,plan=X(plan))
REEL=[
R([(0,'drive'),(3,'dread'),(6,'resolve')],'''
0 court{"t":"8 OCTOBER 2010"} doc{"k":"GUILTY PLEA","t":"Cecilia Ibru","x":["Former Oceanic Bank chief","Three counts"],"hl":[1]}
1 cols{"t":"The sentence","x":[["COUNT ONE","6 months",""],["COUNT TWO","6 months",""],["COUNT THREE","6 months",""]],"k":0.6}
2 count{"v":6,"u":"MONTHS","k":"","n":"","d":0.5}
3 count{"v":191.4,"dp":1,"pre":"₦","u":"BILLION","k":"Forfeited","n":"Valued by the Central Bank","d":1.2,"z":19}
4 tiles{"v":94,"t":"PROPERTIES"}
5 count{"v":100,"u":"COMPANIES","k":"Shares in","n":"","d":0.6}
6 18299 4738
7 4240
8 court{}
'''),
R([(0,'drive'),(3,'dread'),(6,'sad')],'''
0 word{"k":"Friday","t":"14 August 2009","z":16}
1 4835
2 list{"t":"Five banks, one day","x":["Oceanic","Intercontinental","Union Bank","Afribank","Finbank"],"b":"■","n":"","k":0.9}
3 4533
4 count{"v":400,"pre":"₦","u":"BILLION","k":"About","n":"","d":1}
5 word{"t":"Three more in October","z":14}
6 bank{"q":12} 18299
'''),
R([(0,'trap'),(3,'dread'),(6,'drive')],'''
0 4513
1 tiles{"v":94,"t":"PROPERTIES"} @WD
2 cols{"t":"Shares in 100 companies","x":[["LISTED","80",""],["UNLISTED","20",""]],"k":1}
3 count{"v":191.4,"dp":1,"pre":"₦","u":"BILLION","k":"Central Bank valuation","n":"","d":1.2,"z":19}
4 307
5 court{}
6 word{"t":"Only day one","z":17}
7 11 18302
'''),
R([(0,'dread'),(2,'quiet'),(4,'sad')],'''
0 count{"v":6,"u":"MONTHS","k":"The sentence","n":"","d":0.5}
1 doc{"k":"AS REPORTED","t":"The judge's order","x":["Reddington Hospital, Victoria Island"],"hl":[0]} 3109
2 4547
3 doc{"k":"LAGOS BUSINESS SCHOOL SUMMARY","t":"The jail term","x":["Spent in hospital"],"hl":[0]} 3109
4 5294
5 4738 4331
'''),
R([(0,'trap'),(3,'dread'),(5,'sad')],'''
0 word{"t":"Connected lending","z":14}
1 924 307
2 11 price{}
3 count{"v":70,"suf":"%","u":"OF BAD LOANS","k":"Tied to family and associates","n":"According to a Lagos Business School case summary","d":1.2}
4 list{"t":"What she admitted","x":["Loans beyond limits","False accounts","No due process"],"b":"■","n":"","k":1.2}
5 bank{"q":12}
6 4714 5024
''')]
HOOK=['₦191BN.<br><i>6 months.</i>','14 Aug 2009.<br><i>Five gone.</i>','94 properties<br><i>forfeited</i>','Prison,<br><i>or hospital?</i>','Lend to your<br><i>own circle</i>']
