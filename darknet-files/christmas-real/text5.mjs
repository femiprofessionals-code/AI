// type for the voice-led cut: quiet captions, and a serif for the lines that hurt
import {createRequire} from 'module';import fs from 'fs';
const {chromium}=createRequire(import.meta.url)('/opt/node22/lib/node_modules/playwright');
const D=JSON.parse(fs.readFileSync('build/w5.json')),Z=JSON.parse(fs.readFileSync('build/time.json'));
const s=i=>D.s[i][0],e=i=>D.s[i][1],word=(i,t)=>D.w.find(x=>x[1]==i&&x[0].toLowerCase().includes(t));
const O=[];const add=(id,a,b,h,f=.25)=>O.push({id,a,b,h,f});
const till=(i,x=.55)=>i+1<D.s.length?Math.min(e(i)+x,s(i+1)-.06):e(i)+x;
const cap=(i,t,o={})=>add('c'+i,(o.a??s(i))-.04,o.b??till(i),`<div class=cap>${t}</div>`,.16);
const big=(i,t,o={})=>add('b'+i,(o.a??s(i))-.04,o.b??till(i,.7),`<div class=big style="top:${o.y??1090}px">${t}</div>`,.3);
const brand='<b>DARKNET</b><i>FILES</i>',src=(a,b,t)=>add('s'+O.length,a,b,`<div class=src>${t}</div>`,.25);
add('brand',0,Z.f-.3,`<div class=brand>${brand}</div>`,.4);
cap(0,'Look at that chair.');cap(1,'Somebody should be sitting there<br>this Christmas.');cap(2,'Eating.');cap(3,'Laughing.');cap(4,'Arguing over the last<br>piece of meat.');
big(5,'But they’re not<br>coming home.',{y:1130});
cap(6,'Somewhere, a mother still cooks<br>too much food.');cap(7,'Somebody still waits<br>by the window.');
const num=(id,i,at,who,L)=>{const b=Math.min(e(i)+.6,(D.s[i+1]?.[0]??99)-.3);add(id+'k',s(i)-.04,b,`<div class=who style="top:560px">${who}</div>`);
 L.forEach(([n,l,y,t],k)=>add(id+k,(t??at)-.05,b,`<div class=num style="top:${y}px">${n}</div><div class=lab style="top:${y+206}px">${l}</div>`,.3))};
