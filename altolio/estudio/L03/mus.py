exec(open('../largo/musini.py').read())
def snore(t,g=.7,r=1):rl('ronca1',t,g,1.05,1.7,r)
# --- música
tr('hora','hora',noir,84,.8,0);tr('carpa','carpa',tenso,100);tr('general','general',lambda a,z:(rock(a+.2,z,140,.8),stinger(S,a+.1,.7)))
tr('juego','pato',chip,152,1.3);tr('jefe','jefe',lambda a,z:(drone(a,z,28,1.4),trem(a+.4,a+2.1,50,1.2),villano(a+2.1,z,120,1.2)))
tr('bomba','bombaza',chip,176,1.1);tr('escalera','escalera',drone,31,1.2);tr('puerta','puerta',lambda a,z:put(M,a,contra(98,.8),.4))
tr('luz','luz',lambda a,z:(noir(a,a+1.7,88,.7,0),villano(a+1.7,z,96,1.1)));tr('delator','delator',cuna,96,1.3)
tr('pillados','pillados',lambda a,z:drone(a+.5,z-.0,30,.9));tr('dulces','dulces',villano,88,1.1)
tr('abandono','abandono',lambda a,z:(chip(a,a+1.5,176,1.1),chip(a+1.7,z,96,.8,1)));tr('solito','lugares',chip,84,1.0,1);tr('horas','horas',chip,120,1.0)
tr('seunio','seunio',lambda a,z:(trem(a+.4,a+1.6,62,.8),fanf(a+1.65,1.0)));tr('ataque','ataque',lambda a,z:(drone(a,a+.8,33,.8),rock(a+.8,a+3.1,184,1.5)))
tr('amigos','amigos',chip,72,1.1,1);tr('victoria','victoria',lambda a,z:(fanf(a+.1,1.2),chip(a+.9,z,176,1.2)));tr('aprendiste','aprendiste',lambda a,z:chip(a,a+max(1,z-a-1.5),160,.5))
tr('nosoy','nosoy',lambda a,z:trem(a+.3,z-.6,44,.9));tr('unamas','unamas',cuna,84,1.0);tr('manana','manana',alegre,126)
normaliza()
# --- ambiente real
for x,y in(('hora','carpa'),('escalera','zafamos'),('luz','luz'),('hola','hola'),('nosoy','nosoy'),('unamas','unamas')):
    if H(x,y):amb('grillos',I[x],E[y],.13)
if H('fogata','horas'):amb('fuego',I['fogata'],E['horas'],.28);amb('grillos',I['fogata'],E['horas'],.10)
if H('general'):amb('teclas',I['general'],E['general'],.22)
if H('manana'):amb('pajaros2',I['manana'],E['manana'],.14)
# --- efectos
a=I['hora'];put(S,a+1.7,wh(1.0),.3);put(S,a+.3,din(392,1.8),.2);put(S,a+1.0,din(330,1.8),.2)
a=I['carpa'];put(S,a+.05,cris(),.2);[put(S,a+.2+i*.2,bip(600+i*120,900+i*120),.10) for i in range(4)]
a=I['juego'];[(put(S,a+q-.35,sl(900,200,.35),.15),tac(a+q+.33,.9),put(S,a+q+.33,bip(200,90,.2),.4)) for q in(.4,.8,1.3)];put(S,a+2.3,bip(500,1400,.3),.4)
a=I['pato'];put(S,vo('pato',1)-.1,graz(),.5);put(S,vf('pato',1)+.15,graz(),.6)
a=I['jefe'];rl('trueno2',a+.3,.7,0,2.0,.7);[tac(a+x,1.2) for x in(.6,1.1,1.6)];rl('trueno',a+2.1,.8,0,2);rl('gallo2',a+2.15,1.1,0,2,.62)
a=I['bombaza'];put(S,a,raya(.15),.6);tac(a+.3,.8);rl('vidrio',vf('bombaza')-.1,.5);rl('trueno2',a+.1,.3,0,1.5)
a=I['escalera']
for i in range(4):
    b=a+i*1.15+.78
    if b<E['escalera']-.1:rl('paso',b,1.0,0,None,.62);tac(b,.6);rl('puerta3',b+.03,.55 if i==2 else .22,[0,1.6,0,3][i],.9)
