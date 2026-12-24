# everything after the plan: scenes, texts, shots, sound, join
cd /home/user/AI/darknet-files/ranks; r=$1; shift
for x in "$@";do python3 t/cut.py $r $x plan | grep -E "shots|MISSING" | cut -c1-80;python3 t/cut.py $r $x scenes && node t/ov.mjs $r/build/$x.ov.json && node t/scene.mjs $r/build/$x.scenes.json | wc -l;python3 t/cut.py $r $x shots 2>&1 | tail -1 | cut -c1-300 && python3 t/score.py $r $x && python3 t/cut.py $r $x join 2>&1 | tail -1 | cut -c1-300;done
echo ALLDONE
