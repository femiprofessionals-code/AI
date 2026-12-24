# confirm on each chosen clip's own page that it carries the free licence
import json,sys,time,urllib.request
N={a:b for L in json.load(open('build/mk.json')).values() for a,b in L}
import re
import glob
for t in [l for f in glob.glob('build/mk*.log') for l in open(f)]:N.update({a:b for a,b in re.findall(r'(\d+) ([a-z0-9-]+-[a-z0-9-]+)',t)})
F=json.load(open('build/lic.json'))
er='?'
for i in sys.argv[1:]:
    if i in F:print(i,F[i],N[i]);continue
    for k in range(2):
        try:
            h=urllib.request.urlopen(urllib.request.Request(f'https://mixkit.co/free-stock-video/{N[i]}-{i}/',headers={'User-Agent':'Mozilla/5.0 media-search'}),timeout=8).read().decode();F[i]='no' if 'Restricted License' in h else 'free';break
        except Exception as e:F.pop(i,0);er=e;time.sleep(2)
    print(i,F.get(i) or er,N[i]);time.sleep(.6)
json.dump(F,open('build/lic.json','w'))
