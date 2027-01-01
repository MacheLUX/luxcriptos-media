# La taza   (toma, segundos)  o  (toma, [(quién, texto, subtítulos, vel, tono)], antes, después, pausa)
# Basada en algo que le pasó a la familia. Joel le cuenta a la abuela lo del escorpión y cada vez es más grande.
# DESGLOSE (cámara | acción | sonido)
#  gancho    primerísimo plano, zoom | Joel entra corriendo, sombra de escorpión en la pared | golpe grave
#  perro     general, seguimiento    | lo que imagina: un escorpión-perro persigue a Mache en el patio | ladridos
#  galletita plano medio, 1ª persona de Joel | Alicia en su mundo, revuelve el té y acerca galletitas | cucharita
#  auto      desde abajo             | el escorpión-auto frena encima de la cámara, faros y bocina | frenada
#  edificio  gran general            | noche, ciudad, tiembla todo, el monstruo tapa la luna | trueno, órgano
#  heroe     primer plano heroico    | Mache con capa y escoba | viento, fanfarria
#  salto     cámara lenta, contraluz | salta contra el monstruo | silencio y latido
#  valiente  medio, dos personajes   | Joel sentado: "fue re valiente" | silencio
#  silla     fija, general           | la realidad: Mache arriba de una silla, un bichito, Laisa mira | raya de disco
#  taza      desde arriba            | con una escoba larguísima empuja la taza | clac
#  mano      primer plano de manos y suben las caras | Joel le da la mano | cajita de música
#  pregunta  zoom lento a Joel       | se corta la música
#  quieta    fija, silencio          | Alicia con la taza en la boca, baja los ojos. Claudio espía por la ventana
#  adentro   1ª persona de Alicia    | mira adentro de la taza
#  pasa      fija                    | por atrás pasa Zapi mojado, con el saquito de té de sombrero
#  final     general, desde abajo    | Alicia arriba de la silla con Mache (que nunca se bajó). Joel come una galletita
import sys
sys.path.insert(0,'../largo')
from gui import *
def L(q,x,s=None,v=1,t=1):return (q,x,s or [x.upper().replace('...','…').rstrip('.')],v,t)
T=[
('gancho',[L('joel','¡Abuela! ¡El tío encontró un escorpión!',['¡ABUELA!','¡EL TÍO ENCONTRÓ','UN ESCORPIÓN!'])],.04,.1,0),
('perro',[L('joel','¡Era grande como un perro!',['¡ERA GRANDE','COMO UN PERRO!'])],.1,.85,0),
('galletita',[L('alicia','Ajá. ¿Querés una galletita?',['AJÁ','¿QUERÉS UNA GALLETITA?'])],.3,.15,0),
('auto',[L('joel','¡No! ¡Como un auto!',['¡NO!','¡COMO UN AUTO!'])],.05,.75,0),
('edificio',[L('joel','¡Como un edificio!')],.35,1.15,0),
('heroe',[L('mache','¡Atrás, bestia!')],.45,.2,0),
('salto',1.5),
('valiente',[L('joel','El tío fue re valiente.',['EL TÍO FUE','RE VALIENTE'])],.3,.45,0),
('silla',[L('mache','¡Mamá! ¡Mamá!',['¡MAMÁ!','¡MAMÁ!'])],.3,1.75,0),
('taza',[L('joel','Y lo tapó con una taza.',['Y LO TAPÓ','CON UNA TAZA'])],.45,.9,0),
('mano',[L('joel','Yo le di la mano.')],.35,1.35,0),
('pregunta',[L('joel','Abuela... ¿sabés en qué taza?',['ABUELA…','¿SABÉS EN QUÉ TAZA?'])],.25,.35,0),
('quieta',3.1),
('adentro',[L('alicia','Acá no hay nada.')],.75,.3,0),
('pasa',4.5),
('final',[L('alicia','¡Mamá!'),L('joel','Como un edificio.')],.3,1.3,.8),
]
EN={'gancho_0':'Grandma! Uncle found a scorpion!','perro_0':'It was as big as a dog!','galletita_0':'Uh-huh. Want a cookie?','auto_0':'No! Like a car!','edificio_0':'LIKE A BUILDING!','heroe_0':'Back, beast!','valiente_0':'Uncle was SO brave.','silla_0':'MOMMY! MOMMY!','taza_0':'And he trapped it with a cup.','mano_0':'I held his hand.','pregunta_0':'Grandma... guess which cup?','adentro_0':"There's nothing in here.",'final_0':'MOMMY!','final_1':'Like a building.'}
if __name__=='__main__':graba(T)
