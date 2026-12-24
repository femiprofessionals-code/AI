import {G,B,M,X} from '../src/kit.js';import {eo,io,clamp} from '../src/gl.js';import {fit} from '../src/lib.js';import {grid} from './scenes.js';
const SY='Symbolic illustration',CH='Illustration: one chair for each person counted';
// quiet type: fades up, no slam
const f=(at,d=.35,out)=>{const q=eo((X.now-at)/d),o=out!=null?1-clamp((X.now-out)/.3):1;return `opacity:${q*o};transform:translateY(${(1-q)*22}px)`};
const T=(t,at,y,cap=230,o={})=>{const L=t.split('|'),s=fit(L,o.w||930,cap);return L.map((x,i)=>`<div class=ty style="top:${y+i*s*1.13}px;font-size:${s}px;${o.c?`color:${o.c};`:''}${f(at+i*(o.st||.12),.4,o.out)}">${x.replace(/\*(.+?)\*/g,'<em>$1</em>')}</div>`).join('')};
const S=(t,at,y,s=40)=>`<div class=sm style="top:${y}px;font-size:${s}px;${f(at)}">${t}</div>`;
const N=(n,at,y,cap,c,dur=.9)=>{const v=Math.round(n*eo((X.now-at)/dur));return `<div class=ty style="top:${y}px;font-size:${fit([n.toLocaleString('en-US')],940,cap)}px;color:${c||'#ffc93c'};${f(at,.25)}">${v.toLocaleString('en-US')}</div>`};
// flight over the field: from between the chairs up until every chair is in view
const fly=(n,o={})=>{const g=grid(n),m=Math.max(g.d,g.w*1.3);return['field',{n,a:o.a||[0,1.5,3.4,0,.55,-4,42],b:[0,m*.62,m*.40,0,0,-m*.36,42],sz:o.sz,fn:m*.8,ff:m*4,...o}]};
const AF=Object.fromEntries('Morocco|Western Sahara|Algeria|Tunisia|Libya|Egypt|Mauritania|Mali|Niger|Chad|Sudan|South Sudan|Eritrea|Ethiopia|Djibouti|Somalia|Somaliland|Kenya|Uganda|Rwanda|Burundi|United Republic of Tanzania|Democratic Republic of the Congo|Republic of the Congo|Gabon|Equatorial Guinea|Cameroon|Central African Republic|Nigeria|Benin|Togo|Ghana|Ivory Coast|Burkina Faso|Liberia|Sierra Leone|Guinea|Guinea-Bissau|Gambia|Senegal|Angola|Zambia|Malawi|Mozambique|Zimbabwe|Botswana|Namibia|South Africa|Lesotho|eSwatini|Madagascar'.split('|').map(n=>[n,['#8a5f22',null]]));
const map=(c0,c1,n,at,hi)=>['map',{fix:1,nl:1,c0,c1,hi,st:{[n]:['#b8862c',at]},lit:6}];
export default{reel1:(s,w)=>({pre:.25,tail:1.2,mood:[[0,'sad'],[s(6),'dark'],[s(9),'sad'],[s(19),'hope'],[s(23)-.1,'sad']],shots:[
 G(-.25,['feast',{a:[.5,1.95,3.3,0,1.0,-1.4,40],b:[.22,1.72,1.9,0,1.05,-1.5,40]}],()=>T('LOOK AT|THAT *CHAIR*',-.9,235,230),SY,{hits:[[.1,'piano']]}),
 G(s(1)-.05,['feast',{a:[-1.0,1.55,.55,0,.98,-1.45,38],b:[-.62,1.42,.2,0,.98,-1.45,38]}],()=>T('SOMEBODY SHOULD BE|*SITTING THERE*',s(1),235,170),SY),
 G(s(2)-.05,['feast',{a:[.95,1.35,1.25,.42,.8,.35,34],b:[.86,1.28,1.1,.42,.8,.35,34],ex:.7}],()=>'',SY),
 G(s(3)-.05,['feast',{a:[-.9,1.12,1.35,-.1,.95,-.5,34],b:[-.8,1.1,1.2,-.1,.95,-.5,34]}],()=>'',SY),
 G(s(4)-.05,['feast',{a:[.38,1.28,1.12,0,.83,.4,32],b:[.28,1.16,.92,0,.83,.41,32],ex:.62}],()=>T('THE LAST PIECE|OF MEAT',w(4,/last/)-.1,235,170),SY,{hits:[[w(4,/meat/),'piano']]}),
 G(s(5)-.12,['door1',{a:[.5,1.5,4.9,0,1.25,-2,40],b:[.35,1.45,4.2,0,1.25,-2,40],ex:1.5,shut:1,at:.35,dur:1.3}],()=>T("THEY'RE NOT|*COMING HOME*",w(5,/not/)-.1,235,190),SY,{hits:[[w(5,/home/),'boom']]}),
 G(s(6)-.15,map([18,-4,128,1.3],[18,-3,112,1.3],'Nigeria',99,AF),()=>T('AFRICA',s(6),235,230)+S('Africa Center for Strategic Studies<br>12 months to June 2026',s(6)+.25,500,44),'Map: simplified, modern borders'),
 G(w(6,/23,872/)-.12,fly(23872,{sz:1.9}),()=>N(23872,w(6,/23,872/),225,330,0,.9)+S('DEATHS LINKED TO MILITANT<br>ISLAMIST VIOLENCE IN AFRICA',w(6,/people/),600,50)+S('Africa Center, 12 months to June 2026',w(6,/militant/),750,42),CH,{hits:[[w(6,/23,872/)+.1,'boom']]}),
 G(s(7)-.1,map([8.5,7.5,44,1.25],[8.3,8.2,29,1.25],'Nigeria',s(7)),()=>T('NIGERIA',w(7,/Nigeria/)-.1,235,230)+S('PLAC, December 2025 to November 2026',w(7,/PLAC/),510,42),'Map: simplified, modern borders'),
 G(w(7,/3,747/)-.12,fly(3747,{sz:1.7}),()=>N(3747,w(7,/3,747/),225,360,0,.8)+S('DEATHS IN NIGERIA',w(7,/3,747/)+.15,640,58)+S('from insecurity, in published reports - PLAC',w(7,/3,747/)+.15,725,42),CH,{hits:[[w(7,/3,747/)+.1,'boom']]}),
 G(w(7,/3,380/)-.12,fly(3380,{sz:1.7,cold:1}),()=>N(3380,w(7,/3,380/),225,360,'#9fc0ff',.8)+S('PEOPLE TAKEN AWAY',w(7,/3,380/)+.15,640,58)+S('abducted in the same 12 months - PLAC',w(7,/3,380/)+.15,725,42),CH,{hits:[[w(7,/3,380/)+.1,'boom']]}),
 G(s(8)-.1,map([69.5,30.5,46,1.25],[69.5,31.2,34,1.25],'Pakistan',s(8)),()=>T('PAKISTAN',w(8,/Pakistan/)-.1,235,230)+S('PICSS, January to November 2026',w(8,/PICSS/),500,42),'Map: simplified, modern borders'),
 G(w(8,/639/)-.12,fly(639,{sz:1.0}),()=>N(639,w(8,/639/),225,360,0,.6)+S('CIVILIANS KILLED',w(8,/639/)+.15,640,58)+S('PICSS, reported by Daily Times',w(8,/639/)+.15,725,42),CH,{hits:[[w(8,/639/)+.1,'boom']]}),
 G(w(8,/704/)-.12,fly(704,{sz:1.0}),()=>N(704,w(8,/704/),225,360,0,.6)+S('SECURITY PERSONNEL KILLED',w(8,/704/)+.15,640,58)+S('PICSS, reported by Daily Times',w(8,/704/)+.15,725,42),CH,{hits:[[w(8,/704/)+.1,'boom']]}),
 G(s(9)-.1,['relay',{dur:60,a:[0,1.0,3.4,0,.95,1,40],b:[0,.95,3.0,0,.95,1,40]}],()=>['23,872','3,747','3,380','639','704'].map((x,i)=>`<div class=ty style="top:${330+i*165}px;font-size:150px;color:#ffc93c;${f(s(9)-.05+i*.06,.2,w(10,/grieve/)+i*.14)}">${x}</div>`).join(''),''),
 G(s(11)-.1,['wall',{a:[-1.0,1.5,3.1,.2,1.5,-1.6,42],b:[-.4,1.5,2.4,.3,1.5,-1.6,42]}],()=>T('THEY GRIEVE|*NAMES*',s(11),235,230),SY,{hits:[[w(11,/names/),'piano']]}),
 G(s(12)-.12,['three',{on:[.02,s(13)-s(12)+.05,s(14)-s(12)+.05]}],()=>T('A MOTHER',s(12),235,150)+T('A FATHER',s(13),405,150)+T('*A CHILD*',s(14),575,150),SY,{hits:[[s(12),'piano'],[s(13),'piano'],[s(14)+.1,'piano']]}),
 G(w(14,/church/)-.25,'pews',()=>T('CHURCH',w(14,/church/)-.1,235,200),SY),
 G(w(14,/school/)-.25,['class',{ex:2.3,a:[-1.2,1.65,4.0,.1,1.0,-.6,40],b:[-1.0,1.6,3.7,.1,1.0,-.6,40]}],()=>T('SCHOOL',w(14,/school/)-.1,235,200),SY),
 G(w(14,/work/)-.25,'work',()=>T('WORK',w(14,/work/)-.1,235,200),SY),
 G(w(14,/and/)-.12,['three',{on:[-1,-1,-1],a:[.55,1.55,3.6,-.34,1.12,1,40],b:[.42,1.4,3.05,-.34,1.08,1,40]}],()=>T('NEVER|*CAME BACK*',w(14,/never/)-.05,235,220),SY,{hits:[[w(14,/back/),'boom']]}),
 G(s(15)-.12,['candles',{a:[0,1.35,4.0,0,.55,-.8,40],b:[.1,1.1,3.2,0,.55,-.8,40]}],()=>T('A ONE-HOUR|*MEMORIAL*',s(15)+.3,235,230),SY),
 G(s(16)-.08,['wall',{a:[.6,1.35,2.7,.5,1.4,-1.6,42],b:[1.2,1.35,2.1,1.0,1.4,-1.6,42]}],()=>T('NO BLOOD',s(16),235,150)+T('NO SHOW',s(17),405,150)+T('*JUST THEIR NAMES*',s(18),575,150),SY),
 G(s(19)-.12,['feast',{a:[-.5,1.3,-.1,0,1.1,-1.5,36],b:[-.35,1.27,-.25,0,1.1,-1.5,36],dim:-3}],()=>{const n='REMEMBER',k=clamp((X.now-w(19,/REMEMBER/)+.1)/.6)*n.length;return T('WRITE THIS|IN THE COMMENTS',s(19)-.05,235,170)+`<div class=cbox style="${f(s(19)-.1)}"><small>Add a comment</small><div class=in>${n.slice(0,Math.ceil(k))}${k<n.length||X.now*2%1<.6?'<u></u>':''}</div><span class=nm style="opacity:${clamp((X.now-w(19,/then/))/.3)}">their name</span></div>`},SY),
 G(s(20)-.12,['relay',{dur:s(22)-s(20)}],()=>T('SEND THIS|*TO SOMEBODY*',s(20),235,200,{out:w(21,/know/)-.35})+(X.now>w(21,/know/)-.1?T("WE HAVEN'T|*FORGOTTEN*",w(21,/know/),235,210):''),SY,{hits:[[s(20)+.1,'piano'],[w(21,/know/),'piano']]}),
 G(s(22)-.12,['feast',{a:[-.45,1.95,3.0,0,1.1,-1.5,42],b:[-.25,1.85,2.5,0,1.1,-1.5,42]}],()=>T('CHRISTMAS|IS HERE',s(22),235,230),SY),
 G(s(23)-.12,['feast',{a:[.5,1.75,1.7,0,1.0,-1.45,38],b:[.2,1.5,.75,0,.98,-1.5,38],dim:w(23,/is/)-s(23)-.1,dd:1.0}],()=>T('THAT CHAIR IS|*STILL EMPTY*',w(23,/still/)-.1,235,200),SY,{hits:[[w(23,/empty/),'boom']]})]})};
