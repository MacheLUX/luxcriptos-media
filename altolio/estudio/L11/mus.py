exec(open('../largo/musini.py').read())
def clac(t,g=1):put(S,t,crunch(),1.3*g);tac(t+.02,1.6*g);put(S,t+.01,din(1900,.12),.5*g)
def muere(t,d=.9):   # todo lo eléctrico se apaga
    put(S,t,sl(900,60,d),.5);put(S,t,sl(450,40,d),.35)
def prende(t):put(S,t,sl(90,900,.45),.4);put(S,t+.4,din(1568,.5),.35)
def cri(t,n=3,g=1):[put(S,t+.55*i,grillo(),.16*g) for i in range(n)]
def organoV(a,z):
    for n in(26,38,45,50,53):put(M,a,organo(nt(n),max(.3,z-a)),.22)
def marcha(a,z,b=.62):   # marcha fúnebre propia
    ME=[45,45,45,48,47,45,45,44,45]
    for i,n in enumerate(ME*2):
        if a+i*b<z-.3:put(M,a+i*b,cuerda(nt(n),b*1.1,.8),.34);put(M,a+i*b,cuerda(nt(n+7),b*1.1,.8),.2);put(M,a+i*b,golpe(),.35)
def aurora(a,z):   # sale el sol: acorde que crece
    d=z-a
    for n in(48,55,60,64,67,72):put(M,a,cuerda(nt(n),d,1.4)*np.linspace(.1,1,int(d*sr)),.16)
