import json,wave,subprocess,sys,numpy as np,soundfile as sf
# (texto que se lee en pantalla, texto como se pronuncia)
G=[("¿Cansado de mirar gráficos todo el día?",)*2,("El mercado no duerme. Pero tú sí lo necesitas.",)*2,
 ("Por eso creamos el bot de LUX Criptos, y opera solo. Aquí abre un long, con el stop y el objetivo ya definidos.","Por eso creamos el bot de Lux Criptos, y opera solo. Aquí abre un long, con el stop y el objetivo ya definidos."),
 ("Pasan las horas, y sigue ahí. No se cansa, ni se desespera.",)*2,("El precio llega al objetivo, y cierra solo.",)*2,
 ("Después abre un short. Y esta vez, toca el stop.",)*2,
 ("Sí, también pierde. Ningún sistema acierta siempre. Por eso el stop va primero.",)*2,("Y mientras el bot de LUX trabaja, tu día sigue.","Y mientras el bot de Lux trabaja, tu día sigue."),
 {"ig":("Conoce el bot de LUX Criptos, en luxcriptos.com","Conoce el bot de Lux Criptos, en Lux Criptos punto com."),"tt":("Es el bot de LUX Criptos. ¿Lo dejarías operar solo?","Es el bot de Lux Criptos. ¿Lo dejarías operar solo?")}]
from faster_whisper import WhisperModel
W=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
def daniela(t,o):
    from piper import PiperVoice,SynthesisConfig
    global PV
    try:PV
    except NameError:PV=PiperVoice.load('/tmp/r/voz/es_AR-daniela-high.onnx')
    with wave.open(o,'wb') as f:PV.synthesize_wav(t,f,syn_config=SynthesisConfig(length_scale=.93,noise_scale=.6,noise_w_scale=.75))
def kok(v,vel):
    def f(t,o):
        from kokoro_onnx import Kokoro
        global KK
        try:KK
        except NameError:KK=Kokoro('/tmp/r/voz/kokoro-v1.0.onnx','/tmp/r/voz/voices-v1.0.bin')
        # inglés de trading con su sonido real
        x,r=KK.create(t,voice=v,speed=vel,lang='es-419');sf.write(o,x,r)
    return f
for nom,fn in(('alex',kok('em_alex',1.0)),):
    for red in('ig','tt'):
        R=[]
        for i,g in enumerate(G):
            g=g[red] if isinstance(g,dict) else g;o=f'/tmp/r/voz/{nom}_{red}_{i}.wav';fn(g[1],o);x,r=sf.read(o);a=np.abs(x);k=np.where(a>.012*a.max()/.5)[0];x=x[max(0,k[0]-int(.03*r)):k[-1]+int(.08*r)];sf.write(o,x,r)
            n6=int(len(x)*16000/r);s,_=W.transcribe(np.interp(np.arange(n6)/16000,np.arange(len(x))/r,x).astype(np.float32),language='es',word_timestamps=True,beam_size=3);w=[(q.word.strip(),round(q.start,2),round(q.end,2)) for z in s for q in z.words]
            R.append(dict(texto=g[0],dur=len(x)/r,oido=' '.join(q[0] for q in w),palabras=w))
        json.dump(R,open(f'/tmp/r/voz/{nom}_{red}.json','w'),ensure_ascii=False);print(nom,red,round(sum(q['dur'] for q in R),1));[print('  ',round(q['dur'],2),q['oido']) for q in R]
