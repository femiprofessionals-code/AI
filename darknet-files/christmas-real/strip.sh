i=$1; [ -s raw/$i.mp4 ] || curl -s -f -m 60 -A "Mozilla/5.0 media-search" -o raw/$i.mp4 https://assets.mixkit.co/videos/$i/$i-1080.mp4
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 raw/$i.mp4)
fs=""; n=0; for k in .05 .35 .65 .93;do t=$(python3 -c "print($d*$k)");ffmpeg -v error -y -ss $t -i raw/$i.mp4 -frames:v 1 -vf scale=230:130:force_original_aspect_ratio=increase,crop=230:130 build/st/${i}_$n.png;n=$((n+1));done
convert build/st/${i}_[0-3].png +append -gravity northwest -fill yellow -undercolor black -pointsize 15 -annotate +2+2 "$i ${d%????}" build/st/$i.jpg
