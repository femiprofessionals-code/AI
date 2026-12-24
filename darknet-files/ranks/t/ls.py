import json,sys;sys.path.insert(0,'t')
from voice import sents
D=json.load(open(sys.argv[1]+'/script.json'));i=0
for c in D['ch']:
    print('##',c['t'])
    for p in c['p']:
        for s in sents(p):print(i,s[:int(sys.argv[2])]);i+=1
for k,x in enumerate(D['reels'],1):
    print('## reel',k,x['screen']);[print(j,s[:75]) for j,s in enumerate(sents(x['script']))]
