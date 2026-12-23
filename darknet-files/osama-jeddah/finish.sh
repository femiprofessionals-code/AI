# Encode each chapter as soon as its frames are complete, then join picture and sound.
one(){ until [ "$(ls build/fr/$1 2>/dev/null|wc -l)" = "$(python3 -c "import json;print(json.load(open('build/$1.meta.json'))['n'])")" ];do sleep 5;done;sleep 3;bash enc.sh $1; }
export -f one
printf 'ch0%d\n' 0 1 2 3 4 5 6 7 | xargs -P2 -I{} bash -c 'one {}' || exit 1
printf "file 'ch0%d.v.mp4'\n" 0 1 2 3 4 5 6 7 > out/v.txt
python3 - <<'P'
import json,numpy as np
from scipy.io import wavfile
o=[]
for i in range(8):
    n=json.load(open(f'build/ch0{i}.meta.json'))['n'];sr,x=wavfile.read(f'out/ch0{i}.wav');L=n*sr//30
    x=x[:L];o.append(np.concatenate([x,np.zeros((L-len(x),2),x.dtype)]))
wavfile.write('out/full.wav',sr,np.concatenate(o))
P
ffmpeg -v error -y -f concat -i out/v.txt -i out/full.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart deliver/Young-Osama-Jeddah-Full-Video.mp4 && ls -la deliver && echo joined
