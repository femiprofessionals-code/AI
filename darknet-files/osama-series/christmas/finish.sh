# encode the finished frames with the sound
F=deliver/They-Should-Be-Here-This-Christmas.mp4
ffmpeg -nostats -v error -y -framerate 24 -i build/fr/reel1/%05d.jpg -i out/reel1.wav -vf "noise=alls=2:allf=t,format=yuv420p" -c:v libx264 -preset faster -crf 18 -maxrate 12M -bufsize 24M -g 48 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 224k -shortest -movflags +faststart $F
