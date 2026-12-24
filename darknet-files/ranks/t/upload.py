# python3 t/upload.py r2 ...  writes rN/deliver/Upload-text.md; chapters come from the finished video's timing
import json,sys,runpy,os
E='https://youtu.be/';Y=dict(hush=E+'hevgc1LGaH8',aba=E+'pgoRmktU3YE',evans=E+'YJNxFxx4Eic',chib=E+'Zv19dZVImZQ',orkar=E+'-BuakIk5ffw',inv=E+'2Egkl3v_Ah8')
D=dict(
r2=dict(h='The Arup deepfake video call',A='Arup Deepfake Video Call $25 Million Hong Kong Scam Explained',B='Everyone on the Video Call Was Fake. Except One.',
d=f'''The faces were familiar. The voices were right. None of the colleagues on that call were really there.

In January 2024 a finance worker at the engineering firm Arup in Hong Kong sent HK$200 million, about $25.6 million, in 15 transfers after a video call with fake senior colleagues. Arup confirmed in May 2024 that fake voices and images were used, and said its internal systems were not compromised.

The employee is not named in this video and is accused of nothing. The call you see is a reconstruction. No real person's face has been copied.

Watch next: Hushpuppi {Y['hush']}''',
s=['South China Morning Post, Arup confirmed as the victim: https://www.scmp.com/news/hong-kong/law-and-crime/article/3263151/uk-multinational-arup-confirmed-victim-hk200-million-deepfake-scam-used-digital-version-cfo-dupe','Fortune, May 2024: https://fortune.com/europe/2024/05/17/arup-deepfake-fraud-scam-victim-hong-kong-25-million-cfo/','World Economic Forum, interview with Arup: https://www.weforum.org/stories/2025/02/deepfake-ai-cybercrime-arup/','ReadWrite: https://readwrite.com/deepfake-scam-arup-25-million-loss/','Case summary: https://crypted.io/cases/hong-kong-deepfake-video-call/'],
tags='Arup deepfake, deepfake video call, 25 million deepfake scam, Hong Kong deepfake, CFO fraud, AI scam, fake video call, voice cloning scam, business email compromise, Darknet Files',ht='#Deepfake #Arup #AIScam #CyberCrime #DarknetFiles',
pin=f"The employee suspected phishing first and is accused of nothing. Would your workplace catch a fake video call tomorrow? Tell us your call back rule. Next, watch Hushpuppi: {Y['hush']}",
n='The case is live in the sense that no arrest or recovery had been publicly announced in the reports checked on 24 December 2026. Look again on the day.',
R=['Everyone on the call was fake. Except one. #deepfake #scam #DarknetFiles','He was suspicious. Then he saw their faces. #deepfake #DarknetFiles','No computer was hacked. Trust was. #cybersecurity #DarknetFiles','They only needed videos anyone can watch. #deepfake #AI #DarknetFiles','Sixty seconds that could save your job. Send this to someone who pays invoices. #scamalert #DarknetFiles']),
r3=dict(h='Diezani Alison-Madueke: cleared in London',A='Diezani Alison-Madueke Acquitted London Forfeiture Explained',B='She Was Cleared in London. Nigeria Still Holds the Assets.',
d=f'''On 17 June 2026 a London jury cleared Diezani Alison-Madueke of all six bribery counts. Her two co-defendants were cleared too.

So why are assets still gone? This video keeps three things apart: what a criminal jury decided, what US civil forfeiture recovered (about $53.1 million, with about $52.88 million agreed for Nigeria), and what Nigerian courts ordered, which she is still fighting. Her case against the EFCC was adjourned to 26 January 2027.

Watch next: Abacha {Y['aba']}''',
s=['Sowetan, the verdict, 17 June 2026: https://www.sowetan.co.za/news/2026-06-17-former-nigerian-oil-minister-cleared-of-all-six-bribery-charges/','Energy Focus Report, all defendants cleared: https://www.energyfocusreport.com/diezani-alison-madueke-cleared-of-all-charges-after-uk-corruption-trial/','Neusroom, the verdict: https://neusroom.com/diezani-alison-madueke-verdict-london-verdict/','Lawyard, suit adjourned to January 2027: https://www.lawyard.org/news/ex-petroleum-minister-diezanis-suit-against-efcc-over-forfeited-assets-adjourned-to-jan-2027/','The Whistler, asset suit: https://thewhistler.ng/diezanis-asset-recovery-suit-stalls-as-lawyer-seeks-more-time/','Spotlight on Corruption, case file: https://www.spotlightcorruption.org/cases/diezani-alison-madueke-nigerias-biggest-oil-woman-faces-uk-bribery-trial/'],
tags='Diezani Alison-Madueke, Diezani acquitted, Diezani London trial, Southwark Crown Court, EFCC forfeiture, Galactica Star, Nigeria oil minister, asset forfeiture explained, NNPC, Darknet Files',ht='#Diezani #Nigeria #EFCC #Oil #DarknetFiles',
pin=f"A London jury acquitted her on all six counts on 17 June 2026. The US and Nigerian forfeitures are separate cases, explained in the video. Should an acquittal change asset orders? Keep it factual. Next, watch Abacha: {Y['aba']}",
n='Her Nigerian case returns to court on 26 January 2027. If you publish after that date, check what happened and add it to the pinned comment.',
R=['Cleared on all six counts. Here is what the jury decided. #Diezani #Nigeria #DarknetFiles','Forfeiture is not conviction. Say it until it sticks. #law #Nigeria #DarknetFiles','They alleged a life of luxury. The jury said not guilty. #Diezani #DarknetFiles','Cleared in London. So why are the assets still gone? #Nigeria #EFCC #DarknetFiles','First woman to run the oil ministry. Then came the investigations. #Nigeria #OPEC #DarknetFiles']),
r4=dict(h='The Gardner Museum heist',A='Isabella Stewart Gardner Museum Heist $500 Million Unsolved Explained',B='They Stole $500 Million in Art. The Empty Frames Still Hang.',
d=f'''In a museum in Boston, empty gold frames hang on the wall. They have been waiting since 1990.

On 18 March 1990 two men dressed as Boston police officers stole 13 works, valued at more than $500 million, from the Isabella Stewart Gardner Museum. Nobody has been charged. Nothing has come home. The museum still offers up to $10 million, shared across the works.

Every theory in this video is labelled as a theory. No suspect is presented as guilty.

Watch next: Evans {Y['evans']}''',
s=['Isabella Stewart Gardner Museum, the theft: https://www.gardnermuseum.org/about/theft','Isabella Stewart Gardner Museum, the reward: https://www.gardnermuseum.org/isabella-stewart-gardner-museums-board-trustees-extends-10-million-reward-return-13-works-stolen','FBI, Inside the FBI: https://www.fbi.gov/news/podcasts/inside-the-fbi-podcast-the-isabella-stewart-gardner-museum-heist','FBI, the 13 works: https://www.fbi.gov/wanted/seeking-info/stolen-museum-artwork/seeking-information-8-5x11-museum-art.pdf','AP, 2026: https://www.ap.org/news-highlights/spotlights/2026/inside-the-worlds-largest-art-heist-when-over-500m-of-paintings-were-stolen-from-a-boston-museum','ARTnews, interview with former agent Geoffrey Kelly: https://www.artnews.com/art-news/news/thirteen-perfect-fugitives-book-geoffrey-kelly-interview-1234776743/'],
tags='Isabella Stewart Gardner heist, Gardner museum theft, stolen Vermeer The Concert, Rembrandt Storm on the Sea of Galilee, art heist unsolved, 13 stolen works, Boston art heist, 10 million reward, empty frames, Darknet Files',ht='#ArtHeist #GardnerMuseum #Vermeer #Rembrandt #DarknetFiles',
pin=f"13 works, none back, and a reward of up to $10 million shared work by work. Theories are welcome, but label them as theories. No suspect has been convicted. Next, watch Evans: {Y['evans']}",
n='Check that none of the 13 works has been recovered since 24 December 2026.',
R=['Why does a museum hang empty frames? #arttheft #DarknetFiles','Two men in police uniform rang the bell. #heist #DarknetFiles','The FBI says it knows who did it. Nobody was charged. #truecrime #DarknetFiles','They left a fortune and took a flagpole ornament. Why? #arttheft #DarknetFiles','Ten million dollars, if you know where to look. #mystery #DarknetFiles']),
r5=dict(h='Ayman al-Zawahiri: the balcony in Kabul',A='He Hid for 21 Years. One Balcony Gave Him Away.',B='The $25 Million Man Killed on His Own Balcony',
d=f'''We start with the families. 224 people killed in Nairobi and Dar es Salaam in 1998. 17 sailors on USS Cole in 2000. Nearly 3,000 people on 11 September 2001.

The man tied to that trail hid for 21 years with a $25 million reward on his head. Then his family moved to downtown Kabul, and one morning habit gave him away. This video separates what US officials confirmed about 31 July 2022 from what was only reported. He was indicted for an alleged role in the 1998 bombings and was never tried. The Taliban denied harbouring him.

No propaganda, no speeches, no strike footage.

Watch next: Chibok {Y['chib']}
Also on this channel: Orkar {Y['orkar']}''',
s=['President Biden, 1 August 2022: https://www.govinfo.gov/content/pkg/DCPD-202200676/html/DCPD-202200676.htm','White House background call on the operation: https://www.presidency.ucsb.edu/documents/background-press-call-senior-administration-official-us-counterterrorism-operation','FBI Most Wanted page: https://www2.fbi.gov/wanted/terrorists/teralzawahiri.htm','Wilson Center: https://www.wilsoncenter.org/article/zawahiri-killed-us-strike-afghanistan','Government Executive: https://www.govexec.com/defense/2022/08/reports-al-qaeda-leader-killed-us-drone-strike/375247/'],
tags='Ayman al-Zawahiri, Zawahiri Kabul balcony, Zawahiri strike, 1998 embassy bombings, Nairobi 1998, Dar es Salaam 1998, USS Cole, manhunt documentary, Sherpur Kabul, Darknet Files',ht='#Manhunt #Nairobi1998 #Documentary #DarknetFiles',
pin=f"We start with the victims: Nairobi and Dar es Salaam 1998, USS Cole 2000, 11 September 2001. Which question would a trial have answered that a missile never could? Next, watch Chibok: {Y['chib']}",
n='This subject can be age restricted or get limited ads. The video has no propaganda, weapon footage or gore. Keep the title and thumbnail as they are, without his name and a weapon together.',
R=['One habit ended a 21 year hunt. #manhunt #DarknetFiles','Before you say his name, say theirs. #Nairobi #Kenya #Tanzania #DarknetFiles','His family moved house. That was the thread. #manhunt #DarknetFiles','What was confirmed, and what was only reported. #documentary #DarknetFiles','Not a cave. A house in the middle of the capital. #Kabul #DarknetFiles']),
r6=dict(h='The Hatton Garden heist',A="Pensioners Drilled Into London's Vault. Police Ignored the Alarm.",B='73 Boxes, £14 Million, One Alarm Nobody Answered',
d=f'''Everyone laughed at the old men. Nobody asked the jewellers.

Over Easter 2015 a gang drilled into the Hatton Garden Safe Deposit vault in London, went home when a cabinet beat them, and came back two nights later. They broke open 73 boxes. The court put the loss at just short of £14 million, not the £200 million some papers guessed. The alarm did go off. The call reached the Metropolitan Police at 00:21. No officer was sent, and the Met later apologised.

Watch next: Evans {Y['evans']}
Also on this channel: Hushpuppi {Y['hush']}''',
s=['CNN, the case and the police apology: https://www.cnn.com/2015/10/16/europe/uk-hatton-garden-heist','Case account: https://reddotcase.com/hatton-garden-heist/','Case account, both nights: https://facezem.com/hatton-garden-heist-story-what-happened/','Overview and references: https://en.wikipedia.org/wiki/Hatton_Garden_safe_deposit_burglary','Yahoo News UK, Seed appeal 2021: https://uk.news.yahoo.com/hatton-garden-robber-basil-wins-103600228.html','Yahoo News UK, Terry Perkins: https://uk.news.yahoo.com/hatton-garden-raid-ringleader-terry-134052861.html','Yahoo News UK, Brian Reader: https://uk.news.yahoo.com/man-behind-hatton-garden-heist-203509192.html','History of Safes: https://historyofsafes.com/hatton-garden-heist/'],
tags='Hatton Garden heist, Hatton Garden burglary, Brian Reader, Basil Michael Seed, London vault heist, safe deposit burglary, Easter 2015 heist, Flying Squad, true crime London, Darknet Files',ht='#HattonGarden #Heist #London #TrueCrime #DarknetFiles',
pin=f"Comedy or crime? If police had answered the 00:21 alarm, would the gang have been caught underground on night one? Next, watch Evans: {Y['evans']}",
n='Hugh Doyle was convicted of a money laundering offence only, and one defendant was acquitted. Please keep that right in replies.',
R=['00:21. The alarm rang. Nobody came. #heist #London #DarknetFiles','One steel cabinet beat them. For a night. #HattonGarden #DarknetFiles','Forget £200 million. Ask who owned the boxes. #truecrime #DarknetFiles','They beat the vault. Then they went to the pub. #heist #DarknetFiles','Three years as a nickname. Then a knock on the door. #truecrime #DarknetFiles']),
r7=dict(h='Cecilia Ibru and Oceanic Bank',A='She Gave Back ₦191 Billion. She Served Six Months.',B="Nigeria's Bank Queen, 94 Properties, One Plea Deal",
d=f'''Start with the depositor in the queue.

In October 2010 Cecilia Ibru, former chief executive of Oceanic Bank, pleaded guilty to three counts. She was sentenced to six months and forfeited assets the Central Bank of Nigeria valued at ₦191.4 billion: 94 properties and shares in 100 companies. Smart recovery, or soft justice?

₦191.4 billion is the value of what she gave up. It is not a figure for money stolen. This video separates what she admitted from what was only alleged.

Watch next: Abacha {Y['aba']}
Also on this channel: Invictus Obi {Y['inv']}''',
s=['Central Bank of Nigeria press release, October 2010: https://www.cbn.gov.ng/out/2010/pressrelease/gov/press%20release%20mrs%20ibru.pdf','Lagos Business School case repository: https://casestudy.lbs.edu.ng/case-study/efcc-v-cecilia-ibru','The Citizen, AMCON and the 2015 suit: https://thecitizenng.com/amcon-asks-court-to-dismiss-cecilia-ibrus-suit-to-recover-assets/','TheCable, reacquisition claims: https://www.thecable.ng/cecilia-ibru-reacquired-forfeited-n569bn-assets/','Overview and references: https://en.wikipedia.org/wiki/Cecilia_Ibru','2009 Nigerian banking crisis: https://www.edgepedia.org/2009-nigerian-banking-crisis'],
tags='Cecilia Ibru, Oceanic Bank, 191 billion naira, AMCON, EFCC plea bargain, Sanusi 2009 banks, Nigerian banking crisis, Oceanic Bank collapse, 94 properties, Darknet Files',ht='#CeciliaIbru #OceanicBank #Nigeria #EFCC #DarknetFiles',
pin=f"Restitution or soft justice? Would you trade a possible ten year sentence for ₦191.4 billion back quickly? Next, watch Abacha: {Y['aba']}",
n='Never write that ₦191.4 billion was stolen. It is the value of the forfeited assets. The reacquisition claims were looked into, not proved.',
R=['₦191 billion back. Six months. Fair? #Nigeria #EFCC #DarknetFiles','Five bank chiefs removed in one day. #Nigeria #banking #DarknetFiles','Read the list slowly: 94 properties, 100 companies. #Nigeria #DarknetFiles','A six month sentence, and a hospital. As reported. #Nigeria #DarknetFiles','Connected lending, in 40 seconds. #money #Nigeria #DarknetFiles']))
for r in sys.argv[1:]:
    d=D[r];P=runpy.run_path(r+'/plan.py');T=json.load(open(r+'/build/full.time.json'));tc=[0]+T['cards'];assert len(tc)==len(P['CH']),(len(tc),len(P['CH']))
    ch='\n'.join(f'{int(t//60):02d}:{int(t%60):02d} {c}' for t,c in zip(tc,P['CH']));S=[x['screen'] for x in json.load(open(r+'/script.json'))['reels']]
    used=json.load(open('img/credits.json')) if os.path.exists('img/credits.json') else {}
    open(r+'/deliver/Upload-text.md','w').write(f'''# Rank {r[1]} - {d['h']}

Darknet Files. Nothing has been uploaded. Oluwashola approves the video and each reel first.

## Titles
A: {d['A']}
B: {d['B']}

Use Thumbnail-A with title A, Thumbnail-B with title B.

## Description (paste-ready)
{d['d']}

Chapters:
{ch}

Sources:
{chr(10).join(d['s'])}

Footage: Mixkit (free licence). People in stock footage are not connected to the case. Drawn scenes, maps and figures are illustrations or reconstructions by Darknet Files. The narration uses a synthetic voice. Map data: Natural Earth.

{d['ht']}

## Pinned comment
{d['pin']}

## Tags
{d['tags']}

## Reels (set the full video as the related video on each)
{chr(10).join(f'{i+1}. {S[i]} - {x}' for i,x in enumerate(d['R']))}

## Before you publish
- YouTube asks about altered or synthetic content: say yes, because the narration is a synthetic voice.
- Upload Captions.srt as the English subtitles.
- {d['n']}
- The end screen leaves space for one video and the subscribe button in the last 14 seconds.
''');print(r,'ok',len(ch.split(chr(10))))
