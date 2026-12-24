# licence-check then download Commons pictures at a polite pace: python3 t/pic.py list.txt   lines: short-name<TAB>File name
import sys,os,re,json,time,html,hashlib,urllib.request,urllib.parse as U
G=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'media-search/1.0'}),timeout=60).read()
P='img/credits.json';C=json.load(open(P)) if os.path.exists(P) else {}
def get(u):
    for w in (60,120,240,400):
        try:return G(u)
        except Exception as e:
            print('   ',e,flush=True)
            if '404' in str(e) or '400' in str(e):return None
            time.sleep(w)
for l in open(sys.argv[1]):
    k,_,f=l.strip().partition('\t')
    if not f or k in C:continue
    f=f.replace(' ','_');q=f'build/wf/{k}.html'
    if not os.path.exists(q):
        h=get('https://commons.wikimedia.org/wiki/File:'+U.quote(f))
        if not h:print('no page',k,flush=True);continue
        open(q,'wb').write(h);time.sleep(10)
    h=open(q).read().replace('&#95;','_');tx=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).strip()
    lic=[tx(x) for x in re.findall(r'class="licensetpl_short"[^>]*>(.*?)</span>',h,re.S)];au=re.search(r'id="fileinfotpl_aut".*?</td>\s*<td[^>]*>(.*?)</td>',h,re.S);au=tx(au[1])[:90] if au else ''
    ok=any(re.search(r'public domain|CC0|CC BY|No restrictions|PD|GFDL|Attribution|KOGL',x,re.I) for x in lic)
    print(k,lic,au,'OK' if ok else 'NOT CLEAR',flush=True)
    if not ok:continue
    m=hashlib.md5(f.encode()).hexdigest();d=None
    for z in (1920,1280,960):  # the standard preview sizes Wikimedia asks tools to use
        d=get(f'https://upload.wikimedia.org/wikipedia/commons/thumb/{m[0]}/{m[:2]}/{U.quote(f)}/{z}px-{U.quote(f)}')
        if d:break
        time.sleep(12)
    if d:
        e=f.rsplit('.',1)[1].lower();o=f'img/{k}.src.{e}';open(o,'wb').write(d);os.system(f"convert '{o}' -auto-orient -resize '2880x2880>' -quality 90 img/{k}.jpg && rm -f '{o}'")
        C[k]=dict(file=f,lic=lic[0],author=au);json.dump(C,open(P,'w'),indent=1,ensure_ascii=False)
    time.sleep(12)
print('PICS DONE',flush=True)