tr('gancho','nadie',lambda a,z:chip(a+.9,z-1.2,132,.8))
tr('enfria','enfria',lambda a,z:alegre(a,z,120));tr('minuto','minuto',lambda a,z:chip(a,z,160,.8));tr('hielo','hielo',lambda a,z:drama(a,z,80,.8))
tr('muybien','muybien',lambda a,z:(drone(a+.1,z,31,1.0),trem(a+.3,vo('muybien')-.1,50,1.1)))
tr('orden','orden',lambda a,z:(fiesta(a,vf('orden')+.28,140,.5),villano(a,vf('orden')+.28,96,.9)))
tr('titulo','titulo',lambda a,z:(stinger(M,a+.25,1.3),noir(a+.9,z,96,.9,0)))
tr('ojos','ojos',lambda a,z:noir(a,vf('ojos')+.4,84,.7,0));tr('grito','grito',lambda a,z:stinger(M,a+.1,1.5))
tr('enfrente','enfrente',lambda a,z:(tenso(a,vo('enfrente',1)-.15,120),fiesta(vo('enfrente',1)-.14,vo('enfrente',2)-.1,152,1.4)))
tr('caja','caja',lambda a,z:fanf(a+.1,1.3));tr('caja','caja',lambda a,z:rock(a+1.0,z,132,.6))
tr('tres','tres',lambda a,z:drama(a,z,62,.9));tr('rayita','rayita',lambda a,z:carrera(a,vf('rayita')+.35,150));tr('manos','manos',lambda a,z:cuna(a+1.35,z,66,1.1))
tr('puerta','puerta',lambda a,z:drone(a,z,35,.8));tr('sombra','sombra',lambda a,z:(trem(a+.3,vo('sombra')-.1,45,1.2),organoV(vo('sombra')-.05,vf('sombra')+.4)))
tr('discurso','discurso',lambda a,z:villano(a,z,92,1.2));tr('imagina','imagina',lambda a,z:(western(a,a+2.1,96,1.1),drama(a+2.1,a+3.9,70,.9),fanf(a+3.95,1.3)))
tr('pide','majestad',lambda a,z:villano(a+.1,z-.5,104,.9));tr('lavarropa','lavarropa',lambda a,z:funk(a,vf('lavarropa')+.25,108,1));tr('lavarropa','lavarropa',lambda a,z:carrera(vf('lavarropa')+.3,z,180))
tr('uno','uno',lambda a,z:(trem(a,vo('uno')-.1,52,1),drama(vo('uno'),z,70,1.3)));tr('entierro','entierro',lambda a,z:marcha(a,z))
tr('alto','barba',lambda a,z:noir(a,z-1.0,88,.6,0));tr('nomedigas','nomedigas',lambda a,z:cuna(a,vf('nomedigas')+.3,92,1));tr('nomedigas','nomedigas',lambda a,z:noir(vf('nomedigas')+.45,z,80,1,0))
tr('plan','plan',lambda a,z:tenso(a,z,116));tr('arma','arma',lambda a,z:rock(a,z,150,1));tr('sale','sale',lambda a,z:(funk(a,vf('sale')+.2,92,.8),aurora(vf('sale')+.25,z)))
tr('maneja','maneja',lambda a,z:tenso(a,vo('maneja')+1.2,128));tr('maneja','maneja',lambda a,z:fanf(vo('maneja')+1.3,1.2));tr('disco','disco',lambda a,z:fiesta(a,z,145,1.4))
tr('laisa','laisa',lambda a,z:(drone(a,a+.95,33,.9),alegre(a+1.0,vf('laisa')+.1,150)));tr('huye','huye',lambda a,z:carrera(a,z,184))
tr('sombras','sombras',lambda a,z:cuna(a,vf('sombras')+.3,96,1.1));tr('mesa','mesa',lambda a,z:fiesta(a,z,132,1));tr('estrellas','ojala',lambda a,z:cuna(a,z,70,1.3))
tr('arregle','arregle',lambda a,z:(tenso(a,vo('arregle')-.4,132),fanf(vo('arregle')-.1,1.3)));tr('solos','solos',lambda a,z:cuna(a+.2,vf('solos',0)+.3,60,1))
tr('solos','solos',lambda a,z:(drone(vf('solos',0)+.35,z,31,1.1),trem(vf('solos',0)+.45,vo('solos',1)-.05,50,1.1)))
tr('otravez','otravez',lambda a,z:noir(a+.5,z,92,.8,0));tr('revela','revela',lambda a,z:(trem(a,a+1.5,55,1.1),stinger(M,a+1.56,1.5)))
tr('antes','antes',lambda a,z:noir(a+.1,z,112,1.3));tr('todos','todos',lambda a,z:fiesta(vf('todos')+.3,z,156,1.3));tr('espia','espia',lambda a,z:villano(a,z,92,1.1))
tr('final','final',lambda a,z:rock(vo('final')-.1,vf('final')+.3,156,1));tr('final','final',lambda a,z:funk(vf('final')+2.5,z,120,1.1))
normaliza()
if 'orden' not in I:clac(I['ojos']-.02,1.3);muere(I['ojos'],.5)   # en el adelanto el corte de luz suena acá
for k in('fuiyo','sombra','pide','majestad','maneja','estrellas','ojala','hola','entierro','sale','tapa'):amb('grillos',I[k],E[k],.10)
a=I['gancho'];put(S,a+.02,din(1046,.5),.5)
a=I['yavoy'];[put(S,vf('yavoy',i)+.02,wh(.16),.7) for i in range(2)];[put(S,a+.1+i*.4,bip(900,1200,.07),.3) for i in range(5)]
a=I['nadie'];cri(a+.7,3,1.3);put(S,a+1.3,sl(900,500,.6),.18)
a=I['enfria'];rl('fuego',a,.3,0,1.8)
a=I['minuto'];[put(S,a+.1+i*.13,bip(400+(i%4)*150,700,.07),.35) for i in range(14)]
a=I['hielo'];rl('viento',a,.9,0,2.9);[put(S,a+.4+i*.12,din(2200+i*190,.35),.28) for i in range(7)];[put(S,a+1.25+i*.11,escob(.1),.6) for i in range(5)];rl('comida',a+1.9,.5,0,.8)
a=I['muybien'];[put(S,a+.2+i*.5,golpe(),.8) for i in range(3)];put(S,vf('muybien')+.2,din(2637,.7),.4)
v=vf('orden')+.3;clac(v);muere(v+.03);put(S,I['orden']+.2,wh(.4),.7);put(S,vo('orden')-.3,wh(.3),.9);cri(v+.9,1,1.2)
a=I['fuiyo'];put(S,a+.45,gota(300),.9)
a=I['titulo'];put(S,a+.15,wh(.25),.8);tac(a+.3,1.8);[put(S,a+.05+i*.1,pop1(400+i*90),.5) for i in range(6)]
a=I['ojos'];[put(S,a+t_,pop1(f),.9) for t_,f in((.15,420),(.35,520),(.5,620),(.65,700))];v=vf('ojos');put(S,v+.45,pop1(200),1.3);rl('jadeo',v+.5,.9,0,1.15)
a=I['grito'];rl('risasgrupo',a+.1,.01,0,.3);[put(S,a+.1,grito(f),.34) for f in(310,420,560,690)];tac(a+.1,2)
a=vo('enfrente',1);rl('risasgrupo',a-.1,.4,0,1.0);tac(vo('enfrente',2)-.1,1.5);put(S,I['enfrente']+.05,wh(.3),.6)
a=I['caja'];tac(a+.55,2.0);[put(S,a+.6+i*.06,din(1500+i*330,.25),.25) for i in range(4)];put(S,a+.9,din(2637,.6),.4)
a=I['tres'];rl('viento',a,.5,0,2.5);rl('trueno2',a+.1,.4,0,2);put(S,a+1.2,bip(500,300,.2),.5)
a=I['rayita'];v=vf('rayita');put(S,vo('rayita')-.1,bip(880,1320,.2),.5);[put(S,a+.2+i*.3,boing(220,.25),.35) for i in range(8)];put(S,v+.35,sl(900,160,.4),.6);tac(v+.74,2.4);put(S,v+.75,raya(.3),.8)
a=I['manos'];put(S,a+.7,gota(260),.6);put(S,a+1.35,din(1318,1.0),.4)
a=I['puerta'];rl('puerta2',a+.02,.8,0,1.0)
a=I['sombra'];rl('trueno',a+.3,.6,0,1.6);put(S,a+.35,wh(.9),.7);v=vf('sombra');put(S,v+.45,raya(.2),.9);put(S,v+.9,coc(900),.6)
a=I['discurso'];put(S,a+.5,pop1(500),.8);put(S,a+.5,din(1046,.4),.3)
a=I['imagina'];put(S,a+.35,sl(300,900,.7),.35);put(S,a+1.15,gota(140),1.6);muere(a+1.2,.6);rl('viento',a+2.1,.6,0,1.7);rl('aplauso',a+3.95,.5,0,1.25)
a=vo('pide',1);put(S,a+.05,pop1(600),.8);put(S,a+.85,din(1760,.7),.5);rl('comida',vf('pide')-.1,.45,0,.5)
a=I['majestad'];put(S,a+.15,wh(.35),.7);put(S,vo('majestad',1)-.05,raya(.16),.8)
a=I['lavarropa'];v=vf('lavarropa');amb('fuego',a,a+.1,.0);[put(S,a+i*.25,golpe(),.5) for i in range(7)];tac(v+.3,2);put(S,v+.3,agua(1.3),1.1);put(S,v+.75,agua(.8),.9);put(S,v+.5,boing(160,.5),.6)
a=I['uno'];[put(S,a+.1+i*.3,bip(880,880,.08),.45) for i in range(3)];put(S,a+.8,bip(600,80,.5),.8);rl('trueno2',vo('uno')+.9,.7,0,1.8)
a=I['entierro'];put(S,a+.1,din(392,1.8),.6);put(S,a+1.3,din(392,1.6),.5);[put(S,vo('entierro')-.15+i*.1,graz(),.4) for i in range(2)];rl('bebe2',vf('entierro')+.1,.01,0,.5)
a=I['hola'];cri(a+.5,3,1.6)
a=vf('alto',0);put(S,a+.15,wh(.25),.7);put(S,vf('barba')+.3,wh(.15),.8);tac(vf('barba')+.33,1.1)
a=I['nomedigas'];[put(S,a+.1+i*.5,escob(.2),.35) for i in range(4)];rl('fuego',a,.35,0,3);v=vf('nomedigas');put(S,v+.6,din(2093,.8),.6);put(S,v+.66,din(3136,.8),.4)
a=I['plan'];put(S,a+.05,pop1(500),.7);put(S,vo('plan',1)-.1,boing(260,.3),.5)
a=I['arma'];d=(E['arma']-a)/4
if d<100:
    [tac(a+i*d+.03,1.2) for i in range(4)];put(S,a+.05,boing(150,.4),.7);put(S,a+d+.05,wh(.35),1);put(S,a+2*d+.25,din(1400,.2),.5);prende(a+3*d)
