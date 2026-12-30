# Nochebuena en lo de Belén   (toma, segundos)  o  (toma, [(quién, texto, subtítulos, vel, tono)], antes, después, pausa)
import sys,os
sys.path.insert(0,'../largo')
from gui import *
def L(q,x,s=None,v=1,t=1):return (q,x,s or [x.upper().replace('...','…').rstrip('.')],v,t)
T=[
('gancho',[L('joel','Es... un cascote.',['ES…','UN CASCOTE'])],2.6,1.6,0),
('titulo',3.8),
('casa',4.6),
('mesa',5.2),
('dulces',[L('rocio','¿No será mucho?'),L('belen','No, falta la quinta torta.',['NO,','FALTA LA QUINTA TORTA'])],1.6,1.0,.4),
('tiktok',[L('brisa','¡Y una, y dos!'),L('pifi','¡Pará, pará! ¡Se me voló una uña!',['¡PARÁ, PARÁ!','¡SE ME VOLÓ UNA UÑA!'])],.8,.9,1.8),
('duermen',[L('alicia','No están durmiendo. Están descansando los ojos.',['NO ESTÁN DURMIENDO','ESTÁN DESCANSANDO','LOS OJOS'])],2.6,1.0,0),
('voleyale',[L('ale','¡Punto!'),L('diego','¡Protesto!')],1.9,1.8,.9),
('reloj',[L('mia','No se mueve.'),L('uma','Lo estoy vigilando.')],1.6,1.2,.6),
('doce',[L('belen','¡Las doce! ¡Feliz Navidad!',['¡LAS DOCE!','¡FELIZ NAVIDAD!'])],.9,2.6,0),
('corren',3.8),
('pinturas',[L('mia','¡Pinturas!')],1.2,.5,0),
('pinta',[L('mia','Quietito, abuelo.')],1.0,2.2,0),
('caramelos',5.6),
('uno',[L('rocio','Theo, ¿cuántos tenés en la boca?',['THEO, ¿CUÁNTOS TENÉS','EN LA BOCA?']),L('theo','Uno.')],.5,3.0,.7),
('regalo',[L('joel','¡Es pesado! ¡Es una consola!',['¡ES PESADO!','¡ES UNA CONSOLA!'])],.8,.6,0),
('cascote',[L('joel','¿Quién me regaló un cascote?')],3.0,1.6,0),
('miradas',4.0),
('edicion',[L('mache','Es un cascote... de colección.',['ES UN CASCOTE…','DE COLECCIÓN']),L('joel','¿En serio?'),L('mache','Edición limitada.')],.6,1.0,.6),
('cacho',[L('joel','Se llama Cacho.')],1.6,1.4,0),
('pileta',[L('mache','¡Todos al agua!')],.7,1.4,0),
('mia1',[L('mache','¡Mía!'),L('mia','¿Qué?')],1.3,1.6,.35),
('mia2',[L('belen','¡Mía!'),L('mia','¿Qué?')],1.0,1.4,.35),
('puntaje',[L('uma','Dos a cero. Por mirar a Mía.',['DOS A CERO','POR MIRAR A MÍA'])],.4,.8,0),
('saque',[L('rocio','Con mucho amor.')],1.4,3.6,0),
('ola',[L('oscar','¿Ya llegó el tren?')],2.2,1.2,0),
('chau',6.2),
('silencio',3.0),
('panza',[L('joel','Tío... me duele la panza.',['TÍO…','ME DUELE LA PANZA']),L('mache','¿Qué comiste?'),L('joel','Todo.')],1.5,1.2,.6),
('mama',[L('alicia','Tu padre y tu hermana hacen cola en el baño.',['TU PADRE Y TU HERMANA','HACEN COLA EN EL BAÑO'])],.8,.6,0),
('bano',[L('oscar','¡Brisa, apurate!'),L('brisa','¡Recién entro!')],1.0,2.0,.4),
('desastre',[L('sergy','¿Terminamos?'),L('belen','Falta adentro.')],3.0,1.0,.7),
('puerta',3.6),
('timbre',[L('sergy','Listo. Ahora sí.',['LISTO','AHORA SÍ'])],1.2,1.4,0),
('sobras',[L('alicia','¡Vinimos a comer lo que sobró!',['¡VINIMOS A COMER','LO QUE SOBRÓ!'])],1.1,1.0,0),
('final',[L('theo','Dos.')],3.2,3.0,0),
]
if __name__=='__main__':graba(T)
