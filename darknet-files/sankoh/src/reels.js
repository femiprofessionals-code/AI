import {BIG,CAL,DOC,SIL,NUM,VS,LIST,BEAT,END} from './lib.js';
const SY='Symbolic illustration',RC='Reconstruction',MP='Map: simplified, modern borders',SL='Silhouette, not a likeness',DS='Document summary',IL='Illustrative sequence';
const G=(t,gl,dom,lb=SY,o={})=>({t,gl,dom,lb,...o}),B=(t,bg,dom,lb='',o={})=>({t,bg,dom,lb,...o});
const slam=t=>({fx:'flash',hits:[[t,'slam']]});const R='#7a1f28';
const fin=(s,i,a='SEE THE|WHOLE *FILE*')=>G(s(i),['stone',{a:[.5,.9,2.7,0,.52,0,34],b:[.35,.85,2.4,0,.5,0,34]}],()=>END(s(i)+.1,a,'Watch the full video on DARKNET FILES',{ry:250}),SY,{hits:[[s(i)+.2,'slam']]});
export default{
reel1:(s,w)=>({pre:.35,tail:2.1,mood:[[0,'tense'],[s(7),'drive'],[s(18),'groove']],shots:[
 G(-.35,['stone',{a:[.5,1.0,2.6,0,.28,0,32],b:[.3,.8,2.1,0,.28,0,32]}],()=>BIG('One dirty stone','*BOUGHT*|AN ARMY',-1.2),SY,{hits:[[-.15,'slam']]}),
 G(s(3),['stone',{a:[-.7,.6,1.8,0,.26,0,30],b:[-.5,.55,1.5,0,.26,0,30]}],()=>BIG('It does not','*SHINE* YET',w(3,/shine/))),
 G(s(4),['ring',{}],()=>BIG('In a shop window','A *PROMISE*',w(4,/promise/))),
 G(s(5),['rounds',{grow:1}],()=>BIG('In Sierra Leone','IT BECAME|*BULLETS*',w(5,/became/)),SY,{hits:[[w(5,/bullets/),'slam']]}),
 G(s(6),['rifle',{a:[-.4,1,3.2,.1,.55,0,32],b:[.2,.85,2.7,.1,.55,0,32]}],()=>BIG('In a child’s hands','A *RIFLE*',w(6,/rifle/))),
 G(s(7),['gears',{}],()=>BIG('Here is','THE *MACHINE*',w(7,/machine/)),IL),
 G(s(8),['sieve',{}],()=>BEAT(1,'DIG',w(8,/dig/)),IL,slam(w(8,/dig/))),
 G(s(9)+.1,['river',{a:[-1.4,1.4,6.2,0,.8,-.8,34],b:[-.8,1.2,5.4,0,.8,-.8,34]}],()=>BIG('In Kono','FORCED|LABOUR',w(9,/Forced/)),RC),
 G(s(10),['pouch',{a:[.5,1,2.7,.1,.3,0,34],b:[.25,.85,2.4,.1,.3,0,34]}],()=>BEAT(2,'CARRY',w(10,/carry/)),IL,slam(w(10,/carry/))),
 G(s(12),['border',{open:1}],()=>BEAT(3,'CROSS',w(12,/cross/)),IL,slam(w(12,/cross/))),
 G(s(13)+.1,['map',{c0:[-10.9,8.2,3.6,.95],c1:[-10.7,7.6,4.6,.95],routes:[['KONO','MONROVIA',s(13)+.1,1.3]],pins:[['KONO'],['MONROVIA',w(13,/Liberia/)]]}],()=>BIG('Stones left through','*LIBERIA*',w(13,/Liberia/)),MP),
 G(s(14),['loupe',{}],()=>BEAT(4,'SELL',w(14,/sell/)),IL,slam(w(14,/sell/))),
 G(w(15,/Antwerp/)-.2,['loupe',{a:[.3,.9,1.6,0,.1,.1,30],b:[.1,.75,1.3,0,.1,.1,30]}],()=>BIG('The stone','*FORGETS*|ITS PAST',w(15,/forgets/))),
 G(s(16),['crate',{}],()=>BEAT(5,'REARM',w(16,/rearm/)),IL,slam(w(16,/rearm/))),
 G(s(18),['squad',{}],()=>BIG('Of war','ELEVEN|*YEARS*',w(18,/Eleven/))),
 G(s(19),['pouch',{a:[-1,.7,2.1,.15,.3,0,30],b:[-.7,.6,1.8,.15,.3,0,30]}],()=>BIG('That is how a stone','*BOUGHT*|AN ARMY',w(19,/bought/)),SY,{hits:[[w(19,/army/),'slam']]}),fin(s,20)]}),
reel2:(s,w)=>({pre:.35,tail:2.1,mood:[[0,'tense'],[s(3),'groove'],[s(9),'dark'],[s(11),'drive']],shots:[
 B(-.35,'red',()=>BIG('He was accused of terror','MADE|*VICE PRESIDENT*',-1.2,{cap:240})+DOC('Lomé Peace Agreement',[9],-1.2,{stamp:'AMNESTY',stampAt:.25,rs:.92,ry:1155}),DS,{hits:[[-.15,'slam'],[.25,'stamp']]}),
 G(s(1),['hand',{}],()=>LIST('His movement was accused of',[['AMPUTATIONS',w(1,/amputations/)],['RAPE',w(1,/rape/)],['CHILD SOLDIERS',w(1,/child/)]],{at:s(1)+.3})),
 G(s(2),['talks',{a:[-.6,1.9,4.6,0,.85,-.3,36],b:[-.2,1.7,3.9,0,.88,-.3,36]}],()=>BIG('Peace, at Lomé','*1999*',w(2,/1999|nineteen/i))),
 B(s(3),'dark',()=>BIG('Read','THE *PRICE*',w(3,/price/))+DOC('The agreement',[1,['A full pardon',w(4,/pardon/)-.2],['Amnesty for his fighters',w(5,/Amnesty/)],['Status of vice president',w(6,/Status/)],['Chairman: strategic resources',w(7,/chairmanship/)],2],s(3),{rs:.96,ry:1075}),DS),
 G(s(8),['throne',{a:[1.4,1.4,4.6,.4,1,0,34],b:[1,1.3,3.9,.4,1,0,34]}],()=>BIG('He was put in charge of','THE|*DIAMONDS*',w(8,/charge/)),SY,{hits:[[w(8,/charge/),'slam']]}),
 G(s(9),['scales',{}],()=>LIST('They called it',[['THE PRICE OF PEACE',w(9,/price/),'g'],['A REWARD FOR TERROR',w(10,/reward/)]],{at:s(9)+.2})),
 G(s(11),['helmet',{}],()=>BIG('UN peacekeepers','TAKEN|*HOSTAGE*',w(11,/took/)),SY,{hits:[[w(11,/hostage/),'slam']]}),
 B(w(11,/bargain/)-.2,'red',()=>BIG('The bargain','*COLLAPSED*',w(11,/collapsed/))+DOC('Lomé Peace Agreement',[9],w(11,/bargain/)-.3,{stamp:'COLLAPSED',stampAt:w(11,/collapsed/)}),DS,{hits:[[w(11,/collapsed/),'stamp']]}),
 G(s(12),['candles',{}],()=>BIG('Judge the evidence','WAS IT|*WORTH IT?*',w(12,/worth/))),fin(s,14)]}),
reel3:(s,w)=>({pre:.35,tail:2.1,mood:[[0,'tense'],[s(2),'drive'],[s(4),'sad'],[s(6),'march'],[s(7),'dark']],shots:[
 B(-.35,'red',()=>BIG('One date','6 JANUARY|*1999*',-1.2)+CAL('JANUARY','6','1999',-1.2,{rs:.86,ry:1205}),'Date card',{hits:[[-.15,'slam']]}),
 G(s(2),['street',{a:[1.1,1.5,5.2,.9,1.4,-.5,36],b:[1.1,1.4,4.6,.9,1.4,-.5,36]}],()=>BIG('Rebels attacked','*FREETOWN*',w(2,/attacked/)),RC,{fx:'flash',hits:[[w(2,/attacked/),'slam']]}),
 G(w(2,/capital/)-.2,['map',{c0:[-11.8,9.1,8,1],c1:[-11.9,9.0,6.6,.95],pins:[['FREETOWN',w(2,/capital/)]],hi:{'Sierra Leone':[R,w(2,/Sierra/)]}}],()=>BIG('The capital of','SIERRA|LEONE',w(2,/Sierra/)),MP),
 G(s(3),['city',{a:[-1,4,8.4,0,2.1,-12,38],b:[0,3.6,7,0,2.1,-12,38]}],()=>BIG('They called the operation','NO *LIVING*|THING',w(3,/No/)),RC,{hits:[[w(3,/Living/),'slam']]}),
 G(s(4),['street',{a:[-.4,1.3,4.6,0,1.25,-1,36],b:[-.2,1.3,3.9,0,1.25,-1,36]}],()=>BIG('For three weeks','FAMILIES|MURDERED',w(4,/families/)),'Reconstruction. Source: Human Rights Watch'),
 G(w(4,/hands/)-.1,['candles',{a:[.6,1,3.6,0,.25,-.6,34],b:[.2,.85,3,0,.25,-.6,34]}],()=>BIG('Documented by','HUMAN RIGHTS|WATCH',w(4,/hands/))),
 G(w(4,/thousands/)-.1,['road',{}],()=>BIG('Mostly children and young women','*THOUSANDS*|ABDUCTED',w(4,/thousands/)),RC),
 G(s(5),['candles',{a:[0,1.5,4.4,0,.2,-1,36],b:[0,1.3,3.7,0,.2,-1,36],ex:.8}],()=>NUM('The United Nations reported','3,000–5,000','DEAD',w(5,/three/),{red:1}),'Estimate. Symbolic illustration'),
 G(w(5,/least/)-.2,['frame',{}],()=>BIG('At least','*2,000*|CIVILIANS',w(5,/two/)),SY),
 G(s(6),['convoy',{a:[1.6,1.3,8.6,-.2,1.2,0,36],b:[1.2,1.2,7.8,-.2,1.2,0,36]}],()=>BIG('Nigerian-led','*ECOMOG*|FOUGHT BACK',w(6,/ECOMOG/)-.2),RC),
 G(s(7),['throne',{a:[1.2,1.4,4.6,.35,1,0,34],b:[.8,1.3,3.9,.35,1,0,34]}],()=>BIG('Months later, the rebel leader','OFFERED|*AMNESTY*',w(7,/offered/)),SY,{hits:[[w(7,/amnesty/),'slam']]}),
 G(s(8),['talks',{a:[-.6,1.9,4.6,0,.85,-.3,36],b:[-.2,1.7,3.9,0,.88,-.3,36]}],()=>BIG('That bargain','WHO *PAID*|FOR IT?',w(8,/paid/))),fin(s,9)]}),
reel4:(s,w)=>({pre:.35,tail:2.1,mood:[[0,'tense'],[s(2),'groove'],[s(3),'drive'],[s(6),'dark']],shots:[
 G(-.35,['throne',{a:[1.3,1.4,4.6,.4,1.05,0,34],b:[1,1.35,4.1,.4,1.05,0,34]}],()=>BIG('A president','CONVICTED|FOR *DIAMONDS*',-1.2),SY,{hits:[[-.15,'slam']]}),
 G(s(1),['talks',{a:[-.6,1.9,4.6,0,.85,-.3,36],b:[-.2,1.7,3.9,0,.88,-.3,36]}],()=>BIG('Publicly','HE WANTED|*PEACE*',w(1,/wanted/))),
 G(s(2),['crate',{}],()=>BIG('Secretly, a court found','HE *ARMED*|THE RUF',w(2,/armed/)),SY,{fx:'flash',hits:[[w(2,/armed/),'slam']]}),
 G(w(2,/received/)-.1,['pouch',{a:[.5,1,2.7,.1,.3,0,34],b:[.25,.85,2.4,.1,.3,0,34]}],()=>BIG('He received','*BLOOD*|DIAMONDS',w(2,/blood/))),
 B(s(3),'red',()=>BIG('Special Court for Sierra Leone','*11* COUNTS',w(3,/convicted/))+SIL('CHARLES TAYLOR','Former president of Liberia','suit',s(3),{rs:1.2,ry:1080,stamp:'CONVICTED',stampAt:w(3,/convicted/)}),SL,{hits:[[w(3,/convicted/),'stamp']]}),
 G(w(3,/war/),['gavel',{}],()=>LIST('Including',[['MURDER, RAPE',w(3,/murder/)],['MUTILATION',w(3,/mutilation/)],['CHILD SOLDIERS',w(3,/child/)]],{at:w(3,/including/)})),
 G(s(4),['cell',{a:[-.4,1.6,5,.05,1.35,-1,36],b:[0,1.5,4.2,.05,1.35,-1,36]}],()=>BIG('Sentence','*FIFTY*|YEARS',w(4,/fifty/)),SY,{hits:[[w(4,/fifty/),'clank']]}),
 G(s(6),['court',{a:[-.8,1.9,5.8,.1,.95,-.5,34],b:[-.3,1.7,4.9,.1,.92,-.5,34]}],()=>BIG('First former head of state convicted','SINCE|*NUREMBERG*',w(6,/since/)-.6)),
 G(s(7),['map',{c0:[-10.9,8.2,3.8,.95],c1:[-10.7,7.6,4.8,.95],pins:[['KONO',s(7)],['MONROVIA',w(7,/president/)]],routes:[['KONO','MONROVIA',w(7,/open/),2.4]]}],()=>BIG('Traced in open court','FROM GRAVEL|TO A *PRESIDENT*',w(7,/gravel/)),MP),fin(s,8)]}),
reel5:(s,w)=>({pre:.35,tail:3.6,mood:[[0,'tense'],[s(2),'dark'],[s(5),'pulse'],[s(9),'hope'],[s(11),'groove']],shots:[
 G(-.35,['book',{a:[.4,1.6,2.9,.2,.05,.05,34],b:[.3,1.35,2.5,.2,.08,.05,34]}],()=>BIG('The pattern did not die','KONO|TO *CHIBOK*',-1.2),SY,{hits:[[-.15,'slam']]}),
 G(s(1),['rifle',{a:[-.4,1,3.2,.1,.55,0,32],b:[.2,.85,2.7,.1,.55,0,32]}],()=>BIG('Rebels','*ABDUCT*|CHILDREN',w(1,/abduct/))),
 G(w(1,/use/)-.1,['river',{a:[1.6,1.4,5.6,.8,.8,-.8,34],b:[1.4,1.3,4.9,.8,.8,-.8,34]}],()=>BIG('Terror to control','*DIAMOND*|LAND',w(1,/diamond/)),RC),
 G(s(2),['map',{c0:[-6,9.5,17,1.05],c1:[6,10.3,17,1.05],routes:[['KONO','CHIBOK',s(2)-.2,1.8]],pins:[['CHIBOK',w(2,/fourteen/)]],hi:{Nigeria:['#1f6a40',s(2)]}}],()=>BIG('Nigeria','*2014*',w(2,/twenty/)),MP),
 G(s(3),['dorm',{}],()=>BIG('Schoolgirls taken from Chibok','*276*',w(3,/two/)),SY,{hits:[[w(3,/two/),'boom']]}),
 B(s(4),'dark',()=>BIG('Treated as','BARGAINING|*CHIPS*',w(4,/bargaining/))+SIL('SHEKAU','Boko Haram leader','civ',s(4),{rs:1.02,ry:1190}),SL),
 B(s(5),'dark',()=>BIG('Do not confuse them','THE CAUSES|*DIFFER*',w(5,/causes/))+VS('SANKOH','Power and diamond money','is not','SHEKAU','Claimed ideology',s(6),s(7),{ry:865})),
 G(s(8),['class',{a:[-1,1.7,4.6,.1,.75,-.4,34],b:[-.5,1.45,3.7,.1,.78,-.4,34]}],()=>BIG('The method is the same','SEIZE|*CHILDREN*',w(8,/seize/)),SY,{hits:[[w(8,/seize/),'slam']]}),
 G(s(9),['court',{a:[-.8,1.9,5.8,.1,.95,-.5,34],b:[-.3,1.7,4.9,.1,.92,-.5,34]}],()=>LIST('Sierra Leone answered with',[['A COURT',w(9,/court/),'g'],['TRUTH COMMISSION',w(9,/truth/),'g'],['CERTIFICATES',w(9,/diamond/),'g']],{at:s(9)+.2})),
 G(s(10),['class',{a:[1.2,1.4,3.6,.1,.75,-.4,34],b:[.8,1.3,3.1,.1,.75,-.4,34]}],()=>BIG('What is','NIGERIA’S|*ANSWER?*',w(10,/answer/))),
 G(s(11),['stone',{a:[-.7,.6,1.9,0,.26,0,30],b:[-.5,.55,1.6,0,.26,0,30]}],()=>BIG('Step by step','THE *PATTERN*',w(11,/pattern/))),
 fin(s,13),
 G(W(s),['book',{a:[.4,1.5,2.9,.2,.3,.05,34],b:[.3,1.4,2.7,.2,.3,.05,34]}],()=>END(W(s)+.05,'SEE THE|*SHEKAU* FILE','Next on DARKNET FILES',{ry:250}),SY,{hits:[[W(s)+.1,'slam']]})]})
};
const W=s=>s(99)+1.7;
