# mux.sh reel1 "Reel-1-The-Crane" : join picture and sound
ffmpeg -v error -y -i out/$1.v.mp4 -i out/$1.wav -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart deliver/$2.mp4 && echo $2 $(du -h deliver/$2.mp4|cut -f1)
