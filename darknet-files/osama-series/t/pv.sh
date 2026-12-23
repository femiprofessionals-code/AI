# t/pv.sh ep names... : one frame per shot, tiled
cd $1;shift
for n in "$@";do rm -rf build/pv/$n;done
for k in 0 1 2 3;do node ../t/shot.mjs p $k 4 "$@" & done;wait
for n in "$@";do if [ ${n:0:1} = r ];then V="scale=240:-1,tile=8x2:padding=6";else V="scale=480:-1,tile=4x5:padding=4";fi;ffmpeg -v error -y -pattern_type glob -i "build/pv/$n/*.jpg" -vf "$V" -frames:v 1 build/pv_$n.jpg;done
