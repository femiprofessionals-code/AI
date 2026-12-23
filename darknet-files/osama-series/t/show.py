import json,sys,re
D=json.load(open(f'{sys.argv[1]}/script.json'))
for n in sys.argv[2:] or D:
    c=D[n];print('##',n,c['title']);i=0
    for p in c['paras']:
        for s in re.findall(r'.+?[.?!](?=\s|$)',p):print(i,s);i+=1
