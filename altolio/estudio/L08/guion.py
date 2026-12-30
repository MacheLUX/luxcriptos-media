# El secreto de Joel   (toma, segundos)  o  (toma, [(quién, texto, subtítulos, vel, tono)], antes, después, pausa)
# Las frases de Joel son su voz real (pedacitos de audios suyos, con ok de la familia): ver REAL. No regrabarlas ni imitarlas.
# No se nombra a nadie de afuera de la familia ni se dice escuela, barrio, edad ni recorrido.
import sys,os
sys.path.insert(0,'../largo')
from gui import *
def L(q,x,s=None,v=1,t=1):return (q,x,s or [x.upper().replace('...','…').rstrip('.')],v,t)
REAL={'gancho_0','apodo_0','apodo_1','interro_1','perdi_0','llorar_0','aguante_0','cai_0','salvo_0','hablo_0','confiesa_0','fin_0'}
T=[
('gancho',[L('joel','Chicos, hoy me gustaría decirles a ustedes...',['CHICOS…','HOY ME GUSTARÍA','DECIRLES A USTEDES…'])],1.2,1.3,0),
('apodo',[L('joel','¿Ustedes quieren que ponga un apodo?',['¿USTEDES QUIEREN','QUE PONGA UN APODO?']),L('joel','Pepito, no sé.')],.5,.9,1.3),
('escucha',[L('mia','¿Quién es Pepito?'),L('camilo','¡Un monstruo!'),L('uma','Caso número dos.')],1.0,1.0,.35),
('titulo',3.4),
('tmons',[L('camilo','Con tres cabezas. ¡Y una es de otro!',['CON TRES CABEZAS','¡Y UNA ES DE OTRO!'])],.6,1.8,0),
('tvirus',[L('abiel','Según el celu, es un virus.',['SEGÚN EL CELU…','ES UN VIRUS'])],.7,2.2,0),
('interro',[L('uma','¿Dónde está Pepito?'),L('joel','Yo tengo muchos nervios.')],1.4,.5,.6),
('tiembla',5.4),
('papel',[L('mia','¡Está escondiendo un papel!')],3.0,.9,0),
('santo',[L('alicia','¡Ay, pero qué dulce es este gallo!',['¡AY, PERO QUÉ DULCE','ES ESTE GALLO!'])],1.6,1.6,0),
('cambia',3.8),
('quienva',[L('uma','¿Quién va?'),L('camilo','¿Por qué yo?')],.6,1.3,1.5),
('corre1',[L('camilo','¡Ay!')],2.8,1.5,0),
('plan2',[L('abiel','Está todo calculado.')],1.0,.6,0),
('corre2',[L('abiel','¡Ay!')],2.4,1.3,0),
('arbusto',[L('mia','No me ve. No me ve.',['NO ME VE','NO ME VE']),L('mia','¡Ay!')],1.5,1.3,1.6),
('duelo1',4.4),
('duelo2',[L('uma','Permiso.')],.8,1.6,0),
('duelo3',[L('uma','Ay.')],1.8,1.6,0),
('arma',[L('uma','Es un dibujo.'),L('camilo','¿Y Pepito cuál es?')],2.4,1.2,.5),
('puerta',[L('mia','Joel... contanos.')],3.2,1.0,0),
('perdi',[L('joel','Yo me perdí ahí.')],2.2,1.6,0),
('llorar',[L('joel','Y a punto de llorar.')],.8,.6,0),
('aguante',[L('joel','Me aguanté.')],1.6,1.6,0),
('ella',4.6),
('cai',[L('joel','Yo me caí.')],.6,4.2,0),
('salvo',[L('joel','Es que tengo un compañero que me salvó la tonta vida.',['ES QUE TENGO UN COMPAÑERO','QUE ME SALVÓ','LA TONTA VIDA'])],2.0,1.5,0),
('hablo',[L('joel','Ella me habló.')],1.4,4.0,0),
('confiesa',[L('joel','Otro día le voy a confesar que ella me gusta.',['OTRO DÍA LE VOY A CONFESAR','QUE ELLA ME GUSTA'])],1.4,2.4,0),
('eraeso',[L('camilo','¿Entonces Pepito no muerde?'),L('uma','Caso cerrado.')],.9,1.2,.6),
('consejo',[L('mia','Mañana decile hola. Y listo.',['MAÑANA DECILE HOLA','Y LISTO'])],1.6,2.4,0),
('ala',[L('mia','¡Miren! ¡Se hizo bueno!',['¡MIREN!','¡SE HIZO BUENO!'])],2.4,1.6,0),
('pica',[L('camilo','¡Ay!')],.9,2.8,0),
('fin',[L('joel','No hay capítulos. Bye bye, hasta pronto.',['NO HAY CAPÍTULOS','BYE BYE, HASTA PRONTO'])],1.4,2.2,0),
]
EN={'gancho_0':"Guys, today I'd like to tell you...",'apodo_0':'Should I use a nickname?','apodo_1':"Pepito... I don't know.",'escucha_0':"Who's Pepito?",'escucha_1':'A monster!','escucha_2':'Case number two.','tmons_0':"With three heads. And one isn't his!",'tvirus_0':"According to my phone, it's a virus.",'interro_0':'Where is Pepito?','interro_1':"I'm really nervous.",'papel_0':"He's hiding a note!",'santo_0':"Aww, what a sweet rooster!",'quienva_0':"Who's going?",'quienva_1':'Why me?','corre1_0':'Ouch!','plan2_0':"It's all calculated.",'corre2_0':'Ouch!','arbusto_0':"He can't see me. He can't see me.",'arbusto_1':'Ouch!','duelo2_0':'Excuse me.','duelo3_0':'Ouch.','arma_0':"It's a drawing.",'arma_1':'Which one is Pepito?','puerta_0':'Joel... tell us.','perdi_0':'I got lost.','llorar_0':'I was about to cry.','aguante_0':'I held it in.','cai_0':'And I fell.','salvo_0':'A classmate saved my silly life.','hablo_0':'She talked to me.','confiesa_0':"One day I'll tell her that I like her.",'eraeso_0':"So Pepito doesn't bite?",'eraeso_1':'Case closed.','consejo_0':"Just say hi tomorrow. That's it.",'ala_0':'Look! He turned good!','pica_0':'Ouch!','fin_0':'No more episodes. Bye bye, see you soon.'}
if __name__=='__main__':graba(T)
