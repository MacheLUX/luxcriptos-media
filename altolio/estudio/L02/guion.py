# El cruce   (toma, segundos)  o  (toma, [(quién, texto, subtítulos, vel, tono)], antes, después, pausa)
import sys,os
sys.path.insert(0,'../largo')
from gui import *
def L(q,x,s=None,v=1,t=1):return (q,x,s or [x.upper().replace('...','…').rstrip('.')],v,t)
T=[
('desierto',5.2),('ojosj',2.3),('ojosc',2.3),
('bici',[L('joel','Si no vuelvo... cuidame la bici.',['SI NO VUELVO…','CUIDAME LA BICI'],.9,.95),L('mia','No tenés bici.')],.5,.8,.45),
('titulo',3.6),
('sal',[L('alicia','¡Chicos! ¿Me traen la sal de la otra casa? Es un segundito.',['¡CHICOS!','¿ME TRAEN LA SAL','DE LA OTRA CASA?','ES UN SEGUNDITO'])],.9,.3,0),
('baile',[L('alicia','¡Ay, mirá qué divino mi gallito!',['¡AY, MIRÁ QUÉ DIVINO','MI GALLITO!'],1,1.05)],2.6,1.3,0),
('doscaras',6.4),
('santo',[L('joel','Abuela... ese gallo es malo.',['ABUELA…','ESE GALLO ES MALO'],.95,1),L('alicia','¿Claudio? ¡Si es un santo!',['¿CLAUDIO?','¡SI ES UN SANTO!'])],.3,.5,.4),
('ida',[L('joel','¿Viste? No pasó nada.',['¿VISTE?','NO PASÓ NADA']),L('mia','Demasiado fácil.',None,.88,.92)],2.0,.7,.6),
('tesoro',[L('mia','La sal.',None,.8,.95)],1.3,1.0,0),
('lejos',[L('joel','Tranquila. Está lejísimos.',['TRANQUILA','ESTÁ LEJÍSIMOS'])],1.0,.6,0),
('parpadeo',6.6),
('cuenta',[L('mia','A la cuenta de tres. Uno... dos... ¡tres!',['A LA CUENTA DE TRES','UNO…','DOS…','¡TRES!'],.95,1)],.3,.1,0),
('solo',[L('joel','¿Mía?',None,.85,1.05)],1.6,1.1,0),
('vuelve',2.6),
('contando',[L('joel','¡No saliste!',None,1,1.1),L('mia','Me quedé contando.',None,.95,1)],.35,.8,.45),
('maiz',[L('joel','No pestañea.',None,.85,.9)],2.7,1.2,0),
('armadura',[L('joel','No puedo mover las piernas.',None,1,1),L('mia','Yo no veo nada.')],1.4,.3,.3),
('caen',2.4),
('anos',[L('joel','¿Cuánto tiempo pasó?',None,.85,.85),L('mia','Siete minutos.',None,.85,.88)],1.9,1.0,.6),
('pruebas',[L('mia','Nadie nos cree. Necesitamos pruebas.',['NADIE NOS CREE','NECESITAMOS PRUEBAS'],.98,.95)],.5,.5,0),
('filma',[L('joel','¡Filmá! ¡Filmá!',None,1.05,1.15)],.7,2.0,0),
('miranvideo',[L('oscar','A ver ese gallo asesino.',['A VER ESE','GALLO ASESINO']),L('alicia','¡Ay! ¡Está bailando!',['¡AY!','¡ESTÁ BAILANDO!'],1,1.1)],.3,1.0,2.0),
('oscarva',[L('oscar','Yo les muestro. Es un amor.',['YO LES MUESTRO','ES UN AMOR'])],1.3,1.2,0),
('pic',[L('oscar','¿Ven? Un am...',['¿VEN? UN AM…'],.95,1),L('oscar','¡Ay!',None,1.1,1.45)],.5,.7,.25),
('besito',[L('oscar','Fue... un besito.',['FUE…','UN BESITO'],.85,1)],.9,.9,0),
('enfria',[L('alicia','¡Chicos! ¡Se enfría la comida!',['¡CHICOS!','¡SE ENFRÍA LA COMIDA!'],1,1.12)],.3,.4,0),
('ahora',[L('joel','Es ahora... o nunca.',['ES AHORA…','O NUNCA'],.88,.92),L('mia','Esta vez salgo.',None,.92,.95)],.7,.7,.5),
('carrera',8.0),
('salvuela',[L('joel','¡Laaaa saaaal!',['¡LAAA SAAAL!'],.62,.72)],1.0,1.0,0),
('laisa',[L('joel','Laisa...',['LAAAISA…'],.65,.95),L('laisa','¡Mimo!',None,1,1.05)],.4,2.4,.9),
('entran',[L('mia','¡Llegamos! ¡Con la sal!',['¡LLEGAMOS!','¡CON LA SAL!'],1,1.1)],1.6,.6,0),
('aceite',[L('alicia','Mmm... ¿Y el aceite?',['MMM…','¿Y EL ACEITE?'],.9,1)],1.5,.9,0),
('ventana',4.2),
('pasillo',6.2),
('grito',[L('oscar','¡Aaaay!',[''],.8,1.5)],.5,.6,0),
('pobrecito',[L('alicia','¡Pobrecito! ¡Lo asustaste!',['¡POBRECITO!','¡LO ASUSTASTE!'],1,1.05)],1.2,3.4,0),
]
if __name__=='__main__':graba(T)
