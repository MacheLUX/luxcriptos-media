# Graba la voz de un video con Qwen3-TTS (Apache 2.0) y saca los tiempos de cada palabra. python3 voz.py contenido/ID.json
# pip install --break-system-packages qwen-tts faster-whisper soundfile librosa   ·  Las voces son INVENTADAS (no copian a nadie) y quedan fijas en ref/.
# «voz» en el .json del video: profe (mujer) o profesor (varón).
import sys,os,json,difflib,re,unicodedata,subprocess
import torch,numpy as np,soundfile as sf,librosa
from qwen_tts import Qwen3TTSModel
from faster_whisper import WhisperModel
A=os.path.dirname(os.path.abspath(__file__));C=json.load(open(sys.argv[1],encoding='utf8'));V=C['video'];D=f"{A}/tmp/{C['id']}";os.makedirs(D,exist_ok=True);os.makedirs(A+'/ref',exist_ok=True);torch.set_num_threads(max(2,(os.cpu_count() or 2)-1))
B='Acento argentino rioplatense de Buenos Aires. Habla espontánea, cercana y con ritmo, como quien le cuenta algo útil a un colega por el celular. Nada de locutor. '
P={'profe':(B+'Mujer de treinta y cinco años, voz femenina cálida, clara, simpática y segura.','Che, profe, escuchame un segundo, que esto te va a servir. Te lo cuento rápido y sin vueltas, así no perdés ni un minuto.'),
'profesor':(B+'Hombre de treinta y ocho años, voz masculina media, amable, ágil y con humor.','Che, profe, escuchame un segundo, que esto te va a servir. Te lo cuento rápido y sin vueltas, así no perdés ni un minuto.')}
q=V.get('voz','profe');ref=f'{A}/ref/{q}.wav';dt=torch.bfloat16
if not os.path.exists(ref):   # sólo la primera vez: se diseña la voz y queda guardada en el repo
    m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign',device_map='cpu',dtype=dt);torch.manual_seed(3);w,r=m.generate_voice_design(max_new_tokens=190,text=P[q][1],language='Spanish',instruct=P[q][0]);sf.write(ref,w[0],r);del m
m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-0.6B-Base',device_map='cpu',dtype=dt);W=WhisperModel('small',device='cpu',compute_type='int8');pr=m.create_voice_clone_prompt(ref_audio=ref,ref_text=P[q][1])[0]
lim=lambda s:re.sub(r'[^a-z0-9ñ ]','',''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('ñ','\1')) if unicodedata.category(c)!='Mn').replace('\1','ñ')).strip()
SR=24000;X=V['escenas'];best=[None]*len(X);pend=[i for i,s in enumerate(X) if s.get('voz')]
for vuelta in range(4):
    if not pend:break
    torch.manual_seed(50+vuelta*13);tx=[X[i]['voz'] for i in pend];w,r=m.generate_voice_clone(text=tx,language=['Spanish']*len(tx),voice_clone_prompt=[pr]*len(tx),max_new_tokens=int(12.5*(max(map(len,tx))*.13+4)),temperature=.8);sig=[]
    for i,a in zip(pend,w):
        y=librosa.resample(np.asarray(a,dtype=float),orig_sr=r,target_sr=SR);y,_=librosa.effects.trim(y,top_db=38);seg=list(W.transcribe(librosa.resample(y,orig_sr=SR,target_sr=16000).astype('float32'),language='es',word_timestamps=True)[0]);oi=' '.join(s.text for s in seg)
        nota=max(difflib.SequenceMatcher(None,lim(oi),lim(g)).ratio() for g in (X[i]['voz'],X[i].get('sub') or X[i]['voz']))   # «2027» o «dos mil veintisiete»: las dos valen
        print(vuelta+1,i,round(len(y)/SR,2),round(nota,2),oi,flush=True)
        if best[i] is None or nota>best[i][0]:best[i]=(nota,y,[(p.word.strip(),p.start,p.end) for s in seg for p in s.words],oi)
        if best[i][0]<.9:sig.append(i)
    pend=sig
T=[];pista=[];t=0
for i,s in enumerate(X):   # las palabras en pantalla son las del guion; los tiempos, los de la voz
    if best[i] is None:d=float(s.get('dur',2));T.append(dict(a=t,b=t+d,w=[]));pista.append(np.zeros(int(d*SR)));t+=d;continue
    _,y,ws,_=best[i];y=y/np.sqrt(np.mean(y[np.abs(y)>.02*np.abs(y).max()]**2))*.12;G=s.get('sub',s['voz']).split();dy=len(y)/SR;ini=.0 if i==0 else .1
    pg=np.cumsum([0]+[len(g)+1 for g in G])/sum(len(g)+1 for g in G);pw=np.cumsum([0]+[len(x[0])+1 for x in ws]) if ws else np.array([0,1]);pw=pw/pw[-1];tw=[ws[0][1]]+[x[2] for x in ws] if ws else [0,dy];ti=np.interp(pg,pw,tw)
    d=ini+dy+float(s.get('pausa',.22));T.append(dict(a=t,b=t+d,w=[[g,round(t+ini+ti[k],3),round(t+ini+ti[k+1],3)] for k,g in enumerate(G)]));z=np.zeros(int(round(d*SR)));k0=int(ini*SR);z[k0:k0+len(y)]=y[:len(z)-k0];pista.append(z);t+=d
v=np.concatenate(pista);sf.write(D+'/voz.wav',np.clip(v/max(1,abs(v).max()),-1,1),SR,subtype='PCM_16');json.dump(T,open(D+'/t.json','w'))
print('dura',round(t,1),'s');fl=[(i,round(b[0],2),b[3]) for i,b in enumerate(best) if b and b[0]<.85]
if fl:print('✗ FRASES QUE NO SE ENTIENDEN BIEN (reescribilas):',fl)
subprocess.run([sys.executable,A+'/musica.py',sys.argv[1]],check=True)
