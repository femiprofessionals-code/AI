# licence-check then download each clip at a polite pace: bash t/get.sh id...   (run from ranks/)
cd /home/user/AI/darknet-files/christmas-real
for i in "$@";do
 python3 lic3.py $i >> ../ranks/build/lic.log 2>&1
 python3 - $i <<'P' && [ ! -s raw/$i.mp4 ] && curl -s -f -m 90 -A "Mozilla/5.0 media-search" -o raw/$i.mp4 https://assets.mixkit.co/videos/$i/$i-1080.mp4
import json,sys;sys.exit(json.load(open('build/lic.json')).get(sys.argv[1])!='free')
P
 [ -s raw/$i.mp4 ] && bash strip.sh $i
 sleep 14
done; echo done >> ../ranks/build/lic.log
