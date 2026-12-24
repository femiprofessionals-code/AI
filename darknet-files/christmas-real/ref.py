# reference for the narrator: the approved blended (synthetic) voice, no real person's recording
import sys,os,numpy as np,soundfile as sf
sys.path.insert(0,os.path.abspath('../osama-series/t'));H=os.getcwd();os.chdir('../osama-series/t');import vo;os.chdir(H)
x,_=vo.k.create(vo.phon("There are nights when the whole house is quiet, and you can still hear them laughing in the next room. You set the table. You count the plates. And then you remember. Some people never really leave us. We carry them, every single day, and we say their names."),voice=vo.V,speed=.9,is_phonemes=True)
sf.write('build/ref.wav',x,24000);print(len(x)/24000)
