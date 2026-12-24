# extra takes of the last line, spoken as two short sentences so the breath after "chair" is real
import torch,sys,soundfile as sf
torch.set_num_threads(2)
from chatterbox.tts import ChatterboxTTS
m=ChatterboxTTS.from_pretrained('cpu');T="Christmas is here. And that chair. It is still empty." if 0 else "Christmas is here... And that chair. Is still empty."
for sd in map(int,sys.argv[1:]):
    torch.manual_seed(sd);w=m.generate(T,audio_prompt_path='build/ref.wav',exaggeration=.75,cfg_weight=.3);sf.write(f'build/tk/8_e_{sd}.wav',w.squeeze().numpy(),m.sr);print('DONE',sd,w.shape[-1]/m.sr,flush=True)
