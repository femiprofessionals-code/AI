# redo.sh EP name:shot... : redraw single shots of a finished chapter (bundle must be rebuilt first), re-encode it
cd $(dirname $0)/../$1; shift; python3 - "$@" <<'P'
import sys,json,os
for a in sys.argv[1:]:
    n,i=a.split(':');M=json.load(open(f'build/{n}.meta.json'));s=M['shots'][int(i)];k=0
    for f in range(max(0,int(s['t']*24)-1),min(M['n'],int(s['e']*24)+2)):
        p=f'build/fr/{n}/{f:05d}.jpg'
        if os.path.exists(p):os.remove(p);k+=1
    v=f'out/{n}.v.mp4';os.path.exists(v) and os.remove(v);print(a,k,'frames to redraw')
P
N=$(printf '%s\n' "$@" | cut -d: -f1 | sort -u); for k in 0 1 2 3;do node ../t/shot.mjs r $k 4 $N & done;wait; [ -n "$NOENC" ] || for n in $N;do bash ../t/enc.sh $(basename $PWD) $n;done
