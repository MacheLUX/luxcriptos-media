import glob,librosa,numpy as np,pyworld as pw,sys
from faster_whisper import WhisperModel
W=WhisperModel('small',device='cpu',compute_type='int8')
for f in sorted(glob.glob(sys.argv[1])):
    x,r=librosa.load(f,sr=16000);g,_=pw.harvest(x.astype(float),r,f0_floor=60,f0_ceil=700);v=g[g>0];print(f,round(len(x)/r,1),'f0',int(np.median(v)),'rango',int(np.percentile(v,10)),int(np.percentile(v,90)),' '.join(s.text for s in W.transcribe(x,language='es')[0]))
