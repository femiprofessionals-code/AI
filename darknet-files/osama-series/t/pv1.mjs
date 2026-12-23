// single previews: node pv1.mjs out name:shot ...
import {createRequire} from 'module';const {chromium}=createRequire('/')('playwright');
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});let j=0;
for(const a of process.argv.slice(3)){const [n,i,f=.86]=a.split(':');const r=n[0]=='r';const p=await b.newPage({viewport:r?{width:1080,height:1920}:{width:1920,height:1080}});await p.goto('file://'+process.cwd()+'/build/index.html');const M=await p.evaluate(x=>F.init(x),n);const s=M.shots[+i];await p.evaluate(t=>F.seek(t),s.t+(s.e-s.t)*f);await p.screenshot({path:`${process.argv[2]}${j++}.jpg`,type:'jpeg',quality:85});await p.close()}
await b.close();
