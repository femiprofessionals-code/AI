# stand-in timings for chapters whose voice is not recorded yet (storyboard checks only)
import json,sys,os,glob
for e in sys.argv[1:]:
    D=json.load(open(f'{e}/script.json'));import re
    out={}
    for n,c in D.items():
        f=f'{e}/vo/{n}.w.json'
        if os.path.exists(f):out[n]=json.load(open(f));continue
        t=.2;S=[];W=[];si=0
        for p in c['paras']:
            for s in re.findall(r'.+?[.?!](?=\s|$)',p):
                a=t
                for w in s.split():
                    d=.12+.052*len(w);W.append([w,si,round(t,3),round(t+d,3)]);t+=d
                S.append([round(a,3),round(t,3)]);t+=.35;si+=1
        out[n]=dict(end=t,s=S,w=W,fake=1)
    os.makedirs(f'{e}/build',exist_ok=True);open(f'{e}/build/data.js','w').write('window.DATA='+json.dumps(out,ensure_ascii=False))
    print(e,'fake:',*[n for n in out if 'fake' in out[n]])
