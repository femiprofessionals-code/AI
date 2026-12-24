// plain documentary type: every overlay becomes a transparent picture
import {createRequire} from 'module';import fs from 'fs';
const {chromium}=createRequire(import.meta.url)('/opt/node22/lib/node_modules/playwright');
const O=[];const add=(id,a,b,h,f=.14)=>O.push({id,a,b,h,f});
const cap=(a,b,t)=>add('c'+O.length,a,b,`<div class=cap>${t}</div>`,.10);
const brand='<b>DARKNET</b><i>FILES</i>';
add('brand',0,52.1,`<div class=brand>${brand}</div>`,.3);
const src=(a,b,t)=>add('s'+O.length,a,b,`<div class=src>${t}</div>`,.12);
src(4.46,10,'Stock footage');src(10.05,15.05,'Stock footage');src(15.15,18.2,'Village in Nigeria');src(18.3,20.4,'Abuja, Nigeria');src(20.5,23.3,'Sheikhupura, Pakistan');src(23.42,25.1,'Northern Pakistan');src(25.2,28.1,'National Theatre, Accra');src(28.2,34.28,'Stock footage');src(34.98,35.5,'Stock footage');src(36.7,49.89,'Stock footage');
cap(.12,1.98,'Look at that chair.');cap(2.18,4.42,'Somebody should be sitting there<br>this Christmas.');
cap(4.5,5.16,'Eating.');cap(5.2,5.85,'Laughing.');cap(5.9,7.86,'Arguing over the last<br>piece of meat.');cap(7.95,9.95,'But they’re not coming home.');
// numbers: who counted -> the number, with its label, as it is spoken
const num=(p,a,at,b,who,n,l,y)=>{if(who)add(p+'k',a,b,`<div class=who style="top:${y-74}px">${who}</div>`);add(p,at,b,`<div class=num style="top:${y}px">${n}</div><div class=lab style="top:${y+214}px">${l}</div>`,.2)};
num('n1',10.1,10.87,15.02,'Africa Center for Strategic Studies','23,872','deaths linked to militant Islamist violence<br>in Africa, in the year to June 2026',820);
num('n2',15.2,16.4,20.36,'PLAC, Nigeria','3,747','deaths from insecurity in Nigeria',640);
num('n3',18.3,18.38,20.36,'','3,380','people taken away<span>Dec 2025 to Nov 2026, from published reports</span>',1000);
num('n4',20.55,21.87,25.08,'PICSS, Pakistan','639','civilians killed',640);
num('n5',23.4,23.42,25.08,'','704','security personnel killed<span>Jan to Nov 2026, reported by Daily Times</span>',1000);
cap(25.2,26.4,'Those are numbers.');cap(26.46,28.1,'Families don’t grieve numbers.');cap(28.2,29.6,'They grieve names.');
cap(29.7,30.36,'A mother.');cap(30.44,31.22,'A father.');
add('hero',31.3,32.86,'<div class=big style="top:1130px">Somebody’s hero.</div>',.18);
cap(33,34.28,'A child who left for church,');cap(34.34,34.9,'for school,');cap(34.94,35.5,'for work...');cap(35.58,36.6,'and never came back.');
add('mem',36.72,39.9,`<div class=mk style="top:520px;line-height:1.22">Should we make a<br>one-hour memorial?</div><div class=logo style="top:668px">${brand}</div><div class=mk2 style="top:850px">Tell us in the comments</div>`,.2);
cap(40.02,40.74,'No blood.');cap(40.82,41.6,'No show.');cap(41.66,42.9,'Just their names.');
add('rem',43,46.17,`<div class=box><div class=t>If yes, write in the comments</div><div class=r>REMEMBER</div><div class=t>then their name</div></div>`,.16);
cap(44.99,46.15,'Send this to somebody.');cap(46.27,48.47,'Let one family know<br>we haven’t forgotten.');cap(48.57,49.89,'Christmas is here.');
cap(50.01,50.94,'And that chair...');cap(51.01,52.19,'is still empty.');
add('tag',40.04,52.09,'<div class=tag>One-hour memorial: should we make it?</div>',.4);
add('end',52.36,99,`<div class=mk style="top:1090px;font-size:50px">Do you want the one-hour memorial?</div><div class=logo style="top:1156px">${brand}</div><div class=mk2 style="top:1346px">Write REMEMBER, then their name</div>`,.35);
const font=fs.readFileSync('oswald-600.woff2').toString('base64');
const css=`@font-face{font-family:Oswald;src:url(data:font/woff2;base64,${font});font-weight:200 700}*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;position:relative;font-family:Inter;color:#f4efe6;background:transparent;text-align:center}
div{text-shadow:0 2px 14px rgba(0,0,0,.65),0 0 3px rgba(0,0,0,.5)}
.cap{position:absolute;left:90px;right:90px;top:1330px;font-weight:600;font-size:56px;line-height:1.25;letter-spacing:-.5px}
.brand{position:absolute;left:0;right:0;top:150px;font:600 34px Oswald;letter-spacing:7px}.brand i,.logo i{font-style:normal;color:#e0332b;margin-left:.22em}.brand b,.logo b{font-weight:600}
.tag{position:absolute;left:0;right:0;top:210px;font-weight:500;font-size:32px}
.src{position:absolute;left:0;right:0;top:1498px;font-weight:500;font-size:29px;opacity:.85}
.who{position:absolute;left:80px;right:80px;font-weight:600;font-size:40px}
.num{position:absolute;left:0;right:0;font:600 216px/1 Oswald;letter-spacing:-2px}
.lab{position:absolute;left:80px;right:80px;margin-top:26px;font-weight:600;font-size:42px;line-height:1.28}.lab span{display:block;font-weight:500;font-size:31px;opacity:.85;margin-top:8px}
.big{position:absolute;left:60px;right:60px;font-weight:600;font-size:96px;letter-spacing:-2.5px}
.mk{position:absolute;left:60px;right:60px;font-weight:600;font-size:54px;letter-spacing:-.5px}.mk2{position:absolute;left:60px;right:60px;font-weight:500;font-size:40px}
.logo{position:absolute;left:0;right:0;font:600 148px/1.1 Oswald;letter-spacing:3px;white-space:nowrap}
.box{position:absolute;left:90px;right:90px;top:600px}.box .t{font-weight:600;font-size:48px}.box .r{font:600 176px/1.18 Oswald;letter-spacing:4px}`;
fs.mkdirSync('build/tx',{recursive:true});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});const L=[];
for(const o of O){await p.setContent(`<style>${css}</style>${o.h}`);await p.evaluate(()=>document.fonts.ready);
 const bad=await p.evaluate(()=>[...document.querySelectorAll('div')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.className));if(bad.length)console.log('WIDE',o.id,bad);
 await p.screenshot({path:`build/tx/${o.id}.png`,omitBackground:true});L.push([o.id,o.a,o.b,o.f])}
fs.writeFileSync('build/tx.json',JSON.stringify(L));await b.close();console.log(L.length);
