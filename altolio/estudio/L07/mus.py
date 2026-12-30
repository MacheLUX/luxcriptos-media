exec(open('../largo/musini.py').read())
def cumbia(a,z,g=1):fiesta(a,z,104,g)
def temblor(f,d):t=tm(d);return np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*.7*t))*(.6+.4*np.sin(2*np.pi*5*t))*adsr(t,d,.3,.5)
def misterio(a,z,g=1):   # la melodía de Hernán: caja de música desafinada y un silbido fantasma
    b=.62;k=0;ME=[69,72,76,75,None,72,69,None,68,71,74,72,None,68,64,None]
    while a+k*b/2<z-.1:
        n=ME[k%16]
        if n:put(M,a+k*b/2,caja(nt(n+12)*(1+.006*np.sin(k)),1.1),.26*g)
        if k%8==0:put(M,a+k*b/2,contra(nt(33),1.6),.6*g)
        k+=1
    t=a+.4
    while t<z-1.2:put(M,t,temblor(nt(81+(int(t)%3)),1.2),.09*g);t+=2.3
def piano(a,z,g=1):   # la tristeza de Sergy: notas solas
    ME=[(0,69),(.9,67),(1.7,64),(2.7,62),(3.6,60)]
    for q,n in ME:
        if a+q<z-.2:put(M,a+q,caja(nt(n-12),2.2),.5*g);put(M,a+q,cuerda(nt(n-24),1.2),.16*g)
