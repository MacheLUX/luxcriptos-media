# Motor de voces de Alto Lío: base sintética + tono y tamaño de voz (formantes) por separado.
import numpy as np,sherpa_onnx as so,pyworld as pw,librosa,os
from scipy.signal import butter,sosfilt
D=os.environ.get('VOCES',os.path.dirname(os.path.abspath(__file__)));_c={}
def base(n):
    if n in _c:return _c[n]
    if n=='sup':
        p=D+'/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
        m=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=p+'duration_predictor.int8.onnx',text_encoder=p+'text_encoder.int8.onnx',vector_estimator=p+'vector_estimator.int8.onnx',vocoder=p+'vocoder.int8.onnx',tts_json=p+'tts.json',unicode_indexer=p+'unicode_indexer.bin',voice_style=p+'voice.bin'),num_threads=2)
    else:
        p=D+f'/vits-piper-{n}/';f=[x for x in os.listdir(p) if x.endswith('.onnx')][0]
        m=so.OfflineTtsModelConfig(vits=so.OfflineTtsVitsModelConfig(model=p+f,tokens=p+'tokens.txt',data_dir=p+'espeak-ng-data'),num_threads=2)
    _c[n]=so.OfflineTts(so.OfflineTtsConfig(model=m));return _c[n]
import re
def arg(t):
    'yeísmo rioplatense: ll / y + vocal suenan sh'
    t=re.sub(r'll(?=[aeiouáéíóú])','sh',t);t=re.sub(r'Ll(?=[aeiouáéíóú])','Sh',t);t=re.sub(r'\by(?=[aeiouáéíóú])|(?<=[aeiouáéíóú])y(?=[aeiouáéíóú])','sh',t);return re.sub(r'\bY(?=[aeiouáéíóú])','Sh',t)
def crudo(n,sid,txt,vel=1):
    if n!='sup':
        from piper import PiperVoice,SynthesisConfig
        if n not in _c:
            p=D+f'/vits-piper-{n}/';f=[x for x in os.listdir(p) if x.endswith('.onnx')][0];_c[n]=PiperVoice.load(p+f)
        o=[c for c in _c[n].synthesize(txt,syn_config=SynthesisConfig(speaker_id=sid,length_scale=1/vel,noise_scale=.75,noise_w_scale=.9))]
        return np.concatenate([c.audio_float_array for c in o]).astype(np.float64),o[0].sample_rate
    t=base(n);txt=arg(txt)
    if n=='sup':
        g=so.GenerationConfig();g.sid=sid;g.speed=vel;g.num_steps=12;g.extra={'lang':'es'};a=t.generate(txt,g)
    else:a=t.generate(txt,sid=sid,speed=vel)
    return np.array(a.samples,dtype=np.float64),a.sample_rate
def f0med(x,r):
    f,_=pw.harvest(x,r,f0_floor=60,f0_ceil=600);v=f[f>0];return float(np.median(v)) if len(v) else 0
def cambia(x,r,tono,form,exp=1.0):
    """tono=Hz medianos buscados, form=tamaño de voz (>1 más chico), exp=entonación"""
    f,t=pw.harvest(x,r,f0_floor=60,f0_ceil=600);f=pw.stonemask(x,f,t,r);sp=pw.cheaptrick(x,f,t,r);ap=pw.d4c(x,f,t,r)
    v=f>0;md=np.median(f[v]);g=f.copy();g[v]=tono*(f[v]/md)**exp
    n=sp.shape[1];k=np.arange(n)/form
    s2=np.exp(np.array([np.interp(k,np.arange(n),q) for q in np.log(sp)]));a2=np.array([np.interp(k,np.arange(n),q) for q in ap])
    return pw.synthesize(np.clip(g,0,700),s2,a2,r)
def limpia(x,r,fin=.12):
    a=np.abs(x);k=np.where(a>.02*a.max())[0];x=x[max(0,k[0]-int(.03*r)):k[-1]+int(fin*r)]
    return x/np.sqrt(np.mean(x[np.abs(x)>.02*np.abs(x).max()]**2))*.14