v=vf('sale');rl('comida',I['sale']+.1,.5,0,.8);put(S,v+.3,sl(120,520,1.4),.25);[put(S,v+1.5+i*.09,coc(380+i*14),.3+.03*i) for i in range(11)]
a=I['canta'];rl('gallo1',a+.02,1.3,0,1.35);put(S,a+1.38,pal(),1.4);tac(a+1.38,.8);cri(a+1.6,1)
v=vf('tapa');prende(v+.2);rl('gallo2',v+.33,1.3,0,1.05);put(S,v+1.35,pal(),1.2);prende(v+1.85);rl('gallo3',v+1.96,1.3,0,.7)
a=vo('maneja');put(S,a+1.3,din(1760,.9),.6);put(S,a+1.35,din(2217,.9),.45)
a=I['disco']
for n in range(7):
    if n%2==0:rl('gallo%d'%(n%4+1),a+n*.62,1.0,.08,.5)
    put(S,a+n*.62,crunch(),.6)
a=I['laisa'];rl('jadeo',a+.1,.6,0,.9);rl('perro',a+.95,.8,0,.7);v=vf('laisa');put(S,v+.16,raya(.3),.9);[put(S,v+.3+i*.1,coc(700-i*30),.35) for i in range(8)]
a=I['huye'];corre_(a,E['huye'],.09,.7);rl('cacareo',a+.1,.01,0,.4);rl('gallo4',a+.2,.8,0,1.3);rl('perro2',a+1.2,.8,0,1.0)
v=vf('acomer');put(S,v+.35,wh(.3),1.4);tac(v+.45,2.2);[put(S,v+.5+i*.05,din(1300+i*240,.2),.25) for i in range(5)];rl('risasgrupo',v+.9,.3,0,1.1)
v=vf('sombras');rl('risanena',I['sombras']+.1,.35,0,.9);put(S,v+.3,wh(.2),.5);drone(v+.4,E['sombras'],33,.0);rl('gallo3',v+.85,.35,0,.5);put(S,v+.55,boing(120,.4),.5)
a=I['mesa'];rl('risasgrupo',a,.8,0,3.0);rl('risa',a+.4,.5,0,2.4);[put(S,a+.5+i*.7,din(1500+i*200,.3),.3) for i in range(5)]
a=I['estrellas'];put(S,a+.1,sl(2600,1100,.7),.14);[put(S,a+.9+i*.8,din(2093+i*260,.9),.12) for i in range(4)]
v=vo('arregle')-.35;clac(v,1.2);prende(v+.05);[put(S,v+.05*i,crunch(),.35) for i in range(6)]
a=I['vuelve'];clac(a+.01);put(S,a+.05,din(1046,.6),.4);[put(S,a+1.5+i*.16,bip(1100+i*120,1500+i*120,.14),.55) for i in range(4)];put(S,a+2.5,wh(.5),1.8);put(S,a+2.55,sl(300,1400,.4),.4);corre_(a+2.5,a+3.1,.05,.9);[put(S,a+3.5+i*.13,din(1700-i*90,.16),.3*(1-i*.1)) for i in range(7)]
a=I['solos'];v=vf('solos',0);[put(S,v+.5+i*.5,golpe(),.8) for i in range(3)];put(S,vf('solos')+.25,din(2637,.7),.4)
a=I['otravez'];clac(a+.02,1.3);muere(a+.05,.7);[put(S,a+.4+i*.12,pop1(420+i*80),.7) for i in range(4)]
a=I['revela'];put(S,a+.05,bip(300,500,.05),.5);[put(S,a+t_,paso(),.6) for t_ in(.3,.7,1.1)]
a=I['antes'];clac(a+1.85,1.3);muere(a+1.9,.5);put(S,a+1.5,wh(.3),.8);put(S,a+2.45,gota(300),.8)
a=vf('todos');corre_(a+.3,a+1.05,.05,1.0);put(S,a+.35,wh(.6),1.5);tac(a+1.07,1.8);rl('risasgrupo',a+1.1,.4,0,.9)
a=I['espia'];[put(S,a+.15+i*.13,escob(.1),.6) for i in range(4)];rl('risamala',vf('espia')-.05,.9,0,.85)
v0=vo('final');v=vf('final');d=(v-v0)/4
if d<100:[clac(v0+i*d,.8) for i in range(4)]
clac(v+.35,.8);rl('jadeo',v+.4,1.0,0,1.1);clac(v+1.55,1.3);muere(v+1.56,.4);put(S,v+2.0,pop1(300),1);rl('gallo4',v+2.45,.9,0,1.2)
cierra(TELE=(),ECO=('discurso','sombra'))
