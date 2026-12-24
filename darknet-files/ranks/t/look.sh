# look.sh rN : contact sheets of the finished rank -> build/k.jpg (long video) build/ab.jpg (reels)
cd /home/user/AI/darknet-files/ranks; r=$1; tail -4 $r/build/go.log | cut -c1-160; grep -E "MISSING \['|too short clips \['|Traceback" $r/build/go.log; ls -l $r/deliver | awk '{print $5,$9}'; ffprobe -v error -show_entries format=duration -of csv=p=0 $r/deliver/Full-Video.mp4
rm -f build/st/k*.jpg
python3 - $r <<'P'
import json,subprocess,sys,concurrent.futures as c
r=sys.argv[1];S=json.load(open(r+'/build/full.shots.json'));N=88
def f(i):
    s=S[int((i+.5)*len(S)/N)];subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{(s[0]+.8*(s[1]-s[0]))/24:.2f}','-i',r+'/deliver/Full-Video.mp4','-frames:v','1','-vf','scale=240:-2',f'build/st/k{i:03d}.jpg'])
list(c.ThreadPoolExecutor(3).map(f,range(N)))
P
montage build/st/k0??.jpg -tile 8x -geometry +2+2 build/k.jpg
for k in 1 2 3 4 5;do bash t/sheet.sh $r/deliver/Reel-$k.mp4 build/rr$k.jpg 10 10 170 & done; wait; convert build/rr?.jpg -append build/ab.jpg
