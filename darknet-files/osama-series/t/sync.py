import subprocess,json,re
from pocketsphinx import Decoder,Config
import glob
F=glob.glob('deliver/*Full-Video.mp4')[0];off=0
for n in sorted(x[3:7] for x in glob.glob('vo/ch*.wav')):
    M=json.load(open(f'build/{n}.meta.json'));W=json.load(open(f'vo/{n}.w.json'))
    ok=[i for i in range(len(W['s'])) if 5<=sum(w[1]==i for w in W['w'])<=14 and not any(ch.isdigit() for w in W['w'] if w[1]==i for ch in w[0])]
    for si in (ok[1],ok[len(ok)//2],ok[-1]):
        a,b=W['s'][si];ws=[w for w in W['w'] if w[1]==si];t0=off+M['pre']+a-.15
        raw=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-t',str(b-a+.4),'-i',F,'-vn','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
        d=Decoder(Config(samprate=16000,loglevel='FATAL'));t=' '.join(re.sub(r"[^a-z' ]",'',w[0].lower().replace('-',' ')) for w in ws)
        try:
            d.set_align_text(t);d.start_utt();d.process_raw(raw,full_utt=True);d.end_utt()
            g=[s.start_frame/100+a-.15 for s in d.seg() if s.word[0] not in '<([']
            print(n,round(t0),'worst offset',max(abs(x-w[2]) for x,w in zip(g,ws)).__round__(2),'|',t[:60])
        except Exception as e:print(n,round(t0),'skipped, word not in checker dictionary |',t[:50])
    off+=M['n']/24
