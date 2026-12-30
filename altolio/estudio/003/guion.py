# La panza de Navidad · (toma, quién, texto, subtítulo, antes, después, vel, tono) ; sin voz: (toma, None, segundos)
T=[('manos',None,2.6),
('belen','belen','¡Coman, coman, que hay un montón!',['¡COMAN, COMAN,','QUE HAY UN MONTÓN!'],.2,.2,1,1.05),
('torre','mache','Pará, Joel... ¿todo eso es para vos?',['PARÁ, JOEL…','¿TODO ESO ES PARA VOS?'],.25,.3,1,1),
('entrada','joel','No, tío. Esto es la entrada.',['NO, TÍO.','ESTO ES LA ENTRADA'],.25,.45,.95,1),
('comen',None,2.3),
('pileta','sergy','¡Tranquilos, esta es mía!',['¡TRANQUILOS,','ESTA ES MÍA!'],.5,.35,1.05,1.15),
('pelota',None,1.7),
('barriga','oscar','Pura técnica.',['PURA TÉCNICA'],1.35,.4,.95,1),
('vuelta','belen','Bueno... ¿quién quiere más?',['BUENO…','¿QUIÉN QUIERE MÁS?'],.25,.95,.95,1.05),
('comen2',None,2.4),
('monte',None,3.0),
('adentro','zapi','¡Esta es mía!',['¡ESTA ES MÍA!'],1.0,.8,1,1.1),
('audio','joel',[('Ay... ay... ay...',['AY… AY… AY…'],.25,.62,1.0),('Tío...',['TÍO…'],.3,.6,.95),('me duele...',['ME DUELE…'],.35,.6,.9),('la panza...',['LA PANZA…'],0,.55,.82)],None,.35,.35,1,1),
('mache','mache','¿Y qué comiste?',['¿Y QUÉ COMISTE?'],.25,.3,1,1),
('nada','joel',[('Nada...',['NADA…'],.3,.6,.88),('un sanguchito...',['UN SANGUCHITO…'],0,.68,.9)],None,.3,.75,1,1),
('bandeja','joel','De cada bandeja.',['DE CADA BANDEJA'],.15,.55,.85,.9),
('ruido','mache','Joel... ¿estás comiendo?',['JOEL…','¿ESTÁS COMIENDO?'],.95,.25,.95,1),
('pillado','joel','¡Es que es de carne!',['¡ES QUE','ES DE CARNE!'],1.75,.75,1,1.05),
('banos','brisa','¡Permiso, permiso, permiso!',['¡PERMISO, PERMISO,','PERMISO!'],.35,.55,1.1,1.05),
('ocupado','laisa','¡Ocupado! ¿Me hacés un mimito en la panza?',['¡OCUPADO!','¿ME HACÉS UN MIMITO','EN LA PANZA?'],.45,.25,.95,1),
('llamada','belen','¡Sobraron sanguchitos de carne! ¿Les llevo?',['¡SOBRARON','SANGUCHITOS DE CARNE!','¿LES LLEVO?'],.25,.1,1,1.05),
('silencio',None,1.7),
('poquito','joel','Bueno... uno solito.',['BUENO…','UNO SOLITO'],.45,1.1,.85,1)]
import json,sys,re,unicodedata,difflib
def tiempos():   # VO: inicio, fin, subtítulos, quién, toma, archivo
    J=json.load(open('v.json'));S=[0];VO=[]
    for i,x in enumerate(T):
        if x[1] is None:S.append(S[-1]+x[2]);continue
        a=S[-1]+x[4]
        for k,p in enumerate(partes(x)):
            d=J[f'{i}_{k}'];VO.append([a,a+d+.04,p[1],x[1],i,f'{i}_{k}']);a+=d+p[2]
        S.append(a+x[5])
    return S,VO
def partes(x):return x[2] if isinstance(x[2],list) else [(x[2],x[3],0,x[6],x[7])]
def lim(s):return re.sub('[^a-z ]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
if __name__=='__main__':
    sys.path.insert(0,'..');from elenco import *;import soundfile as sf
    from faster_whisper import WhisperModel
    W=WhisperModel('small',device='cpu',compute_type='int8');J={}
    for i,x in enumerate(T):
        if not x[1]:continue
        for n,p in enumerate(partes(x)):
            best=None
            for k in range(5):   # varias tomas: queda la que mejor se entiende
                y,r=voz(x[1],p[0],p[3]*(1+.03*(k%3-1)),p[4]*(1+.02*(k%2)));tx=' '.join(s.text for s in W.transcribe(librosa.resample(y,orig_sr=r,target_sr=16000).astype('float32'),language='es')[0]);q=difflib.SequenceMatcher(None,lim(tx),lim(p[0])).ratio()
                if best is None or q>best[0]+.01:best=(q,y,r,tx)
            q,y,r,tx=best
            if isinstance(x[2],list):   # dolor: voz temblorosa que se apaga
                t=np.arange(len(y))/r;w=t+.0035*np.sin(2*np.pi*5.5*t);y=np.interp(w,t,y)*(.72+.28*np.sin(2*np.pi*6.5*t))*np.linspace(1,.6,len(y))
            sf.write(f'voz/{i}_{n}.wav',y,r);J[f'{i}_{n}']=len(y)/r;print(i,x[1],round(len(y)/r,2),round(q,2),tx)
    json.dump(J,open('v.json','w'));print('dura',round(tiempos()[0][-1],1))
