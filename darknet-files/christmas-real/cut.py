# real-footage edit: python3 cut.py f0 f1 out.mp4   |   python3 cut.py still t1 t2 ...
import sys,json,subprocess,numpy as np,cv2
from shots import S,END
W,H,FPS=1080,1920,24;NF=round(END*FPS)
cv2.setNumThreads(1);rng=np.random.default_rng(7)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);xx=xx/W-.5;yy=yy/H-.5
VIG=(1-.55*np.clip(xx*xx*1.1+yy*yy*1.3,0,1))[...,None]
SHADE=(1-.30*np.exp(-((yy-.21)/.11)**2)-.22*np.clip((-yy-.33)/.17,0,1))[...,None]   # keeps small text readable
SPOT=(.10+.98*np.exp(-((xx/.46)**2+((yy-.02)/.42)**2)))[...,None]
GR=[cv2.GaussianBlur(rng.normal(0,1,(H+64,W+64)).astype(np.float32),(0,0),.8)*9 for _ in range(3)]
LOOK={ # exposure, contrast, saturation, bgr gain
'candles':(.66,1.06,.92,(.9,.98,1.03)),'plain':(1,1.04,.95,(.97,1,1.03)),'dinner':(1.02,1.12,.92,(.80,.97,1.13)),'warm':(.80,1.12,.85,(.86,.97,1.08)),
'dusk':(.74,1.10,.68,(.90,.97,1.07)),'village':(.60,1.12,.62,(.88,.97,1.08)),'storm':(1.12,1.08,.75,(.96,.98,1.0)),'seats':(.72,1.14,.66,(.90,.95,1.05)),
'cool':(.78,1.16,.65,(.97,1,1)),'warmlift':(1.0,1.10,.80,(.84,.97,1.10)),'gold':(.98,1.08,.95,(.88,.98,1.06)),
'gold1':(.98,1.10,1,(.76,.94,1.12)),'dawn':(1.38,1.05,1.05,(.86,.98,1.12)),'chair':(.86,1.18,.80,(.74,.93,1.12))}
TX=[]
for i,a,b,f in json.load(open('build/tx.json')):
    m=cv2.imread(f'build/tx/{i}.png',-1).astype(np.float32);A=m[...,3]/255;r=np.where(A.max(1)>0)[0];c=np.where(A.max(0)>0)[0]
    s=np.s_[r[0]:r[-1]+1,c[0]:c[-1]+1];TX.append((a,b,f,s,m[s][...,:3]*A[s][...,None],A[s][...,None]))
def shot(t):
    k=max(i for i,s in enumerate(S) if s[0]<=t+1e-6);return k,(S[k+1][0] if k+1<len(S) else END)
