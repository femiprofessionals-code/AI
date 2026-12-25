# edit: plan -> shots -> video. python3 t/cut.py r1 full|reelK plan|scenes|shots|join
import sys,os,json,re,runpy,subprocess,hashlib
from concurrent.futures import ThreadPoolExecutor as Pool
r,nm,step=sys.argv[1:4];full=nm=='full';W=json.load(open(f'{r}/vo/{nm}.json'));PL=runpy.run_path(f'{r}/plan.py');w,h=(1920,1080) if full else (1080,1920)
RAW='/home/user/AI/darknet-files/christmas-real/raw/';B=f'{r}/build/';os.makedirs(B+'sc',exist_ok=True);os.makedirs(B+'sh',exist_ok=True);os.makedirs(B+'ov',exist_ok=True);CL=PL['CLIP']
last=W[-1]['b'];HK='' if full else 'h:'+PL['HOOK'][int(nm[4])-1];END=round((last+(14 if full else 1.7))*24)/24
# rows: "sentence[.tenths] src src ... | overlay"
rows=[]
for ln in (PL['PLAN'] if full else PL['REEL'][int(nm[4])-1]['plan']).strip().split('\n'):
    ln=ln.strip()
    if not ln or ln[0]=='#':continue
    a,_,o=ln.partition(' | ');i,_,src=a.partition(' ');k,_,f=i.partition('.');k=int(k);s=W[k];t=s['a']-.08+(float('.'+f)*(s['b']-s['a']) if f else 0);src=re.findall(r'\w+\{.*?\}(?=\s|$)|\S+',src);rows.append([t,[CL.get(x,x) for x in src],o.strip()])
POOL=['144 269 1711 1787 4915','242 308 1781 1808 39854 41642 221','4547 4809 4807 914 918 4835','4603 4610 4658','4330 4331 4332 11 4240 2034 4495','4079 4265 4168 4169 4170 4457 4499 4299','3438 3453 3458 3461 41718 41739 42148','4196 3109','18299 18302 5024 5023 5025','3925 3923 3978 5294 5197','1183 1944 3876 3980 2246']
POOL=[[y for y in q.split() if os.path.exists(RAW+y+'.mp4')] for q in POOL];cnt={}
LON='4079 4265 4168 4169 4170 4457 4499 4299'.split()   # London landmarks stay out of stories set elsewhere
ALT=dict(r4='4181 4183 4547 4809 4807 914 918',r5='4183 4547 4809 4807 914 918',r7='4183 4547 4809 4807 914 918').get(r,'').split()
def lon(x):
    x=CL.get(x,x)
    if x in LON and ALT:
        x=min([y for y in ALT if os.path.exists(RAW+y+'.mp4')],key=lambda y:lc.get(y,0));lc[x]=lc.get(x,0)+1
    return x
lc={}
if r=='r7':LON+='4330 4331 4332 4240 4181 4183 18302 18299 5023 5025'.split();ALT='4547 4809 4807 914 918 4533 307 308 11 2034 4495 4835 241 5024'.split()
if r=='r6':LON='4330 4331 4332 4240 4181 4183 2034'.split();ALT='4079 4265 4168 4169 4170 4457 4499 4299 11 4495'.split()   # and US streets out of the London one
def vary(x):   # after five uses of one clip, borrow the least used clip of the same kind
    x=CL.get(x,x)
    if not x.isdigit() or r=='r1':return x
    if cnt.get(x,0)>=5:
        q=[g for g in POOL if x in g]
        q=[[y for y in g if y not in LON or not ALT] for g in q];q=[g for g in q if g]
        if q:x=min(q[0],key=lambda y:cnt.get(y,0))
    cnt[x]=cnt.get(x,0)+1;return x
