// node t/thumbs.mjs r3 r4 ...   real 1280x720 thumbnails for ranks 3-7: one lit scene, three words
import {createRequire} from 'module';import fs from 'fs';import {pathToFileURL} from 'url';const {chromium}=createRequire(import.meta.url)('/opt/node22/lib/node_modules/playwright');
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1280,height:720}});const U=pathToFileURL(process.cwd()+'/t/scene.html').href;
async function base(s,a,t,d){await p.setViewportSize({width:1920,height:1080});await p.goto(U+'?a='+encodeURIComponent(JSON.stringify({...a,s})));await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load())));await p.evaluate(([t,d])=>go(t,d),[t,d]);return 'data:image/jpeg;base64,'+(await p.screenshot({type:'jpeg',quality:95})).toString('base64')}
const css=`<style>@font-face{font-family:Os;src:url(oswald-600.woff2)}@font-face{font-family:Os;src:local("Inter ExtraBold"),local("Inter Bold");unicode-range:U+20A6}*{margin:0;box-sizing:border-box}body{background:#0b0908;width:1280px;height:720px;overflow:hidden;font-family:Os;color:#fff}</style>`;
const W=(t,s,c)=>`<div style="font-size:${s}px;${c?'color:'+c:''}">${t}</div>`,Y='#ffd23c',R=(t,s)=>`<div style="font-size:${s}px;background:#e02a20;padding:0 24px 12px;margin-top:14px;width:max-content;text-shadow:none">${t}</div>`;
const page=(img,css2,txt,side='l')=>css+`<img src="${img}" style="position:absolute;${css2}"><div style="position:absolute;inset:0;background:linear-gradient(${side=='l'?90:270}deg,#080a0dee 22%,#080a0d88 52%,transparent 76%)"></div><div style="position:absolute;${side=='l'?'left':'right'}:52px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;line-height:1.03;text-shadow:0 6px 30px #000,0 0 5px #000">${txt}</div>`;
const J={
r3:async()=>[page(await base('court',{},1,4),'left:60px;top:-60px;width:1500px;filter:brightness(1.5)',W('CLEARED',190)+W('IN',110,Y)+R('LONDON',178)),
 page(await base('map',{f:[2,30,2.2],g:[2,30,2.6],h:['Nigeria','United Kingdom'],p:[['London',-.1,51.5,1.4],['Abuja',7.4,9,1.4]],d:2},3.5,4),'left:160px;top:-70px;width:1480px;filter:brightness(1.5)',W('ACQUITTED',164)+W('ASSETS',150,Y)+R('GONE?',178))],
r4:async()=>[page(await base('frame',{t:'',z:1.3},2.5,6),'left:300px;top:-60px;width:1420px;filter:brightness(1.45)',W('EMPTY',182)+W('FRAMES',176)+R('$500M',196)),
 page(await base('frame',{t:'',n:2},2.5,6),'left:210px;top:-60px;width:1420px;filter:brightness(1.4)',W('13',290,Y)+W('STOLEN',150)+R('NONE BACK',140))],
r5:async()=>[page(await base('balcony',{mark:1},4,6),'left:180px;top:-60px;width:1440px;filter:brightness(1.5)',W('21 YEARS',178,Y)+W('ONE',160)+R('BALCONY',164)),
 page(await base('above',{z:2.2},5.6,6),'left:330px;top:-30px;width:1400px;filter:brightness(1.3)',W('$25M',230,Y)+W('MAN',160)+R('FOUND',184))],
r6:async()=>[page(await base('holes',{t:' '},4,6),'left:230px;top:-60px;width:1560px;filter:brightness(1.6)',W('OLD MEN',176)+W('£14M',216,Y)+R('VAULT',180)),
 page(await base('boxes',{v:73,h:1},5.6,6),'left:0;top:0;width:1420px;filter:brightness(1.35)',W('00:21',200,Y)+W('ALARM',178)+R('IGNORED!',164))],
r7:async()=>[page(await base('bank',{name:'OCEANIC',q:9},3,6),'left:230px;top:-40px;width:1380px;filter:brightness(1.5)',W('₦191BN',196,Y)+W('BACK',170)+R('6 MONTHS',156)),
 page(await base('tiles',{v:94,t:' '},5.9,6),'left:210px;top:110px;width:1300px;filter:brightness(1.35)',W('94',290,Y)+W('PROPERTIES',128)+R('GONE',180))]};
for(const r of process.argv.slice(2)){fs.mkdirSync(r+'/deliver',{recursive:true});const H=await J[r]();await p.setViewportSize({width:1280,height:720});await p.goto(U);let i=0;for(const h of H){await p.setContent(h);await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load())));await p.waitForTimeout(150);await p.screenshot({path:`${r}/deliver/Thumbnail-${'AB'[i++]}.jpg`,type:'jpeg',quality:93})}}
await b.close();
