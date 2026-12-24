# polite Commons search, one request at a time, waits when told to: python3 find.py < queries.txt  (lines: video|image: query)
import time,sys,json,urllib.request,urllib.parse,urllib.error,re
D={}
for ln in sys.stdin:
    k,q=ln.strip().split(': ')
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',generator='search',gsrsearch=f'filetype:{"video" if k=="video" else "bitmap"} {q}',gsrnamespace=6,gsrlimit=30,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=330,iiextmetadatafilter='LicenseShortName|Artist'))
    d={}
    for t in range(6):
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'media-search/1.0'}),timeout=40))
            if 'error' in d:time.sleep(15);continue
            break
        except urllib.error.HTTPError as e:time.sleep(int(e.headers.get('retry-after') or 30)+3)
        except Exception:time.sleep(10)
    o=[]
    for p in sorted(d.get('query',{}).get('pages',{}).values(),key=lambda p:p['index']):
        i=p['imageinfo'][0];m=i.get('extmetadata',{});o.append(dict(t=p['title'][5:],w=i['width'],h=i['height'],d=round(i.get('duration',0)),l=m.get('LicenseShortName',{}).get('value'),a=re.sub('<[^>]+>','',m.get('Artist',{}).get('value','')).strip()[:40],u=i['url'],th=i.get('thumburl')))
    D[ln.strip()]=o;json.dump(D,open('build/find.json','w'));print('##',ln.strip(),len(o),flush=True);time.sleep(5)
