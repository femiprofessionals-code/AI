while pgrep -f "shot.mjs r . 4" >/dev/null;do sleep 5;done
python3 score.py reel2
(for i in 0 1 2 3 4 5 6 7 8 9;do echo ch0$i;done;for r in 1 2 3 4 5;do echo reel$r;done)| xargs -P2 -n1 bash enc.sh
echo finished
