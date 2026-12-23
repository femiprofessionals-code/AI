for k in 0 1 2 3;do node shot.mjs r $k 4 reel1 reel2 reel3 reel4 reel5 ch00 ch01 ch02 ch03 ch04 ch05 ch06 ch07 ch08 ch09 > build/r$k.log 2>&1 & done;wait;echo done
