# finish.sh EP Title : score where missing, join chapters, mux reels, write chapter times
cd $(dirname $0)/../$1; T=$2; mkdir -p deliver
ls vo/*.w.json | xargs -n1 basename | sed 's/.w.json//' | while read n;do [ -f out/$n.wav ] || echo $n;done | OMP_NUM_THREADS=1 xargs -r -P3 -I{} python3 ../t/score.py {}
C=$(ls vo/ch*.w.json | xargs -n1 basename | sed 's/.w.json//'); for c in $C;do [ -f out/$c.v.mp4 ] || { echo missing $c;exit 1; };done
for c in $C;do echo "file '$c.v.mp4'";done > out/v.txt
python3 - $C <<'P'
import json,sys,numpy as np
from scipy.io import wavfile
o=[];t=0;D=json.load(open('script.json'));L=[]
for c in sys.argv[1:]:
    n=json.load(open(f'build/{c}.meta.json'))['n'];sr,x=wavfile.read(f'out/{c}.wav');k=n*sr//24;L.append(f"{int(t//60):02d}:{int(t%60):02d} {'Cold open' if c=='ch00' else 'Chapter '+str(int(c[2:]))} - {D[c].get('title','')}");t+=n/24
    x=x[:k];o.append(np.concatenate([x,np.zeros((k-len(x),2),x.dtype)]))
wavfile.write('out/full.wav',sr,np.concatenate(o));open('out/chapters.txt','w').write('\n'.join(L)+'\n');print('\n'.join(L),t)
P
ffmpeg -nostats -v error -y -f concat -i out/v.txt -i out/full.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 224k -movflags +faststart "deliver/$T-Full-Video.mp4" && ls -la deliver
E=$(basename $PWD); i=0
for r in $(cd ..; python3 t/upload.py $E names);do i=$((i+1)); ffmpeg -nostats -v error -y -i out/reel$i.v.mp4 -i out/reel$i.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 224k -shortest -movflags +faststart deliver/Reel-$i-$r.mp4;done
(cd ..; python3 t/upload.py $E); for f in deliver/Thumbnail-?.png;do [ -f "$f" ] && ffmpeg -v error -y -i $f -vf scale=1280:-1:flags=lanczos -q:v 2 ${f%.png}.jpg;done; ls -la deliver
