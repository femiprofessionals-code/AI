import {BIG,CAL,DOC,SIL,PIC,PRT,WANT,GIRLS,NUM,VS,LIST,END,STAMP,AUD,SPLIT} from './lib.js';
const PS='Video still, via US Rewards for Justice',PM='Photo: White House, public domain',PV='Photo: Voice of America, public domain',SY='Symbolic illustration',RC='Reconstruction',MP='Map: simplified, modern borders',SL='Silhouette, no rights-safe photograph',DC='Illustrative document';
const G=(t,gl,dom,lb=SY,o={})=>({t,gl,dom,lb,...o}),B=(t,bg,dom,lb='',o={})=>({t,bg,dom,lb,...o});
const slam=t=>({hits:[[t,'slam']]}),stp=t=>({hits:[[t,'stamp']]});const R='#7a1f28',GR='#1f6a40';
const BT=(n,t,at)=>`<div class=btag style="opacity:${Math.min(1,Math.max(0,(performance.X-at)/.3))}">${n} of 5 - ${t}</div>`;
const SHK=(at,role,o={})=>PIC('ABUBAKAR SHEKAU',role,at,{rs:1.14,ry:1060,...o});
const V1={a:[1.5,1.8,3.6,-.05,1.15,.1,40],b:[1.2,1.7,3.0,-.05,1.2,.1,40]},V2={a:[1.0,1.6,2.6,-.1,1.35,.2,42],b:[.75,1.55,2.0,-.12,1.4,.25,42]};
const F1={a:[.4,1.5,6,0,1.9,-6,50],b:[.1,1.45,4.4,0,1.9,-6,50]},D1={a:[-.9,1.9,3.0,.03,.66,.2,42],b:[-.6,1.8,2.5,.03,.68,.2,42]};
const fin=(s,i,sub)=>G(s(i),['vcam',{...V1,dim:.6}],()=>END(s(i)+.1,'SEE THE|WHOLE *FILE*',sub,{ry:240}),SY,{hits:[[s(i)+.2,'slam']]});
export default{
reel1:(s,w)=>({pre:.35,tail:2.4,mood:[[0,'tense'],[s(6),'dark'],[s(10),'sad'],[s(12),'drive']],shots:[
 G(-.35,['vcam',V1],()=>BIG('Start with','THE|*CAMERA*',-1.2)+BT(1,'The camera',-1),SY,slam(-.15)),
 G(s(1),['vcam',V2],()=>LIST('The weapon was',[['NOT A GUN',w(1,/gun/)-.3],['*A CAMERA*',w(2,/camera/)-.2,'g']],{cap:200,at:s(1)-.2}),SY),
 B(s(3),'red',()=>SHK(s(3),'5 May 2014')+BIG('5 May 2014','HE *CLAIMED* IT',w(3,/claimed/)-.4,{cap:185}),PS),
 G(s(4),['dorm',{a:[0,1.7,5,0,1.0,-3,46],b:[0,1.6,4,0,1.0,-3,46]}],()=>BIG('HE CLAIMED'.replace('HE CLAIMED','He claimed'),'<span style="color:#ff3a42">276</span>|GIRLS',w(4,/seventy-six/)-.5),SY,slam(w(4,/seventy-six/)-.5)),
 G(s(5),['map',{c0:[9,9.3,17,1.05],c1:[12.6,11.2,8,1.0],st:{Borno:[R,s(5)-.1]},pins:[['CHIBOK',s(5)+.1]]}],()=>BIG('Chibok, Borno State','HE THREATENED|TO *SELL* THEM',w(5,/threatened/)),MP),
 G(s(6),['screens',{a:[0,1.4,4.6,0,2.0,-1.2,48],b:[0,1.9,6.4,0,2.1,-1.2,48]}],()=>BIG('One town to a nation','*FEAR*|TRAVELLED',w(6,/turned/)),SY,slam(w(6,/fear/))),
 G(s(7),['mast',{a:[0,1.5,8,0,6.6,-9,54],b:[0,1.5,6.6,0,7,-9,54]}],()=>BIG('It forced','PRESIDENTS|TO *ANSWER*',w(7,/presidents/)-.2),SY),
 G(s(8),['place',{}],()=>BIG('It forced parents to watch','WITH GIRLS|*MISSING*',w(8,/parents/)+.3),SY),
 G(s(9),['vcam',{...V2,off:w(9,/without/)-s(9)}],()=>BIG('We follow the camera','NO *GLORY*|FOR HIM',w(9,/without/)),SY),
 G(s(10),['candles',{}],()=>BIG('Evidence labelled','VICTIMS|*FIRST*',w(10,/Victims/)),SY),
 B(s(12),'dark',()=>SHK(s(12)+.05,'Reported dead in 2009',{stamp:'REPORTED DEAD',stampAt:w(13,/dead/)})+BIG('How did he survive','2009 TO *2021*?',w(13,/How/)-.3,{cap:185}),PS,stp(w(13,/dead/))),
 fin(s,14,'Watch the full video on DARKNET FILES')]}),
reel2:(s,w)=>({pre:.35,tail:2.4,mood:[[0,'dark'],[s(3),'tense'],[s(6),'drive'],[s(9),'dark'],[s(12),'groove']],shots:[
 B(-.35,'red',()=>WANT(-1.2,-1.1,{rs:1.02,ry:1090,stamp:'DEAD?',stampAt:w(0,/dead/)})+BIG('2009','*REPORTED* <span style="color:#ff3a42">DEAD</span>',-1.1,{cap:185})+BT(2,'Reported dead',-1),PS+' - notice is illustrative',stp(w(0,/dead/))),
 B(s(1),'dark',()=>SIL('MOHAMMED YUSUF','Founder of Boko Haram','x',s(1)+.02,{rs:1.3,ry:1095})+BIG('His leader','*EXECUTED*|IN CUSTODY',w(1,/captured/),{cap:155}),SL),
 G(s(2),['ruin',{a:[-.4,1.7,7,0,1.7,-6,48],b:[0,1.6,5.4,0,1.7,-6,48]}],()=>BIG('The movement looked','*FINISHED*',w(2,/looked/)),RC),
 G(s(3),['vcam',{...V2}],()=>BIG('July 2010','HE RETURNED|ON *VIDEO*',w(3,/appeared/)),SY,slam(w(3,/video/))),
 B(s(4),'dark',()=>SHK(s(4)+.05,'His own account',{stamp:'HIS CLAIM',stampAt:w(5,/own/)})+BIG('He said he was','SHOT, AND *LIVED*',w(4,/shot/)-.2,{cap:185}),PS,stp(w(5,/own/))),
 G(s(6),['screens',{a:[0,1.6,5.4,0,2.0,-1.2,48],b:[0,1.7,4.6,0,2.1,-1.2,48]}],()=>BIG('The deputy was','*ALIVE*',w(7,/alive/)-.6),SY,slam(w(7,/alive/)-.1)),
 G(s(8),['vcam',V1],()=>BIG('Proof of life became','A *WEAPON*',w(8,/weapon/)-.5),SY,{hits:[[w(8,/weapon/),'boom']]}),
 G(s(9),['tv',{a:[0,1.25,3.4,0,1.0,-.4,42],b:[0,1.2,2.9,0,1.0,-.4,42]}],()=>BIG('The pattern begins','EVERY DEATH|<span style="color:#ff3a42">DOUBTED</span>',w(9,/death/)-.3),SY,slam(w(9,/doubt/))),
 G(s(10),['tv',{a:[-.3,1.2,2.8,0,1.0,-.4,40],b:[-.1,1.15,2.3,0,1.0,-.4,40]}],()=>BIG('The question','IS THIS|*REAL*?',w(10,/real/)-.2),SY),
 G(s(11),['forest',{...F1}],()=>BIG('It followed him for','*12* YEARS',w(11,/twelve/)-.2),SY),
 fin(s,12,'From reported death to the forest')]}),
reel3:(s,w)=>({pre:.35,tail:2.4,mood:[[0,'tense'],[s(3),'dark'],[s(5),'drive'],[s(7),'tense'],[s(11),'groove']],shots:[
 B(-.35,'dark',()=>SHK(-1.2,'Leader of Boko Haram',{rs:1.05,ry:1095})+BIG('March 2015','HE PLEDGED|TO *ISIS*',-1.1,{cap:155})+BT(3,'Even ISIS rejected him',-1),PS,slam(-.15)),
 G(s(1),['map',{c0:[9,9.3,18,1.05],c1:[12.6,11.8,11,1.0],st:{Borno:[R,s(1)]},pins:[['MAIDUGURI',s(1)+.2]]}],()=>BIG('Boko Haram became its','WEST AFRICA|*PROVINCE*',w(1,/West/)-.2),MP),
 G(s(2),['mast',{a:[0,1.5,8,0,6.6,-9,54],b:[0,1.5,6.6,0,7,-9,54]}],()=>BIG('He expected','A BIGGER|*BANNER*',w(2,/bigger/)-.2),SY),
 B(s(3),'red',()=>SHK(s(3)+.05,'Judged by Islamic State',{stamp:'REJECTED',stampAt:w(3,/disobedient/)})+BIG('Instead, he was','TOO *BRUTAL*',w(3,/brutal/)-.3,{cap:185}),PS,stp(w(3,/disobedient/))),
 G(s(4),['board',{a:[0,1.8,4.6,0,1.8,0,46],b:[0,1.8,3.9,0,1.85,0,46]}],()=>LIST('Rival accounts cited',[['KILLING MUSLIM CIVILIANS',w(4,/killing/)],['*IGNORING ORDERS*',w(4,/refusal/),'g']],{at:s(4),cap:150}),SY),
 B(s(5),'dark',()=>SIL('AL-BARNAWI','Named leader, August 2016','x',s(5)+.05,{rs:1.3,ry:1095})+BIG('August 2016','ISIS <span style="color:#ff3a42">REPLACED</span>|HIM',w(5,/replaced/)-.2,{cap:155}),SL,slam(w(5,/replaced/)-.2)),
 G(s(6),['forest',F1],()=>BIG('Shekau said no','HE KEPT|*SAMBISA*',w(6,/kept/)),SY),
 B(s(7),'dark',()=>SPLIT(p=>PIC('SHEKAU','JAS',s(7),{...p,rs:.8}),p=>SIL('AL-BARNAWI','ISWAP','x',s(7)+.1,{...p,rs:1.0}),s(7)-.3,w(7,/rival/),{ry:1095})+BIG('One movement','TWO *RIVAL*|ARMIES',w(7,/two/),{cap:155}),PS+' - right: silhouette',{hits:[[w(7,/rival/),'slam'],[w(7,/rival/),'boom']]}),
 G(s(8),['night',{a:[-.4,1.7,7,0,1.7,-6,48],b:[0,1.6,5.4,0,1.7,-6,48]}],()=>LIST('Both fought',[['NIGERIA',w(8,/Nigeria/)-.2],['*THEN EACH OTHER*',w(9,/Then/),'g']],{at:s(8)-.1,cap:170}),RC),
 G(s(10),['forest',{...F1,red:1}],()=>BIG('That split decided','HOW HE|WOULD *DIE*',w(10,/how/)),SY),
 fin(s,11,'And watch the Chibok file')]}),
reel4:(s,w)=>({pre:.35,tail:2.4,mood:[[0,'dark'],[s(3),'tense'],[s(4),'drive'],[s(8),'dark'],[s(10),'groove']],shots:[
 G(-.35,['forest',{...F1,red:.8}],()=>BIG('Sambisa Forest, May 2021','RIVALS|<span style="color:#ff3a42">CORNERED</span> HIM',-1.2)+BT(4,'Sambisa, May 2021',-1),SY,slam(-.15)),
 G(w(0,/invaded/)-.1,['map',{c0:[13.3,12.2,11,1.0],c1:[13.35,11.5,7,.95],st:{Borno:[R,w(0,/invaded/)-.1]},routes:[['LAKE CHAD','SAMBISA',w(0,/invaded/),1]],pins:[['SAMBISA',w(0,/Sambisa/)-.2]]}],()=>BIG('ISWAP fighters','*INVADED*',w(0,/invaded/)),MP),
 B(s(1),'red',()=>CAL('MAY','19','2021',s(1),{ry:1050})+BIG('They had him','*CORNERED*',w(1,/cornered/)-.2,{cap:220}),'',slam(w(1,/cornered/)-.1)),
 G(s(2),['forest',{...F1,red:1}],()=>LIST('Their account: they demanded',[['SURRENDER',w(2,/surrender/)-.2],['*ALLEGIANCE*',w(2,/allegiance/),'g']],{at:s(2),cap:180}),'According to ISWAP'),
 B(s(3),'dark',()=>SHK(s(3)+.03,'According to ISWAP',{rs:1.05,ry:1095})+BIG('19 May 2021','HE *REFUSED*|TO SURRENDER',w(3,/refused/)-.2,{cap:155}),PS,slam(w(3,/refused/)-.1)),
 G(w(3,/detonated/)-.15,['forest',{...F1,red:1.4}],()=>BIG('Reported by ISWAP','HE *DETONATED*|AN EXPLOSIVE',w(3,/detonated/)),'According to ISWAP',{hits:[[w(3,/detonated/),'boom']]}),
 G(s(4),['talks',{}],()=>AUD('Who confirmed it',[['Nigerian officials',w(4,/officials/)-.4,'CONFIRMED'],['His own loyalists',w(5,/loyalists/)-.3,'CONFIRMED']],{ry:250,fs:56}),SY),
 G(s(6),['scales',{}],()=>BIG('Accounts labelled','FINAL MINUTES|*REPORTED*',w(6,/final/)-.2),SY),
 G(s(7),['candles',{}],()=>BIG('The death itself','*CONFIRMED*',w(7,/confirmed/)-.3),SY),
 G(s(8),['screens',{a:[0,1.6,5.4,0,2.0,-1.2,48],b:[0,1.7,4.6,0,2.1,-1.2,48]}],()=>BIG('For twelve years','ANSWERED|BY *VIDEO*',w(8,/answered/)-.2),SY),
 G(s(9),['screens',{off:w(9,/dark/)-s(9)-.4,a:[0,1.7,4.6,0,2.1,-1.2,48],b:[0,1.7,4.2,0,2.1,-1.2,48]}],()=>BIG('This time','THE SCREEN|STAYED <span style="color:#ff3a42">DARK</span>',w(9,/screen/)-.2),SY,{hits:[[w(9,/dark/),'boom']]}),
 fin(s,10,'Every account labelled')]}),
reel5:(s,w)=>({pre:.35,tail:2.4,mood:[[0,'sad'],[s(3),'tense'],[s(5),'dark'],[s(7),'hope'],[s(10),'groove']],shots:[
 G(-.35,['court',{a:[0,1.9,5,0,1.0,-.6,46],b:[0,1.8,4.2,0,1.0,-.6,46]}],()=>BIG('After Shekau','DEATH IS NOT|*JUSTICE*',-1.2)+BT(5,'Death is not justice',-1),SY,slam(-.15)),
 B(s(1),'dark',()=>SHK(s(1)+.03,'Died May 2021, never tried')+BIG('He never','ANSWERED *CHIBOK*',w(1,/answer/)-.2,{cap:185}),PS),
 G(s(2),['desk1',D1],()=>BIG('He never','NAMED THE|*MISSING*',w(2,/name/)-.1),SY),
 G(s(3),['dorm',{a:[0,1.7,5,0,1.0,-3,46],b:[0,1.6,4,0,1.0,-3,46]}],()=>BIG('Chibok families','STILL|<span style="color:#ff3a42">WAITING</span>',s(3)+.2,{sub:'Counts differ by source',subAt:w(3,/counts/)}),SY),
 G(s(4),['camp',{a:[-.6,2,8.4,0,1.2,-3,46],b:[-.3,1.9,7,0,1.2,-3,46]}],()=>LIST('Survivors still need',[['CARE',w(4,/care/)-.1],['DOCUMENTS',w(4,/documents/)-.1],['SCHOOLING',w(4,/schooling/)-.1],['*SAFETY*',w(4,/safety/)-.1,'g']],{at:s(4)-.1}),RC),
 G(s(5),['forest',F1],()=>BIG('One leader gone','THE WAR DID|*NOT* END',w(6,/not/)-.2,{cap:200}),SY),
 G(s(7),['candles',{}],()=>BIG('This file keeps','VICTIMS|*FIRST*',w(7,/victims/)-.2),SY),
 G(s(8),['gate',{open:1,at:.2,a:[-.8,1.6,8.4,0,1.9,0,46],b:[-.3,1.5,7,0,1.9,0,46]}],()=>BIG('For the girls and families','THE *CHIBOK*|FILE',w(8,/Chibok/)-.1),SY),
 B(s(9),'dark',()=>SHK(s(9)+.03,'The man and the camera')+BIG('For the man and the camera','THE *SHEKAU* FILE',w(9,/Shekau/)-.1,{cap:185}),PS),
 fin(s,10,'Tell us which question comes next')]})
};
