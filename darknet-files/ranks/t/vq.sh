# record every rank's narration one after another at low priority
while pgrep -f "voice.py r2" >/dev/null;do sleep 5;done
for r in "$@";do nice -n 15 python3 t/voice.py $r reel1 reel2 reel3 reel4 reel5 full > $r/vo.log 2>&1;done
