import {createRequire} from 'module';import fs from 'fs';import {execSync} from 'child_process';
const {chromium}=createRequire(import.meta.url)('/opt/node22/lib/node_modules/playwright');
execSync('python3 cut.py plate 50.0 build/plate.png');
const b64=f=>fs.readFileSync(f).toString('base64');
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.setContent(`<style>@font-face{font-family:Oswald;src:url(data:font/woff2;base64,${b64('oswald-600.woff2')})}*{margin:0}body{width:1080px;height:1920px;background:url(data:image/png;base64,${b64('build/plate.png')});color:#f4efe6;text-align:center;position:relative;font-family:Inter}
div{position:absolute;left:60px;right:60px;text-shadow:0 3px 20px #000c,0 0 4px #0008}</style>
<div style="top:330px;font:600 148px/1.08 Oswald">They should<br>be here this<br>Christmas</div><div style="top:1330px;font-weight:600;font-size:50px">Should we make a one-hour memorial?</div><div style="top:1394px;font:600 118px/1.15 Oswald;letter-spacing:3px">DARKNET <span style="color:#e0332b">FILES</span></div>`);
await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'deliver/Cover.jpg',type:'jpeg',quality:94});await b.close();
