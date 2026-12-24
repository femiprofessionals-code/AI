# one zip per rank: long video, reels, thumbnails, subtitles, upload text, under the 400 MiB zip limit. pack.sh r2 Rank2-Arup-Deepfake
cd /home/user/AI/darknet-files/ranks; set -e; r=$1; N=$2; D=$r/deliver; M=417000000
S(){ du -cb $D/Full-Video.mp4 $D/Reel-?.mp4 $D/*.jpg $D/*.srt $D/*.md | tail -1 | cut -f1; }
if [ $(S) -gt $M ] && [ ! -d $r/build/fullq ];then mkdir -p $r/build/fullq; for k in 1 2 3 4 5;do mv $D/Reel-$k.mp4 $r/build/fullq/; ffmpeg -v error -y -i $r/build/fullq/Reel-$k.mp4 -c:v libx264 -preset medium -crf 23 -maxrate 3M -bufsize 5M -pix_fmt yuv420p -c:a copy -movflags +faststart $D/Reel-$k.mp4;done;fi
if [ $(S) -gt $M ];then o=$(( $(S) - $(stat -c %s $D/Full-Video.mp4) )); d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $D/Full-Video.mp4); b=$(python3 -c "print(int((409e6-$o)*8/$d/1000-262))")
 ffmpeg -v error -y -i $([ -s $r/build/master.mp4 ] && echo $r/build/master.mp4 || echo $D/Full-Video.mp4) -c:v libx264 -preset veryfast -b:v ${b}k -maxrate 8M -bufsize 12M -pix_fmt yuv420p -c:a copy -movflags +faststart $r/build/fit.mp4; mv -f $r/build/fit.mp4 $D/Full-Video.mp4; echo refitted ${b}k; fi
rm -rf $r/build/pack; mkdir -p $r/build/pack/$N/Reels; P=$r/build/pack/$N
ln $D/Full-Video.mp4 $P/$N-Full-Video.mp4; for k in 1 2 3 4 5;do ln $D/Reel-$k.mp4 $P/Reels/$N-Reel-$k.mp4;done; ln $D/Thumbnail-A.jpg $D/Thumbnail-B.jpg $D/Captions.srt $D/Upload-text.md $P/
mkdir -p zips; rm -f zips/$N.zip; (cd $r/build/pack && zip -q -0 -r ../../../zips/$N.zip $N); python3 -c "import zipfile;z=zipfile.ZipFile('zips/$N.zip');assert z.testzip() is None;print(*[i.filename for i in z.infolist()],sep='\n')"; ls -l zips/$N.zip
