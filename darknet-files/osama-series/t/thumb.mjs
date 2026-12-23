// thumbnails: node ../t/thumb.mjs (from ep3) ; writes ../<ep>/deliver/Thumbnail-*.jpg
import {createRequire} from 'module';import fs from 'fs';const {chromium}=createRequire('/')('playwright');
const b=await chromium.launch();const q=await b.newPage({viewport:{width:1920,height:1080}});await q.goto('file://'+process.cwd()+'/build/index.html');
const W='#f5f2ea',Y='#ffc93c',R='#ff2f38',S='file://'+process.cwd()+'/../build/st/';
// [ep,name,image,{scale,x,y,bright},[[text,color,size]...],stamp,extra html,text y]
const pin=`<svg viewBox="0 0 1920 1080" style="position:absolute;inset:0"><path d="M40 940C420 1010 780 1000 1010 900S1290 640 1420 560" fill=none stroke=#ff2f38 stroke-width=13 stroke-dasharray="34 20" stroke-linecap=round /><path d="M1420 560c-70-90-84-116-84-150a84 84 0 0 1 168 0c0 34-14 60-84 150z" fill=#ff2f38 stroke=#fff stroke-width=8 /><circle cx=1420 cy=410 r=30 fill=#fff /></svg><div style="position:absolute;left:1180px;top:575px;font:400 84px/1 Anton;color:#fff;background:#c0141f;padding:10px 24px 16px">ABBOTTABAD</div>`;
const page=`<div style="position:absolute;right:300px;top:330px;width:330px;height:420px;background:#f1ead8;transform:rotate(-3deg);box-shadow:0 14px 50px #000c;padding:34px 30px;box-sizing:border-box">${[90,70,85,60,80].map(w=>`<div style="height:12px;width:${w}%;background:#b9b09a;margin-bottom:24px"></div>`).join('')}<div style="position:absolute;left:-60px;top:235px;font:400 104px/1 Anton;color:#c0141f;border:9px solid #c0141f;padding:4px 20px 14px;transform:rotate(-9deg);background:#f1ead8e8">WATCHED</div></div>`;
const T=[
['ep3','Thumbnail-A','dozer',[1.14,24,2,1.6],[['HE BUILT',W,330],['AL-QAEDA',R,330],['ROADS TO TERROR',Y,150]],'FILE 03 - PESHAWAR','',90],
['ep3','Thumbnail-B','guest',[1.05,0,0,1.25],[['THE GUEST',W,290],['HOUSE',W,370],['AN ARMY WAS BORN',Y,146]],'FILE 03 - 1988','',90],
['ep4','Thumbnail-A','guest0',[1.12,23,2,1.35],[['HE',W,400],['SAID NO',R,400]],'1996-2001','',110,1],
['ep4','Thumbnail-B','gate2',[1.4,22,2,1.35],[['THE',W,250],['GUEST',R,370],['DOOR',W,250]],'KANDAHAR','',60],
['ep5','Thumbnail-A','farm',[1.15,-6,0,1.7],[['SUDAN',W,350],['EXILE',W,290],['1992-1996',R,220]],'30 BUSINESSES?',`<img src="${S}ledger.jpg" style="position:absolute;right:-60px;bottom:-60px;width:1010px;-webkit-mask-image:radial-gradient(ellipse 50% 52% at 54% 52%,#000 72%,transparent 100%);filter:brightness(1.12)">`,40],
['ep5','Thumbnail-B','farm',[1.2,8,0,1.8],[['EXPLOSIONS',W,290],['AT THE',W,190],['FARM',Y,420]],'KHARTOUM',page,40],
['ep6','Thumbnail-A','chairfile',[1.25,24,0,1.7],[['THE',W,420],['SON',Y,520]],'REPORTED DEAD','',40],
['ep6','Thumbnail-B','family',[1.0,24,0,1.2],[['GROWING',W,270],['UP IN',W,270],['HIDING',R,350]],'FAMILY FILE','',70],
['bonus','Thumbnail-A','compound',[1.05,17,-2,1.6],[['FOUR MEN',Y,300],['ONE HOUSE',W,264],['NO PHONE',R,306]],'RECONSTRUCTION',pin,40],
['bonus','Thumbnail-B','trash',[1.1,-4,0,1.3],[['NO PHONE',W,290],['NO CALLS',W,290],['ONE COURIER',R,232]],'BONUS FILE','',60],
['ep2','Thumbnail-B','site',[1.15,14,-2,1.3],[['HE HAD',W,290],['EVERYTHING',Y,270],['HE CHOSE MURDER',R,150]],'FILE 02 - JEDDAH','',150]];
for(const [ep,f,im,[z,x,y,br],L,st,ex,ty,wb] of T){const src=S+im+'.jpg';if(!fs.existsSync(src.slice(7))){console.log('skip',ep,f);continue}
await q.evaluate(h=>{document.body.innerHTML=h},`<div style="position:absolute;inset:0;overflow:hidden;background:#050408"><img src="${src}" style="position:absolute;inset:0;width:1920px;height:1080px;object-fit:cover;transform:translate(${x}%,${y}%) scale(${z});filter:brightness(${br}) contrast(1.08) saturate(1.15)">
<div style="position:absolute;inset:0;background:linear-gradient(90deg,#050408 0,#050408 19%,#050408b8 38%,#05040800 68%)"></div>${ex}
${wb?'<div style="position:absolute;inset:0;box-sizing:border-box;border:30px solid #c0141f"></div>':''}
<div style="position:absolute;left:${wb?90:64}px;top:${ty}px">${L.map(([t,c,s])=>`<div style="font:400 ${s}px/1.1 Anton;color:${c};white-space:nowrap;text-shadow:0 8px 40px #000,0 3px 12px #000">${t}</div>`).join('')}</div>
<div style="position:absolute;right:${wb?80:46}px;top:${wb?76:42}px;font:400 76px/1 Anton;background:#f1ead8;color:#c0141f;padding:12px 26px 18px;transform:rotate(3deg);border:7px solid #c0141f">${st}</div>
<div style="position:absolute;left:${wb?94:70}px;bottom:${wb?44:20}px;font:400 34px Anton;color:${W};letter-spacing:1px">DARKNET <span style="color:${R}">FILES</span></div></div>`);
await q.waitForTimeout(350);fs.mkdirSync(`../${ep}/deliver`,{recursive:true});await q.screenshot({path:`../${ep}/deliver/${f}.png`})}
await b.close();
