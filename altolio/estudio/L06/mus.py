exec(open('../largo/musini.py').read())
def navi(a,z,bpm=126,g=1):   # aire navideño propio: campanitas, cascabel y bajo
    b=60/bpm;AC=[(48,[60,64,67]),(45,[57,60,64]),(53,[57,60,65]),(55,[59,62,67])];ME=[76,None,79,76,84,None,83,79,81,None,84,81,79,None,76,None,77,79,81,None,84,83,81,77,79,None,83,86,84,None,None,None];k=0
    while a+k*b/2<z-.05:
        t=a+k*b/2;r,c=AC[(k//8)%4]
        if ME[k%32]:put(M,t,caja(nt(ME[k%32]),.9),.32*g);put(M,t,din(nt(ME[k%32]+12),.5),.05*g)
        if k%4==0:put(M,t,tuba(nt(r-12),.35),.42*g)
        if k%4==2:put(M,t,tuba(nt(r-5),.3),.32*g)
        if k%2:[put(M,t,uke(nt(n),.25),.10*g) for n in c]
        put(M,t,cascabel(),.16*g if k%2==0 else .09*g);k+=1
def snore(t,g=.7,r=1):rl('ronca1',t,g,1.05,1.7,r)
# --- música
tr('gancho','gancho',lambda a,z:(trem(a+.1,a+1.5,58,.8),put(M,a+1.6,contra(98,1),.4)));tr('titulo','titulo',lambda a,z:(navi(a+.2,z,138,1.2),stinger(S,a+1.1,.5)))
tr('casa','dulces',navi,120);tr('tiktok','tiktok',lambda a,z:funk(a,vo('tiktok',1),122,1.2));tr('duermen','duermen',cuna,76,1.0);tr('voleyale','voleyale',lambda a,z:alegre(a,vo('voleyale')+.35,132))
tr('reloj','reloj',lambda a,z:drone(a,z,33,.4));tr('doce','doce',lambda a,z:(fanf(vo('doce')+.05,1.2),fiesta(vo('doce')+1.2,z,150,1.2)));tr('corren','corren',carrera,192)
tr('pinturas','pinta',navi,132);tr('caramelos','caramelos',lambda a,z:(tenso(a,z,132)));tr('regalo','regalo',lambda a,z:(navi(a,z,150,1.1)));tr('cascote','cascote',lambda a,z:(put(M,a+.8,contra(82,1.4),.5),drama(a+1.5,z,60,1.1)))
tr('miradas','miradas',lambda a,z:(noir(a,a+2.9,104,.9,0),villano(a+2.9,z,100,1.3)));tr('edicion','edicion',cuna,84,.8);tr('cacho','cacho',navi,132,1.1);tr('pileta','pileta',rock,150,1.0)
tr('mia1','mia2',alegre,150);tr('puntaje','puntaje',funk,100,.7);tr('saque','saque',lambda a,z:(cuna(a,vf('saque')+.1,80,1.2),rock(vf('saque')+.1,z,176,1.4)));tr('ola','ola',cuna,66,1.2)
tr('chau','chau',lambda a,z:(navi(a,z,112,.8)));tr('panza','bano',tenso,92);tr('desastre','desastre',drama,62,1.2);tr('puerta','puerta',lambda a,z:trem(a,a+1.0,50,1.1));tr('timbre','timbre',lambda a,z:cuna(a,vf('timbre')+.35,72,1.0));tr('sobras','sobras',lambda a,z:(fanf(a+.3,1.1),fiesta(a+1.0,z,150,.9)));tr('final','final',lambda a,z:navi(a+1.4,z,132,1.2))
normaliza()
# --- ambiente real
for x,y in(('casa','casa'),('duermen','duermen'),('silencio','panza')):
    if H(x,y):amb('grillos',I[x],E[y],.16)
for x,y in(('casa','mesa'),('pileta','mia2')):
    if H(x,y):amb('risasgrupo',I[x],E[y],.16,1.2)
if H('desastre'):amb('pajaros2',I['desastre'],E['desastre'],.12)
if H('timbre'):amb('pajaros2',I['timbre'],E['timbre'],.12)
def cohete(t,g=1):
    put(S,t,sl(500,1600,.45),.07*g);x=fil(R.normal(size=int(1.1*sr)),1400)*np.exp(-tm(1.1)*5);put(S,t+.5,x,1.0*g);put(S,t+.5,golpe(),.7*g);[put(S,t+.65+i*.05+.02*(i%3),crunch(),.12*g) for i in range(8)]
# --- efectos
a=I['gancho'];rl('perro',a+.0,.0);put(S,a+.4,sl(200,420,.8),.2);[put(S,a+.4+i*.12,crunch(),.18) for i in range(7)];tac(a+1.55,.8)
a=I['titulo'];tac(a+.2);tac(a+1.1,1.3);cohete(a+1.6,.5);cohete(a+2.4,.5)
a=I['mesa'];[put(S,a+.1+i*.21,mord(),.35) for i in range(24)];[put(S,a+.4+i*.7,din(1900+(i%3)*200,.25),.12) for i in range(7)];rl('sorbo',a+2.5,.6,0,.9)
a=I['tiktok'];put(S,vo('tiktok',1)-.05,raya(.25),.7);put(S,vo('tiktok',1)+.4,sl(700,1500,.7),.2);[snore(a+.2+i*1.9,.15) for i in range(3)]
a=I['duermen'];[snore(a+.05+i*2.4,1.0) for i in range(3)];[rl('ronca2',a+1.25+i*2.4,.9,0,1.1,.85) for i in range(2)]
a=I['voleyale'];v=vo('voleyale');put(S,a+.1,pop1(300),.5);tac(a+.12,.5);put(S,v+.2,wh(.4),.7);tac(v+.8,1.2);put(S,v+.8,boing(300,.4),.5);snore(vf('voleyale')+.35,.9)
a=I['reloj'];[put(S,a+i*.5,caja(2200 if i%2 else 1700,.1),.4) for i in range(int((E0('reloj') if H('reloj') else 0)/.5))]
a=I['doce'];v=vo('doce');[put(S,a+i*.3,din(523,1.4),.35) for i in range(3)];[cohete(v+.1+i*.45,.8) for i in range(6)];rl('aplauso',v+1,.4,0,3)
a=I['corren'];corre_(a,E['corren'],.08,.9);rl('risanena',a+.1,.55,0,3.5);[put(S,a+q,wh(.3),.6) for q in(1.6,2.3)]
a=I['pinturas'];put(S,a+.1,raya(.3),.7);put(S,a+.5,cris(),.35);[put(S,a+.6+i*.1,cris(),.15) for i in range(6)]
a=I['pinta'];[snore(a+.1+i*2.1,.6) for i in range(3)];[put(S,a+.5+i*.29,raya(.18)*.8,.35) for i in range(14)];put(S,E['pinta']-.5,din(1046,.8),.3)
a=I['caramelos'];[(put(S,a+1.0+(i+1)*.42,pop1(380+i*60),.5),put(S,a+1.12+(i+1)*.42,mord(),.5)) for i in range(10)];rl('bebe1',a+2.4,.75,0,3.2,1.1);rl('teclas',a+.1,.0)
v=vf('uno');rl('bebe2',v+.4,1.4,0,2.6,1.1);put(S,v+.38,wh(.2),.6)
a=I['regalo'];[put(S,a+.1+i*.39,golpe(),.35) for i in range(6)];[put(S,a+.2+i*.2,cris(),.10) for i in range(8)]
a=I['cascote'];put(S,a+.3,raya(.35),.7);tac(a+.8,1.5);put(S,a+.82,crunch(),.5);amb('grillos',a+1.5,E['cascote'],.18)
a=I['miradas'];[(put(S,a+i*.48,wh(.18),.6),tac(a+i*.48+.05,.35)) for i in range(6)];put(S,a+2.9,wh(.3),.7);rl('risamala',a+3.1,.8,0,.9,1.3)
a=I['cacho'];[put(S,a+x,raya(.15),.5) for x in(.2,.5,.68,.85)];put(S,a+1.2,cris(),.4)
a=I['pileta'];[(put(S,a+.6+i*.12,sl(300,900,.5),.10),put(S,a+1.7+i*.12,agua(1.0),1.1),tac(a+1.7+i*.12,.7)) for i in range(5)]
for k in('mia1','mia2'):
    a=I[k];put(S,a+.1,pop1(300),.5);w=vo(k,1);put(S,w+.38,agua(.8),1.0);put(S,w+.4,boing(170,.4),.3);rl('risa',w+.7,.35,0,.8)
a=I['puntaje'];put(S,a+.1,din(880,.5),.3);put(S,a+.3,din(1175,.7),.3)
v=vf('saque')+.1;put(S,v,raya(.2),.7);put(S,v+.05,wh(.3),1);tac(v+.3,2.0);put(S,v+.3,crunch(),1.0);rl('trueno',v+1.3,.8,0,1.6,.8);[put(S,v+1.35+i*.13,agua(1.1),1.0) for i in range(9)]
a=I['ola'];[put(S,a+.1+i*.7,agua(.8),.35) for i in range(6)];[snore(a+.1+i*2.1,.6) for i in range(1)];snore(vf('ola')+.3,.7)
a=I['chau'];[put(S,a+i*1.55,din(784,.7),.3) for i in range(4)];amb('gente' if False else 'risasgrupo',a,E['chau'],.22,1.1);rl('perro2',a+3.2,.25,0,1)
a=I['silencio'];put(S,a+.1,sl(500,200,.6),.0);rl('portazo',a+.05,.4,0,.6)
a=I['panza'];[put(S,a+.1+i*.12,din(1400 if i%2 else 1100,.12),.35) for i in range(8)];[put(S,x,tripa(1.1),.7) for x in(a+1.3,vf('panza')+.05)]
a=I['bano'];[rl('golpes',a+.1+i*1.4,.8,0,.8) for i in range(2)];put(S,E['bano']-1.6,tripa(1.1),.8);put(S,E['bano']-.8,tripa(.9),.6)
a=I['desastre'];put(S,a+.1,sl(400,120,2.2),.10);[put(S,a+2.9+i*.45,raya(.3),.35) for i in range(6)];rl('ronca2',a+1.2,.4,0,1.1,.85)
a=I['puerta'];rl('puerta1',a+.5,1.0,.6,.6);rl('trueno',a+1.0,.9,0,2.2,.9);[put(S,a+1.0+i*.09,crunch(),.7) for i in range(18)];[tac(a+1.05+i*.23,.9) for i in range(6)];rl('vidrio',a+1.5,.8);rl('vidrio',a+2.1,.6,0,None,1.2)
v=vf('timbre')+.4;put(S,v,din(659,1.0),.6);put(S,v+.35,din(523,1.3),.6)
a=I['sobras'];rl('puerta2',a+.25,.6);rl('aplauso',a+1.2,.3,0,2.5);rl('perro',E['sobras']-.7,.6)
a=I['final'];put(S,a+.45,sl(500,120,.4),.25);tac(a+.8,2.0);rl('bebe1',a+1.5,.4,0,1.5,1.1);v=vo('final');put(S,v-.1,pop1(500),.4);[cohete(v+1.0+i*.5,.6) for i in range(4)]
cierra(TELE=('panza',),ECO=())
