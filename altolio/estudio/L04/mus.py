exec(open('../largo/musini.py').read())
# --- música
tr('fiesta','fiesta',fiesta,146);tr('lista','lista',funk,96,.7);tr('perdon','perdon',lambda a,z:(fiesta(a+.15,a+.15+max(.5,z-a-.75),146,1.1)))
tr('titulo','titulo',lambda a,z:(fiesta(a+.2,z,150,1.3),stinger(S,a+1.1,.6)));tr('velas','velas',alegre,138);tr('brillito','brillito',lambda a,z:(alegre(a,a+1.4,150),put(M,a+1.6,contra(98,1),.3)))
tr('noticia','noticia',cuna,80,.8);tr('pera','pera',lambda a,z:(drama(a,z,66,.9),trem(a+1.2,z,58,.8)));tr('llanto','llanto',drama,84,1.5);tr('paraguas','paraguas',noir,80,.8,0)
tr('cordon','cordon',noir,72,.9);tr('plan','plan',lambda a,z:robo(a+1.5,z,116,1.2));tr('sergia','sergia',robo,112,.7);tr('caja','caja',tenso,108);tr('afuera','afuera',drama,60,.9)
tr('vincha','vincha',lambda a,z:fiesta(a,z,146,.8));tr('claudia','claudia',cuna,96,1.2);tr('malvado','malvado',lambda a,z:(villano(a,z,100,1.2)))
tr('deseo','deseo',lambda a,z:(cuna(a,a+2.7,76,1.3)));tr('corrida','corrida',carrera,190);tr('estatua','estatua',lambda a,z:(tenso(a+1.6,z,92)))
tr('anotado','anotado',funk,96,.6);tr('porcion','porcion',cuna,76,1.1);tr('vereda','vereda',fiesta,150,1.4);tr('belenafuera','belenafuera',funk,96,.7);tr('sologallos','sologallos',lambda a,z:(villano(a,z,104,1.3)))
normaliza()
# --- ambiente real
for x,y in(('fiesta','perdon'),('cordon','afuera'),('latengo','belenafuera')):
    if H(x,y):amb('pajaros2',I[x],E[y],.10)
for x in('fiesta','vincha','velas','vereda'):
    if H(x):amb('risasgrupo',I[x],E[x],.16,1.35)