for R_ in rows:R_[1]=[lon(x) for x in R_[1]]
if full:
    for R_ in rows:R_[1]=[vary(x) for x in R_[1]]
    pv=''
    for R_ in rows:   # rank 7: no clip twice in a row
        for j,x in enumerate(R_[1]):
            if r in ('r6','r7') and x==pv and x.isdigit():x=R_[1][j]=('3093' if r=='r6' else '11') if x!='11' else '4495'
            pv=x
cards=[]
if full:
    for i,s in enumerate(W):
        if i and s['c']!=W[i-1]['c']:cards.append((W[i-1]['b']+.55,s['a']-.08,s['c']))
rows[0][0]=0;S=[]
for i,(t,src,o) in enumerate(rows):
    e=rows[i+1][0] if i+1<len(rows) else (last+.5 if full else last+.35)
    c=[x for x in cards if t<x[0]<=e+.2];e2=c[0][0] if c else e;n=len(src)
    for j,x in enumerate(src):S.append([t+(e2-t)*j/n,t+(e2-t)*(j+1)/n,x,o if j==0 else ''])
    if c:S.append([c[0][0],c[0][1],'chapter',json.dumps(dict(n=c[0][2]+1,t=PL['CH'][c[0][2]]))]);
    if c and c[0][1]<e-.3:pass
