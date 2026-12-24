# list Mixkit clips by tag page: python3 mk.py tag ...
import sys,re,json,time,urllib.request,html
H={'User-Agent':'Mozilla/5.0 media-search'}
try:D=json.load(open('build/mk.json'))
except:D={}
for tag in sys.argv[1:]:
    try:h=urllib.request.urlopen(urllib.request.Request('https://mixkit.co/free-stock-video/'+(tag.replace('?','/?') if '?' in tag else tag+'/'),headers=H),timeout=30).read().decode()
    except Exception as e:print('##',tag,e);continue
    L=[]
    for m in re.finditer(r'href="/free-stock-video/([a-z0-9-]+?)-(\d+)/"[^>]*>([^<]*)',h):
        if m[2] not in [x[0] for x in L]:L.append([m[2],m[1]])
    D[tag]=L;print('##',tag,len(L),'|',' ; '.join(f'{a} {b}' for a,b in L)[:2600]);time.sleep(.6)
json.dump(D,open('build/mk.json','w'))
