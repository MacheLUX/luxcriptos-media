# ¡Dejame dormir!   (toma, segundos)  o  (toma, [(quién, texto, subtítulos, vel, tono)], antes, después, pausa)
# Idea del dueño: Joel y Mía duermen en lo de Uma, no la dejan dormir, ella madruga, y a la vuelta los recibe Claudio.
import sys,os
sys.path.insert(0,'../largo')
from gui import *
def L(q,x,s=None,v=1,t=1):return (q,x,s or [x.upper().replace('...','…').rstrip('.')],v,t)
T=[
('gancho',[L('uma','Me la van a pagar.')],2.6,1.1,0),
('titulo',3.4),
('regla',[L('uma','Mañana entro muy temprano. A las nueve se duerme.',['MAÑANA ENTRO MUY TEMPRANO','A LAS NUEVE SE DUERME']),L('joel','¡Prometido!')],1.3,.9,.35),
('luz',[L('belen','¡Buenas noches, chicos!')],.5,1.3,0),
('dormida',[L('joel','Uma... ¿estás dormida?',['UMA…','¿ESTÁS DORMIDA?']),L('uma','Sí.')],1.5,1.3,.9),
('sed',[L('joel','Tengo sed.')],1.0,2.6,0),
('pis',[L('joel','Ahora tengo pis.')],1.0,1.7,0),
('sombra',[L('mia','Joel... hay un monstruo.',['JOEL…','HAY UN MONSTRUO'])],1.7,1.1,0),
('monst',3.8),
('campera',[L('uma','Es una campera.')],.5,2.4,0),
('ronca',5.0),
('hablan',[L('mia','Señor, yo pedí empanadas.'),L('joel','No quedan más.'),L('mia','Entonces, sanguchitos.'),L('joel','¿Dónde?')],1.3,1.3,.4),
('cinco',4.6),
('arriba',[L('belen','¡Uma! ¡Arriba, que es tarde!',['¡UMA!','¡ARRIBA, QUE ES TARDE!'])],.9,1.5,0),
('visten',4.4),
('tostada',2.8),
('auto',[L('sergy','¡Arriba ese ánimo, guachines!')],1.3,1.0,0),
('pozo',[L('joel','¿Está viva?'),L('mia','Respira.')],2.4,1.0,.6),
('pinta',[L('mia','Listo. Despierta.')],2.6,1.5,0),
('clase',4.4),
('llegan',[L('joel','Por fin... a dormir.',['POR FIN…','A DORMIR']),L('sergy','¡Chau, guachines!')],1.4,1.3,.4),
('giran',3.6),
('reloj',[L('claudio','¿Estas son horas de llegar?',['¿ESTAS SON HORAS','DE LLEGAR?'])],1.6,1.1,0),
('corre',[L('mia','¡Corré!')],.8,2.8,0),
('pico',2.6),
('puerta',[L('joel','¡Lo logramos!')],1.7,.9,0),
('cama',[L('joel','Silencio... qué lindo.',['SILENCIO…','QUÉ LINDO'])],1.7,3.3,0),
('ventana',3.2),
('otra',4.6),
('escon',5.4),
('laisa',[L('laisa','¡Mimo, mimo, mimo!')],2.2,1.6,0),
('guiso',[L('alicia','¡A comer, mis chicos!')],1.0,2.2,0),
('llama',[L('uma','¿Están dormidos?'),L('joel','Sí.')],1.7,1.3,1.0),
('trato',[L('uma','Gracias, Claudio.')],1.3,2.8,0),
('manta',[L('uma','Shhh. Ya está.',['SHHH','YA ESTÁ'])],4.4,2.6,0),
('final',[L('joel','Uma... ¿estás dormida?',['UMA…','¿ESTÁS DORMIDA?'])],1.5,3.4,0),
]
EN={'gancho_0':"They're going to pay for this.",'regla_0':'I have school very early. Lights out at nine.','regla_1':'Promise!','luz_0':'Good night, kids!','dormida_0':'Uma... are you asleep?','dormida_1':'Yes.','sed_0':"I'm thirsty.",'pis_0':'Now I need to pee.','sombra_0':"Joel... there's a monster.",'campera_0':"It's a jacket.",'hablan_0':'Sir, I ordered empanadas.','hablan_1':"We're all out.",'hablan_2':'Then, meat sandwiches.','hablan_3':'WHERE?','arriba_0':"Uma! Wake up, it's late!",'auto_0':'Rise and shine, buddies!','pozo_0':'Is she alive?','pozo_1':"She's breathing.",'pinta_0':'Done. Awake.','llegan_0':'Finally... sleep.','llegan_1':'Bye, buddies!','reloj_0':'Is this any time to come home?','corre_0':'RUN!','puerta_0':'We made it!','cama_0':'Silence... so nice.','laisa_0':'Cuddles! Cuddles! Cuddles!','guiso_0':'Lunch is ready, kids!','llama_0':'Are you asleep?','llama_1':'Yes.','trato_0':'Thank you, Claudio.','manta_0':"Shhh. That's enough.",'final_0':'Uma... are you asleep?'}
if __name__=='__main__':graba(T)
