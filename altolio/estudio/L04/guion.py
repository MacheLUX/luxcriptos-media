# Solo chicas   (toma, segundos)  o  (toma, [(quién, texto, subtítulos, vel, tono)], antes, después, pausa)
import sys,os
sys.path.insert(0,'../largo')
from gui import *
def L(q,x,s=None,v=1,t=1):return (q,x,s or [x.upper().replace('...','…').rstrip('.')],v,t)
T=[
('fiesta',4.4),
('lista',[L('uma','¿Está en la lista?',None,.9,.92),L('sergy','Uma... es mi casa.',['UMA…','ES MI CASA']),L('uma','Nombre.',None,.9,.92),L('sergy','Sergy.'),L('uma','No figura.',None,.88,.9)],1.6,.8,.5),
('perdon',[L('belen','¡Perdón, amor! ¡Es solo chicas!',['¡PERDÓN, AMOR!','¡ES SOLO CHICAS!'],1,1.05)],.6,.9,0),
('titulo',3.6),
('velas',[L('belen','¡Hoy hacemos velas! ¡Con brillito!',['¡HOY HACEMOS VELAS!','¡CON BRILLITO!'],1,1.05)],.6,.6,0),
('brillito',[L('mia','¡Más brillito!',None,1,1.08)],.4,2.4,0),
('noticia',[L('alicia','Es un cumple solo de chicas, mi amor.',['ES UN CUMPLE','SOLO DE CHICAS, MI AMOR'],.95,1)],.6,.4,0),
('pera',4.0),
('llanto',5.0),
('paraguas',[L('oscar','Subió hasta la heladera.',None,.92,1),L('oscar','Bueno... Lo llevo.',['BUENO…','LO LLEVO'],.92,1)],1.4,.8,1.2),
('cordon',[L('joel','¿A vos tampoco te dejaron?',None,.95,1),L('sergy','Yo vivo acá.',None,.88,.95)],1.2,1.2,.7),
('plan',[L('sergy','Tranquilo. Yo me encargo.',['TRANQUILO','YO ME ENCARGO'],.95,.95)],.6,2.2,0),
('sergia',[L('sergia','Hola. Soy Sergia.',['HOLA','SOY SERGIA'],.95,1),L('uma','¿Y esa barba?',None,.92,.95),L('sergia','De familia.',None,.9,1)],1.5,1.1,.7),
('caja',[L('uma','Los regalos, al fondo.',None,.95,.95),L('uma','Los regalos no caminan.',None,.92,.95),L('joel','Este sí.',None,.95,1.05)],1.0,.9,1.3),
('afuera',3.0),
('vincha',[L('sergy','¿Ese no es Claudio?',None,1,1.1)],1.6,1.4,0),
('claudia',[L('uma','¿Nombre?',None,.92,.95),L('claudio','Clau... dia.',['CLAU…','DIA'],.85,1.35),L('uma','Pase.',None,.92,.95)],2.6,.8,.5),
('malvado',[L('claudio','Y ahora... la torta.',['Y AHORA…','LA TORTA'],.8,.88)],1.0,2.0,0),
('deseo',[L('belen','¡Pedí un deseo!',None,1,1.05)],1.6,2.6,0),
('ylatorta',[L('mia','¿Y la torta?',None,.95,1.05)],.7,.9,0),
('corrida',4.0),
('vuela',[L('sergy','¡Nooo! ¡La torta!',['¡NOOO!','¡LA TOOORTAAA!'],.66,.75)],1.6,1.4,0),
('latengo',[L('sergy','La tengo.',None,.9,1)],1.5,1.1,0),
('estatua',[L('laisa','¿Mimo?',None,.9,1)],.8,1.9,0),
('anotado',[L('uma','Bueno... Anotado.',['BUENO…','ANOTADO'],.88,.92)],2.0,.8,0),
('porcion',[L('mia','Mi deseo era que vengas.',None,.92,.98),L('joel','¿En serio?',None,.92,1.05),L('mia','No. Pero quedó lindo.',['NO','PERO QUEDÓ LINDO'],.95,1),L('mia','Bueno... un poquito sí.',['BUENO…','UN POQUITO SÍ'],.88,.95)],1.6,1.5,.8),
('vereda',5.2),
('belenafuera',[L('uma','¿Está en la lista?',None,.9,.92),L('belen','¡Pero es mi casa!',None,1,1.1),L('uma','Eso dicen todos.',None,.9,.92)],1.0,1.2,.45),
('sologallos',[L('claudio','Solo... gallos.',['SOLO…','GALLOS'],.8,.95)],2.4,3.0,0),
]
if __name__=='__main__':graba(T)