class Src:
    def __init__(z,k,t,e):
        s=S[k];z.k=k;z.s=s;z.e=e;z.p=None;z.ph=isinstance(s[1],str)
        if z.ph:
            m=cv2.imread(s[1]);h=max(H*1.02,W*1.02*m.shape[0]/m.shape[1])*max(1,min(s[6],s[7]));q=h/m.shape[0]
            m=cv2.fastNlMeansDenoisingColored(m,None,3,3,5,15);m=cv2.resize(m,None,fx=q,fy=q,interpolation=cv2.INTER_LANCZOS4)
            z.im=cv2.addWeighted(m,1.45,cv2.GaussianBlur(m,(0,0),2.2),-.45,0);return
        f=f'raw/{s[1]}.mp4';o=t-s[0];sp=abs(s[3]);d=e-t+.2
        if s[3]<0:a=s[2]-sp*(e-s[0]+.2);vf=f'reverse,setpts=PTS/{sp},'
        else:a=s[2]+sp*o;vf=f'setpts=PTS/{sp},' if sp!=1 else ''
        a=max(0,a)
        z.p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{a}','-t',f'{(e-s[0]+.2)*sp if s[3]<0 else d*sp}','-i',f,'-vf',f'{vf}fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,format=bgr24','-f','rawvideo','-'],stdout=subprocess.PIPE)
        w,h=map(int,subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',f]).decode().strip().strip(',').split(','))
        q=max(W/w,H/h);cand=[(round(w*q/2)*2,round(h*q/2)*2),(round(w*q),round(h*q))]
        sz=subprocess.check_output(['ffmpeg','-v','error','-i',f,'-frames:v','1','-vf',f'scale={W}:{H}:force_original_aspect_ratio=increase','-f','image2pipe','-c:v','png','-'])
        z.h,z.w=cv2.imdecode(np.frombuffer(sz,np.uint8),1).shape[:2]
        if s[3]<0:
            for _ in range(round(o*FPS)):z.next()
    def next(z):
        b=z.p.stdout.read(z.w*z.h*3)
        if len(b)==z.w*z.h*3:z.im=np.frombuffer(b,np.uint8).reshape(z.h,z.w,3)
    def get(z,t):
        if not z.ph:z.next()
        s=z.s;u=(t-s[0])/(z.e-s[0]);h,w=z.im.shape[:2];zm=s[6]+(s[7]-s[6])*u
        q=max(W/w,H/h)*zm;cw,ch=W/q,H/q
        # a breath of hand-held drift on stills only
        dx=dy=0
        if z.ph:dx=2.2*np.sin(t*1.1+z.k);dy=1.8*np.sin(t*.83+2*z.k)
        x=np.clip(s[4]*w+dx-cw/2,0,w-cw);y=np.clip(s[5]*h+dy-ch/2,0,h-ch)
        M=np.float32([[q,0,-x*q],[0,q,-y*q]]);im=cv2.warpAffine(z.im,M,(W,H),flags=cv2.INTER_CUBIC if q>1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)/255
        e,c,sa,g=LOOK[s[8]];l=im.mean(2,keepdims=True);im=(l+(im-l)*sa)*np.float32(g)*e
        if s[8]=='chair':im=im*SPOT*(1+.018*np.sin(t*5.1)+.012*np.sin(t*8.7))
        im=np.clip(im,0,1.4);im=np.clip(.38+(im-.38)*c,0,None);im=im/(1+np.maximum(0,im-.82)*.9)
        return im*VIG*SHADE
def frame(z,t,n):
    im=z.get(t)*255
    if n is not None:
        g=GR[n%3];ox,oy=(n*37)%64,(n*23)%64;im+=g[oy:oy+H,ox:ox+W,None]*(.35+.65*(1-abs(im.mean(2,keepdims=True)/255-.4)))*.55
    if t<.12:im*=.55+.45*t/.12
    if t>END-.35:im*=max(0,(END-t)/.35)
    for a,b,f,s,c,A in TX:
        if a<=t<b:
            o=min(1,(t-a+.02)/f,(b-t)/f);im[s]=im[s]*(1-A*o)+c*o*.97
    return np.clip(im,0,255).astype(np.uint8)
if sys.argv[1]=='plate':
    t=float(sys.argv[2]);k,e=shot(t);TX=[];cv2.imwrite(sys.argv[3],frame(Src(k,t,e),t,3))
elif sys.argv[1]=='still':
    for v in sys.argv[2:]:
        t=float(v);k,e=shot(t);cv2.imwrite(f'build/f_{t:05.2f}.jpg',cv2.resize(frame(Src(k,t,e),t,3),(432,768),interpolation=cv2.INTER_AREA))
else:
    a,b=int(sys.argv[1]),int(sys.argv[2])
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','17','-threads','2','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',sys.argv[3]],stdin=subprocess.PIPE)
    z=None
    for n in range(a,min(b,NF)):
        t=n/FPS;k,e=shot(t)
        if z is None or z.k!=k:
            if z and z.p:z.p.kill()
            z=Src(k,t,e)
        p.stdin.write(frame(z,t,n).tobytes())
    p.stdin.close();sys.exit(p.wait())
