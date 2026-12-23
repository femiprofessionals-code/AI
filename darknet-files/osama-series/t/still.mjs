// contact stills of bare scenes: node still.mjs scene[:l[:e[:json]]]...
import {createRequire} from 'module';const {chromium}=createRequire('/')('playwright');import fs from 'fs';
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log(e.message));
await p.goto('file://'+process.cwd()+'/build/index.html');await p.evaluate(()=>F.init('ch00'));fs.mkdirSync('../build/st',{recursive:true});
for(const a of process.argv.slice(2)){const [n,l=3,e=.6,...j]=a.split(':');await p.evaluate(([n,o,l,e])=>F.still(n,o,l,e),[n,j.length?JSON.parse(j.join(':')):{},+l,+e]);await p.screenshot({path:`../build/st/${n}.jpg`,type:'jpeg',quality:92})}
await b.close();
