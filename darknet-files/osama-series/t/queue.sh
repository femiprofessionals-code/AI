# queue.sh ep... : photos -> bundle -> draw -> encode, one episode after another (encoding overlaps the next render)
cd $(dirname $0)/..
for e in "$@";do [ -f build/hold ] && { echo held; exit; }; python3 -I t/img.py; bash t/build.sh $e; date; bash t/render.sh $e
(for f in $e/vo/*.w.json;do basename $f .w.json;done | xargs -P1 -I{} bash t/enc.sh $e {} 22; echo $e encoded) & done;wait;echo QUEUEDONE
