# reel captions: 3-4 words at a time, spoken word in red. + hook title png over the first 2.4s; also SRT for the long video
import sys,json,os,re
r=sys.argv[1]
def tc(t,c=','):h=int(t//3600);m=int(t%3600//60);return f'{h:02d}:{m:02d}:{t%60:06.3f}'.replace('.',c)
def at(t):return f'{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}'
os.makedirs(f'{r}/deliver',exist_ok=True)
for k in range(1,6):
    W=json.load(open(f'{r}/vo/reel{k}.json'));L=[]
    for s in W:
        w=[x+[s['w'][i+1][1] if i+1<len(s['w']) else s['b']] for i,x in enumerate(s['w'])];g=[];
        for x in w:
            if g and (len(g[-1])>=4 or sum(len(z[0]) for z in g[-1])+len(x[0])>19 or g[-1][-1][0][-1] in ',.?!'):g.append([])
            if not g:g.append([])
            g[-1].append(x)
        for c in g:
            for i,x in enumerate(c):
                t=' '.join(('{\\c&H4A5AFF&}'+z[0]+'{\\c&HF0F6FF&}') if j==i else z[0] for j,z in enumerate(c));b=c[i+1][1] if i+1<len(c) else x[2]
                L.append(f'Dialogue: 0,{at(x[1])},{at(b)},C,,0,0,0,,{t}')
    open(f'{r}/build/reel{k}.ass','w').write('[Script Info]\nPlayResX: 1080\nPlayResY: 1920\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\nStyle: C,Inter ExtraBold,84,&H00F0F6FF,&H00101010,&H80000000,0,1,6,2,2,60,60,330,1\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n'+'\n'.join(L))
W=json.load(open(f'{r}/vo/full.json'));O=[];n=1
for s in W:
    g=[[]]
    for i,x in enumerate(s['w']):
        if len(g[-1])>=11 or (len(g[-1])>=6 and g[-1][-1][0][-1] in ',;'):g.append([])
        g[-1].append(x)
    for j,c in enumerate(g):O.append(f"{n}\n{tc(c[0][1])} --> {tc(g[j+1][0][1] if j+1<len(g) else s['b'])}\n{' '.join(x[0] for x in c)}\n");n+=1
open(f'{r}/deliver/Captions.srt','w').write('\n'.join(O));print(n)
