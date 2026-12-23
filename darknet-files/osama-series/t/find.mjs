// node ../t/find.mjs re [names...] : list chapter:shot where a matching photo is on screen, with its credit label
import {createRequire} from 'module';import fs from 'fs';const {chromium}=createRequire('/')('playwright');
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const re=new RegExp(process.argv[2]);
const N=process.argv.length>3?process.argv.slice(3):Object.keys(JSON.parse(fs.readFileSync('script.json')));
const p=await b.newPage({viewport:{width:640,height:360}});for(const n of N){await p.goto('file://'+process.cwd()+'/build/index.html');let M;try{M=await p.evaluate(x=>F.init(x),n)}catch(e){console.log('INIT FAIL',n,e.message.slice(0,200));continue}
for(let i=0;i<M.shots.length;i++){const s=M.shots[i];const r=await p.evaluate(t=>{F.seek(t);return[[...document.querySelectorAll('#ui img')].map(x=>x.src.split('/').pop()).join(','),document.querySelector('.lb')?.textContent]},s.t+(s.e-s.t)*.8);if(re.test(r[0]))console.log(n+':'+i,r.join(' | '))}}
await b.close();
