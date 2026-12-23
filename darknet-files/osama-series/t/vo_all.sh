# all episodes: 4 workers over a shared queue (longest first)
for e in ep3 ep4 ep5 ep6 bonus;do for n in $(python3 -c "import json;print(*json.load(open('$e/script.json')))");do [ -f $e/vo/$n.wav ]||echo "$e $n";done;done | sort -k2 | xargs -P4 -L1 bash -c 'cd $0 && OMP_NUM_THREADS=1 python3 ../t/vo.py $1'
