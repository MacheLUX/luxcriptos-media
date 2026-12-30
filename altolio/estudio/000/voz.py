import json,numpy as np,soundfile as sf,librosa
from kokoro_onnx import Kokoro
V='/home/claude/bot/voz/';import os
if not os.path.exists(V):V='../modelos/'
K=Kokoro(V+'kokoro-v1.0.onnx',V+'voices-v1.0.bin')
CF={'joel':('ef_dora',.95,4),'alicia':('ef_dora',.95,-2.5),'pepe':('em_alex',1.1,8),'oscar':('em_alex',.86,-4),'camilo':('ef_dora',1.0,6.5),'sergy':('em_alex',.96,-1.5),'mache':('em_alex',1.0,0),'mia':('ef_dora',1.05,5)}
G=[('joel','Abuela... tengo un poquito de hambre.',['ABUELA…','TENGO UN POQUITO','DE HAMBRE']),
('alicia','¿Hambre? ¡Ay, mi vida! ¡Ya te cocino!',['¿¡HAMBRE!?','¡AY, MI VIDA!','¡YA TE COCINO!']),
('pepe','¡Joel tiene hambre! ¡Joel tiene hambre!',['¡JOEL TIENE HAMBRE!','¡JOEL TIENE HAMBRE!']),
('oscar','Alicia... es un solo nene.',['ALICIA…','ES UN SOLO NENE']),
('alicia','¡Es por las dudas!',['¡ES POR LAS DUDAS!']),
('camilo','¡Hay comida! ¡Vamos!',['¡HAY COMIDA!','¡VAMOS!']),
('sergy','Tranquilos, que hay para todos.',['TRANQUILOS…','HAY PARA TODOS']),
(None,1.75,['¡KIKIRIKÍÍÍ!']),
('mache','Yo no le tengo miedo a un gallo.',['YO NO LE TENGO MIEDO','A UN GALLO']),
('mia','¡Corran todos!',['¡CORRAN TODOS!']),
(None,2.3,[]),
('oscar','Yo dije que era un solo nene.',['YO DIJE QUE ERA','UN SOLO NENE']),
('joel','Abuela... ahora tengo mucha hambre.',['ABUELA…','AHORA TENGO','¡MUCHA HAMBRE!']),
('alicia','¡Ya te cocino!',['¡YA TE COCINO!'])]
R=[]
for i,(q,g,s) in enumerate(G):
    if q is None:R.append(dict(q='',dur=g,s=s));sf.write(f'voz/{i}.wav',np.zeros(int(g*24000)),24000);continue
    vo,sp,p=CF[q];x,r=K.create(g,voice=vo,speed=sp,lang='es-419');a=np.abs(x);k=np.where(a>.02*a.max())[0];x=x[max(0,k[0]-int(.03*r)):k[-1]+int(.12*r)]
    if p:x=librosa.effects.pitch_shift(x,sr=r,n_steps=p)
    x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.14;sf.write(f'voz/{i}.wav',x,r);R.append(dict(q=q,dur=len(x)/r,s=s))
json.dump(R,open('v.json','w'),ensure_ascii=False)
from faster_whisper import WhisperModel
W=WhisperModel('small',device='cpu',compute_type='int8')
for i,z in enumerate(R):
    if z['q']:
        x,r=sf.read(f'voz/{i}.wav');print(i,z['q'],round(z['dur'],2),' '.join(t.text for t in W.transcribe(librosa.resample(x,orig_sr=r,target_sr=16000).astype('float32'),language='es')[0]))
