# Graba un episodio en grupos: python3 graba.py L06 [tomas]   (corre desde altolio/estudio). Mismas voces y mismos ajustes que clona.py.
import sys,os,json,time;t00=time.time()
AQ=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,AQ)
import torch,numpy as np,soundfile as sf,librosa,difflib
E=os.path.abspath(sys.argv[1]);os.chdir(E);sys.path.insert(0,E);sel=sys.argv[2:]
import guion;from gui import lim
from disena import P
from qwen_tts import Qwen3TTSModel
from faster_whisper import WhisperModel
torch.set_num_threads(2);LOTE=int(os.environ.get('LOTE','6'));CFG=json.load(open(AQ+'/elegidas.json'));SR=24000
m=Qwen3TTSModel.from_pretrained(os.environ.get('QWEN','Qwen/Qwen3-TTS-12Hz-0.6B-Base'),device_map='cpu',dtype=torch.bfloat16);W=WhisperModel('small',device='cpu',compute_type='int8');TC=time.time()-t00
src=open(AQ+'/clona.py').read();ns=dict(np=np);i=src.index('FAC={');exec(src[i:src.index('\n',i)],ns);i=src.index('def recorta');exec(src[i:src.index('\nos.makedirs',i)],ns);FAC,recorta=ns['FAC'],ns['recorta']
AL={'pepe':'loro','lulu':'loro','morita':'loro'};PR={}
def prompt(q):
    k=AL.get(q,q)
    if k not in PR:PR[k]=m.create_voice_clone_prompt(ref_audio=f'{AQ}/ref/{k}_{CFG.get(k,0)}.wav',ref_text=P[k][1])
    return PR[k][0]
os.makedirs('voz',exist_ok=True);J=json.load(open('v2.json')) if os.path.exists('v2.json') else {};C=[]
for x in guion.T:
    if len(x)==2 or (sel and x[0] not in sel):continue
    for n,p in enumerate(x[1]):
        f=f'{x[0]}_{n}'
        if f not in J or sel:C.append(dict(f=f,q=p[0],x=p[1],v=p[3],esp=.5+len(p[1])*.075,n=n,best=None,k=0))
def voc(y):   # silencio o ruido: una frase corta tiene que tener voz de verdad
    f0=librosa.yin(y,fmin=80,fmax=700,sr=SR,frame_length=1024);r=librosa.feature.rms(y=y,frame_length=1024)[0];return float(np.mean((r[:len(f0)]>.25*r.max())))
NUM={'0':'cero','1':'uno','2':'dos','3':'tres','4':'cuatro','5':'cinco','6':'seis','7':'siete','8':'ocho','9':'nueve','10':'diez','11':'once','12':'doce','20':'veinte','100':'cien'}
import re
def nota(c,y,tx):   # el oído escribe los números con cifras: se pasan a palabras antes de comparar
    tx=re.sub(r'\d+',lambda z:NUM.get(z[0],z[0]),tx);a,b=lim(tx).strip(),lim(c['x']).strip();s=difflib.SequenceMatcher(None,a,b).ratio();d=len(y)/SR;return s-max(0,d-c['esp']*1.7)*.15,s,d
def sirve(c,q,s,d):
    b=lim(c['x']).strip();corta=len(b)<=9   # en frases de una o dos palabras el oído automático se equivoca: alcanza con que suene parecido y dure lo que tiene que durar
    if corta:return s>=.8 and .22<=d<=c['esp']*1.9 and s>0
    return q>.93
TONO=json.load(open(AQ+'/tono.json')) if os.path.exists(AQ+'/tono.json') else {}   # altura de voz conocida de cada personaje (mediana de los capítulos publicados)
def afina(y,q):   # misma identidad en todas las frases: si salió más grave o más aguda que siempre, se acerca (hasta 14 %)
    if q not in TONO:return y,1
    f,v,_=librosa.pyin(y,fmin=70,fmax=700,sr=SR);f=f[v]
    if len(f)<10:return y,1
    k=float(np.clip((TONO[q]/np.median(f))**.75,.9,1.14));return (librosa.resample(y,orig_sr=int(SR*k),target_sr=SR) if abs(k-1)>.03 else y),k
tg=te=0;tomas=0;pend=list(C)
for vuelta in range(4):
    pend=sorted(pend,key=lambda c:len(c['x']));sig=[]
    for i in range(0,len(pend),LOTE):
        g=pend[i:i+LOTE];t=time.time();torch.manual_seed(100+vuelta*13);mx=max(c['esp'] for c in g)
        w,r=m.generate_voice_clone(text=[c['x'] for c in g],language=['Spanish']*len(g),voice_clone_prompt=[prompt(c['q']) for c in g],max_new_tokens=int(12.5*(mx*2+2.5)),temperature=.85+.05*vuelta);tg+=time.time()-t;tomas+=len(g);t=time.time()
        for c,a in zip(g,w):
            a=a.astype(float);y=recorta(librosa.resample(a,orig_sr=int(r*FAC.get(c['q'],1)),target_sr=r) if c['q'] in FAC else a,r)
            tx=' '.join(s.text for s in W.transcribe(librosa.resample(y,orig_sr=r,target_sr=16000).astype('float32'),language='es')[0]);q,s,d=nota(c,y,tx);c['k']+=1
            if c['best'] is None or q>c['best'][0]+.01:c['best']=(q,y,r,tx)
            ok=sirve(c,q,s,d);print(vuelta+1,c['f'],c['q'],round(d,2),round(q,2),'OK' if ok else 'otra',tx,flush=True)
            if not ok:sig.append(c)
        te+=time.time()-t
    pend=sig
    if not pend:break
for c in C:
    q,y,r,tx=c['best']
    if c['q']=='lulu':y=librosa.effects.pitch_shift(y,sr=r,n_steps=2.5)
    if c['v']<.72:y=librosa.effects.time_stretch(y,rate=max(.6,c['v']))
    y,kt=afina(y,c['q']);sf.write(f"voz/{c['f']}.wav",y,r);J[c['f']]=len(y)/r
json.dump(J,open('v2.json','w'));json.dump({**(json.load(open('v.json')) if os.path.exists('v.json') else {}),**J},open('v.json','w'))
print('dura',round(guion.tiempos(T=guion.T)[0][-1],1));print(json.dumps(dict(frases=len(C),tomas=tomas,cargar=round(TC,1),generar=round(tg,1),escuchar=round(te,1),total=round(time.time()-t00,1),flojas=[(c['f'],round(c['best'][0],2),c['best'][3]) for c in C if c['best'][0]<.8])))
