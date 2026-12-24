# pull one rank out of the scripts text: chapters, paragraphs, reels. python3 t/parse.py N out.json
import re,sys,json
n=int(sys.argv[1]);L=open('/tmp/claude-0/s/446340716583/scratchpad/ranks.txt').read().replace('\f','\n')
R=re.split(r'\nRANK (\d) - ',L);B=R[R.index(str(n))+1]
import os
N=re.split(r'\[Narration',B.split('FULL NARRATION',1)[1])[0];N=re.sub(r'\[VISUAL:[^\]]*\]','\n\n',N)
A=json.load(open(f'r{n}/anchors.json')) if os.path.exists(f'r{n}/anchors.json') else []  # [title, first words of the chapter]
C=[];cur=None
# page breaks split paragraphs: join a line to the last one unless a blank line follows a finished sentence
for b in re.split(r'\n\s*\n|\n(?=\d\d:\d\d )',N):
    b=b.strip()
    if not b:continue
    m=re.match(r'(\d\d:\d\d) ([^\n]+)\n?(.*)',b,re.S)
    if m:cur=dict(t=m[2].strip(),p=[]);C.append(cur);b=m[3].strip()
    b=re.sub(r'\s+',' ',b)
    if not b:continue
    for a in A:
        if b.startswith(a[1]):cur=dict(t=a[0],p=[]);C.append(cur)
    if cur['p'] and not re.search(r'[.?!]"?$',cur['p'][-1]):cur['p'][-1]+=' '+b
    else:cur['p'].append(b)
X=B.split('REELS - RANK',1)[1];Q=[]
for r in re.split(r'\nReel \d - Title: ',X)[1:]:
    r=r.replace('Huge text:','On-screen text:');g=lambda a,b:re.sub(r'\s+',' ',r.split(a,1)[1].split(b,1)[0]).strip()
    Q.append(dict(title=r.split('\n')[0].strip(),screen=g('On-screen text:','Script:'),script=g('Script:','Bridge:'),bridge=g('Bridge:','\n\n')))
json.dump(dict(ch=C,reels=Q),open(sys.argv[2],'w'),indent=1,ensure_ascii=False)
print(len(C),[ (c['t'],len(c['p'])) for c in C],len(Q),sum(len(p.split()) for c in C for p in c['p']))
