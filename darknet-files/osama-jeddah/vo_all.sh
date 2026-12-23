P="env OMP_NUM_THREADS=1 python3 vo.py"
$P ch04 ch06 reel1 & $P ch03 ch01 reel2 & $P ch00 ch05 reel3 & $P ch02 ch07 reel4 reel5 & wait
python3 align.py ch00 ch01 ch02 ch03 ch04 ch05 ch06 ch07 reel1 reel2 reel3 reel4 reel5 2>&1 | grep sent
