exec(open('../largo/musini.py').read())
def caji(a,z,g=1,ME=(69,72,76,None,74,72,71,None,69,64,67,None,65,64,62,None),b=.42):   # cajita de música: el tema del secreto
    k=0
    while a+k*b<z-.1:
        n=ME[k%len(ME)]
        if n:put(M,a+k*b,caja(nt(n+12),1.2),.30*g)
        if k%4==0:put(M,a+k*b,contra(nt([45,41,43,40][(k//4)%4]),1.2),.45*g)
        k+=1
def viol(a,z,g=1):   # violines de telenovela para ella
    AC=[(57,60,64,69),(53,57,60,65),(48,55,60,64),(55,59,62,67)];k=0
    while a+k*1.7<z-.3:
        d=min(1.9,z-a-k*1.7);[put(M,a+k*1.7,cuerda(nt(n+(12 if i==3 else 0)),d),.13*g) for i,n in enumerate(AC[k%4])];k+=1
def lat(t,g=1):put(S,t,golpe(),.7*g);put(S,t+.16,golpe(),.5*g)
def pic(t):put(S,t,pop1(900),.9);put(S,t+.02,crunch(),.8);tac(t+.03,1.3);rl('gallo3',t+.12,.45,0,.8,1.2)
tr('gancho','gancho',lambda a,z:(drone(a,z,33,.55),caji(vo('gancho')+.1,z,.45)));tr('apodo','apodo',lambda a,z:(drone(a,vo('apodo',1)-.1,33,.45),funk(vo('apodo',1),z,96,.8)))
tr('escucha','escucha',lambda a,z:noir(a,z,100,.9,1));tr('titulo','titulo',lambda a,z:fiesta(a+.1,z,150,1.1));tr('tmons','tmons',lambda a,z:villano(a,z,104,1.3));tr('tvirus','tvirus',lambda a,z:chip(a,z,140,1.1,1))
tr('interro','interro',lambda a,z:(drone(a,z,31,.6),tenso(vo('interro',1),z,140)));tr('tiembla','tiembla',lambda a,z:(trem(a,z,45,1.3),drama(a+3.3,z,90,.8)));tr('papel','papel',lambda a,z:noir(a,z,112,1.0,1));tr('santo','santo',cuna,84,1.2)
tr('cambia','cambia',lambda a,z:(cuna(a,a+1.0,84,1.0),stinger(M,a+1.7,1.1),villano(a+1.9,z,96,1.4)));tr('quienva','quienva',lambda a,z:tenso(a,z,96));tr('corre1','corre1',lambda a,z:carrera(a,vo('corre1')-.1,190));tr('plan2','plan2',lambda a,z:chip(a,z,150,1.0));tr('corre2','corre2',lambda a,z:chip(a,vo('corre2')-.3,150,1.0))
tr('arbusto','arbusto',lambda a,z:noir(a,vo('arbusto',1)-.1,92,.9,0));tr('duelo1','duelo2',western,92,1.6);tr('duelo3','duelo3',lambda a,z:alegre(a,a+1.5,120));tr('arma','arma',lambda a,z:caji(a,z,.9));tr('puerta','puerta',lambda a,z:(put(M,a+.8,contra(58,2.0),.9),caji(a+2.8,z,.7)))
tr('perdi','perdi',lambda a,z:(drone(a,z,34,.7),caji(a,z,.6,b=.55)));tr('llorar','llorar',lambda a,z:viol(a,z,1.0));tr('aguante','aguante',lambda a,z:(trem(a,vo('aguante')-.1,50,1.2),fanf(vo('aguante')+.1,1.6)));tr('ella','ella',lambda a,z:viol(a+.4,z,1.5))
tr('cai','cai',lambda a,z:(viol(a,vf('cai'),1.1),carrera(vf('cai')+.05,vf('cai')+2.6,200)));tr('salvo','salvo',lambda a,z:(rock(a,vo('salvo')-.1,150,1.5),cuna(vo('salvo'),z,84,1.0)));tr('hablo','hablo',lambda a,z:(viol(a,vf('hablo')+.2,1.5),viol(vf('hablo')+2.6,z,1.4)))
tr('confiesa','confiesa',lambda a,z:caji(a,z,.8));tr('eraeso','eraeso',lambda a,z:cuna(a,z,84,.8));tr('consejo','consejo',lambda a,z:(cuna(a,z,70,1.0),viol(vf('consejo'),z,.7)));tr('ala','ala',cuna,84,1.2);tr('pica','pica',lambda a,z:carrera(vo('pica')+.6,z,196));tr('fin','fin',lambda a,z:funk(a,z,100,1.0))
normaliza()
for k in('puerta','confiesa','eraeso','arma','papel','plan2'):put(S,I[k],lluv(max(.8,(E[k]-I[k]))),.10) if k in O else None
for k in('santo','cambia','quienva','duelo2','duelo3','ala'):amb('pajaros',I[k],E[k],.10)
amb('grillos',I['consejo'],E['consejo'],.22)
a=I['gancho'];rl('puerta1',a+.05,.5,0,.8);put(S,a+.95,pal(),.8);lat(a+.3,.6)
a=I['apodo'];put(S,vo('apodo',1)-.05,wh(.2),.6);tac(vo('apodo',1)+.02,1.2);put(S,vo('apodo',1)+.05,din(880,.5),.3)
a=I['escucha'];rl('puerta2',a+.1,.7,0,.8);put(S,vo('escucha',1)-.05,boing(300,.4),.4);[put(S,vo('escucha',2)+x,golpe(),.6) for x in(-.1,)]
a=I['titulo'];tac(a+.2,1);tac(a+.85,1.5);rl('gallo1',a+1.7,.5)
a=I['tmons'];[tac(a+.1+i*.52,1.2) for i in range(6)];rl('trueno2',a,.6,0,2)
a=I['tvirus'];[put(S,a+.15*i,bip(900+(i*137)%400,1400),.10) for i in range(14)]
a=I['interro'];tac(a+.1,1.2);[put(S,vo('interro',1)+i*.2,gota(800+i*60),.35) for i in range(7)]
a=I['tiembla'];rl('trueno2',a,1.2,0,3,.8);rl('trueno',a+1.7,1.0,0,2,.7);[put(S,a+i*.09,crunch(),.25) for i in range(36)];rl('vidrio',a+2.3,.7);put(S,a+3.3,sl(80,40,1.8),.6);put(S,a+4.2,pop1(500),.6)
a=I['papel'];[put(S,a+.1+i*.22,paso(),.7) for i in range(9)];put(S,a+2.25,raya(.25),.5)
if H('santo'):baile_(I['santo'],E['santo'],1.0)
a=I['cambia'];put(S,a+1.7,raya(.35),.8);tac(a+1.72,1.6);rl('risamala',a+2.7,.9,0,1.0,1.3)
a=I['quienva'];put(S,vo('quienva',1)-1.0,wh(.3),.8);corre_(vo('quienva',1)-1.0,vo('quienva',1)-.7,.07,.6);amb('grillos',vo('quienva',1)-.7,vo('quienva',1),.2)
a=I['corre1'];corre_(a,vo('corre1')-.2,.08,1);pic(vo('corre1')-.12)
a=I['plan2'];[put(S,a+.1+i*.1,bip(700+i*60,1300),.12) for i in range(10)]
a=I['corre2'];corre_(a,vo('corre2')-.5,.12,.8);put(S,vo('corre2')-.45,bip(500,200,.3),.5);pic(vo('corre2')-.12);rl('vidrio',vo('corre2')+.7,.5)
a=I['arbusto'];[put(S,a+.62+i*1.25,escob(.35),.8) for i in range(3)];pic(vo('arbusto',1)-.12)
a=I['duelo1'];rl('viento',a,.9,0,3);[tac(a+1.5+i*.5,.9) for i in range(6)];put(S,a+3.6,gota(700),.5)
a=I['duelo2'];put(S,vf('duelo2')+.15,raya(.25),.5);put(S,vf('duelo2')+.5,pop1(400),.6)
a=I['duelo3'];[put(S,a+.1+i*.24,paso(),.8) for i in range(6)];put(S,a+1.55,pop1(900),.8);put(S,a+1.57,golpe(),.7);rl('comida',vo('duelo3')+.9,.6,0,1.0)
a=I['arma'];[(put(S,a+i*.45,raya(.18),.6),tac(a+i*.45+.1,.6)) for i in range(4)]
a=I['puerta'];rl('trueno',a+.65,1.2,0,2.2,.85);rl('puerta1',a+.25,.9,0,.8);put(S,a+2.1,gota(260),1.1)
a=I['perdi'];[put(S,a+i*.4,paso(),1.0-.05*i) for i in range(12)];rl('viento',a,.6,0,4,.8);rl('puerta3',a+1.4,.5,0,1.2)
a=I['llorar'];[put(S,a+.6+i*.7,gota(620),.5) for i in range(3)]
a=I['aguante'];put(S,a,sl(60,120,1.4),.5);[put(S,a+i*.11,crunch(),.3) for i in range(12)];[put(S,a+.2+i*.3,agua(.3),.35) for i in range(4)];rl('aplauso',vf('aguante')+.05,.6,0,1.5)
a=I['ella'];rl('puerta3',a+.4,.5,0,1.4);[put(S,a+1.0+i*.24,cris(),.12) for i in range(13)];[lat(a+1.0+i*.8,1.0) for i in range(4)]
v=vf('cai');put(S,v,sl(1500,180,2.6),.30);[put(S,v+.65*i,wh(.4),1.0) for i in range(4)];tac(v+2.62,3.0);rl('trueno',v+2.6,1.0,0,1.4,.8);[put(S,v+2.65+i*.07,crunch(),.7) for i in range(9)];put(S,v+3.2,boing(160,.6),.4)
a=I['salvo'];put(S,a,sl(200,900,1.5),.2);tac(vo('salvo')-.15,1.6);rl('aplauso',vf('salvo')+.1,.4,0,1.3)
v=vf('hablo')+.2;put(S,v,raya(.35),1.0);[lat(I['hablo']+.1+i*.6,.9) for i in range(5)];[lat(v+2.5+i*.55,1.0) for i in range(3)]
v=vf('confiesa');lat(I['confiesa']+.2,.7);lat(I['confiesa']+1.0,.7)
put(S,vo('eraeso',1)+.35,golpe(),1.6);put(S,vo('eraeso',1)+.33,pal(),1.0)
if H('ala'):baile_(I['ala'],E['ala'],.9)
a=I['pica'];put(S,a+.35,raya(.3),.7);pic(vo('pica')-.12);corre_(vo('pica')+.6,E['pica'],.06,1);rl('risanena',vo('pica')+.8,.6,0,2.2);rl('comida',vo('pica')+.7,.5,0,2,1.3)
a=I['fin'];put(S,vf('fin')-1,wh(.3),.7);rl('gallo4',vf('fin')+.55,.7,0,1.4,1.05);ding=put(S,vf('fin')+.2,din(1175,.6),.35)
cierra(TELE=(),ECO=('perdi','cai'))
