// preview: node shot.mjs p k n name...   | render: node shot.mjs r k n name
import {createRequire} from 'module';const {chromium}=createRequire('/')('playwright');import fs from 'fs';
const [,,mode,k,n,...names]=process.argv;const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
for(const name of names){const reel=name[0]=='r';const p=await b.newPage({viewport:reel?{width:1080,height:1920}:{width:1920,height:1080}});p.on('pageerror',e=>console.log('ERR',name,e.message.slice(0,300)));
await p.goto('file://'+process.cwd()+'/build/index.html');let M;try{M=await p.evaluate(x=>F.init(x),name)}catch(e){console.log('INIT',name,e.message.slice(0,300));continue}
if(+k==0)fs.writeFileSync(`build/${name}.meta.json`,JSON.stringify(M));
const cdp=await p.context().newCDPSession(p);const snap=async(f,q)=>{const r=await cdp.send('Page.captureScreenshot',{format:'jpeg',quality:q,optimizeForSpeed:true});fs.writeFileSync(f,Buffer.from(r.data,'base64'))};
if(mode=='p'){const d=`build/pv/${name}`;fs.mkdirSync(d,{recursive:true});for(let i=+k;i<M.shots.length;i+=+n){const s=M.shots[i];await p.evaluate(t=>F.seek(t),s.t+(s.e-s.t)*(+process.env.FR||.86));await snap(`${d}/${String(i).padStart(2,'0')}.jpg`,80)}}
else{const d=`build/fr/${name}`;fs.mkdirSync(d,{recursive:true});for(let i=+k;i<Math.min(M.n,+(process.env.LIM||1e9));i+=+n){const f=`${d}/${String(i).padStart(5,'0')}.jpg`;if(fs.existsSync(f)&&fs.statSync(f).size>2000)continue;await p.evaluate(t=>F.seek(t),i/24);await snap(f,92)}}
await p.close()}
await b.close();
