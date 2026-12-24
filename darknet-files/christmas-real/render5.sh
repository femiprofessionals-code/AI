cd "$(dirname "$0")"; mkdir -p out/seg5; N=$(python3 -c "from shots5 import END;print(round(END*24))")
for k in 0 1 2 3;do python3 cut5.py $((N*k/4)) $((N*(k+1)/4)) out/seg5/$k.mp4 2>/dev/null & done; wait
for k in 0 1 2 3;do echo "file 'seg5/$k.mp4'";done > out/list5.txt
ffmpeg -v error -y -f concat -safe 0 -i out/list5.txt -i out/mix5.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart deliver/They-Should-Be-Here-This-Christmas-v7.mp4; echo rendered
