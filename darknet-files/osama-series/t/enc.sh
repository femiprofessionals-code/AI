# enc.sh EP name [crf] : encode finished frames (refuses if any frame is missing), then drop the frames
cd $(dirname $0)/../$1; n=$2; want=$(python3 -c "import json;print(json.load(open('build/$n.meta.json'))['n'])"); have=$(ls build/fr/$n 2>/dev/null| wc -l)
[ -f out/$n.v.mp4 ] && { echo $n already encoded; exit 0; }
[ "$have" = "$want" ] || { echo "$n frames $have/$want"; exit 1; }
nice -n 3 ffmpeg -nostats -v error -y -framerate 24 -i build/fr/$n/%05d.jpg -vf "noise=alls=2:allf=t,format=yuv420p" -c:v libx264 -preset faster -crf ${CRF:-20} -maxrate 7M -bufsize 14M -g 48 -threads 2 -color_primaries bt709 -color_trc bt709 -colorspace bt709 out/$n.tmp.mp4 && [ "$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 out/$n.tmp.mp4)" = "$want" ] && mv out/$n.tmp.mp4 out/$n.v.mp4 && echo $1 $n ok $(du -h out/$n.v.mp4|cut -f1)
