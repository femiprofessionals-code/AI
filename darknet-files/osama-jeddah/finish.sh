# Runs after render.sh: encode every part, join, then mux the scores.
while pgrep -f "shot.mjs r . 4" >/dev/null || pgrep -f "score.py" >/dev/null;do sleep 5;done
mkdir -p out deliver
A="ch00 ch01 ch02 ch03 ch04 ch05 ch06 ch07 reel1 reel2 reel3 reel4 reel5"
echo $A | tr ' ' '\n' | xargs -P2 -n1 bash enc.sh || exit 1
ls out build/*.wav out/*.wav 2>/dev/null
echo encoded
