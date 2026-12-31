exec(open('../largo/musini.py').read())
def caji(a,z,g=1,ME=(76,None,72,None,74,72,69,None,72,None,69,None,67,None,None,None),b=.44):   # cajita de música: canción de cuna propia
    k=0
    while a+k*b<z-.1:
        n=ME[k%len(ME)]
        if n:put(M,a+k*b,caja(nt(n+12),1.2),.30*g)
        if k%4==0:put(M,a+k*b,contra(nt([48,45,41,43][(k//4)%4]),1.2),.40*g)
        k+=1
def lat(t,g=1):put(S,t,golpe(),.7*g);put(S,t+.16,golpe(),.5*g)
def pic(t):put(S,t,pop1(900),.9);put(S,t+.02,crunch(),.8);tac(t+.03,1.3);rl('gallo3',t+.12,.45,0,.8,1.2)
def ring(a,d=1.0,g=1):   # campanilla del despertador
    for i in range(int(d/.045)):put(S,a+i*.045,din([1900,2300][i%2],.12),.34*g)
def zz_(a,z,g=.3):   # respiración de dormido
    t=a
    while t<z-.8:rl('ronca1',t,g,0,1.4,1.5);t+=2.1
def kiki(t,g=1,n='gallo1',r=1):rl(n,t,1.15*g,0,1.6,r)
tr('gancho','gancho',lambda a,z:(drone(a,a+.7,33,.5),drone(a+1.75,z,31,.6),stinger(M,vf('gancho')+.1,1.0)));tr('titulo','titulo',lambda a,z:fiesta(a+.95,z,150,1.1))
tr('regla','regla',lambda a,z:alegre(a,z,128));tr('luz','luz',lambda a,z:caji(a,vf('luz')+.4,.9));tr('dormida','dormida',lambda a,z:caji(a,vo('dormida')-.7,.7))
tr('sed','sed',lambda a,z:tenso(a,vf('sed')+.2,92));tr('pis','pis',lambda a,z:tenso(a,vf('pis')+.3,104));tr('sombra','sombra',lambda a,z:trem(a,z,45,1.1));tr('monst','monst',lambda a,z:(drama(a,z,96,1.3),trem(a,z,42,.8)))
tr('campera','campera',lambda a,z:(caji(a,vf('campera')+.8,.5),drone(vf('campera')+1.4,z,33,.7)));tr('ronca','ronca',lambda a,z:rock(a+2.5,z,128,1.2));tr('hablan','hablan',lambda a,z:caji(a,z,.6))
tr('cinco','cinco',lambda a,z:caji(a+.3,a+2.9,1.0));tr('arriba','arriba',lambda a,z:alegre(a,z,132));tr('visten','tostada',lambda a,z:fiesta(a,z,164,1.0));tr('auto','auto',lambda a,z:funk(a,z,120,1.2))
tr('pinta','pinta',lambda a,z:noir(a,vo('pinta')-.2,112,1.0,0));tr('clase','clase',lambda a,z:alegre(a,z,120));tr('llegan','llegan',lambda a,z:cuna(a+.4,z,80,1.0));tr('giran','giran',lambda a,z:(trem(a+.3,z,48,1.3)))
tr('reloj','reloj',lambda a,z:(stinger(M,a+.02,1.2),villano(a+1.0,z,92,1.2)));tr('corre','pico',lambda a,z:(carrera(vo('corre')+.45,I['pico']+.9,196),tenso(I['pico']+1.3,z,150)));tr('cama','cama',lambda a,z:cuna(a+1.0,E['cama']-1.5,72,1.2))
tr('ventana','ventana',lambda a,z:funk(a+1.9,z,100,.9));tr('otra','otra',lambda a,z:tenso(a,z,150));tr('escon','escon',lambda a,z:[noir(a+i*1.8,a+i*1.8+.92,120,1.0,0) for i in range(3)]);tr('laisa','laisa',lambda a,z:(drone(a+.7,a+2.0,33,.6),cuna(vo('laisa')-.1,z,96,1.2)))
tr('guiso','guiso',lambda a,z:alegre(a,vf('guiso')+.4,116));tr('llama','llama',lambda a,z:drone(vo('llama'),z,38,.35));tr('trato','trato',lambda a,z:(villano(a,vf('trato')+.9,104,1.2),noir(vf('trato')+1.0,z,100,1.0,1)));tr('manta','manta',lambda a,z:cuna(a,z,70,1.3))
tr('final','final',lambda a,z:(caji(a,vf('final')+.4,.8),stinger(M,vf('final')+1.38,1.3)))
normaliza()
for k in('dormida','sed','pis','sombra','campera','hablan','cinco','final'):amb('grillos',I[k],min(E[k],I['cinco']+2.95) if k=='cinco' else (vf('final')+1.3 if k=='final' else E[k]),.16)
for k in('llegan','giran','reloj','corre','pico'):amb('pajaros',I[k],E[k],.12)
a=I['gancho'];[tac(a+.12+i*.3,.6) for i in range(2)];ring(a+.75,1.0,1);put(S,a+2.25,raya(.2),.7);tac(a+2.27,1.3)
a=I['titulo'];put(S,a,sl(1400,200,.9),.4);[tac(a+i*.18,.7) for i in range(5)];tac(a+.97,1.5)
a=I['regla'];[put(S,a+i*.48,boing(170+20*(i%2),.35),.45) for i in range(8)];put(S,vf('regla')-.18,din(1320,.4),.35)
a=I['luz'];rl('puerta2',a,.5,0,.8);put(S,vf('luz')+.45,pal(),1.0);rl('puerta1',vf('luz')+.8,.5,0,.8)
put(S,vf('dormida')+.35,boing(130,.5),.5)
a=vf('sed')+.25;[put(S,a+i*.2,gota(300+30*i),.6) for i in range(9)];put(S,a+1.95,wh(.4),.5)
a=I['pis'];[put(S,a+i*.2,paso(),.6) for i in range(5)];corre_(vf('pis')+.35,E['pis']-.4,.08,1);rl('puerta1',E['pis']-.45,1,0,.45)
a=I['sombra'];put(S,a+.8,sl(300,520,.5),.25);rl('puerta3',a+.1,.5,0,1.4);lat(vo('sombra')-.6,1);lat(vo('sombra')-.2,1)
a=I['monst'];rl('trueno2',a,1.1,0,3);rl('trueno',a+2.2,1.2,0,1.6,.6);[put(S,a+2.2+i*.06,crunch(),.35) for i in range(18)]
a=I['campera'];put(S,a+.05,pal(),1);put(S,vf('campera')+.85,pal(),1);put(S,vf('campera')+1.45,sl(500,900,.18),.4);put(S,vf('campera')+1.7,sl(500,900,.12),.3)
a=I['ronca'];[rl(['ronca1','ronca2'][i%2],a+i*1.96,1.4,0,1.7,.8) for i in range(3)];amb('fuego',a+2.5,E['ronca'],.5);[put(S,a+2.5+i*.085,tuba(52,.08),.55) for i in range(29)]
a=I['hablan'];rl('ronca1',a,.4,0,1.2,1.4);put(S,vo('hablan',3)-.2,boing(300,.5),.7)
a=I['cinco'];ring(a+3.0,1.55,1.2);put(S,a+1.75,din(1568,.9),.2)
a=I['arriba'];rl('golpes',a+.2,.5,0,.7);put(S,vf('arriba')+.02,wh(.3),.8);zz_(vf('arriba')+.3,E['arriba'],.5)
a=I['visten'];[put(S,a+i*1.35,wh(.3),1.0) for i in range(3)];[put(S,a+1.4+i*.14,escob(.12),.7) for i in range(9)];[put(S,a+2.8+i*.12,escob(.09),.8) for i in range(12)]
a=I['tostada'];put(S,a+.42,boing(420,.4),.8);tac(a+.42,1);put(S,a+.5,sl(300,1200,.7),.3);put(S,a+1.3,mord(),1.1);[put(S,a+1.6+i*.38,mord(),.7) for i in range(3)]
for k in('auto','pozo'):[put(S,I[k]+i*.11,tuba(42,.1),.32) for i in range(int((E[k]-I[k])/.11))]
a=I['auto'];[put(S,a+.1+i*.22,silb(nt(n),.2),.35) for i,n in enumerate((76,79,81,79))]
a=I['pozo'];tac(a+.68,2);[put(S,a+.7+i*.05,crunch(),.7) for i in range(5)];put(S,a+.75,sl(300,900,.7),.5);[put(S,a+1.5+i*.2,boing(200-i*20,.3),.5) for i in range(4)];zz_(a+1.9,E['pozo'],.4)
a=I['pinta'];[put(S,a+.5+i*.19,raya(.12),.35) for i in range(8)];put(S,vf('pinta')+.15,din(1175,.6),.4)
a=I['clase'];zz_(a+.2,E['clase'],.5);put(S,a+2.45,din(1568,.8),.5);rl('aplauso',a+2.7,.35,0,1.4);[put(S,a+1.0+i*.1,bip(900,700,.04),0) for i in range(1)]
a=I['llegan'];put(S,a+.75,raya(.35),.5);[put(S,vf('llegan')+.1+i*.06,tuba(46,.1),.5) for i in range(16)];put(S,vf('llegan')+.1,sl(200,700,1),.3)
a=I['giran'];put(S,a+.35,golpe(),1);[lat(a+1.3+i*.62,1.1) for i in range(4)];put(S,a+2.5,gota(260),1.1)
a=I['reloj'];[tac(a+1.05+i*.24,.55) for i in range(max(1,int((vo('reloj')-a-1.05)/.24)))];rl('gallo4',vf('reloj')+.1,.5,0,.8)
a=vo('corre');corre_(a+.55,I['pico'],.055,1);rl('gallo3',a+.7,.7,0,1.2);rl('gallo2',a+1.9,.6,0,1)
a=I['pico'];corre_(a,a+.9,.06,.9);pic(a+.95);[put(S,a+1.0+i*.05,escob(.1),.5) for i in range(10)]
a=I['puerta'];rl('portazo',a+.42,1.2);[tac(a+1.05+i*.16,.8) for i in range(5)];tac(vf('puerta')+.15,2);put(S,vf('puerta')+.15,crunch(),1.2);put(S,vf('puerta')+.2,boing(260,.5),.6)
a=I['cama'];put(S,a+.05,wh(.6),1);put(S,a+1.0,golpe(),1.2);put(S,a+1.0,boing(120,.6),.7);zz_(vf('cama')+.05,E['cama']-1.6,.5);kiki(E['cama']-1.45,1.2)
a=I['ventana'];kiki(a+.55,1.2,'gallo2');[put(S,a+2.0+i*.2,silb(nt(n),.18),.6) for i,n in enumerate((79,76,79,83,81))]
a=I['otra'];[(kiki(a+x,1.1,['gallo1','gallo2','gallo3','gallo4'][i%4],1+.06*i),put(S,a+x,golpe(),.8)) for i,x in enumerate((.75,1.75,2.7,3.4,3.95,4.3))]
a=I['escon'];[(rl('puerta1',a+i*1.8+.88,.8,0,.5),kiki(a+i*1.8+.95,1.1,['gallo2','gallo1','gallo4'][i],1+.05*i),zz_(a+i*1.8,a+i*1.8+.9,.4)) for i in range(3)]
a=I['laisa'];corre_(a,a+.7,.08,.6);put(S,a+.75,raya(.3),.8);rl('jadeo',a+1.4,.7,0,2.5);rl('perro',vf('laisa')+.2,.4,0,.8)
a=I['guiso'];[put(S,a+.1+i*.16,din(700+60*(i%2),.25),.4) for i in range(5)];f=vf('guiso')+.5;[(put(S,f+.12+i*.35,agua(.4),1.1),put(S,f+.12+i*.35,golpe(),1.0)) for i in range(2)];rl('ronca1',f+.9,.6,0,1.1,1.3)
a=I['llama'];ring(a,.35,.5);ring(a+.45,.3,.5);put(S,vf('llama')+.35,gota(240),.9)
a=I['trato'];put(S,vf('trato')+.25,din(1568,.5),.5);rl('comida',vf('trato')+.1,.6,0,.9);u=vf('trato')+1.0;put(S,u,wh(.3),.8);put(S,u+.2,bip(900,1300),.3);put(S,u+.75,bip(700,1100),.3);amb('grillos',u,E['trato'],.2)
a=I['manta'];rl('puerta2',a+.1,.4,0,.7);put(S,a+1.4,escob(.5),.9);put(S,a+2.65,sl(200,900,1.3),.35);put(S,vf('manta')+.2,sl(700,200,.7),.25);zz_(a+.5,E['manta'],.25)
f=vf('final');put(S,f+.45,raya(.2),.8);tac(f+.47,1.2);kiki(f+1.36,1.2)
cierra(TELE=(),ECO=())
