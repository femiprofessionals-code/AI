import {createRequire} from 'module';const q=createRequire('/');const {chromium}=q('playwright');import fs from 'fs';
const [,,k,m,...only]=process.argv;const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:640,height:360}});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',c=>c.type()=='error'&&console.log(c.text().slice(0,300)));
fs.writeFileSync(`build/t${k}.html`,'<body><script src=test.js></script>');await p.goto('file://'+process.cwd()+`/build/t${k}.html`);
const N=(await p.evaluate(()=>N)).filter(n=>n!='map'&&(!only.length||only.includes(n)));fs.mkdirSync('build/sc',{recursive:true});
for(let i=+k;i<N.length;i+=+m){try{const t0=await p.evaluate(n=>go(n,1.6,.6,640,360),N[i]);const t=await p.evaluate(n=>go(n,1.7,.6,1280,720),N[i]);await p.evaluate(n=>go(n,1.7,.6,640,360),N[i]);await p.screenshot({path:`build/sc/${String(i).padStart(2,'0')}_${N[i]}.jpg`,type:'jpeg',quality:88});console.log(N[i],Math.round(t0),Math.round(t))}catch(e){console.log('FAIL',N[i],e.message.slice(0,200))}}
await b.close();
