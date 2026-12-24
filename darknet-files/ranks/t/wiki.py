# list the images on Wikipedia article pages, one polite request at a time: python3 t/wiki.py Title...
import os,sys,re,time,html,urllib.request,urllib.parse as U
for t in sys.argv[1:]:
    f='build/wk/'+t+'.html'
    try:
     if os.path.exists(f):h=open(f).read()
     else:
      h=urllib.request.urlopen(urllib.request.Request('https://en.wikipedia.org/wiki/'+U.quote(t),headers={'User-Agent':'media-search/1.0'}),timeout=30).read().decode();open(f,'w').write(h);time.sleep(20)
    except Exception as e:print('##',t,e,flush=True);time.sleep(60);continue
    L=[]
    for m in re.finditer(r'//upload.wikimedia.org/wikipedia/(commons|en)/(?:thumb/)?(\w/\w\w)/([^"/ ]+)',h):
        x=(U.unquote(html.unescape(m[3])),m[1])
        if x not in L and not x[0].endswith(('.svg','.svg.png')):L.append(x)
    print('##',t,flush=True);[print('  ',*x,flush=True) for x in L]