S.append([S[-1][1],END,'end',''])
F=[round(s[0]*24) for s in S]+[round(END*24)];use={}
for i,s in enumerate(S):s[0],s[1]=F[i],F[i+1]
S=[s for s in S if s[1]>s[0]];J=[];hits=[];pings=[]
MISS=set()
def dur(i):
    if not os.path.exists(RAW+i+'.mp4'):MISS.add(i);return 24,30
    p=B+'dur.json';D=json.load(open(p)) if os.path.exists(p) else {}
    if i not in D:D[i]=[float(z) for z in re.findall(r'[\d.]+',subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration,avg_frame_rate','-of','csv=p=0',RAW+i+'.mp4'],capture_output=True,text=True).stdout)];json.dump(D,open(p,'w'))
    a,b,d=D[i][:3];return a/b,d
for s in S:
    m=re.match(r'([a-z]+)(\{.*\})?$',s[2]);n=s[1]-s[0]
    if m:
        k=m[1];a=json.loads(m[2]) if m[2] else {}
        if k=='chapter':a=json.loads(s[3]);s[3]=''
        key=hashlib.md5(json.dumps([k,a,n,w,(4 if a.get('n')==2 else 3) if k=='frame' and w<h else 3 if k=='bench' else 2]).encode()).hexdigest()[:12];s+=[f'{B}sc/{key}.mp4'];J.append(dict(o=s[4],s=k,a=a,d=n/24,w=w,h=h))
        if k in('count','phones','word'):hits.append(s[0]/24)
        if k=='chat':pings.append(s[0]/24+.4)
    else:
        i,_,at=s[2].partition('@');i=CL.get(i,i);fps,d=dur(i);st=2 if fps>45 else 1;need=n*st/fps
        if at:p=float(at)
        else:
            u=use.setdefault(i,[]);p=.4 if not u else u[-1]
            if p+need>d-.2:p=max(0,min(d-need-.1,.2+.9*len(u)%2))
        use.setdefault(i,[]).append(p+need+.6);s+=[i,p,st,need>d]
if HK:S[0][3]=HK
json.dump(dict(end=END,cards=[c[0] for c in cards],hits=hits,pings=pings),open(f'{B}{nm}.time.json','w'))
if step=='plan':
    json.dump(S,open(f'{B}{nm}.shots.json','w'));L=[(s[1]-s[0])/24 for s in S];print(nm,len(S),'shots',round(END/60,2),'min; longest',sorted([(round(l,1),s[2][:30],round(s[0]/24)) for l,s in zip(L,S)],reverse=True)[:8]);print('too short clips',[s[2] for s in S if len(s)>5 and s[7]]);print('MISSING',sorted(MISS));print('reuse',sorted([(len(v),k) for k,v in use.items()],reverse=True)[:12])
if step=='scenes':
    json.dump(J,open(f'{B}{nm}.scenes.json','w'));T=[dict(o=f'{B}ov/{hashlib.md5((s[3]+str(w)).encode()).hexdigest()[:12]}.png',t=s[3],w=w,h=h) for s in S if s[3]];json.dump(T,open(f'{B}{nm}.ov.json','w'));print(len(J),'scenes',round(sum(j['d'] for j in J)),'s',len(T),'texts')
LK='eq=saturation=.8:contrast=1.07:brightness=-.015,colorbalance=rs=-.03:bs=.05:rh=.04:bh=-.03,vignette=PI/5'
def shot(a):
    q,s=a;n=s[1]-s[0];o=f'{B}sh/{nm}_{hashlib.md5(json.dumps([s[1]-s[0],s[2:],LK]).encode()).hexdigest()[:14]}.mp4'
    if os.path.exists(o):return o
    ov=f'{B}ov/{hashlib.md5((s[3]+str(w)).encode()).hexdigest()[:12]}.png' if s[3] else None
    if len(s)==5:I=['-i',s[4]];v='null'
    else:
        x=CL.get('x'+s[4],.5);I=['-ss',f'{s[5]:.3f}','-i',RAW+s[4]+'.mp4'];v=(f"select='not(mod(n,{s[6]}))'," if s[6]>1 else '')+f"setpts=N/24/TB,scale={w}:{h}:force_original_aspect_ratio=increase:flags=bicubic,crop={w}:{h}:(iw-ow)*{x}:(ih-oh)/2,{LK}"+(',tpad=stop_mode=clone:stop_duration=9' if s[7] else '')
    tag='' if len(s)==5 else 'T';fc=f'[0:v]{v},fps=24,trim=end_frame={n},setsar=1[a]';l='a';k=1
    if tag:I+=['-i',f't/tag{w}.png'];fc+=f';[{l}][{k}:v]overlay[t]';l='t';k+=1
    if ov:I+=['-loop','1','-framerate','24','-t',f'{n/24+.2:.2f}','-i',ov];d=n/24;fc+=f';[{k}:v]format=rgba,fade=in:st={0 if s[3][:2]=='h:' else .25}:d={0.01 if s[3][:2]=='h:' else .35}:alpha=1,fade=out:st={max(.8,min(d-.4,3.2) if s[3][:2]=='h:' else d-.4):.2f}:d=0.35:alpha=1[o];[{l}][o]overlay=shortest=0[z]';l='z'
    subprocess.run(['ffmpeg','-v','error','-y',*I,'-filter_complex',fc+f';[{l}]format=yuv420p[y]','-map','[y]','-frames:v',str(n),'-r','24','-an','-c:v','libx264','-preset','veryfast','-crf','23.3' if full else '19','-maxrate','7M','-bufsize','9M','-threads','1','-video_track_timescale','24000',o+'.part.mp4'],check=True);os.rename(o+'.part.mp4',o);return o
if step=='shots':
    with Pool(4) as P:O=list(P.map(shot,enumerate(S)))
    open(f'{B}{nm}.txt','w').write(''.join(f"file '{os.path.abspath(o)}'\n" for o in O));print(nm,'shots done',len(O))
if step=='join':
    sub=[] if full else ['-vf',f'ass={B}{nm}.ass:fontsdir=t/fonts'];out=f'{r}/deliver/'+('Full-Video.mp4' if full else f'Reel-{nm[4]}.mp4');os.makedirs(f'{r}/deliver',exist_ok=True)
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{B}{nm}.txt','-i',f'{B}{nm}.mix.wav',*sub,*(['-c:v','copy'] if full else ['-c:v','libx264','-preset','medium','-crf','18']),'-c:a','aac','-b:a','256k','-ar','48000','-shortest','-movflags','+faststart',out],check=True);print(out)
