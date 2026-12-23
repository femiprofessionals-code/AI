import subprocess,numpy as np,json,sys
from concurrent.futures import ThreadPoolExecutor
def f(c):
    p=f'deliver/{c}' if c.endswith('mp4') else f'out/{c}.v.mp4';w,h=(192,108) if not c.endswith('mp4') else (108,192)
    r=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-threads','1','-i',p,'-vf',f'fps=5,scale={w}:{h}','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,h,w).astype(float)
    a=r[:,9:84,8:] if w>h else r[:,20:148];s=np.percentile(a.reshape(len(a),-1),99.3,axis=1)-np.median(a.reshape(len(a),-1),axis=1)
    e=s<45;o=[];i=0
    while i<len(e):
        if e[i]:
            j=i
            while j<len(e) and e[j]:j+=1
            if j-i>=4:o.append((round(i/5,1),round(j/5,1)))
            i=j
        i+=1
    return c,o
import glob,os
for x in ThreadPoolExecutor(4).map(f,([] if 'reels' in sys.argv else [os.path.basename(x)[:4] for x in sorted(glob.glob('vo/ch*.wav'))])+[os.path.basename(x) for x in sorted(glob.glob('deliver/Reel*'))]):print(*x)