num('na',8,word(8,'nearly')[2],'Across Africa, in one year',[['23,872','deaths linked to militant violence<span>Africa Center, 12 months to June 2026</span>',640]]);
num('nb',9,word(9,'more')[2],'Nigeria',[['3,747','killed',640],['3,380','taken away<span>PLAC, all insecurity, Dec 2025 to Nov 2026</span>',960]]);
num('nc',10,word(10,'more')[2],'Pakistan',[['639','civilians killed',640],['704','security personnel killed<span>PICSS via Daily Times, Jan to Nov 2026</span>',960]]);
cap(11,'But families don’t grieve numbers.');big(12,'They grieve names.',{y:1290});
big(13,'A mother.',{y:1290});big(14,'A father.',{y:1290});big(15,'Somebody’s hero.',{y:1290});
const nv=word(16,'and')[2];cap(16,'A child who left for school...',{b:nv-.1});add('b16',nv-.02,till(16,.9),`<div class=big style="top:1350px;font-size:112px">and never came back.</div>`,.3);
cap(17,'They deserve more than a number.');cap(18,'We want to tell their story.');
add('mem',s(19)-.05,s(22)-.2,`<div class=mk style="top:560px">One hour. Their names. Their stories.</div><div class=logo style="top:632px">${brand}</div>`,.4);
cap(20,'No blood.');cap(21,'No show.');big(22,'Just their names.');
big(23,'Should we make it?',{y:1240});
add('rem',s(24)-.05,s(25)-.25,`<div class=box><div class=t>Tell us in the comments. Write</div><div class=r>REMEMBER</div><div class=t>then their name</div></div>`,.3);
cap(25,'Let one family know<br>we haven’t forgotten.');cap(26,'Christmas is here.');
const st=word(27,'is')[2];cap(27,'And that chair...',{b:st-.1});add('b27',st-.03,Z.f-.25,`<div class=big style="top:1350px">is still empty.</div>`,.3);
add('end',Z.f+.35,99,`<div class=big style="top:985px;font-size:92px">Help us remember them.</div><div class=logo style="top:1120px">${brand}</div><div class=mk2 style="top:1312px">Want the one-hour memorial?<br>Write REMEMBER, then their name.</div>`,.6);
src(s(2)-.1,s(9)-.3,'Stock footage');src(s(9)-.1,s(10)-.3,'Village in Nigeria');src(s(10)-.1,s(11)-.65,'Sheikhupura, Pakistan');src(s(11)-.4,nv-.3,'Stock footage');src(s(17)-.4,s(27)-.5,'Stock footage');
const sh=(y,h,a)=>`<div class=shade style="top:${y}px;height:${h}px;background:radial-gradient(ellipse 62% 50% at 50% 50%,rgba(8,5,3,${a}),rgba(8,5,3,${a*.55}) 50%,transparent)"></div>`;
const shade=o=>o.id=='brand'?`<div class=shade style="top:0;height:620px;background:linear-gradient(rgba(8,5,3,.50),rgba(8,5,3,.40) 28%,rgba(8,5,3,.16) 62%,transparent)"></div>`:o.id[0]=='c'?sh(1230,330,.5):o.id[0]=='b'?sh(+(o.h.match(/top:(\d+)px/)[1])-120,430,.42):/^n.k$/.test(o.id)?sh(430,o.id=='nak'?660:960,.55):'';
const f=(n,p)=>`@font-face{font-family:${n};src:url(data:font/woff2;base64,${fs.readFileSync(p).toString('base64')})}`;
const css=f('Oswald','oswald-600.woff2')+f('Cormo','serif.woff2')+`*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;position:relative;font-family:Inter;color:#f7f1e6;text-align:center}
div{text-shadow:0 2px 18px rgba(0,0,0,.7),0 0 4px rgba(0,0,0,.45)}

.shade{position:absolute;left:-120px;right:-120px}
.cap{position:absolute;left:80px;right:80px;top:1320px;font-weight:600;font-size:55px;line-height:1.26;letter-spacing:-.4px}
.big{position:absolute;left:50px;right:50px;font:italic 134px/1.02 Cormo;letter-spacing:-1px}
.brand{position:absolute;left:0;right:0;top:150px;font:600 34px Oswald;letter-spacing:7px}.brand i,.logo i{font-style:normal;color:#e5362d;margin-left:.22em}.brand b,.logo b{font-weight:600}
.src{position:absolute;left:0;right:0;top:1498px;font-weight:500;font-size:28px;opacity:.85}
.who{position:absolute;left:60px;right:60px;font-weight:600;font-size:46px}
.num{position:absolute;left:0;right:0;font:600 206px/1 Oswald;letter-spacing:-2px}
.lab{position:absolute;left:60px;right:60px;margin-top:22px;font-weight:600;font-size:42px;line-height:1.28}.lab span{display:block;font-weight:500;font-size:33px;opacity:.95;margin-top:8px}
.mk{position:absolute;left:50px;right:50px;font-weight:600;font-size:50px;letter-spacing:-.5px}.mk2{position:absolute;left:60px;right:60px;font-weight:600;font-size:46px;line-height:1.35}
.logo{position:absolute;left:0;right:0;font:600 148px/1.1 Oswald;letter-spacing:3px;white-space:nowrap}
.box{position:absolute;left:60px;right:60px;top:600px}.box .t{font-weight:600;font-size:48px}.box .r{font:600 176px/1.18 Oswald;letter-spacing:4px}`;
fs.mkdirSync('build/tx5',{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});const L=[];
for(const o of O){if(o.b-o.a<.3)console.log('SHORT',o.id,o.b-o.a);await p.setContent(`<style>${css}</style>${shade(o)}${o.h}`);await p.evaluate(()=>document.fonts.ready);
 const bad=await p.evaluate(()=>[...document.querySelectorAll('div')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.className));if(bad.length)console.log('WIDE',o.id,bad);
 await p.screenshot({path:`build/tx5/${o.id}.png`,omitBackground:true});L.push([o.id,o.a,o.b,o.f])}
fs.writeFileSync('build/tx5.json',JSON.stringify(L));await b.close();console.log(L.length,'overlays');
