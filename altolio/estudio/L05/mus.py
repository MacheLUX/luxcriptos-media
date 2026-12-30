exec(open('../largo/musini.py').read())
# --- música
tr('gancho','gancho',lambda a,z:villano(a,z,72,.8));tr('titulo','titulo',lambda a,z:(fiesta(a+.2,z,140,1.2),stinger(S,a+1.1,.6)))
tr('cumple','cumple',alegre,132);tr('sobre','sobre',lambda a,z:[put(S,a+.4+i*.07,cris(),.2) for i in range(9)] and fanf(a+.8,1.1));tr('lloran','lloran',drama,76,1.4)
tr('velas','velas',lambda a,z:(cuna(a,a+.7,90,.8),put(S,a+.4,sl(900,160,1.6),.22)));tr('diego','enero',lambda a,z:noir(a,z-1.9,92,.9,0));tr('torta','torta',fiesta,140,.6)
tr('travesura','travesura',funk,116,1.0);tr('valija','valija',cuna,92,.8);tr('avion','avion',lambda a,z:(drone(a,z,33,.5)));tr('chau','chau',cuna,88,1.1)
tr('monstruo','monstruo',lambda a,z:(villano(a+1.6,z,84,1.1)));tr('campera','cartel',alegre,116,);tr('lento','lento',lambda a,z:(tenso(a,z,62)));tr('permiso','permiso',cuna,70,.9)
tr('clac','clac',lambda a,z:drone(a,a+1.05,31,.8));tr('funeral','funeral',drama,58,1.3);tr('dientes','dientes',lambda a,z:(drone(a,z-1.5,33,.8),trem(z-1.6,z,60,1.1)))
tr('yonofui','yonofui',lambda a,z:tenso(a,vf('yonofui')+.5,92));tr('quema','quema',carrera,170);tr('video','video',fiesta,136,.7);tr('derriten','derriten',drama,60,.9);tr('empuja','empuja',rock,132,.7)
tr('espejismo','espejismo',lambda a,z:cuna(a,z,66,1.2));tr('mozo','mozo',cuna,100,1.3);tr('robo','robo',lambda a,z:trem(a+.1,z,58,.9));tr('corrida','corrida',carrera,204)
tr('mano','mano',cuna,72,1.1);tr('agua','agua',lambda a,z:(trem(a+.1,a+1,62,.8),fiesta(a+1.95,z,140,1.1)));tr('vuelta','vuelta',cuna,84,.9);tr('otro','otro',lambda a,z:(fanf(a+.5,.8),villano(a+1.5,z,96,1.2)));tr('final','final',fiesta,120,1.0)
def himno(a,z):   # llegada a las Cataratas: crece y se abre
    AC=[(41,60,65,69),(43,62,67,71),(45,64,69,72),(48,64,67,76)];d=(z-a)/4
    for i,c in enumerate(AC):
        for n in c:put(M,a+i*d,cuerda(nt(n),d+.3,2),.20)
        for n in c[1:]:put(M,a+i*d,cuerda(nt(n+12),d+.3,2),.08)
        put(S,a+i*d,golpe(),.8);put(M,a+i*d,din(nt(c[3]+12),2),.2)
tr('cataratas','cataratas',himno)
normaliza()
# --- ambiente real
for x,y in(('gancho','gancho'),('campera','permiso'),('coati','robo'),('mano','mano')):
    if H(x,y):amb('pajaros',I[x],E[y],.12)
for x,y in(('cumple','sobre'),('torta','torta')):
    if H(x,y):amb('risasgrupo',I[x],E[y],.14,1.2)
if H('cataratas','mano'):amb('trueno2',I['frena']+1.6,E['mano'],.10,.7);amb('viento',I['frena']+1.4,E['ojota'],.42,1.3)
def cascada(a,z,g):
    n=int((z-a)*sr);x=fil(R.normal(size=n),[120,3600],'band');x/=abs(x).max();e=np.minimum(1,np.arange(n)/(1.2*sr))*np.minimum(1,(n-np.arange(n))/(.4*sr));put(S,a,x*e,g)