rl('viento',a,.22)
a=I['dormite'];put(S,a+1.35,wh(.3),.6);[snore(a+1.35+i*1.43,.9,.9+.05*i) for i in range(2)]
a=I['puerta'];rl('puerta1',a+.1,.9,.6,1.8);[snore(a+.3+i*1.43,.22) for i in range(int((E['puerta']-a)/1.43))]
a=I['zafamos'];put(S,a+.3,pop1(600),.3);put(S,a+.36,pop1(700),.3)
a=I['luz'];rl('comida',a+.3,.25,0,1.2);stinger(S,a+1.7,.8)
baile_(I['delator'],E['delator'],.9)
a=I['loros'];[put(S,a+.1+i*.33,graz(),.35) for i in range(6)];put(S,vf('loros')+.1,graz(),.6)
a=I['pillados'];rl('golpes',a+.35,.9,0,.5);tac(a+.5,1.5);rl('portazo',a+.4,.8,0,.7);rl('comida',a+1.0,.12,0,1.0)
v=vo('pillados',1);put(S,v-.15,wh(.2),.4);tac(I['adormir'],1.2);put(S,I['adormir'],raya(.2),.5)
a=I['dulces'];rl('puerta1',a+1.9,.6,0,1.3);rl('risamala',vf('dulces')+.05,.45,0,1.1,1.35)
a=I['abandono'];[(put(S,a+q,bip(700,120,.5),.6),put(S,a+q+.05,sl(500,80,.6),.3),[put(S,a+q+.5+i*.05,bip(300-i*14,200,.05),.25) for i in range(8)]) for q in(1.5,3.1)]
a=I['hola'];put(S,a+1.7,sl(420,180,1.0),.12)
a=I['solito'];tac(a+.2,.8);rl('gallo2',a+.3,.25,0,.8,.55)
a=I['lugares'];[put(S,vo('lugares')+x,pop1(300),.3) for x in(.1,1.6)]
a=I['horas'];[(put(S,a+i*1.4,din(660,.8),.25),put(S,a+i*1.4,wh(.25),.5)) for i in range(3)];snore(a+2.85,.6,.7)
a=I['seunio'];put(S,a+.4,bip(500,1300,.3),.5);[put(S,a+.5+i*.06,cris(),.15) for i in range(10)];tac(a+1.6,1.5);put(S,a+1.6,bip(160,60,.3),.6);rl('trueno2',a+1.55,.4,0,1)
a=I['ataque']
for i,x in enumerate(np.arange(.8,3.1,1/7)):put(S,a+x,wh(.13),.6);put(S,a+x+.03,crunch(),.5);put(S,a+x+.03,bip(900-(i%4)*150,200,.1),.5)
tac(a+3.1,1.8);rl('trueno',a+3.1,.8,0,1.5);rl('gallo3',a+3.15,.8,0,1.5,.6);put(S,a+3.6,din(880,1.2),.3)
a=I['amigos'];put(S,a+.1,sl(300,160,.5),.15);rl('gallo4',E['amigos']-.95,.25,0,1,.5)
a=I['victoria'];rl('aplauso',a,.35,0,3);[put(S,a+.2+i*.17,bip(900,1500,.08),.25) for i in range(14)]
a=I['nosoy'];tac(a+.5,.8);v=vf('nosoy');stinger(S,v+.1,1.2);rl('trueno',v+.15,.6,0,1.2)
a=I['vostambien'];[tac(vo('vostambien')+x,.8) for x in(0,.5)];put(S,a,raya(.2),.6)
a=I['simama'];put(S,a+1.05,wh(.4),.9);put(S,a+1.15,boing(200,.4),.3);put(S,a+1.1,bip(400,80,.4),.4)
a=I['unamas'];[put(S,a+.2+i*.45,bip(700+(i%3)*200,900,.07),.18) for i in range(9)];rl('comida',a+.6,.25,0,1.4)
a=I['manana'];rl('gallo1',a+.1,.7,0,1.5,.8);[put(S,a+2+i*.22,bip(700+(i%4)*170,1000,.06),.16) for i in range(26)];rl('gallo3',vf('manana')+.3,.9,0,2.0)
cierra(TELE=(),ECO=('solito','fogata','luz','amigos'))
