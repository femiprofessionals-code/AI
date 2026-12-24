# join the parts and lay the finished sound under them
cd "$(dirname "$0")"
for k in 0 1 2 3;do echo "file 'seg/$k.mp4'";done > out/list.txt
ffmpeg -v error -y -f concat -safe 0 -i out/list.txt -i out/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart deliver/They-Should-Be-Here-This-Christmas-v3.mp4
cp upload.txt deliver/Upload-Text.txt
