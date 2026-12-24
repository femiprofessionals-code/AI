import json,urllib.request,urllib.parse,sys
for q in ['Nigeria street Christmas','Nigeria church service congregation','Jos Plateau Nigeria landscape','Maiduguri street','Khyber Pakhtunkhwa landscape mountains','Quetta Balochistan road mountains']:
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace=6,gsrlimit=12,prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=330,maxlag=5))
    try:r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'media-search/1.0'}),timeout=15))
    except Exception as e:print(q,e,getattr(e,'headers',{}).get('retry-after'));break
    for p in r.get('query',{}).get('pages',{}).values():
        i=p['imageinfo'][0];print(q[:8],'|',p['title'],'|',i['width'],i['height'],'|',i['extmetadata'].get('LicenseShortName',{}).get('value'),'|',i['thumburl'])
