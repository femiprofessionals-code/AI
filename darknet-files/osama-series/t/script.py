# narration for each episode, from the supplied scripts, with the fact and wording fixes in FIX. usage: python3 -I t/script.py
import sys,re,json,os;sys.path.insert(0,'t');import parse
FIX={
'ep3':[
("Those numbers are estimates, and this file labels them as estimates. The grief behind them is not an estimate.","Those numbers are estimates. The grief behind them is not."),
("already influenced, as the last file showed, by teachers including Abdullah Azzam.","already drawn, by most accounts, to teachers including Abdullah Azzam."),
("Label his early role exactly. The verified record","Be exact about his early role. The verified record"),
("Now label the combat claims by source, as promised. Supporters","Now the combat claims, source by source. Supporters"),
("Label that as the reported position in multiple accounts, not as sainthood. Azzam","That is his reported position, not sainthood. Azzam"),
("his own file comes later in this series","he returns later in this series"),
("Label the authorship exactly as the record leaves it: unresolved.","Who ordered it is exactly as the record leaves it: unresolved."),
("so this file labels that detail as disputed. The founding","so that detail is disputed. The founding"),
("guest- house","guest-house"),
("Label his personal combat record at Jaji as claimed and contested, not as settled heroism.","His personal combat record at Jaji is claimed and contested. It is not settled heroism."),
("Do not repeat the legend without its label. A story","A story"),
("In 1987, fighting around Jaji","In the spring of 1987, fighting around Jaji"),
("Hold the sequence, because it answers our pinned question in part.","Hold the sequence, because it answers our question in part."),
("Allegation labelled: direct CIA contact with bin Laden is claimed often and proven never, on the public record used for this file.","Direct CIA contact with bin Laden is claimed often, and proven never, on the public record used for this file. The 9/11 Commission found that he and his comrades had their own sources of support and training, and received little or no assistance from the United States."),
("Then the Taliban guest years, the Zawahiri file, and the 9/11 file, told victim-first.","Then the Taliban guest years, and the men around him. Our 9/11 file, told victim-first, is already here."),
("al- Zawahiri","al-Zawahiri"),
],
'ep4':[
("Bin Laden had lived in Sudan since 1991.","Bin Laden had lived in Sudan since about 1991."),
("al- Qaeda","al-Qaeda"),("al- Zawahiri","al-Zawahiri"),
("and we label it as an account, not a settled contract.","so treat it as an account, not a settled contract."),
("and we label it as allegation, not established fact.","so it stays an allegation, not established fact."),
("Women were barred from work and education.","Women were barred from most work, and girls from school."),
("By mid-1997, the east no longer felt safe.","By 1997, the east no longer felt safe."),
("But prosecutors later presented court-tested evidence that Tarnak and the camps formed one system: protected leadership, a flow of recruits, and planning space beyond any police force.","But trial evidence and the 9/11 Commission later described one connected system: protected leadership, a flow of recruits, and planning space beyond any police force."),
("A man who had been expelled from Sudan in a single week now had years of quiet. And he used that quiet, first, to declare war in writing.","A man who had been pushed out of Sudan now had years of quiet. And from that shelter, he had already begun to declare war in writing."),
("In August 1996, only weeks after landing in Jalalabad, bin Laden issued","In August 1996, about three months after landing in Jalalabad, bin Laden issued"),
("One short, labelled summary is enough for the record: he called","One short summary is enough for the record. He called"),
("is an allegation historians still debate, and we label it as such. What is documented is that the statements were issued from Taliban-controlled territory, that the Taliban did not expel their author for issuing them,","is still debated by historians. What is documented is that the 1998 statement came while he lived under Taliban protection, that the Taliban did not expel its author,"),
("cells in East Africa had watched the embassies and prepared vehicles for years.","cells in East Africa had been in place for years, and had watched the embassies long before the attack."),
("Four men were later convicted in a United States court for their roles in the embassy attacks and sentenced to life in prison.","In 2001, four men were convicted in New York for their roles in the embassy attacks, and sentenced to life in prison. Others followed in later years."),
("Saudi Arabia recalled its ambassador and downgraded relations.","That September, Saudi Arabia pulled its envoy out of Kabul and downgraded relations."),
("lost the ambassador, and heard","lost the Saudi envoy, and heard"),
("Our full file on that day is linked below and on the end screen, because","Our 9/11 file is linked below and on the end screen, because"),
("not a summary inside this one","not a summary inside this one"),
("We label the escape-route details as accounts, not settled fact. The settled","None of those routes is settled fact. The settled"),
("That final hunt is its own episode in this series, linked when published, and it begins","That final hunt is its own episode in this series, and it begins"),
("and we label every allegation as an allegation.","and we say so when a claim is only an allegation."),
("Between those two mornings sits one question.","Between those two mornings sits one question."),
],
'ep5':[
("so we label that detail as reported, not settled in every particular.","so that detail is reported, not settled in every particular."),
("That file is linked in the description. Sudan is where","That is the file before this one. Sudan is where"),
("This is an allegation about terms, so we label it carefully. According","The terms are an allegation, so take them carefully. According"),
("Now the allegation, labelled as allegation. United","Now the allegation. United"),
("in a very different courtroom story, and that comparison is linked in the description. The mechanism","in a very different courtroom story. The mechanism"),
("mass- casualty","mass-casualty"),
("Allegations of funding or facilitation through associates are labelled as allegations, and they were argued over","Claims of funding or facilitation through associates remain allegations, argued over"),
("held meetings in Washington. What was said","met American officials near Washington. What was said"),
("Now the dispute, labelled clearly. Senior","Now the dispute. Senior"),
("Those claims are disputed by the officials who were in the room on the American side.","Those claims are disputed on the American side. And the 9/11 Commission later wrote that it had found no credible evidence that Sudan offered to hand him to the United States."),
("not with a trial, but with a departure lounge and a plane ticket arranged under pressure.","not with a trial, but with a chartered plane, arranged under pressure."),
("Those amounts are claims, labelled as claims, and this episode","Those amounts are claims, and this episode"),
("That is the next file in this series, and it is linked in the description.","That is the Taliban guest file, in this same series."),
("The sources are pinned. Tell us below, and we will pin the strongest answer.","The sources are pinned. Tell us in the comments, and we will pin the strongest answer."),
("Next, the Taliban guest years, and before that, Young Osama and the 9/11 file, linked in the description.","The Taliban guest years continue the story. Young Osama and the 9/11 file are linked in the description."),
("in the early nineteen nineties","in the early 1990s"),
],
'ep6':[
("and this episode labels it that way. Hold the distinction.","and it should be heard that way. Hold the distinction."),
("because Najwa and Omar left Afghanistan shortly before the attacks.","because Najwa and Omar both left Afghanistan in the months before the attacks."),
("and where labels matter most.","and where careful words matter most."),
("One daughter, Iman, brought the hidden arrangement into public view in 2010 when she reached the Saudi embassy in Tehran and was later allowed to leave for Syria to join her mother, according to contemporary reports.","One daughter, Iman, brought the hidden arrangement into public view in late 2009, when she reached the Saudi embassy in Tehran. In March 2010 she was allowed to leave for Syria with her mother, according to reports at the time."),
("are family and legal-petition accounts, labelled as such, and they point","are family and legal-petition accounts, and they point"),
("Here is the labelled answer. Documented","Here is the careful answer. Documented"),
("is the United States government claim, quoted and labelled as a claim.","is the United States government's claim."),
("Later, in 2024, unconfirmed media reports claimed Hamza was still alive and active in Afghanistan. Those reports relied on unnamed intelligence or resistance claims in the versions summarised here, and they were not independently confirmed in the pinned sources. This episode treats them as unconfirmed reports, not as proof of survival.","From 2024 onward, unconfirmed media reports claimed Hamza was still alive and active in Afghanistan. They relied on unnamed intelligence or resistance sources. In September 2026, al-Qaeda released an anniversary video that press reports said held unseen footage of him. Old footage is not proof of life. This episode treats all of it as unconfirmed."),
("They matter only because they show","These reports matter only because they show"),
("remain not publicly verified in the statement and sources pinned here.","remain not publicly verified."),
("in order, with the labels kept visible and the sources pinned for checking.","in order, with the sources pinned for checking."),
("The Abbottabad and associates files, when published and linked, will map the compound and the circle around Zawahiri. Until then, the labels stay on screen, the sources stay pinned, and the question stays open for you.","The associates file maps the compound, and the circle around Zawahiri. The sources stay pinned, and the question stays open for you."),
("Hamza name offered","Hamza's name offered"),("If Hamza voice encouraged","If Hamza's voice encouraged"),("By then, Hamza public messages","By then, Hamza's public messages"),
("A surviving son with the founder name is","A surviving son with the founder's name is"),
("A chair left empty in a victim home.","A chair left empty in a victim's home."),
],
'bonus':[
("Those differences matter, and this script will label them plainly.","Those differences matter, and this file will keep them plain."),
("By the late 1990s, his Egyptian Islamic Jihad had merged with bin Laden's al- Qaeda.","In 1998 he joined forces with bin Laden, and by 2001 his Egyptian Islamic Jihad had merged into al-Qaeda."),
("A raid is not a film scene.","A raid is not a movie scene."),
("and this file labels that dispute rather than filling it with certainty.","and this file leaves that dispute open rather than filling it with certainty."),
("He has not been convicted in a completed trial. That sentence","A plea deal reached in 2024 was withdrawn, and in October 2026 the Supreme Court declined to revive it. A military judge has set the trial for June 2028. He has not been convicted. That sentence"),
("Zubaydah has never been charged with a crime in the American system, yet he remains detained at Guantanamo Bay.","Zubaydah has never been charged with a crime in the American system, yet he remains detained at Guantanamo Bay. In September 2026, a review board heard his case again."),
("In our 9/11 file, we will walk the morning itself, decision by decision, and ask which warnings were missed before the planes took off. In our Gaddafi file, we will ask what happens","Our 9/11 file stays with the people inside that morning, and with what they did for strangers. Our Gaddafi file asks what happens"),
("And in our Chibok file, we will return to Nigeria,","And our Chibok file returns to Nigeria,"),
("One faces charges that have not reached a completed trial.","One waits for a trial date in 2028."),
("al- Qaeda","al-Qaeda"),
]}
R={}
R['ep3']=[
"He came with money and construction machines to build roads in the mountains. He left with the beginnings of al-Qaeda. The bulldozer built more than a road. Before the legend, remember who paid first. Afghan farmers, teachers, mothers, and children, who never invited an invasion. Osama bin Laden arrived in Peshawar as a financier, not a frontline hero. His family built things for a living, so he brought machines. Roads. Shelters. Tunnels. The same skills were turned toward a war, and then toward a murder network. Building a road is not the same as building an army. He chose to do both. Afghanistan, File 03. Victims first. See the whole file.",
"A bed, a meal, and your name in a registry book. In Peshawar in 1984, the Services Office turned arriving volunteers into a network that could be called again. It sounds like paperwork. That is exactly why it mattered. A young man arrives knowing no one. He is met, fed, and written into a book. He is sent toward training, or toward the border. If he survives, his name remains. If he dies, his family is told. Abdullah Azzam saw a system serving Afghanistan. Osama bin Laden saw something larger. A guest house is a bed for the night. A registry is the beginning of an organisation. The guest house that became an army. See the whole file.",
"In August 1988, in Peshawar, a small circle founded al-Qaeda, the Base. Not a mass army. A disciplined core, an oath, and records designed to outlive the war. The guest-house registry became a membership list. The donor list became a treasury. The supply route became a travel network. Other volunteers went home, married, worked, and never killed again. Bin Laden built a structure designed to continue. Its victims had not yet heard its name. Embassy staff in Nairobi. Sailors on the Cole. Office workers in New York. There is nothing here to admire. Only a choice, and the people who paid for it. The Base is born, File 03. See the whole file.",
"Azzam wanted the cause to stay in Afghanistan. Bin Laden wanted a global base with no borders. They had built the Services Office together in 1984. Azzam was no man of peace. He recruited for a war. But his map had borders. Bin Laden's map was losing them. Then, in November 1989, Azzam was assassinated in Peshawar. A bomb killed him and two of his sons, on the way to Friday prayers. Who ordered it remains unresolved. Rival factions, foreign services, and extremists have all been blamed. Nothing has been proven. What is proven is the effect. The mentor was gone, and the network was kept. See the whole file.",
"America armed the mujahideen through Pakistan. That is verified. That the CIA directly armed or trained bin Laden himself has no evidence. Never merge the two facts. He had his own money. He had his own Gulf donors. He had his own network, and he kept his distance from Americans he already distrusted. The 9/11 Commission found he received little or no assistance from the United States. Repeat the myth as fact, and you do two harms. You erase the Afghans who fought for their homes. And you erase his choice, as if his murders were someone else's script. Did Afghanistan create al-Qaeda, or only give it an address? See the whole file."]
R['ep4']=parse.reels(1080,1627,'Reel 1 - Guest Door','Sources And Pinned',r'Script: "(.*?)"')
R['ep5']=parse.reels(1628,2254,'Reel 1 - The Ledger','clintonlibrary.gov',r'Narration: "(.*?)"')
R['ep6']=[
"In 2009, Najwa and Omar bin Laden published Growing Up bin Laden. She was his first wife. He was their son. It is a memoir account, not a court record. Inside it, control, isolation, camps, and children carried through a father's secret. Najwa describes a marriage that began when she was a teenager, and a husband who grew harder as his world narrowed. Omar describes toughness tests, weapons, and pressure to become the son his father wanted. A memoir can show the temperature inside a home. It cannot prove every motive. But it proves one thing. This was never a palace story. It was control, movement, and fear. See the whole file.",
"Abbottabad was not only a hideout. Children lived, studied, and slept behind those walls. They did not choose the secret. On 2 May 2011, armed men came through the door at night. Osama bin Laden and his adult son Khalid were killed. So were the courier, the courier's brother, and a woman in the compound. Amal, his youngest wife, was wounded. The children survived. Then came detention, questioning, and months without school, according to family accounts. They inherited consequences before they inherited anything else. Children are not guilty because of a parent. But they paid for his choices. So did the children of his victims, on three continents. See the whole file.",
"In 2015, Zawahiri promoted Hamza, son of Khairiah, as an al-Qaeda voice. Al-Qaeda had lost its founder. It needed a name that sounded like the beginning. So what is documented? His messages, and his calls for attacks. What is only alleged or assessed? That he was the formal heir, with real operational command. And what has never been publicly proved? A specific attack he personally directed. He grew up in hiding, and spent his youth held in Iran. Childhood explains pressure. It does not excuse incitement. Heir is a propaganda word. No throne. No crown. Only a surname, and a choice. See the whole file.",
"January 2017. The United States designated Hamza bin Laden as a Specially Designated Global Terrorist. In 2019, up to one million dollars was offered for information to identify or locate him. A reward is not a conviction. It is a tool. It tells informants that a location has value. It tells the fugitive that every host is a risk. And it tells the public that the state still could not put hands on him. By then, his messages had already thinned. Silence can mean hiding. It can mean injury, or death. Silence alone proves none of those. Within months, a different announcement came. See the whole file.",
"On 14 September 2019, President Trump stated that Hamza bin Laden was killed in the Afghanistan-Pakistan region. No exact date. No exact place. No body evidence shown. From 2024, unnamed sources claimed he was alive. In September 2026, al-Qaeda released a video with unseen footage of him. Old footage is not proof of life. So accurate words matter. Reported killed. Stated by the United States. Details not publicly verified. If a state announces a death without public evidence, rumour moves into the empty space. Do not let rumour do the work of evidence. The victims deserve better than a guess. See the whole file."]
R['bonus']=parse.reels(2890,3414,'Reel 1 - The House','Production notes',r'Spoken script: "(.*?)"')
RF={'ep4':[("Prosecutors later showed in court that the farm and the training camps formed one protected system:","Trial evidence later described the farm and the training camps as one protected system:"),
("Riyadh recalled its ambassador.","Riyadh pulled out its envoy."),
("That safety is what the victims of Nairobi paid for in 1998, and the full file shows how one farm became the centre of a war declared in writing.","That safety is what the victims of Nairobi paid for in 1998, and the full file shows how one farm sat at the centre of a war declared in writing. See the whole file."),
("and every allegation labelled on screen.","and every allegation marked as one. See the whole file."),("the victims named first, and the sources pinned for every claim made here.","the victims first, and the sources pinned. See the whole file."),("why a wanted poster could not move a guarded guest.","why a wanted poster could not move a guarded guest. See the whole file."),("who paid for every single year that door stayed closed to the world.","who paid for every year that door stayed closed. See the whole file.")],
'ep5':[("The allegation, labelled as allegation, is that","The allegation is that"),("We label that an account, because no court file survives for you to inspect. But","That is an account, because there is no Sudanese court file for you to inspect. But"),
("are still labelled allegation, not settled fact.","are still allegation, not settled fact."),("It also delivered him to the Taliban, mountains and protection.","It also delivered him to Afghanistan, to its mountains, and soon to the Taliban's protection."),
("is still disputed by officials who were there, so we label every claim.","is still disputed, and the 9/11 Commission found no credible evidence for it.")],
'bonus':[("That is the object hook opening our full Darknet Files documentary today. ",""),("He has not been convicted in a completed trial." if 0 else "he has not been convicted in a completed trial.","he has not been convicted. A trial date is now set for June 2028."),
("Our file separates commission findings, coercion claims, charges, and proof with care throughout. ",""),("Our file labels allegations, disputed rank, and documented custody facts separately for viewers. ",""),("yet he remains at Guantanamo.","yet he remains at Guantanamo.")]}
E=parse.raw();E['ep4'][4][0]='War, Declared In Writing'
for e,ch in E.items():
    u=[0]*len(FIX[e])
    for c in ch:
        # paragraph joins matter for multi-sentence fixes, so work on a joined copy
        t='\n'.join(c[1])
        for i,(a,z) in enumerate(FIX[e]):
            q=re.escape(a).replace(r'\ ',r'[ \n]')
            t,n=re.subn(q,lambda m:z,t);u[i]+=n
        c[1]=re.sub('nineteen (eigh|nine)ties',lambda m:'1980s' if m[1]=='eigh' else '1990s',t).split('\n')
    for i,x in enumerate(u):
        if not x:print(e,'UNUSED',FIX[e][i][0][:90])
    S={f'ch{i:02d}':dict(title=c[0],paras=c[1]) for i,c in enumerate(ch)}
    r=[x.replace('al- ','al-').replace('demand-by- ','demand-by-') for x in R[e]];assert len(r)==5,(e,len(r))
    for a,z in RF.get(e,[]):
        if not any(a in x for x in r):print(e,'REEL UNUSED',a[:80])
        r=[x.replace(a,z) for x in r]
    for i,x in enumerate(r):S[f'reel{i+1}']=dict(title=f'Reel {i+1}',paras=[re.sub(r' on Darknet Files\.$','.',x)])
    os.makedirs(e,exist_ok=True);json.dump(S,open(f'{e}/script.json','w'),indent=1,ensure_ascii=False)
    a=' '.join(' '.join(c['paras']) for c in S.values())
    print(e,sum(len(' '.join(c['paras']).split()) for k,c in S.items() if k[0]=='c'),[len(S[f'reel{i}']['paras'][0].split()) for i in range(1,6)],sorted(set(re.findall(r'\S*\d\S*',a))))
    print('  ',[s for s in re.split(r'(?<=[.?!])\s+',a) if re.search(r'\blabel|\bfilms?\b|\w- \w|[^\x00-\x7f]|nineteen',s,re.I)])
