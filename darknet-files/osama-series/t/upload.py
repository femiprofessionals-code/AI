# python3 t/upload.py EP : writes EP/deliver/Upload-text.md using measured chapter times and the photo credits actually used
import sys,re,json,os
exec(re.search(r'^C=\{.*?^\}',open('t/img.py').read(),re.S|re.M)[0])
ALT=dict(re.findall(r"(\w+):'(\w+)'",re.search(r'const ALT=\{(.*?)\}',open('src/kit.js').read())[1]))
IDX=json.load(open('img/index.json'));_b=open(sys.argv[1]+'/build/main.js').read();IDX={k:v for k,v in IDX.items() if re.search(r'[{,]'+k+r':\{cr:',_b)}
LV={'Young Osama':'https://youtu.be/PdehHY-14kY','9/11 file':'https://youtu.be/YfHl2hl1f4g','Gaddafi file':'https://youtu.be/1m8sKjwNuhw','Chibok file':'https://youtu.be/Zv19dZVImZQ'}
BR=('Britannica, Osama bin Laden','https://www.britannica.com/biography/Osama-bin-Laden');CFR=('Council on Foreign Relations, profile','https://www.cfr.org/backgrounders/profile-osama-bin-laden')
CL=('Clinton Presidential Library, finding aid','https://www.clintonlibrary.gov/research/archives/finding-aids/usama-bin-ladin');C4=('9/11 Commission Report, chapter 4','https://www.9-11commission.gov/report/911Report_Ch4.htm');C5=('9/11 Commission Report, chapter 5','https://www.9-11commission.gov/report/911Report_Ch5.htm')
FC=('FactCheck.org on the Sudan offer','https://www.factcheck.org/2008/01/clinton-passed-on-killing-bin-laden/')
E={
'ep3':dict(no='Episode 3. File 03 - Afghanistan and the birth of al-Qaeda',t=['He Came To Build Roads. He Built al-Qaeda. (recommended)','The Guest House That Became An Army - Peshawar 1988'],
 d='''He came with money, machines and a famous construction name. He left with the beginnings of al-Qaeda.

Darknet Files opens File 03 in the Osama series. After the Soviet invasion of Afghanistan in December 1979, a young Saudi named Osama bin Laden began travelling to Peshawar in Pakistan. He was a financier and organiser first, not the frontline legend later stories made of him. With Abdullah Azzam he set up the Services Office in 1984 to support Arab volunteers. In August 1988, in Peshawar, al-Qaeda - the Base - was founded. By 1989 the Soviets had left, Azzam was dead in an attack whose authorship remains unresolved, and bin Laden kept the network.

This episode separates fact from legend. His combat record is labelled as contested. The killing of Azzam is labelled unresolved. The claim that the CIA directly armed or trained bin Laden is answered plainly: there is no evidence for it. United States support to the Afghan mujahideen through Pakistan is a separate, verified fact.

Victims come first: the Afghan civilians who bore the war, and the later victims of al-Qaeda around the world.''',
 s=[BR,CFR,('FactCheck.org on the CIA claim','https://www.factcheck.org/2013/02/rand-pauls-bin-laden-claim-is-urban-myth/'),('9/11 Commission Report, chapter 2','https://www.9-11commission.gov/report/911Report_Ch2.htm')],
 lab='His personal combat record at Jaji, who killed Abdullah Azzam, why the name al-Qaeda was chosen, and the claim of direct CIA contact.',q='Did Afghanistan create al-Qaeda, or only give it an address?',lk=['Young Osama','9/11 file'],
 cap=['He came with machines to build roads. He left with the beginnings of al-Qaeda.','A bed, a meal, and your name in a registry book. How a guest house became something else.','August 1988, Peshawar. A small circle, an oath, and records that outlived the war.','Two men, one network, two futures. Then one of them was assassinated.','Did the CIA create bin Laden? The two facts people keep merging, separated.'],
 n=['The exact words and date of the founding meeting vary by source, so the video says August 1988, Peshawar.','The line on "little or no assistance from the United States" comes from chapter 2 of the 9/11 Commission Report. The page could not be opened from the production machine, so read it once at the source before publishing.'],pre=['Sudan and Taliban episodes: add their links once live.']),
'ep4':dict(no='Episode 4. File 04 - The guest of the Taliban',t=['The Guest The Taliban Would Not Give Up (recommended)','Mullah Omar Said No - And The World Paid'],
 d='''On 7 August 1998, two truck bombs killed 224 people in Nairobi and Dar es Salaam. Three years later, nearly three thousand more were killed on September 11. Between those mornings sits one guest, and one host who refused to give him up.

This episode follows Osama bin Laden from the chartered flight out of Sudan on 18 May 1996 to Kandahar, Tarnak Farms and the protection of Mullah Omar. It tracks each demand to hand him over - Saudi Arabia, the United States, the United Nations - and each refusal, up to the fall of the Taliban government in 2001.

Victims first. Allegations and disputed numbers are labelled.''',
 s=[CL,CFR,C4,('Saudi envoy withdrawn from Kabul, September 1998, Irish Times','https://www.irishtimes.com/news/saudis-recall-top-diplomat-from-kabul-1.196223'),('UN Security Council Resolution 1267 (1999)','https://digitallibrary.un.org/record/287334'),('FBI, embassy bombings verdict, 2001','https://www.fbi.gov/news/pressrel/press-releases/verdict-rendered-in-the-trial-of-four-individuals-associated-with-the-1998-bombings-of-the-u.s.-embassies-in-kenya-and-tanzania')],
 lab='The account of who invited him to Jalalabad, how close he and Omar really were, the number of foreign fighters at Mazar-i-Sharif, and the Tora Bora escape route.',q='Was Omar protecting a guest, an ally, or his own rule?',lk=['9/11 file','Young Osama','Chibok file','Gaddafi file'],
 cap=['For five years a government refused to open one door. This is who was behind it.','Not a cave. A walled compound with gates, guards and a host.','Three demands. Three refusals. And other people paid for them.','On the Ten Most Wanted list, and still at home.','Sanctions squeezed ordinary Afghans. The guest stayed guarded.'],
 n=['Correction to the script: the 1996 declaration came about three months after he landed and before the Taliban held Jalalabad. Only the 1998 statement was made under Taliban protection. Chapter 4 was retitled to match.','Correction: four embassy bombers were convicted in New York in 2001. Bin Laden himself was never tried.','No rights-cleared photograph of Mullah Omar was found, so he appears as a labelled silhouette.'],pre=['Sudan and Abbottabad episodes: add their links once live.']),
'ep5':dict(no='Episode 5. File 05 - Sudan, 1991-1996',t=['Exiled To Sudan, He Built An Empire Of Fronts (recommended)','The Farm Where Explosions Were Heard'],
 d='''Six people were killed in the 1993 World Trade Center bombing, and more than a thousand were injured. Sudanese civilians lived under a regime that welcomed a wealthy exile while their own country faced isolation and war. And later victims paid for what was built in those Sudan years.

This episode follows Osama bin Laden from his break with Saudi Arabia to Khartoum under Hassan al-Turabi and the National Islamic Front, to the roads, farms and companies he ran there, and to the pressure campaign that ended with his expulsion on 18 May 1996.

It separates fact from allegation throughout: what the businesses were, what officials believed they were for, what neighbours reported hearing at a farm, and what is still disputed about an alleged offer to hand him over.''',
 s=[('EBSCO Research Starters, Sudan expels Osama bin Laden','https://www.ebsco.com/research-starters/diplomacy-and-international-relations/sudan-expels-osama-bin-laden/'),CL,C4,FC,CFR],
 lab='Business profits, the terms of any understanding with Turabi, the farm explosions, and the alleged March 1996 offer to hand him over. The 9/11 Commission found no credible evidence that Sudan made that offer to the United States.',q='Did expelling him from Sudan make the world safer, or give him Afghanistan?',lk=['Young Osama','9/11 file','Gaddafi file'],
 cap=['He did not hide in a cave. He kept a ledger.','The neighbours heard it first. What the accounts say, and what no court has tested.','Stripped of his citizenship in 1994, and still running a small state within a state.','A known house, known companies, known visitors. So why did no one move?','Expelled on 18 May 1996. Did it make the world safer?'],
 n=['No evidence in this video says bin Laden personally ordered the 1993 bombing. It is labelled not proved.','The Afghan fighters photograph is from 1987 and the Tora Bora photograph is a general view, not pictures of bin Laden\'s own sites.'],pre=['Afghanistan and Taliban episodes: add their links once live.']),
'ep6':dict(no='Episode 6. File 06 - The family and Hamza',t=['The Son Groomed To Replace Bin Laden (recommended)','Hamza - Heir, Fugitive, Reported Dead'],
 d='''A family photograph with the faces turned away. Children who paid for a father's choices. One son promoted as an heir, then designated, then priced with a reward, then reported dead.

This episode follows the wives and children who lived inside Osama bin Laden's hiding years - through Sudan, Afghanistan, Iran and Pakistan - and asks what happened to Hamza, the son of Khairiah, after al-Qaeda put his voice forward.

Memoir accounts are labelled as memoir. The reported death of Hamza is separated into what United States officials stated, what was not publicly verified, and what later unconfirmed reports claimed. No child's face is shown.''',
 s=[('CNN, Osama bin Laden Fast Facts','https://www.cnn.com/world/osama-bin-laden-fast-facts'),BR,('Publishers Weekly, Growing Up bin Laden','https://www.publishersweekly.com/9780312560164'),('AP via Army Times, CIA release of raid files','https://www.armytimes.com/news/pentagon-congress/2017/11/02/cia-releases-470000-more-files-from-bin-laden-raid/'),('AP via Air Force Times, White House statement on Hamza','https://www.airforcetimes.com/flashpoints/2019/09/14/white-house-confirms-bin-laden-son-schwacked/'),('Jamestown Foundation on Hamza','https://jamestown.org/osamas-heir-hamza-bin-laden-begins-ascent-within-al-qaeda/'),('Al Jazeera, bin Laden daughter in Tehran, 2009','https://www.aljazeera.com/news/2009/12/26/bin-laden-daughter-in-tehran'),('Taipei Times, March 2010','https://www.taipeitimes.com/News/world/archives/2010/03/22/2003468609'),('WION on the September 2026 al-Qaeda video','https://www.wionews.com/world/al-qaeda-releases-video-of-osama-bin-laden-s-son-on-9-11-anniversary-7-years-after-us-declared-him-dead-1789189212566')],
 lab='A formal succession plan, his real command role, a meeting with his father before the raid, and later claims that he survived.',q='Can a son escape a name like bin Laden?',lk=['Young Osama','9/11 file'],
 cap=['A memoir from inside the bin Laden family. What it can show, and what it cannot prove.','Children lived behind those walls. They did not choose the secret.','Al-Qaeda needed a name. It had one.','Up to one million dollars for information. A reward is not a conviction.','The US said he was killed. It never gave an exact date, place or evidence.'],
 n=['Updated: al-Qaeda released footage of Hamza in September 2026. The video says this is not proof of life.','Correction: Najwa and Omar left Afghanistan in the months before September 11, not on the eve of it.'],pre=['Abbottabad and associates episodes: add their links once live.']),
'bonus':dict(no='Bonus file. The men around bin Laden',t=['The Men Around Bin Laden: The Courier Who Led Them Home (recommended)','The House With No Phone: How Bin Laden\'s Network Fell','Zawahiri, KSM and the Courier: The File Around Bin Laden','Four Men, One Compound, Ten Years of Hunting Bin Laden'],
 d='''Four men around Osama bin Laden: the deputy, the planner, the facilitator and the courier. This Darknet Files documentary follows Ayman al-Zawahiri, Khalid Sheikh Mohammed, Abu Zubaydah and Abu Ahmed al-Kuwaiti to the Abbottabad house that burned its own trash, then to a balcony in Kabul in 2022.

Khalid Sheikh Mohammed has not been convicted in a completed trial. Abu Zubaydah has never been charged. The interrogation record is part of this file, including what the Senate study found about it.

Victims first. Allegations labelled. Reconstructions labelled.''',
 s=[C5,('President Obama, remarks of 1 May 2011','https://obamawhitehouse.archives.gov/realitycheck/node/39931'),('White House background call on the Zawahiri operation','https://bidenwhitehouse.archives.gov/briefing-room/press-briefings/2022/08/01/background-press-call-by-a-senior-administration-official-on-a-u-s-counterterrorism-operation/'),('CIA compound notes','https://archive.org/details/cia-readingroom-document-06932655'),('National Security Archive on the interrogation record','https://nsarchive.gwu.edu/briefing-book/intelligence-torture-archive/2018-04-26/gina-haspels-cia-torture-file'),('Britannica, who planned the September 11 attacks','https://www.britannica.com/topic/Who-planned-the-September-11-attacks'),('Al Jazeera, trial set for June 2028','https://www.aljazeera.com/news/2026/8/27/trial-for-9-11-accused-including-khalid-sheikh-mohammed-set-for-june'),('US News, Supreme Court and the plea deal','https://www.usnews.com/news/politics/articles/2026-10-19/supreme-court-rejects-effort-to-revive-khalid-sheikh-mohammed-plea-deal'),('Boston Globe, Abu Zubaydah detention review','https://www.bostonglobe.com/2026/09/17/nation/man-accused-ties-bin-laden-tortured-after-911-has-20-year-guantanamo-detention-reviewed/')],
 lab='Abu Zubaydah\'s rank, whether coercive interrogation produced the courier lead, and US claims that no civilians were hurt in the Kabul strike.',q='Was the courier the real weakness, or was bin Laden already trapped by the system that protected him?',lk=['9/11 file','Gaddafi file','Chibok file'],
 cap=['No phone. No internet. Burned trash. The silence became the clue.','He outlived the man he served by eleven years. Then came a routine, and a balcony.','Captured in 2003. Not convicted. The trial is now set for June 2028.','Held for more than twenty years and never charged. Two things can be true.','A nickname cannot be followed down a road. Then it became a man.'],
 n=['Updated: the 2024 plea deals were withdrawn, the Supreme Court declined to revive them in October 2026, and trial is set for June 2028.','Two alternate titles from the script were left out because they say or imply things the record does not support, such as one phone call exposing him.'],pre=[]),
}
RT={'ep3':['He built al-Qaeda','The guest house','Peshawar 1988','The split','The CIA claim'],'ep4':['The guest door','Tarnak Farms','Omar refuses the world','Ten Most Wanted','Sanctions'],'ep5':['The ledger','Farm explosions','Citizenship stripped','Watched daily','Expelled'],'ep6':['The memoir','Compound children','The heir','The reward','Reported dead'],'bonus':['The house with no phone','The deputy outlived him','The planner still waits','The facilitator problem','Follow the courier']}
ep=sys.argv[1];e=E[ep];src=open(ep+'/shots.js').read()+open(ep+'/reels.js').read()
if len(sys.argv)>2:print('\n'.join(x.title().replace(' ','-') for x in RT[ep]));sys.exit()
used=[]
for k in re.findall(r"'(\w+)'",src):
    k=k if k in IDX else ALT.get(k,k)
    if k=='bashir' and k not in IDX and 'bashir2' in IDX:k='bashir2'
    if k in IDX and k not in used:used.append(k)
