// maps.mjs [regex] : list "part:shot" of map shots whose settings match (run from an episode folder)
import {createRequire} from 'module';const {chromium}=createRequire('/')('playwright');import fs from 'fs';
const b=await chromium.launch({args:["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]});const p=await b.newPage();await p.goto('file://'+process.cwd()+'/build/index.html');
const N=fs.readdirSync('vo').filter(x=>x.endsWith('.w.json')).map(x=>x.slice(0,-7));const out=[];
for(const n of N){const r=await p.evaluate(async n=>{await F.init(n);return F.maps?F.maps():null},n);if(r)out.push(...r.map(i=>n+':'+i));}
console.log(out.join(' '));await b.close();
