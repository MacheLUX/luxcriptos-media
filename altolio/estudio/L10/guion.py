# Nos vemos el año que viene   (toma, segundos)  o  (toma, [(quién, texto, subtítulos, vel, tono)], antes, después, pausa)
# Idea del dueño: fin de año repartidos en varias casas. Real: Alicia miraba videos, Oscar quería atención y terminó retado. Exagerado: Joel cree que no los ve por un año entero.
import sys,os
sys.path.insert(0,'../largo')
from gui import *
def L(q,x,s=None,v=1,t=1):return (q,x,s or [x.upper().replace('...','…').rstrip('.')],v,t)
T=[
('gancho',[L('mia','¡Chau, Joel! ¡Nos vemos el año que viene!',['¡CHAU, JOEL!','¡NOS VEMOS EL AÑO QUE VIENE!'])],.25,.7,0),
('congela',[L('joel','¿Un año... entero?')],1.3,1.0,0),
('titulo',3.0),
('imagina',6.3),
('mesa',3.6),
('scroll',[L('alicia','¡Ay, mirá este gatito!')],1.0,.9,0),
('sal',[L('oscar','Alicia... ¿me pasás la sal?',['ALICIA…','¿ME PASÁS LA SAL?'])],.5,2.9,0),
('luces',[L('oscar','¿No me notás nada?'),L('alicia','Qué lindo, Oscar.')],1.3,1.5,.6),
('sergy',[L('sergy','¡Hasta el año que viene, guachín!',['¡HASTA EL AÑO QUE VIENE,','GUACHÍN!'])],.7,.7,0),
('diego',[L('diego','¡El año que viene, Joel! ¡Estoy trabajando!',['¡EL AÑO QUE VIENE, JOEL!','¡ESTOY TRABAJANDO!'])],.6,.6,0),
('abiel',[L('abiel','Tranquilo, Joel. Técnicamente, son cinco...',['TRANQUILO, JOEL','TÉCNICAMENTE, SON CINCO…'])],.6,1.5,0),
('cinco',[L('joel','¿Cinco años?',['¿¡CINCO AÑOS!?'])],.35,1.0,0),
('theo',[L('joel','Theo ya se enteró.')],2.0,1.0,0),
('baile',5.0),
('copion',[L('claudio','Ese paso es mío.')],.9,.9,0),
('estalla',[L('oscar','¡Alicia! ¡Hace tres horas que te hablo!',['¡ALICIA!','¡HACE TRES HORAS QUE TE HABLO!'])],.5,2.0,0),
('levanta',[L('alicia','Oscar... ¿vos me estás gritando?',['OSCAR…','¿VOS ME ESTÁS GRITANDO?']),L('oscar','No, mi amor.')],2.2,1.0,.8),
('reto',[L('alicia','¡Toda la tarde cocinando! ¡Cinco minutos me senté! ¡Cinco!',['¡TODA LA TARDE COCINANDO!','¡CINCO MINUTOS ME SENTÉ!','¡CINCO!'])],.4,.9,0),
('loros',[L('lulu','¡Lo retaron! ¡Lo retaron!')],.5,.7,0),
('risas',3.0),
('lloran',[L('joel','Están llorando... por mí.',['ESTÁN LLORANDO…','POR MÍ'])],1.3,1.2,0),
('espia',[L('claudio','Un año... sin nenes.',['UN AÑO…','SIN NENES'])],1.5,2.2,0),
('reino',4.2),
('cara',[L('joel','Abuela... no te olvides de mi cara.',['ABUELA…','NO TE OLVIDES DE MI CARA']),L('alicia','¿Cómo me voy a olvidar, mi amor?',['¿CÓMO ME VOY A OLVIDAR,','MI AMOR?'])],.7,1.0,.6),
('idea',3.6),
('llama',[L('oscar','Hola, Alicia.'),L('alicia','¡Ay, Oscar!')],2.0,1.6,.9),
('cuenta',[L('mache','¡Tres, dos, uno!')],.4,.1,0),
('doce',[L('brisa','¡Feliz año!')],.3,3.2,0),
('negro',3.6),
('puerta',[L('joel','¡Abuela! ¡Pasó un año!',['¡ABUELA!','¡PASÓ UN AÑO!'])],1.2,.7,0),
('abrazo',[L('alicia','¡Ay, qué grande que estás!')],.5,1.8,0),
('copa',[L('claudio','¿Ya?')],1.9,.9,0),
('final',[L('claudio','Qué rápido se pasó el año.')],1.3,3.0,0),
]
EN={'gancho_0':'Bye, Joel! See you next year!','congela_0':'A whole... year?','scroll_0':'Aww, look at this kitty!','sal_0':'Alicia... can you pass the salt?','luces_0':'Notice anything different?','luces_1':'Very nice, Oscar.','sergy_0':'See you next year, buddy!','diego_0':"Next year, Joel! I'm working!",'abiel_0':"Relax, Joel. Technically, it's five...",'cinco_0':'FIVE YEARS?!','theo_0':'Theo already knows.','copion_0':"That's MY move.",'estalla_0':"Alicia! I've been talking to you for three hours!",'levanta_0':'Oscar... are you yelling at me?','levanta_1':'No, my love.','reto_0':'I cooked all afternoon! I sat down for FIVE minutes!','loros_0':'He got in trouble! He got in trouble!','lloran_0':"They're crying... over me.",'espia_0':'A year... with no kids.','cara_0':"Grandma... don't forget my face.",'cara_1':'How could I ever forget, my love?','llama_0':'Hello, Alicia.','llama_1':'Oh, Oscar!','cuenta_0':'Three, two, one!','doce_0':'Happy New Year!','puerta_0':"Grandma! It's been a year!",'abrazo_0':"Oh my, you've grown so much!",'copa_0':'Already?','final_0':'This year just flew by.'}
if __name__=='__main__':graba(T)
