import sys,glob,subprocess
ep,out=sys.argv[1:3];F=[f for n in range(1,6) for f in sorted(glob.glob(f'{ep}/build/pv/reel{n}/*.jpg'))]
open(out+'.txt','w').write(''.join(f"file '../{f}'\n" for f in F));c=11
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',out+'.txt','-vf',f'scale=180:-1,tile={c}x{-(-len(F)//c)}:padding=3','-frames:v','1',out])