v=lambda k,n=0:vo(k,n)
# --- música
put(M,I['gancho']+.5,contra(62,1.4),.8);noir(I['gancho']+1.3,vo('gancho',1)-.15,100,.9,0);tr('gancho','gancho',lambda a,z:(stinger(M,vo('gancho',1),.8),drama(vo('gancho',1),z,70,1.1)))
tr('titulo','titulo',lambda a,z:(fiesta(a+.1,z,150,1.1)));tr('parri','suegro',cumbia,.8);tr('volcan','volcan',lambda a,z:(trem(a,a+.85,50,1),rock(a+.85,vo('volcan')-.1,170,1.3)))
tr('quien','quien',lambda a,z:tenso(a,z,96));tr('retrato','retrato',misterio,1.2);tr('caso','caso',lambda a,z:(put(M,a+.05,contra(65,1.2),.9),noir(a+.4,z,96,1.1,1)));tr('evidencia','evidencia',lambda a,z:noir(a+.9,z,104,.8,0));tr('huellas','huellas',lambda a,z:(tenso(a,vo('huellas',1)-.1,96),trem(vo('huellas',1)-.05,z,62,.8)));tr('distrae','distrae',lambda a,z:(tenso(a,vo('distrae',1)-.1,120),fanf(vo('distrae',1),.9)));tr('armas','armas',lambda a,z:(tenso(a,vf('armas'),110),rock(vf('armas')+.1,z,160,1.6)));tr('servir','servir',lambda a,z:fanf(a+.1,1));tr('mastican','mastican',lambda a,z:drone(a,vo('mastican')-.1,33,.5));tr('esconden','esconden',lambda a,z:tenso(a,z,120))
tr('platito','vacio',misterio,1.0);tr('cocina','cocina',cuna,96,1.0);tr('pantalla','pantalla',lambda a,z:(put(M,a+.1,contra(82,1),.5),fanf(a+1.5,2.2),fiesta(a+2.3,z,150,.9)));tr('helada','helada',lambda a,z:(trem(a,vo('helada')-.1,45,1.2)))
tr('suenan','suenan',lambda a,z:(drone(a,z,38,.6)));tr('falta','falta',lambda a,z:western(a,z,96,1.4));tr('bomba','bomba',lambda a,z:tenso(a,z,150,1));tr('pizarra','pizarra',rock,136,.8);tr('gateo','gateo',lambda a,z:noir(a,z,96,1.0,1));tr('tapan','tapan',lambda a,z:(tenso(a,vo('tapan',2)-.1,140),fiesta(vo('tapan',2),z,156,1.5)))
tr('mano','mano',lambda a,z:(tenso(a,a+3.0,118)));tr('voz','voz',lambda a,z:trem(a,vo('voz')-.1,60,.9));tr('comio','comio',lambda a,z:(put(M,a,contra(70,.6),.7),put(M,a+.35,contra(75,.6),.7),put(M,a+.7,contra(82,.6),.8),drama(vo('comio')-.1,z,84,1.5)))
tr('adentro','adentro',lambda a,z:cuna(a,z,70,1.1));tr('gigante','gigante2',lambda a,z:(villano(a,z,112,1.1),drama(a,z,90,.45)));tr('relato','relato',lambda a,z:carrera(a,z,188));tr('perra','perra',lambda a,z:(cuna(a+.7,z,100,1.2)));tr('duelo','duelo',lambda a,z:western(a+1.6,z,92,1.6))
tr('triste','triste',piano,1.3);tr('sigue','sigue',lambda a,z:cuna(vo('sigue')-.05,z,66,1.0));tr('abrazo','abrazo',lambda a,z:(cuna(a,z,66,1.2),[put(M,x,cuerda(nt(n),2.4),.16) for x,n in((vf('abrazo')-.2,60),(vf('abrazo')-.2,64),(vf('abrazo')-.2,67))]))
tr('salio','salio',alegre,120);tr('revela','revela',lambda a,z:(cuna(a,vo('revela')+1.0,80,.8),stinger(M,vo('revela',1)-.1,1.2),drama(vo('revela',1),z,96,1.3)));tr('mia_','mia_',cuna,84,.8);tr('entonces','entonces',lambda a,z:(misterio(vf('entonces')-.6,z,1.3)))
tr('copa','copa',lambda a,z:(fanf(a+.05,1.6),fiesta(a+.8,vf('copa')+.3,160,1.2)));tr('chat','chat',funk,104,.9);tr('noche','noche',lambda a,z:misterio(a+2.6,z-1.6,1.1))
normaliza()
# --- ambiente
for k in('parri','suegra','quien','platito','falta','voz','duelo','canta','abrazo','salio','mia_'):amb('pajaros',I[k],E[k],.10)
for k in('parri','suegra','volcan','platito','vacio','falta'):amb('fuego',I[k],E[k],.22)
amb('fuego',I['noche'],E['noche'],.16);amb('grillos',I['noche'],E['noche'],.30);amb('risasgrupo',I['parri']+1.3,E['suegro'],.10)
ding=lambda t,g=.5:(put(S,t,din(1318,.35),g),put(S,t+.09,din(1760,.5),g))
mast=lambda t,g=1:(put(S,t,mord(),.8*g),put(S,t+.05,crunch(),.7*g))
# --- efectos
a=I['gancho'];put(S,a,sl(1200,200,.5),.18);tac(a+.5,2.2);put(S,a+.5,din(410,1.2),.8);put(S,a+.52,din(233,1.4),.5);[put(S,a+1.0+i*.16,din(1700+i*90,.1),.12) for i in range(2)]
v=vo('gancho',1);put(S,v+.9,cris(),.4);rl('trueno',v-.05,.4,0,1.2)
a=I['titulo'];tac(a+.2,1);tac(a+.85,1.5);ding(a+1.5,.35);rl('gallo1',a+1.9,.5)
a=I['parri'];rl('fuego',a,1.4,0,1.3);[put(S,a+.1+i*.13,crunch(),.10) for i in range(9)];put(S,a+1.2,wh(.5),.8)
a=I['suegra'];put(S,a+.1,wh(.25),.7);put(S,a+.33,pop1(300),.6)
a=I['volcan'];rl('trueno',a+.85,1.2,0,1.6,.8);[put(S,a+1.0+i*.17,sl(300+i*40,120,.4),.12) for i in range(6)];rl('fuego',a+.8,1.6,0,1.4)
a=I['quien'];[put(S,a+x,escob(.25),.6) for x in(.02,.18)];put(S,vf('quien')+.1,din(330,1.4),.35)
a=I['retrato'];rl('trueno2',a+.05,.6,0,2);rl('viento',a,.5,0,E['retrato']-a);[(put(S,vo('retrato')+1.45+i*.35,wh(.35),.6),tac(vo('retrato')+2.1+i*.35,.7)) for i in range(2)]
v=vf('servir')+.35;tac(v,2.4);rl('vidrio',v+.02,.35);put(S,v,din(300,.8),.5)
a=I['mastican'];[mast(a+.12+i*.22,.9) for i in range(15)];put(S,vf('mastican')+.3,pop1(700),.7);[put(S,vf('mastican')+1.1+i*.12,din(2100-i*200,.12),.3/(i+1)) for i in range(4)]
a=I['esconden'];[put(S,a+n*1.4+x,s,g) for n,x,s,g in((0,.55,crunch(),.6),(0,.9,sl(500,140,.5),.22),(1,.35,wh(.3),.5),(2,.6,golpe(),.8),(2,.8,boing(120,.4),.3),(3,.1,raya(.12),.3),(3,.3,raya(.12),.3),(3,1.05,wh(.25),.5))];put(S,a+1.4+.73,din(260,.8),.8);tac(a+1.4+.73,1.2);rl('perro2',a+4.75,.5,0,.8)
put(S,I['platito']+.75,din(1500,.3),.3)
a=I['vacio'];put(S,a+.75,wh(.7),1.0);put(S,a+1.75,sl(200,900,.25),.3);put(S,a+1.8,stinger and din(196,1.2),.5)
a=I['cocina'];corre_(a+.9,vo('cocina')+2,.42,.4);put(S,E['cocina']-.35,pop1(500),.6)
a=I['pantalla'];put(S,a+.45,pop1(700),.7);put(S,a+.5,sl(500,1400,.3),.25);put(S,a+.9,din(880,.4),.4);put(S,a+1.5,wh(.35),1);tac(a+1.85,1.3);rl('aplauso',a+1.9,.5,0,2.4)
a=I['helada'];[put(S,a+.4+i*.17,crunch(),.35) for i in range(5)];rl('vidrio',a+.75,.5);rl('viento',a,.4,0,2)
a=I['suenan'];[ding(a+.25+i*.42,.6) for i in range(6)];[put(S,vo('suenan',1)-.05,wh(.2),.8)];put(S,vo('suenan',1)+.05,pop1(200),.8)
a=I['falta'];[put(S,a+i*.0+x,fil(R.normal(size=int(.35*sr)),[90,260],'band')*np.sign(np.sin(2*np.pi*28*tm(.35)))*6,.35) for i,x in((0,.65),(0,1.05),(0,1.9),(0,2.3))];[tac(a+2.7+i*.45,1) for i in range(3)];put(S,a+4.3,wh(.2),.6)
a=I['bomba'];[put(S,a+i*.5,caja(2100 if i%2 else 1600,.1),.7) for i in range(int((E0('bomba') if H('bomba') else 0)/.5))];rl('fuego',a,.6,0,3)
a=I['pizarra'];[put(S,a+.6+i*.2,raya(.16),.35) for i in range(8)];put(S,vo('pizarra',1)-.05,raya(.3),.5)
a=I['gateo'];[put(S,a+i*.449,escob(.16),.5) for i in range(int((E0('gateo') if H('gateo') else 0)/.449))]
a=I['loros'];[put(S,a+i*.3,graz(),.18) for i in range(9)];[put(S,a+i*.14,wh(.12),.3) for i in range(18)]
a=I['tapan'];rl('risasgrupo',vf('tapan'),.6,0,1.9,1.1);[put(S,vf('tapan')+i*.39,pal(),.6) for i in range(5)]
a=I['mano'];[put(S,a+i*.55,golpe(),.35+.04*i) for i in range(6)];[put(S,a+x,fil(R.normal(size=int(.4*sr)),[90,260],'band')*6,.22) for x in(.05,1.1,2.2)];put(S,a+3.05,wh(.15),1);tac(a+3.15,1.8);rl('comida',a+3.5,.7,0,.9)
a=I['trago'];put(S,a+1.05,sl(500,120,.6),.35);put(S,a+1.1,gota(300),1.2);put(S,a+1.9,golpe(),.5);put(S,a+2.6,fil(R.normal(size=int(.5*sr)),[80,420],'band')*np.sign(np.sin(2*np.pi*36*tm(.5)))*np.sin(np.pi*tm(.5)/.5)*7,.7)
a=I['voz'];put(S,a+.15,fil(R.normal(size=int(1.0*sr)),[800,4000],'band')*np.linspace(0,1,int(1.0*sr))**2,.7)
a=I['comio'];[tac(a+x,1.6) for x in(0,.35,.7)];put(S,vo('comio')-.05,boing(300,.6),.5)
rl('sorbo',vf('adentro')+.1,.8,0,.9)
a=I['gigante'];[(tac(a+.1+i*.63,1.5),rl('trueno',a+.1+i*.63,.22,0,.5,.7)) for i in range(4)];rl('gallo2',a+.7,.9,0,None,.6);put(S,vo('gigante')-.2,wh(.3),1);put(S,vo('gigante')-.05,din(1200,.8),.4)
rl('viento',vo('gigante2'),1.2,0,1.3)
a=I['relato'];corre_(a+1.0,vo('relato',1)-.1,.06,1);rl('comida',a+1.0,.7,0,1.3,1.3);put(S,vo('relato',1)-.5,wh(.3),1.1);put(S,vo('relato',1)-.12,boing(200,.4),.4);amb('risasgrupo',vo('relato',2),E['relato'],.35)
a=I['perra'];corre_(a,a+.45,.07,1);put(S,a+.47,din(988,.3),.7);put(S,a+.45,raya(.25),.7);rl('jadeo',a+.8,.6,0,2);rl('cacareo',vf('perra')+.45,.0);rl('gallo3',vf('perra')+.45,.7,0,1.1,1.2)
a=I['duelo'];put(S,a,sl(300,900,.3),.2);tac(a+.35,1.8);rl('vidrio',a+.36,.7);rl('viento',a+1.6,.6,0,2.3)
a=I['canta'];put(S,a+.1,fil(R.normal(size=int(.7*sr)),[800,4000],'band')*np.linspace(0,1,int(.7*sr))**2,.4);v=vf('canta')+.5;put(S,v,din(1900,.7),.8);put(S,v+.18,din(2300,.5),.4);put(S,v+.3,din(1900,.4),.25)
a=I['triste'];put(S,a+.4,lluv(4.4),.30);rl('trueno2',a+.5,.4,0,2)
a=I['sigue'];put(S,a+.5,sl(300,800,.12),.35);put(S,a+.52,pop1(600),.5)
a=I['abrazo'];tac(vf('abrazo')+.1,.8);[put(S,vf('abrazo')+.2+i*.2,cris(),.10) for i in range(6)]
a=I['humo'];[put(S,a+.1+i*.5,fil(R.normal(size=int(.2*sr)),[600,3000],'band')*np.sin(np.pi*tm(.2)/.2),.35) for i in range(2)];put(S,vf('humo')+.7,fil(R.normal(size=int(.6*sr)),[200,900],'band')*np.sign(np.sin(2*np.pi*60*tm(.6))),.6)
a=I['salio'];put(S,vf('salio')+.2,wh(.2),.6);rl('gallo4',vf('salio')+.4,.4,0,1.2,1.1)
a=I['revela'];put(S,vo('revela')+1.0,wh(.15),.5);put(S,vo('revela')+1.5,wh(.15),.5);put(S,vo('revela',1)-.1,wh(.2),.9)
v=vf('entonces')+.25;[tac(v+.2+i*.12,.7) for i in range(3)];rl('viento',v+1.0,.7,0,2.2)
a=I['copa'];tac(a+.05,1);rl('aplauso',a+.4,.5,0,1.6);put(S,vf('copa')+.35,raya(.3),.8);put(S,vf('copa')+.9,sl(400,150,.9),.3)
a=I['chat'];[ding(a+x,.6) for x in(.9,2.3)];[(put(S,a+x,sl(700,300,.2),.3),put(S,a+x,pop1(300),.6)) for x in(3.6,4.4,5.0)];put(S,a+6.2,pop1(200),.9);rl('gallo1',a+6.5,.7,0,1.4,1.15)
a=I['noche'];[put(S,a+2.9+x,caja(y,1.4),.4) for x,y in((0,880),(.12,1244))];put(S,vo('noche')-.6,temblor(300,1.6),.15);mast(vf('noche')+.1,.8);mast(vf('noche')+.35,.6);tac(vf('noche')+.55,.4);rl('portazo',vf('noche')+1.75,1.0,0,.6);put(S,vf('noche')+1.7,raya(.2),.8)
a=I['caso'];[put(S,a+x,golpe(),.6) for x in(.05,.25)];put(S,a+1.0,wh(.2),.5)
a=I['evidencia'];[tac(a+.05+i*.285,.8) for i in range(4)];put(S,vo('evidencia',1)+.4,din(700,.3),.3);put(S,vo('evidencia',1)+1.0,raya(.35),.5)
a=I['huellas'];[put(S,a+i*.4,escob(.2),.4) for i in range(4)];put(S,vo('huellas',1)-.1,sl(300,1100,.4),.25)
a=I['distrae'];put(S,vo('distrae',1)-.05,cris(),.4);[put(S,a+i*.35,escob(.14),.25) for i in range(9)]
v=vf('armas')+.1;[(tac(v+i*.5+.02,1.3),put(S,v+i*.5+.24,din([420,520,640][i],.9),.7)) for i in range(3)];tac(v+1.5,1.8);rl('fuego',v+1.5,1.2,0,1.4)
cierra(TELE=('voz','gigante2','canta','sigue'),ECO=('retrato','noche','adentro'))