L={'CC BY-SA 2.0':'by-sa/2.0','CC BY 2.0':'by/2.0','CC BY-SA 3.0':'by-sa/3.0','CC BY 3.0':'by/3.0','CC BY-SA 4.0':'by-sa/4.0'}
cr='\n'.join(f"{C[k][5]}: {C[k][0]+('' if C[k][1] in C[k][0] or 'ublic domain' in C[k][0] else ', '+C[k][1])} - https://commons.wikimedia.org/wiki/File:{C[k][4].replace(' ','_')}"+(f" - licence: https://creativecommons.org/licenses/{L[C[k][1]]}" if C[k][1] in L else '') for k in used)
ch=open(ep+'/out/chapters.txt').read().strip();lk='\n'.join(f'{k}: {LV[k]}' for k in e['lk']);so='\n'.join(f'{a}: {b}' for a,b in e['s'])
tag='#DarknetFiles #TrueCrime #History #Documentary'
md=f'''# {e['t'][0].replace(' (recommended)','')}

Darknet Files, Osama Series, {e['no']}. Nothing has been uploaded. Oluwashola approves the video and each reel first.

Title options:
'''+'\n'.join(f'{i+1}. {t}' for i,t in enumerate(e['t']))+f'''

## Before you publish

'''+'\n'.join('- '+x for x in e['pre'])+f'''
- Related episodes that are not live yet are left out of the text below. Add them only when they have a real link.
- Set this video as the related video on every reel.
- Answer YouTube's altered or synthetic content question: the narration is a synthetic voice and the scenes are illustrations.
- Test Thumbnail-A against Thumbnail-B with the same title.

## Description (paste-ready)

{e['d']}

Watch next:
{lk}

Chapters:
{ch}

Labelled as disputed, alleged or unresolved in the video: {e['lab']}

Sources:
{so}

Photo credits (cropped, scaled and darkened for readability):
{cr}

Scenes are labelled illustrations, reconstructions or summary cards, not real footage or real documents. People without a rights-cleared photograph appear as silhouettes. Narration uses a synthetic voice. Map data: Natural Earth (public domain), simplified, modern borders.

{tag}

## Pinned comment (paste-ready)

{e['q']}

Watch next:
{lk}

Sources:
{so}

Labelled as disputed, alleged or unresolved: {e['lab']}

Victims first. No glorification. Corrections welcome with a primary source.

## Reel captions (paste-ready)

'''+'\n\n'.join(f"Reel {i+1} - {RT[ep][i]}\n{c} See the whole file on Darknet Files. #DarknetFiles #Documentary #History" for i,c in enumerate(e['cap']))+'''

## Accuracy notes

'''+'\n'.join('- '+x for x in e['n'])+'\n'
os.makedirs(ep+'/deliver',exist_ok=True);open(ep+'/deliver/Upload-text.md','w').write(md);print(ep,len(md),len(used),'photos; description chars',md.index('## Pinned')-md.index('## Description'))
