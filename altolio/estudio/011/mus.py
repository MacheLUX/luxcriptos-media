exec(open('../largo/musini.py').read())
# MÚSICA: una distinta por escena, con silencio en lo de Alicia, en "fue re valiente" y antes del remate
trem(I['gancho'],E['gancho']-.1,50,.8)
carrera(I['perro'],E['perro'],184)
rock(I['auto'],E['auto'],150,1)
villano(I['edificio'],E['edificio'],96,1.25)
fanf(I['heroe']+.72,9);trem(I['heroe'],I['heroe']+.7,45,.9)
tenso(I['taza'],vf('taza')+.05,112)
cuna(I['mano']+.1,E['mano'],88,1.2)
drone(I['pregunta'],E['pregunta'],36,1.1)
normaliza()
# EFECTOS
a=I['gancho'];put(S,a,wh(.3),.9);tac(a+.12,1.1);put(S,a+.25,sl(90,45,1.6),.5);tac(a+1.35,.9)
a=I['perro'];corre_(a,E['perro'],.1,.8);[rl('perro',vo('perro')+.9+i*.62,.55,0,.5) for i in range(3)];rl('jadeo',a+.1,.4,0,1.0)
a=I['galletita'];[put(S,a+.05+i*.19,din(2300+120*(i%3),.18),.16) for i in range(4)];put(S,vo('galletita')+.55,wh(.35),.6);tac(vo('galletita')+1.05,.5)
a=I['auto'];put(S,a+.02,sl(70,190,1.0),.55);put(S,a+.02,sl(105,285,1.0),.25);put(S,a+.95,raya(.45),1.0);put(S,a+1.05,sl(1500,900,.4),.18);tac(a+1.1,1)
for i in range(4):
    t=a+1.16+i*.55
    if t<E['auto']-.2:put(S,t,np.tanh(3*(np.sin(2*np.pi*392*tm(.3))+np.sin(2*np.pi*494*tm(.3))))*adsr(tm(.3),.3,.01,.04),.28)
a=I['edificio'];[put(S,a+i*.62,golpe(),1.5) for i in range(int((E['edificio']-a)/.62)+1)];[put(S,a+i*.62+.02,crunch(),.5) for i in range(7)];rl('trueno',a+1.5,.5,0,2.2);rl('trueno2',a+2.55,.35,0,1.2)
a=I['heroe'];rl('viento',a,.45,0,min(2.7,E['heroe']-a));put(S,a+.72,wh(.3),1.2);put(S,a+.8,din(1175,.5),.3)
a=I['salto'];put(S,a+.02,wh(.9),1.1)
for i in range(3):put(S,a+.35+i*.62,kick(),1.1);put(S,a+.35+i*.62+.18,kick(),.7)
put(S,E['salto']-.5,sl(200,1400,.48),.22)
a=I['valiente'];rl('sorbo',a+.02,.35,0,.45);rl('sorbo',vf('valiente')+.1,.45,0,.5)
a=I['silla'];put(S,a+.02,raya(.4),1.1);[put(S,a+.1+i*.09,crunch(),.22) for i in range(int((E['silla']-a)/.09))];rl('jadeo',vf('silla')+.05,.4,0,1.2);put(S,vf('silla')+.45,wh(.28),1);put(S,vf('silla')+.78,din(1760,.5),.25);[put(S,vf('silla')+.9+i*.11,pop1(1500),.12) for i in range(4)]
a=I['taza'];c=vf('taza')+.12;[put(S,a+.1+i*.3,escob(.2),.5) for i in range(int((c-a)/.3))];[put(S,x,pop1(1400+200*(i%2)),.13) for i,x in enumerate(np.arange(a,c-.1,.09))]
put(S,c,golpe(),1.2);put(S,c,din(1320,.5),.7);put(S,c+.01,crunch(),.9);[put(S,c+.12+i*.11,din(1250,.15),.3-.08*i) for i in range(3)];put(S,c+.45,wh(.35),.7)
a=I['mano'];[put(S,a+i*.07,crunch(),.16) for i in range(12)];put(S,a+2.2,din(1568,.6),.18)
a=I['pregunta'];put(S,vf('pregunta')+.1,golpe(),1.2)
a=I['quieta'];rl('sorbo',a+.1,.5,0,.6);put(S,a+.75,gota(260),.9)
[put(S,a+1.0+i*.5,coc(900 if i%2 else 1150),.35) for i in range(5)]   # el reloj de la cocina
put(S,a+1.0,pop1(420),.5);put(S,a+2.9,din(1900,.2),.3)
a=I['adentro'];put(S,a+.1,wh(.5),.5);put(S,a+1.0,gota(600),.5);put(S,vf('adentro')+.25,gota(480),.35)
a=I['pasa'];put(S,a+.15,wh(.7),.35)   # suspiro de alivio
def ojot(t,i):put(S,t,boing(520+90*(i%2),.12),.45);put(S,t+.02,agua(.14),.35)   # zapatillas mojadas
[ojot(a+.5+i*.2,i) for i in range(7)];[put(S,a+1.9+i*.07,escob(.07),.7) for i in range(9)];put(S,a+2.55,gota(800),.4)
[ojot(a+2.95+i*.2,i) for i in range(4)];put(S,a+3.72,din(2093,.5),.25);put(S,a+3.9,sl(160,640,.75),.45);tac(a+3.9,.8)
a=I['final'];stinger(S,a+.05,1.1);tac(a+.15,1.2);x,q=sf.read('voz/silla_0.wav');x=x[:int(.95*q)];n=int(len(x)*sr/q);put(S,vo('final')+.03,np.interp(np.arange(n)/sr,np.arange(len(x))/q,x),1.0)
rl('gallo3',vf('final',0)+.05,.4,0,.7)
put(S,vo('final',1)-.28,sl(80,45,1.2),.4)
f=vf('final')+.42;[put(S,f+i*.3,mord(),1.0-.1*i) for i in range(5)];put(S,E['final']-.22,pop1(600),.3)
cierra(TELE=(),ECO=('heroe','salto'))
