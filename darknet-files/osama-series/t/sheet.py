# t/sheet.py ep from to names.. : contact sheet of preview frames without tile limits
import sys,glob,subprocess
ep,out=sys.argv[1:3];F=[f for n in sys.argv[3:] for f in sorted(glob.glob(f'{ep}/build/pv/{n}/*.jpg'))]
open(out+'.txt','w').write(''.join(f"file '../{f}'\n" for f in F));c=6
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',out+'.txt','-vf',f'scale=330:-1,tile={c}x{-(-len(F)//c)}:padding=3','-frames:v','1',out])
