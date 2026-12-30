# El secreto de Joel   (toma, segundos)  o  (toma, [(quién, texto, subtítulos, vel, tono)], antes, después, pausa)
# Las frases de Joel son su voz real (pedacitos de un audio suyo, con ok de la familia): ver REAL. No regrabarlas ni imitarlas.
import sys,os
sys.path.insert(0,'../largo')
from gui import *
def L(q,x,s=None,v=1,t=1):return (q,x,s or [x.upper().replace('...','…').rstrip('.')],v,t)
REAL={'gancho_0','apagon_1','interro_1','pista_0','ayuda_0','confiesa_0'}
T=[
('gancho',[L('joel','Chicos, hoy me gustaría decirles a ustedes...',['CHICOS…','HOY ME GUSTARÍA','DECIRLES A USTEDES…'])],1.1,1.5,0),
('apagon',[L('mia','¿Qué ibas a decir?'),L('joel','Otro día le voy a confesar.')],1.5,1.2,.5),
('titulo',3.6),
('ronda',[L('mia','¡Nos dejó con la intriga!'),L('camilo','¡Yo así no puedo vivir!'),L('uma','Caso número dos.')],1.0,1.0,.4),
('interro',[L('uma','¿Qué vas a confesar?'),L('joel','Yo tengo muchos nervios.')],1.6,.5,.6),
('tiembla',5.6),
('pista',[L('joel','No la puedo enseñar, porque no puedo llevar celular.',['NO LA PUEDO ENSEÑAR','PORQUE NO PUEDO LLEVAR CELULAR']),L('uma','Dijo: la.',['DIJO: "LA"']),L('mia','¿La qué?')],.8,1.3,.8),
('tpelota',[L('camilo','¡La pelota! ¡Pinchó la pelota!',['¡LA PELOTA!','¡PINCHÓ LA PELOTA!'])],.5,3.2,0),
('ttorta',[L('mia','¡La torta de la abuela!')],.5,3.4,0),
('tnave',[L('abiel','La nave. Joel es un extraterrestre.',['LA NAVE','JOEL ES UN EXTRATERRESTRE'])],.5,3.4,0),
('theo',2.8),
('papel',[L('mia','¡Está escondiendo un papel!')],3.2,1.0,0),
('patio',[L('abiel','Hay un solo problema.')],1.2,3.0,0),
('quienva',[L('uma','¿Quién va?'),L('camilo','¿Por qué yo?')],.6,1.4,1.5),
('corre1',[L('camilo','¡Ay!')],3.0,1.6,0),
('letrah',[L('uma','Una hache.'),L('abiel','De helicóptero.')],1.0,1.1,.4),
('plan2',[L('abiel','Está todo calculado.')],1.0,.8,0),
('corre2',[L('abiel','¡Ay!')],2.6,1.4,0),
('letrao',[L('mia','Hache, o... ¡Hospital!',['H, O…','¡HOSPITAL!'])],.9,1.3,0),
('arbusto',[L('mia','No me ve. No me ve.',['NO ME VE','NO ME VE']),L('mia','¡Ay!')],1.6,1.4,1.7),
('letral',[L('camilo','Hol... ¡Se va a Holanda!',['HOL…','¡SE VA A HOLANDA!'])],1.0,1.0,0),
('holanda',[L('mia','¡No te vayas, Joel!')],2.6,2.4,0),
('llanto',3.4),
('duelo1',5.2),
('duelo2',[L('uma','Permiso.')],.8,1.6,0),
('duelo3',[L('uma','Ay.')],1.8,1.6,0),
('arma',[L('camilo','¿Hola?'),L('abiel','¿Hola qué?')],2.4,1.4,.5),
('puerta',4.2),
('ayuda',[L('joel','¿Me pueden ayudar?')],1.2,1.6,0),
('confiesa',[L('joel','Otro día le voy a confesar que ella me gusta.',['OTRO DÍA LE VOY A CONFESAR','QUE ELLA ME GUSTA'])],1.4,2.6,0),
('eraeso',[L('camilo','¿No te vas a Holanda?'),L('mia','Qué susto, Joel.')],.8,1.0,.6),
('consejo',[L('mia','Decile hola, y listo.')],1.8,2.4,0),
('cerrado',[L('uma','Caso cerrado.')],.8,1.8,0),
('come',4.4),
('hola',[L('claudio','Hola.')],1.4,1.2,0),
('laisa',[L('laisa','¡Hola! ¡Hola!')],.8,1.0,0),
('huye',4.0),
]
if __name__=='__main__':graba(T)
