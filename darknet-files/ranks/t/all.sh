# after Rank 1, each rank in order: wait for its whole voice, then build everything. bash t/all.sh r2 r3 ...
cd /home/user/AI/darknet-files/ranks
until grep -q ALLDONE r1/build/go.log 2>/dev/null;do sleep 5;done
for r in "$@";do mkdir -p $r/build
 until [ -s $r/vo/full.json ] && ! pgrep -f "voice.py $r " >/dev/null && { [ $r != r3 ] || [ -s r3/vo2.log ]; };do sleep 5;done
 { python3 t/caps.py $r;bash t/go.sh $r reel1 reel2 reel3 reel4 reel5 full;bash t/fit.sh $r;python3 t/upload.py $r;echo RANKDONE; } >> $r/build/go.log 2>&1
done
