# La panza de Navidad · (toma, quién, texto, subtítulo, antes, después, vel, tono) ; sin voz: (toma, None, segundos)
T=[('manos',None,2.6),
('belen','belen','¡Coman, coman, que hay un montón!',['¡COMAN, COMAN,','QUE HAY UN MONTÓN!'],.2,.2,1,1.05),
('torre','mache','Pará, Joel... ¿todo eso es para vos?',['PARÁ, JOEL…','¿TODO ESO ES PARA VOS?'],.25,.3,1,1),
('entrada','joel','No, papá. Esto es la entrada.',['NO, PAPÁ.','ESTO ES LA ENTRADA'],.25,.45,.95,1),
('comen',None,2.3),
('pileta','sergy','¡Tranquilos, esta es mía!',['¡TRANQUILOS,','ESTA ES MÍA!'],.5,.35,1.05,1.15),
('pelota',None,1.7),
('barriga','oscar','Pura técnica.',['PURA TÉCNICA'],1.35,.4,.95,1),
('vuelta','belen','Bueno... ¿quién quiere más?',['BUENO…','¿QUIÉN QUIERE MÁS?'],.25,.95,.95,1.05),
('comen2',None,2.4),
('monte',None,3.0),
('adentro','zapi','¡Esta es mía!',['¡ESTA ES MÍA!'],1.0,.8,1,1.1),
('audio','joel','Papá... me duele muchísimo la panza.',['PAPÁ…','ME DUELE MUCHÍSIMO','LA PANZA'],.45,.25,.8,.9),
('mache','mache','¿Y qué comiste?',['¿Y QUÉ COMISTE?'],.25,.3,1,1),
('nada','joel','Nada... un sanguchito.',['NADA…','UN SANGUCHITO'],.3,.75,.85,.95),
('bandeja','joel','De cada bandeja.',['DE CADA BANDEJA'],.15,.6,.85,.9),
('banos','brisa','¡Permiso, permiso, permiso!',['¡PERMISO, PERMISO,','PERMISO!'],.35,.55,1.1,1.05),
('ocupado','laisa','¡Ocupado! ¿Me hacés un mimito en la panza?',['¡OCUPADO!','¿ME HACÉS UN MIMITO','EN LA PANZA?'],.45,.25,.95,1),
('llamada','belen','¡Chicos, sobró un montón! ¿Les llevo?',['¡CHICOS,','SOBRÓ UN MONTÓN!','¿LES LLEVO?'],.25,.1,1,1.05),
('silencio',None,1.7),
('poquito','joel','Bueno... un poquito.',['BUENO…','UN POQUITO'],.45,1.1,.85,1)]
import json,sys,re,unicodedata,difflib
def tiempos():
    J=json.load(open('v.json'));S=[0];VO=[]
    for i,x in enumerate(T):
        if x[1] is None:S.append(S[-1]+x[2]);continue
        a=S[-1]+x[4];VO.append([a,a+J[i]+.04,x[3],x[1],i]);S.append(a+J[i]+x[5])
    return S,VO
def lim(s):return re.sub('[^a-z ]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
if __name__=='__main__':
    sys.path.insert(0,'..');from elenco import *;import soundfile as sf
    from faster_whisper import WhisperModel
    W=WhisperModel('small',device='cpu',compute_type='int8');J={}
    for i,x in enumerate(T):
        if not x[1]:continue
        best=None
        for k in range(5):   # varias tomas: queda la que mejor se entiende
            y,r=voz(x[1],x[2],x[6]*(1+.03*(k%3-1)),x[7]*(1+.02*(k%2)));tx=' '.join(s.text for s in W.transcribe(librosa.resample(y,orig_sr=r,target_sr=16000).astype('float32'),language='es')[0]);p=difflib.SequenceMatcher(None,lim(tx),lim(x[2])).ratio()
            if best is None or p>best[0]+.01:best=(p,y,r,tx)
        p,y,r,tx=best;sf.write(f'voz/{i}.wav',y,r);J[i]=len(y)/r;print(i,x[1],round(J[i],2),round(p,2),tx)
    json.dump([J.get(i,0) for i in range(len(T))],open('v.json','w'));print('dura',round(tiempos()[0][-1],1))