if H('cataratas','ojota'):cascada(I['cataratas'],I['mano'],1.0);cascada(I['mano'],E['mano'],.35);cascada(I['agua'],E['ojota'],.55)
# --- efectos
a=I['gancho'];rl('jadeo',a,.7,0,4,.8);[rl('paso',a+.2+i*.7,.5,0,None,.7) for i in range(3)]
a=I['titulo'];tac(a+.2);tac(a+1.1,1.3);rl('risamala',a+2.0,.6,0,1.5,.7)
a=I['cumple'];rl('aplauso',a,.4,0,2.4)
a=I['sobre'];put(S,a+.05,raya(.25),.5);cascada(a+.5,a+1.6,.5)
a=I['lloran'];[put(S,a+.1+i*.55,llanto(330+60*(i%4),1.2),.10) for i in range(6)]
a=I['abiel'];put(S,a+.05,wh(.3),.4);put(S,vf('abiel')+.1,din(130,1.6),.45)
a=I['enero'];amb('grillos',vf('enero')+.3,E['enero'],.22);tac(vf('enero')+.25,.7)
a=I['torta'];rl('aplauso',E['torta']-.7,.0)
a=I['travesura'];put(S,a+.1,cris(),.3);[put(S,a+1.5+i*.155,raya(.13),.4) for i in range(9)];[put(S,a+3+i*.3,agua(.4),.4) for i in range(5)];put(S,a+3.3,din(660,.6),.2);[put(S,a+4.5+i*.286,mord(),.6) for i in range(5)]
a=I['susto'];rl('comida',a+.15,.35,0,.9);stinger(S,a+.65,1.0);rl('bebe2',a+1.5,1.4,0,1.95,1.12);rl('vidrio',a+2.3,1.0);put(S,a+3.4,wh(.4),.7);tac(a+3.85,1.0);[put(S,a+4.3+i*.13,silb(880+(i%3)*110,.12),.10) for i in range(6)]
a=I['valija'];tac(a+.05,.7);put(S,vf('valija')+.15,din(880,.8),.3)
a=I['avion'];x=fil(R.normal(size=int(E0('avion')*sr)) if H('avion') else np.zeros(1000),500);put(S,a,x,.8);rl('jadeo',a+.2,.4,0,1.2,1.4);put(S,a+.15,din(880,.7),.25);put(S,a+.45,din(660,.9),.25)
a=I['chau'];x=fil(R.normal(size=int(E0('chau')*sr)) if H('chau') else np.zeros(1000),600);put(S,a,x,.5);rl('gallo1',a+2.2,.22,0,1.5)
a=I['puerta'];v=vf('puerta')+.25;put(S,v,wh(.6),1.0);rl('trueno',v+.4,.9,0,2.0,.8);rl('risamala',v+.7,1.3,0,1.8,.62)
a=I['monstruo'];amb('viento',a,a+1.7,.9,.8);amb('fuego',a,E['monstruo'],.35);[put(S,a+x,gota(500+80*(i%4)),.2) for i,x in enumerate(np.arange(.5,3.4,.17))]
a=I['lento'];[rl('paso',a+.2+i*.98,.8,0,None,.6) for i in range(6)];rl('jadeo',a,.6,0,4.8,.75);put(S,a+1.2,wh(.5),.4);[put(S,a+1.0+i*.26,din(1500,.08),.12) for i in range(5)];put(S,a+4.7,din(330,1),.4)
a=I['permiso'];[put(S,a+.1+i*.36,pop1(260+30*(i%3)),.2) for i in range(10)];put(S,E['permiso']-1.0,wh(.8),.25)
a=I['clac'];put(S,a+1.1,crunch(),1.3);tac(a+1.1,1.6);put(S,a+1.12,boing(230,.6),.6)
a=I['funeral'];rl('trueno2',a+.1,.35,0,3);amb('viento',a,E['funeral'],.25)
for n in range(3):
    v=vo('arreglo',n);put(S,v-.1,cris(),.25);put(S,v+.35,raya(.15),.5);put(S,v+1.05,crunch(),1.0);tac(v+1.05,1.1);put(S,v+1.07,boing(180+n*50,.5),.45)
