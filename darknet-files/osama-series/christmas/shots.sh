# preview sheet: every shot at fraction FR
for k in 0 1 2 3;do node ../t/shot.mjs p $k 4 reel1 & done;wait
montage build/pv/reel1/*.jpg -resize 360x -tile 7x -geometry +4+4 build/sheet-$1.jpg
