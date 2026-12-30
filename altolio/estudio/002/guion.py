# El gallo no me devuelve la pelota · (toma, quién, texto, subtítulo, antes, después, vel, tono) ; sin voz: (toma, None, segundos)
T=[('pov',None,2.7),
('ojos','joel','Ay, no.',['AY, NO.'],.45,.45,.85,.95),
('rincon','mia','Andá vos, que sos el valiente.',['ANDÁ VOS,','QUE SOS EL VALIENTE'],.35,.1,1,1),
('yo','joel','¿Quién? ¿Yo?',['¿QUIÉN? ¿YO?'],.15,.55,.7,1.1),
('mapa','mia','Vas en puntitas... agarrás la pelota... y volvés. ¡Re fácil!',['VAS EN PUNTITAS…','AGARRÁS LA PELOTA…','Y VOLVÉS.','¡RE FÁCIL!'],.25,.35,.95,1),
('puntitas',None,4.6),
('hojas',None,1.9),
('ojogallo','claudio','Mmm... ¿coc?',['MMM… ¿COC?'],.35,.35,.9,1),
('laisa','laisa','¡Hola! ¿Me hacés un mimo? ¿Un mimito? ¿Uno solo? ¡Dale, dale, dale!',['¡HOLA!','¿ME HACÉS UN MIMO?','¿UN MIMITO?','¿UNO SOLO?','¡DALE, DALE, DALE!'],.2,.1,1,1),
('shh','joel','Shhh... Laisa, ¡ahora no!',['SHHH…','LAISA, ¡AHORA NO!'],.1,.2,1,.85),
('pepe','pepe','¡Joel es la planta! ¡Joel es la planta!',['¡JOEL ES LA PLANTA!','¡JOEL ES LA PLANTA!'],.15,.1,1,1),
('planta','claudio','¿Planta?',['¿PLANTA?'],.75,.7,.8,.85),
('povgallo',None,2.1),
('soga',None,3.0),
('quieto',None,1.7),
('nido','claudio','Ay, mi huevito... Ya volvió papá.',['AY, MI HUEVITO…','YA VOLVIÓ PAPÁ'],1.5,.7,.85,1.12),
('caras','joel','¿Piensa que la pelota es su huevo?',['¿PIENSA QUE LA PELOTA','ES SU HUEVO?'],.5,.25,1,.95),
('papa','mia','Joel... Claudio es papá.',['JOEL…','CLAUDIO ES PAPÁ'],.2,.5,.9,.95),
('oscar','oscar','¿Alguien vio mi calzoncillo?',['¿ALGUIEN VIO','MI CALZONCILLO?'],.55,.45,1,1),
('fin','claudio','¡Shhh! Está durmiendo.',['¡SHHH!','ESTÁ DURMIENDO'],.3,1.0,.9,1)]
import json,os,sys
def tiempos():
    J=json.load(open('v.json'));S=[0];VO=[];k=0
    for i,x in enumerate(T):
        if x[1] is None:S.append(S[-1]+x[2]);continue
        a=S[-1]+x[4];VO.append([a,a+J[i]+.04,x[3],x[1],i]);S.append(a+J[i]+x[5])
    return S,VO
if __name__=='__main__':
    sys.path.insert(0,'..');from elenco import *;import soundfile as sf
    from faster_whisper import WhisperModel
    W=WhisperModel('small',device='cpu',compute_type='int8');J={}
    for i,x in enumerate(T):
        if x[1]:
            y,r=voz(x[1],x[2],x[6],x[7]);sf.write(f'voz/{i}.wav',y,r);J[i]=len(y)/r
            print(i,x[1],round(J[i],2),' '.join(s.text for s in W.transcribe(librosa.resample(y,orig_sr=r,target_sr=16000).astype('float32'),language='es')[0]))
    json.dump([J.get(i,0) for i in range(len(T))],open('v.json','w'));print('dura',round(tiempos()[0][-1],1))
