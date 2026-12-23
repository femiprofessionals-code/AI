# enc.sh name : encode finished frames (refuses if any frame is missing)
n=$1; want=$(python3 -c "import json;print(json.load(open('build/$n.meta.json'))['n'])"); have=$(ls build/fr/$n | wc -l)
[ "$have" = "$want" ] || { echo "$n frames $have/$want"; exit 1; }
[ -f out/$n.v.mp4 ] && { echo $n already encoded; exit 0; }
nice -n 3 ffmpeg -v error -y -framerate 30 -i build/fr/$n/%05d.jpg -vf "noise=alls=3:allf=t,format=yuv420p" -c:v libx264 -preset faster -crf ${2:-19} -maxrate 9M -bufsize 18M -g 60 -threads 2 -color_primaries bt709 -color_trc bt709 -colorspace bt709 out/$n.tmp.mp4 && mv out/$n.tmp.mp4 out/$n.v.mp4 && echo $n ok $(du -h out/$n.v.mp4|cut -f1)
