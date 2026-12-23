P="env OMP_NUM_THREADS=1 python3 vo.py"
$P ch03 ch06 reel1 & $P ch07 ch04 reel2 reel5 & $P ch02 ch08 reel3 & $P ch01 ch00 ch05 reel4 & wait
python3 align.py ch00 ch01 ch02 ch03 ch04 ch05 ch06 ch07 ch08 reel1 reel2 reel3 reel4 reel5 2>&1 | grep sent