a=I['dientes'];put(S,a+.3,wh(1.2),.4);stinger(S,a+1.7,.8)
a=I['grito'];rl('trueno',a+.25,.8,0,1.8);put(S,a+.3,grito(240)[:int(1.5*sr)],.10);[put(S,a+.7+i*.3,wh(.5),.35) for i in range(5)]
a=I['yonofui'];v=vf('yonofui');stinger(S,v+.55,1.0);rl('gallo3',v+.6,.7,0,.6);rl('bebe2',v+1.25,1.4,0,2.2,1.12)
a=I['quema'];[put(S,a+.1+i*.349,fil(R.normal(size=int(.25*sr)),4000,'high')*np.exp(-tm(.25)*12),.5) for i in range(int((E0('quema') if H('quema') else 0)/.349))]
a=I['video'];put(S,a+.05,cris(),.2);[put(S,a+.8+i*.5,pop1(700),.15) for i in range(6)]
a=I['derriten'];[put(S,a+x,gota(260+60*(i%4)),.35) for i,x in enumerate(np.arange(.1,4.5,.22))]
a=I['empuja'];corre_(a,E['empuja'],.2,.6);[put(S,a+.1+i*.3,sl(900,1100,.12),.05) for i in range(11)]
a=I['mozo'];rl('comida',a+.1,.4,0,1.3);[put(S,a+.2+i*.12,cris(),.12) for i in range(10)]
a=I['coati'];put(S,a+.2,sl(900,200,.7),.2);rl('charla',a+.8,.12,0,2,1.6)
a=I['robo'];rl('charla',a,.35,0,.8,1.9);tac(vo('robo')-.1,1.0)
a=I['corrida'];corre_(a,E['corrida'],.085,.85);rl('charla',a+2.4,.4,0,2.2,1.9);[put(S,a+q,wh(.35),.7) for q in(.9,2.4,4.6,5.2)];put(S,a+5.1,boing(260,.6),.4);put(S,a+.1,sl(200,900,2),.10)
a=I['frena'];put(S,a+.02,sl(1500,700,.7),.35);put(S,a+.05,raya(.6),.8)
a=I['agua'];put(S,a+.8,wh(.5),1.0);tac(a+1.05,1.8);[put(S,a+1+i*.09,agua(.7),.8) for i in range(8)];put(S,a+1.95,fil(R.normal(size=int(1.4*sr)),5000,'high')*np.exp(-tm(1.4)*2.4),.6);rl('risa',a+2.3,.35,0,1.8)
a=I['ojota'];put(S,a+.4,sl(500,1100,.4),.2);put(S,a+1.1,sl(1200,150,E0('ojota')-1.3 if H('ojota') else 1),.18);put(S,E['ojota']-.35,gota(300),.7)
a=I['vuelta'];put(S,a+.1,fil(R.normal(size=int(1.2*sr)),5000,'high')*np.exp(-tm(1.2)*3),.35)
a=I['otro'];rl('risamala',a+1.9,.8,0,1.4,.65)
a=I['desmayo'];put(S,a+.75,sl(500,120,.4),.25);tac(a+1.18,2.0);rl('portazo',a+1.15,.6,0,.5)
a=I['final'];rl('comida',a+.1,.4,0,1.4);rl('risamala',vf('final')+.1,.8,0,1.6,1.3);rl('gallo2',E['final']-1.5,.5,0,1.4);rl('bebe2',E['final']-1.2,.3,0,1.2,1.12)
cierra(TELE=('video',),ECO=('grito','funeral'))
