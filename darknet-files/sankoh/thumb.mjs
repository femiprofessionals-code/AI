import {createRequire} from 'module';const {chromium}=createRequire('/')('playwright');
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+process.cwd()+'/build/index.html');await p.evaluate(()=>F.init('ch00'));await p.evaluate(()=>F.seek(3.2));
const stone=(await p.locator('canvas').screenshot({type:'png'})).toString('base64');void stone;
await p.evaluate(()=>{const c=document.querySelector('canvas');const u=c.toDataURL('image/png');const s=document.getElementById('st');s.innerHTML=`
<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 74% 42%,#8a1018 0,#3a060b 34%,#080304 68%)"></div>
<svg viewBox="0 0 200 230" style="position:absolute;right:-20px;top:50px;width:930px"><defs><linearGradient id=q x1=0 x2=1><stop offset=0 stop-color=#050507 /><stop offset=.72 stop-color=#0c0d12 /><stop offset=1 stop-color=#6a2028 /></linearGradient></defs><path fill=url(#q) stroke=#ff4650 stroke-opacity=.55 stroke-width=.7 d="M100 40c27 0 38 20 37 45-1 22-10 36-17 43v14c10 9 58 13 66 42 5 16 6 32 6 46H8c0-14 1-30 6-46 8-29 56-33 66-42v-14c-7-7-16-21-17-43-1-25 10-45 37-45z"/><path fill=#0a0b10 stroke=#ff4650 stroke-opacity=.55 stroke-width=.7 d="M58 66c-4-26 18-40 44-41 30-1 52 12 48 30-2 8-14 6-26 8-22 3-44 2-66 3z"/></svg>
<div style="position:absolute;inset:0;background:linear-gradient(90deg,#050304 8%,#050304aa 46%,transparent 66%),linear-gradient(transparent 62%,#050304 100%)"></div>
<img src="${u}" style="position:absolute;left:-330px;top:470px;width:1190px;mix-blend-mode:screen;filter:brightness(1.5) contrast(1.15);-webkit-mask-image:radial-gradient(ellipse 34% 50% at 50% 48%,#000 60%,transparent 100%)">
<svg viewBox="0 0 1920 1080" style="position:absolute;inset:0"><path d="M430 900 C640 1010 860 960 1010 860" fill=none stroke=#ff2f3a stroke-width=13 stroke-dasharray="30 16" stroke-linecap=round /><path d="M1010 850c-34-48-46-66-46-92a46 46 0 0 1 92 0c0 26-12 44-46 92z" fill=#ff2f3a /><circle cx=1010 cy=758 r=17 fill=#fff /></svg>
<div style="position:absolute;left:1075px;top:735px;font:400 76px Anton;text-shadow:0 4px 20px #000">LIBERIA</div>
<div style="position:absolute;left:70px;top:34px;font:400 238px/1.08 Anton;text-shadow:0 10px 50px #000"><div>BLOOD</div><div>DIAMONDS</div></div>
<div style="position:absolute;left:690px;top:34px;font:400 238px/1.08 Anton;color:#ffc93c;display:none"></div>
<div style="position:absolute;right:64px;bottom:52px;font:400 210px/1 Anton;color:#ffc93c;text-shadow:0 8px 44px #000">SANKOH</div>
<div style="position:absolute;right:64px;top:50px;background:#e01b28;font:400 70px/1 Anton;padding:16px 26px 20px">1991-2002</div>`});
await p.waitForTimeout(400);await p.screenshot({path:'deliver/Thumbnail.png'});await b.close();
