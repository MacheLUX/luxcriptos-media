# python3 ../largo/control.py VIDEO : escucha el video final y muestra lo que se entiende y el volumen por toma
import sys,subprocess,librosa,json,numpy as np
from faster_whisper import WhisperModel
subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[1],'-ar','16000','-ac','1','/tmp/c.wav']);x,_=librosa.load('/tmp/c.wav',sr=16000)
print(' / '.join(f'{round(s.start)} {s.text.strip()}' for s in WhisperModel('small',device='cpu',compute_type='int8').transcribe(x,language='es')[0]))
J=json.load(open('t_v.json' if len(sys.argv)>2 else 't.json'))
print(' '.join(f"{o}:{round(20*np.log10(np.sqrt(np.mean(x[int(J['T0'][i]*16000):int(J['T0'][i+1]*16000)]**2))+1e-6))}" for i,o in enumerate(J['ORD'])))
e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',sys.argv[1],'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.strip().split('\n');print([l.strip() for l in e[-14:] if 'I:' in l or 'LRA:' in l][:2])