# --- efectos
a=I['fiesta'];rl('aplauso',a+.2,.25,0,3)
a=I['lista'];[rl('paso',a+.1+i*.3,.5) for i in range(5)];[put(S,vo('lista',n)-.08,pop1(260),.25) for n in(2,4)];tac(vf('lista')+.05,.7)
a=I['perdon'];rl('puerta2',a+.05,.5);put(S,a+.3,cris(),.4);rl('portazo',E['perdon']-.35,.6,0,.5);put(S,E['perdon']-.3,golpe(),.7)
a=I['titulo'];tac(a+.2);tac(a+1.1,1.3)
a=I['velas'];[put(S,a+.1+i*.13,cris(),.12) for i in range(10)]
a=I['brillito'];[put(S,a+.2+i*.12,shk(),.5) for i in range(9)];tac(a+1.55,1.6);put(S,a+1.55,wh(.6),1.0);[put(S,a+1.6+i*.05,cris(),.16) for i in range(18)];put(S,a+2.25,pop1(400),.3)
a=I['pera'];put(S,a+.1,sl(200,520,3.4,.2)[:int((E['pera']-a-.1)*sr)],.07);tac(E['pera']-.35,.5)
a=I['llanto'];rl('bebe1',a,1.05,0,4.9,.8);rl('bebe2',a+1.4,.6,0,3.5,.72);[put(S,x,agua(.7),.5) for x in np.arange(a+.5,E['llanto'],.33)]
a=I['paraguas'];amb('bebe1',a,E['paraguas'],.10,.8);[put(S,x,gota(500+300*(i%3)),.25) for i,x in enumerate(np.arange(a,E['paraguas'],.27))];rl('sorbo',a+.35,.9,0,1.0,.9);rl('perro',a+2.6,.25,0,None,1.1);[put(S,x,agua(.8),.22) for x in np.arange(a,E['paraguas'],.7)]
a=I['cordon'];put(S,vf('cordon')+.2,din(110,1),.25)
a=I['plan'];put(S,a+1.7,raya(.2),.5);[put(S,a+x,raya(.14),.45) for x in(1.9,2.1,2.35,2.55)];put(S,a+2.85,din(880,.8),.35)
a=I['sergia'];[rl('paso',a+.1+i*.24,.6,0,None,1.5) for i in range(5)];v=vo('sergia',1);tac(v-.3,.6)
a=I['caja'];[put(S,a+.05+i*.19,piz(nt(76+(i%2)*3),.15),.35) for i in range(5)];v=vo('caja',0)+.95;[put(S,v+i*.12,piz(nt(76+(i%2)*3),.12),.35) for i in range(6)];put(S,vo('caja',1)-.7,raya(.15),.5);put(S,vo('caja',2)-.2,pop1(500),.4)
a=I['afuera'];put(S,a,sl(300,1100,.45),.3);tac(a+.5,1.5);put(S,a+.55,boing(170,.6),.35)
a=I['vincha'];put(S,a+1.45,wh(.8),.5);rl('comida',a+1.7,.3,0,1.8)
v0,v1,v2=vo('claudia',0),vo('claudia',1),vo('claudia',2);put(S,I['claudia'],caja(1200,1.2),.3);baile_(I['claudia']+.1,v0-.1,1.0);baile_(v2-.15,E['claudia'],1.0);[put(S,v1-.3+i*.12,cris(),.12) for i in range(6)];put(S,v2-.1,din(1046,.5),.3)
a=I['malvado'];rl('trueno',a,.5,0,1.5);rl('risamala',vf('malvado')+.05,.8,0,1.8,1.3)
a=I['deseo'];put(S,a+2.45,fil(R.normal(size=int(.5*sr)),[300,3000],'band')*np.sin(np.pi*tm(.5)/.5),.5);put(S,a+2.78,sl(500,90,.3),.2);amb('grillos',a+3.0,E['deseo'],.08);[rl('paso',a+3.0+i*.12,.5,0,None,1.3) for i in range(5)];put(S,a+3.45,wh(.3),.6)
a=I['ylatorta'];stinger(S,a+.05,1.0);rl('gallo4',E['ylatorta']-.6,.4,0,.6)
a=I['corrida'];rl('gallo2',a+.1,1.0,0,2.2,1.1);rl('gallo3',a+2.8,.8,0,1.1,1.1);corre_(a,E['corrida'],.095,.8);rl('risanena',a+.3,.25,0,1.2);tac(a+.02,.9)
a=I['vuela'];tac(a+.3,1.6);rl('gallo3',a+.32,.8,0,.6,1.2);put(S,a+.95,sl(900,150,1.0),.3);amb('viento',a+1,E['vuela'],.4,.7)
a=I['latengo'];put(S,a,crunch(),1.2);tac(a,1.6);put(S,a+.02,agua(.5),.8);[put(S,a+.7+i*.35,gota(420-i*40),.3) for i in range(5)]
a=I['estatua'];rl('perro',vo('estatua')-.35,.6,0,None,1.1);corre_(a,a+.6,.08,.7);put(S,a+1.5,din(1300,.9),.45);put(S,a+1.5,raya(.1),.6);rl('jadeo',a+1.9,.3,0,1.5,1.6);[put(S,a+2.3+i*.35,agua(.25),.35) for i in range(4)]
a=I['anotado'];[put(S,a+x,raya(.1),.45) for x in(1.8,1.92,2.05,2.5,2.62,2.75)]
rl('risanena',E['porcion']-1.4,.22,0,1.3)
a=I['vereda'];rl('aplauso',a+.3,.4,0,4.5);rl('risanena',a+1,.3,0,3);rl('perro2',a+2.2,.3,0,1)
tac(vo('belenafuera',2)+.02,.6)
a=I['sologallos'];rl('puerta1',a+.1,.6,.6,1.4);stinger(S,vo('sologallos')-.5,.9);rl('gallo2',vf('sologallos')+.25,1.0,0,2.6);rl('risamala',E['sologallos']-.9,.5,0,.9,1.3)
cierra(ECO=('vuela','malvado','plan'))
