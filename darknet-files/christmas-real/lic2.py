# keep only clips whose page shows the free (commercial use) licence
import json,re,urllib.request,time
from concurrent.futures import ThreadPoolExecutor
D=json.load(open('build/mk.json'));N={a:b for L in D.values() for a,b in L}
bad=re.compile('3d|2d|animation|gamer|witch|zombie|yoga|dog|cat-|phone|laptop|motherboard|makeup|fashion|model|football|basket|ski|cake|donut|vr|robot|office|business|santa|tarot|ritual|chipset|elephant|zebra|baking|cookie|dance|dancing|concert|dj|wine|autumn-table|pumpkin|pizza|burger')
try:F=json.load(open('build/lic.json'))
except:F={}
good=re.compile('sunrise|sunset|dawn|silhouet|cloud|sun-|star|candle|door|family|father|mother-|soldier|flower|savann|light|prayer|praying|window|worker|construction|toy|child|sea|fire|hand-|rain')
T=[i for i in N if i not in F and not bad.search(N[i]) and good.search(N[i])]
def f(i):
    try:h=urllib.request.urlopen(urllib.request.Request(f'https://mixkit.co/free-stock-video/{N[i]}-{i}/',headers={'User-Agent':'Mozilla/5.0 media-search'}),timeout=20).read().decode();return i,('no' if 'Restricted License' in h else 'free')
    except Exception as e:
        time.sleep(2);return i,None
t=time.time();print(len(T))
with ThreadPoolExecutor(3) as X:
    for i,r in X.map(f,T[:330]):
        if r:F[i]=r
json.dump(F,open('build/lic.json','w'));print(time.time()-t,len(F));print(' ; '.join(f'{i} {N[i]}' for i in F if F[i]=='free' and i in T))
