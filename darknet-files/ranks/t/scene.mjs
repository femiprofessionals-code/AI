// animated graphics to video. node t/scene.mjs jobs.json [still]   jobs: [{o,s,a,d,w,h}]
import {createRequire} from 'module';import fs from 'fs';import {spawn} from 'child_process';import {pathToFileURL} from 'url';
const {chromium}=createRequire(import.meta.url)('/opt/node22/lib/node_modules/playwright');
const J=JSON.parse(fs.readFileSync(process.argv[2])).filter(j=>process.argv[3]||!fs.existsSync(j.o)),still=process.argv[3];const b=await chromium.launch();let i=0;
async function work(){const p=await b.newPage();while(i<J.length){const j=J[i++];if(fs.existsSync(j.o))continue;await p.setViewportSize({width:j.w||1920,height:j.h||1080});await p.goto(pathToFileURL(process.cwd()+'/t/scene.html').href+'?a='+encodeURIComponent(JSON.stringify({...j.a,s:j.s})));await p.evaluate(()=>document.fonts.ready);await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load())));
 if(still){await p.evaluate(([t,d])=>go(t,d),[j.d*.85,j.d]);await p.screenshot({path:j.o+'.jpg',type:'jpeg',quality:85});continue}
 const n=Math.ceil(j.d*24),T=j.o+'.'+process.pid+'.part.mp4',f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','24','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-threads','1','-pix_fmt','yuv420p',T],{stdio:['pipe','inherit','inherit']});
 for(let k=0;k<n;k++){await p.evaluate(([t,d])=>go(t,d),[k/24,j.d]);const s=await p.screenshot({type:'jpeg',quality:93});if(!f.stdin.write(s))await new Promise(r=>f.stdin.once('drain',r))}
 f.stdin.end();await new Promise(r=>f.on('close',r));fs.renameSync(T,j.o);console.log(j.o,n)}}
await Promise.all([1,2,3,4].map(work));await b.close();
