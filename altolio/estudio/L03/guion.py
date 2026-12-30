# Abandonaron la partida   (toma, segundos)  o  (toma, [(quién, texto, subtítulos, vel, tono)], antes, después, pausa)
import sys,os
sys.path.insert(0,'../largo')
from gui import *
def L(q,x,s=None,v=1,t=1):return (q,x,s or [x.upper().replace('...','…').rstrip('.')],v,t)
T=[
('hora',4.2),
('carpa',[L('mia','¿Listo?',None,.9,.85),L('joel','Listo.',None,.9,.85)],1.0,.5,.3),
('general',[L('mache','Equipo... hoy le ganamos al monstruo final.',['EQUIPO…','HOY LE GANAMOS','AL MONSTRUO FINAL'],.92,.92)],.9,.6,0),
('juego',4.6),
('pato',[L('joel','Tío... ¿qué tenés en la cabeza?',['TÍO…','¿QUÉ TENÉS EN LA CABEZA?']),L('mache','Un pato. Es edición limitada.',['UN PATO','ES EDICIÓN LIMITADA'])],.7,.7,.4),
('jefe',4.2),
('bomba',[L('mache','¡Tirá la bomba, Joel!',None,1,1.15),L('joel','No puedo gritar.',None,.88,.8)],.5,.5,.5),
('bombaza',[L('mache','¡La bomba! ¡La bomba!',['¡LA BOMBA!','¡LA BOMBAAA!'],.95,1.35)],.3,.9,0),
('escalera',5.4),
('dormite',[L('mia','¡Hacete el dormido!',None,1.05,.88)],.3,2.8,0),
('puerta',[L('alicia','Qué raro... Me pareció escuchar una bomba.',['QUÉ RARO…','ME PARECIÓ','ESCUCHAR UNA BOMBA'],.9,.95)],1.6,.9,0),
('zafamos',[L('joel','Zafamos.',None,.9,.85),L('mia','Roncás horrible.',None,.92,.85)],.5,.7,.4),
('luz',[L('claudio','Mmm... Luz.',['MMM…','LUZ'],.8,.9)],2.0,1.2,0),
('delator',[L('alicia','¿Qué pasa, mi amor? ¿Qué me querés mostrar?',['¿QUÉ PASA, MI AMOR?','¿QUÉ ME QUERÉS MOSTRAR?'],.95,1.02)],2.6,1.1,0),
('loros',[L('pepe','¡Tirá la bomba, Joel!'),L('lulu','¡La bomba! ¡La bomba!')],.4,.5,.2),
('pillados',[L('alicia','¿Ustedes saben qué hora es?',None,.92,.92),L('joel','¿Temprano?',None,.88,1.05)],1.4,.9,.7),
('adormir',[L('alicia','¡A dormir!',None,.95,1.1)],.3,1.0,0),
('dulces',[L('claudio','Dulces sueños.',None,.78,.88)],1.0,1.2,0),
('abandono',5.6),
('hola',[L('mache','¿Chicos?',None,.9,1),L('mache','¿Hola?',None,.85,1.05)],.8,1.4,1.3),
('solito',[L('monstruo','¿Te dejaron solo?',None,.95,1),L('mache','Ya vuelven.',None,.9,1.02)],1.4,1.0,.8),
('fogata',[L('monstruo','A mí también me dejaron.',None,.85,1)],2.6,1.2,0),
('lugares',[L('mache','Este lugar es de Joel. Y este... de Mía.',['ESTE LUGAR ES DE JOEL','Y ESTE… DE MÍA'],.88,1)],.7,1.0,0),
('horas',4.2),
('seunio',[L('mache','¡Volvió! ¡Volvió!',None,1,1.25)],2.0,.6,0),
('ataque',4.6),
('amigos',[L('monstruo','Pero... si ya éramos amigos.',['PERO…','SI YA ÉRAMOS AMIGOS'],.85,1.1)],.5,1.0,0),
('victoria',3.0),
('aprendiste',[L('mache','¡Joel! ¿Dónde aprendiste a jugar así?',['¡JOEL!','¿DÓNDE APRENDISTE','A JUGAR ASÍ?'],1,1.1)],.3,1.6,0),
('nosoy',[L('alicia','No soy Joel.',None,.78,.85)],1.0,1.3,0),
('vostambien',[L('alicia','¡Y vos también... a dormir!',['¡Y VOS TAMBIÉN…','A DORMIR!'],.9,1.12)],.3,.7,0),
('simama',[L('mache','Sí, mamá.',None,.85,1.15)],1.3,1.0,0),
('unamas',[L('alicia','Bueno. Una más... y me voy.',['BUENO','UNA MÁS… Y ME VOY'],.92,1)],2.0,1.0,0),
('manana',[L('joel','Abuela... ¿dormiste?',['ABUELA…','¿DORMISTE?'],.95,1),L('alicia','¡Shhh! ¡Tirá la bomba, Claudio!',['¡SHHH!','¡TIRÁ LA BOMBA, CLAUDIO!'],1,1.12)],2.4,3.2,.7),
]
if __name__=='__main__':graba(T)
