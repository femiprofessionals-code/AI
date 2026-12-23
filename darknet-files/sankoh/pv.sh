# preview chapters: one frame per shot, tiled
for n in "$@";do rm -rf build/pv/$n;done
for k in 0 1 2 3;do node shot.mjs p $k 4 "$@" & done;wait
for n in "$@";do if [ ${n:0:1} = r ];then V="scale=270:-1,tile=6x2:padding=6";else V="scale=480:-1,tile=5x7:padding=4";fi;ffmpeg -v error -y -pattern_type glob -i "build/pv/$n/*.jpg" -vf "$V" -frames:v 1 build/pv_$n.jpg;done
