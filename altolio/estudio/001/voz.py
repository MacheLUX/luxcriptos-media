import json,numpy as np,soundfile as sf,librosa
from kokoro_onnx import Kokoro
V='../modelos/';K=Kokoro(V+'kokoro-v1.0.onnx',V+'voices-v1.0.bin')
# quien, texto, subtitulo
G=[('n','¡Zapi tiene zapatillas nuevas! ¡Y son súper rápidas!',['¡ZAPI TIENE','ZAPATILLAS NUEVAS!','¡Y SON SÚPER RÁPIDAS!']),
('z','¡Caracol! ¡Te juego una carrera!',['¡CARACOL!','¡TE JUEGO UNA CARRERA!']),
('c','Bueno... pero despacito.',['BUENO…','PERO DESPACITO']),
('n','¡Preparados! ¡Listos! ¡Ya!',['¡PREPARADOS!','¡LISTOS!','¡YA!']),
('n','Zapi salió como un rayo. Pero se olvidó de algo.',['ZAPI SALIÓ','COMO UN RAYO','PERO SE OLVIDÓ DE ALGO…']),
('n','Los cordones... ¡no se los ató!',['LOS CORDONES…','¡NO SE LOS ATÓ!']),
('z','¡Eh! ¡Mis zapatillas! ¡Vuelvan!',['¡EH!','¡MIS ZAPATILLAS!','¡VUELVAN!']),
('n','Las zapatillas siguieron corriendo solas. ¿Y a quién encontraron?',['LAS ZAPATILLAS','SIGUIERON SOLAS','¿Y A QUIÉN ENCONTRARON?']),
('c','¡Uy! Me quedan justo.',['¡UY!','ME QUEDAN JUSTO']),
('n','¡Y ganó Caracol!',['¡Y GANÓ CARACOL!']),
('n','Zapi, ¿qué aprendiste hoy?',['ZAPI…','¿QUÉ APRENDISTE HOY?']),
('z','¡Que tengo ocho patas, y no sé hacer ni un moño!',['¡QUE TENGO OCHO PATAS','Y NO SÉ HACER','NI UN MOÑO!'])]
CF={'n':('ef_dora',.98,1.5),'z':('em_alex',.98,6.5),'c':('em_santa',.88,-2)}
R=[]
for i,(q,g,s) in enumerate(G):
    vo,sp,p=CF[q];x,r=K.create(g,voice=vo,speed=sp,lang='es-419')
    a=np.abs(x);k=np.where(a>.02*a.max())[0];x=x[max(0,k[0]-int(.03*r)):k[-1]+int(.1*r)]
    x=librosa.effects.pitch_shift(x,sr=r,n_steps=p);x=x/np.sqrt(np.mean(x[abs(x)>.02]**2))*.14
    sf.write(f'voz/{i}.wav',x,r);R.append(dict(q=q,dur=len(x)/r,s=s));print(i,q,round(len(x)/r,2))
json.dump(R,open('v.json','w'),ensure_ascii=False)
