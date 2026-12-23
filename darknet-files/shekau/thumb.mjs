import {createRequire} from 'module';import fs from 'fs';const {chromium}=createRequire('/')('playwright');
const b=await chromium.launch();const q=await b.newPage({viewport:{width:1920,height:1080}});await q.goto('file://'+process.cwd()+'/build/index.html');
const P=JSON.parse(fs.readFileSync('build/ng2.json')).st.find(s=>s[0]=='Borno')[1][0];const d='M'+P.map(p=>[(p[0]-11.4)*395+640,(13.85-p[1])*340+20].map(v=>v.toFixed(0)).join(' ')).join('L')+'Z';
const face=`<div style="position:absolute;right:0;top:-90px;width:1060px;height:1270px;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 26%)"><img src="../img/shekau.jpg" style="width:1060px;height:1236px;object-fit:cover;filter:contrast(1.18) brightness(1.08) saturate(.75)"><div style="position:absolute;inset:0;background:radial-gradient(ellipse 47% 56% at 51% 52%,transparent 62%,#07060ae0 100%)"></div></div>`;
const sil=`<svg viewBox="0 0 200 230" style="position:absolute;right:-20px;top:40px;width:960px"><defs><linearGradient id=q x1=0 x2=1><stop offset=0 stop-color=#8a1f24 /><stop offset=.16 stop-color=#1b0c0f /><stop offset=.8 stop-color=#0c0a0d /><stop offset=1 stop-color=#3a1216 /></linearGradient></defs><path fill=url(#q) stroke=#c8323a stroke-width=1 d="M100 38c26 0 36 19 35 44-1 23-9 37-16 44v14c10 9 56 13 66 42 5 16 6 32 6 50H9c0-18 1-34 6-50 10-29 56-33 66-42v-14c-7-7-15-21-16-44-1-25 9-44 35-44z"/></svg>`;
for(const [f,im,L,y,cr] of [['Thumbnail',face,['SHEKAU','THE CAMERA','WEAPON'],'2009-2021','Video still, via US Rewards for Justice'],['Thumbnail-Backup-Silhouette',sil,['SHEKAU','THE CAMERA','WEAPON'],'2009-2021',''],['Thumbnail-Test-B',face,['SHEKAU','EVEN ISIS','REJECTED HIM'],'2021','Video still, via US Rewards for Justice']]){
const z=L[2].length>8?[300,228,186]:[306,205,306],c=['#fff','#ffc93c','#ff2f38'];
await q.evaluate(h=>{document.body.innerHTML=h},`<div style="position:absolute;inset:0;overflow:hidden;background:radial-gradient(ellipse at 70% 45%,#3d0d12 0,#12070a 55%,#070508 90%)">
<svg viewBox="0 0 1920 1080" style="position:absolute;inset:0;opacity:.5"><path d="${d}" fill=none stroke=#ffc93c stroke-width=5 /></svg>${im}
<svg viewBox="0 0 1920 1080" style="position:absolute;inset:0;opacity:.5;${im==face?'-webkit-mask-image:radial-gradient(ellipse 480px 640px at 1430px 560px,transparent 90%,#000 100%)':'display:none'}"><path d="${d}" fill=none stroke=#ffc93c stroke-width=4 /></svg>
<div style="position:absolute;inset:0;background:linear-gradient(90deg,#070508 22%,#070508b0 45%,transparent 62%)"></div>
<div style="position:absolute;left:62px;top:26px">${L.map((x,i)=>`<div style="font:400 ${z[i]}px/1.13 Anton;color:${c[i]};white-space:nowrap;text-shadow:0 8px 40px #000,0 2px 10px #000">${x}</div>`).join('')}</div>
<div style="position:absolute;right:50px;top:44px;font:400 74px/1 Anton;background:#f1ead8;color:#c0141f;padding:12px 26px 16px;transform:rotate(3deg);border:6px solid #c0141f">${y}</div>
<div style="position:absolute;left:70px;bottom:26px;font:700 26px Inter;color:#d8d4ca">${cr}</div></div>`);
await q.waitForTimeout(500);fs.writeFileSync(`deliver/${f}.png`,await q.screenshot())}
await b.close();
