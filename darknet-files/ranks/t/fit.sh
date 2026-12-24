# keep a full video under the 500 MiB sending limit: fit.sh rN
cd /home/user/AI/darknet-files/ranks; F=$1/deliver/Full-Video.mp4; s=$(stat -c %s $F); [ $s -lt 495000000 ] && exit 0
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $F); b=$(python3 -c "print(int(470e6*8/$d/1000-256))")
ffmpeg -v error -y -i $F -c:v libx264 -preset faster -b:v ${b}k -maxrate 9M -bufsize 14M -pix_fmt yuv420p -c:a copy -movflags +faststart $1/build/fit.mp4 && mv $1/build/fit.mp4 $F && echo fitted $b
