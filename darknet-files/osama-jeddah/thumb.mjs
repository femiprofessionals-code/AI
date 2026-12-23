import {createRequire} from 'module';const {chromium}=createRequire('/')('playwright');
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1280,height:720}});
await p.goto('file://'+process.cwd()+'/build/t0.html');await p.setContent('<body style="margin:0"></body>');await p.goto('file://'+process.cwd()+'/build/t0.html');
const u=await p.evaluate(()=>{go('mecca',2.2,.5,1920,1080,{a:[-1,2.4,17,5.2,9.0,-16,46],ex:1.75,slew:0});return document.querySelector('canvas').toDataURL('image/png')});
const q=await b.newPage({viewport:{width:1920,height:1080}});await q.goto('file://'+process.cwd()+'/build/index.html');await q.evaluate(()=>F.init('ch00'));
await q.evaluate(u=>{document.getElementById('st').innerHTML=`
<img src="${u}" style="position:absolute;left:0;top:0;width:1920px;filter:saturate(1.25) contrast(1.08)">
<div style="position:absolute;inset:0;background:linear-gradient(transparent 52%,#050304e8 92%)"></div>
<div style="position:absolute;right:0;top:0;width:930px;height:1080px;clip-path:polygon(170px 0,100% 0,100% 100%,0 100%);background:radial-gradient(ellipse at 62% 40%,#4a5058 0,#23272d 45%,#0a0b0e 85%)"></div>
<svg viewBox="0 0 200 230" style="position:absolute;right:-30px;top:20px;width:900px"><defs><linearGradient id=q x1=0 x2=1><stop offset=0 stop-color=#6a5a34 /><stop offset=.14 stop-color=#121317 /><stop offset=.8 stop-color=#0a0b0e /><stop offset=1 stop-color=#1a1c22 /></linearGradient></defs><path fill=url(#q) d="M100 38c26 0 36 19 35 44-1 23-9 37-16 44v14c10 9 56 13 66 42 5 16 6 32 6 50H9c0-18 1-34 6-50 10-29 56-33 66-42v-14c-7-7-15-21-16-44-1-25 9-44 35-44z"/></svg>
<svg viewBox="0 0 1920 1080" style="position:absolute;inset:0"><path d="M1160 0L990 1080" stroke=#ffc93c stroke-width=10 /></svg>
<div style="position:absolute;inset:0;background:linear-gradient(transparent 55%,#050304d0 100%)"></div>
<div style="position:absolute;left:60px;bottom:215px;font:400 262px/1.1 Anton;text-shadow:0 10px 44px #000,0 2px 10px #000;white-space:nowrap;letter-spacing:-.005em">BILLIONAIRE SON</div>
<div style="position:absolute;left:68px;bottom:60px;font:400 142px/1.1 Anton;color:#ffc93c;text-shadow:0 8px 40px #000,0 2px 8px #000;white-space:nowrap">HE CHOSE MURDER</div>
<div class=stamp style="left:1530px;top:165px;font-size:92px;transform:translate(-50%,-50%) rotate(-7deg)">FILE 02 - JEDDAH</div>`},u);
await q.waitForTimeout(400);await q.screenshot({path:'deliver/Thumbnail.png'});await b.close();
