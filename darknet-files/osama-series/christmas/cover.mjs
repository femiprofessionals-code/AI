// cover image, 1080x1920
import {createRequire} from 'module';const {chromium}=createRequire('/')('playwright');
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+process.cwd()+'/build/index.html');await p.evaluate(()=>F.init('reel1'));await p.evaluate(()=>F.seek(1.5));
await p.evaluate(()=>{const u=document.getElementById('ui');u.querySelectorAll('.ty,.cp,.fx').forEach(e=>e.remove());u.insertAdjacentHTML('beforeend',`<div class=ty style="top:235px;font-size:196px">THEY SHOULD</div><div class=ty style="top:452px;font-size:262px"><em>BE HERE</em></div><div class=ty style="top:1440px;font-size:112px">THIS CHRISTMAS</div>`)});
await p.screenshot({path:'deliver/Cover.jpg',type:'jpeg',quality:93});await b.close();
