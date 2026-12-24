import json,re
class Fix:
    def __init__(z,r):z.r=r;z.D=json.load(open(f'{r}/src.json'));z.n=0
    def t(z,a,b):
        h=0
        for c in z.D['ch']:
            for i,p in enumerate(c['p']):
                if a in p:c['p'][i]=p.replace(a,b,1);h+=1
        assert h,('not found',a);z.n+=1
    def after(z,a,new):
        for c in z.D['ch']:
            for i,p in enumerate(c['p']):
                if a in p:c['p'].insert(i+1,new);return
        assert 0,a
    def reel(z,k,a,b):
        assert a in z.D['reels'][k-1]['script'],a;z.D['reels'][k-1]['script']=z.D['reels'][k-1]['script'].replace(a,b)
    def save(z):
        for c in z.D['ch']:c['p']=[re.sub(r'(\w)- (?=\w)',r'\1-',p) for p in c['p']]   # words split at a line end
        for r in z.D['reels']:r['script']=re.sub(r'(\w)- (?=\w)',r'\1-',r['script'])
        C=[p for c in z.D['ch'] for p in c['p']]
        for c in z.D['ch']:c['p']=[re.sub(r'\bfilm\b','video',re.sub(r'\bfilms\b','videos',p)) for p in c['p']]
        for r in z.D['reels']:r['script']=re.sub(r'\bfilm\b','video',r['script'].replace('Share this with one person today because one careful check can stop the next loss before it starts.','Send this to one person today.'))
        json.dump(z.D,open(f'{z.r}/script.json','w'),indent=1,ensure_ascii=False);t=' '.join(p for c in z.D['ch'] for p in c['p'])
        print(z.n,'fixes',len(t.split()),'words; leftovers:',re.findall(r'[^.]*(?:script |percent mark|two minutes|open loop|payoff|label this|our check|retention|viewer)[^.]*\.',t)[:12]);print(sorted(set(re.findall(r'\S*\d\S*(?: \w+)?',t+' '.join(r['script'] for r in z.D['reels'])))))
