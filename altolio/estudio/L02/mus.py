exec(open('../largo/musini.py').read())
# --- música
tr('desierto','bici',western);tac(I['desierto']);rl('viento',I['desierto'],.5,0,5)
tr('titulo','titulo',lambda a,z:(western(a+.3,z,104),stinger(S,a+.25,1),tac(a+1.0)))
tr('sal','sal',alegre,118);tr('baile','baile',cuna,96,1.3)
a=I['doscaras'];ps=[(0,1.5,0),(1.5,2.4,1),(2.4,3.5,0),(3.5,4.4,1),(4.4,5.3,0),(5.3,6.4,1)]
for x,y,m in ps:
    if m:drone(a+x,a+y,33,1.3);stinger(S,a+x,.9);rl('trueno',a+x,.5,0,y-x)
    else:cuna(a+x,a+y,96,1.4);baile_(a+x,a+y,.9)
tr('santo','santo',cuna,84,.8);tr('ida','ida',tenso,112);tr('tesoro','tesoro',lambda a,z:([put(S,a+.1+i*.07,cris(),.22) for i in range(6)],fanf(a+.95,.9)))
tr('lejos','lejos',tenso,96);tr('parpadeo','parpadeo',lambda a,z:(drone(a,z,31),trem(a+2.6,z-.2,56,1.1)))
tr('cuenta','cuenta',lambda a,z:(put(M,a,contra(110,.5),0),[put(S,a+.2+i*.5,caja(1400,.12),.12) for i in range(int((z-a-.2)/.5))]))
tr('vuelve','vuelve',carrera,190);tr('contando','contando',noir,92,.6,0);tr('armadura','caen',villano,96,.7)
tr('anos','anos',drama,70,1.0);tr('pruebas','pruebas',funk,112,.7);tr('oscarva','oscarva',cuna,92);tr('besito','besito',drama,64,.8)
tr('ahora','ahora',western,96,1.1);tr('carrera','carrera',carrera,196);tr('entran','entran',lambda a,z:fanf(a+.35,1.2))
tr('ventana','ventana',lambda a,z:(cuna(a,a+2.9,96,1.3),drone(a+2.9,z,33,1.3)));tr('pasillo','pasillo',drone,31,1.1);tr('pobrecito','pobrecito',lambda a,z:(cuna(a,z-2,84,1.1),villano(z-1.9,z,92,1.2)))
normaliza()
# --- ambiente real
for x,y in(('sal','ida'),('lejos','lejos'),('oscarva','enfria'),('ventana','ventana')):
    if H(x,y):amb('pajaros2',I[x],E[y],.10)
if H('pasillo'):amb('grillos',I['pasillo'],E['pasillo'],.14)
# --- efectos
rl('gallo1',I['desierto']+3.4,.55)
seq(I['desierto']+.8,I['desierto']+5,.7,lambda:escob(.25),.12)
for k in('ojosj','ojosc'):tac(I[k],.9);put(S,I[k]+.1,raya(.2),.3)
rl('gallo2',I['titulo']+1.0,.65,0,2.4)
baile_(I['baile'],E['baile'],1.0);[put(S,I['baile']+.5+i*.8,cris(),.12) for i in range(5)]
a=I['santo'];put(S,a+.05,wh(),.3)
a=I['ida'];[put(S,a+x,piz(nt(84 if i%2 else 79),.12),.25) for i,x in enumerate(np.arange(.1,2,.24))];rl('gallo3',a+1.15,.0)
a=I['tesoro'];put(S,a,wh(.5),.4)
rl('puerta1',I['lejos'],.55,0,1.9);rl('comida',I['lejos']+2.3,.12,0,1.2)
a=I['parpadeo'];rl('viento',a,.3);[(put(S,a+q-.1,wh(.25),.5),tac(a+q+.1,.55+.15*i),rl('comida',a+q+.25,.12+.1*i,i*.5,.6,.9-.06*i)) for i,q in enumerate((1.4,2.7,3.9,4.9))];rl('gallo2',a+5.25,.95,0,1.2)
a=I['solo'];corre_(a,a+.8);amb('grillos',a+.9,E['solo'],.12);put(S,a+2.1,boing(150,.4),.3)
a=I['vuelve'];rl('gallo2',a+.05,.9,0,1.6,1.12);corre_(a,a+1.7,.09,.7);put(S,a+.1,grito(560)[:int(1.5*sr)],.10);tac(a+1.7,1.5);rl('golpes',a+1.7,.6,0,.7)
a=I['contando'];put(S,a+.02,wh(),.3);amb('jadeo',a,E['contando'],.12,1.35)
a=I['maiz'];[put(S,a+.1+i*.698+.17,crunch(),.55) for i in range(4)];[rl('golpes',a+.16+i*.698,.3,0,.12,1.5) for i in range(4)];rl('comida',a+.3,.2,.2,2);stinger(S,a+2.6,.7)
a=I['armadura'];tac(a+.35,.8);[put(S,a+x,din(420+x*90,.3),.16) for x in(.3,.5,.9,1.6,2.4)]
a=I['caen'];put(S,a+.4,sl(300,900,.4),.12);[(put(S,a+x,din(f,.7),.4),put(S,a+x,crunch(),.5)) for x,f in((.95,330),(1.08,520),(1.2,410),(1.45,620),(1.7,560))];tac(a+.97,1.3);[put(S,a+1.7+i*.13,din(500-i*20,.2),.12) for i in range(6)]
a=I['anos'];amb('grillos',a,E['anos'],.14);amb('fuego',a,E['anos'],.12);put(S,a,stinger and din(196,2),.3)
a=I['filma'];rl('gallo3',a+.1,.8,0,1.2,1.05);put(S,a+1.32,cris(),.4);put(S,a+1.32,raya(.1),.6);baile_(a+1.45,E['filma'],.9);put(S,a+.05,caja(1800,.1),.2)
a=I['miranvideo'];rl('comida',a+.2,.16,0,3.4,1.3)
a=I['oscarva'];rl('comida',a,.45,0,3)
a=I['pic'];v=vo('pic',1)-.12;drone(a+.55,v,33,.02);put(S,a+.55,sl(300,120,.4),.2);put(S,v,crunch(),1.0);tac(v,1.6);rl('golpes',v,.7,0,.15,1.4);rl('gallo3',v+.55,.45,0,1.0,1.1)
amb('grillos',I['besito']+.2,E['besito'],.16)
a=I['ahora'];tac(a,1.0);put(S,a+.05,raya(.3),.4);rl('gallo4',E['ahora']-.75,.35)
a=I['carrera'];corre_(a,E['carrera'],.095,.75);rl('gallo2',a+.2,.8,0,1.9,1.1);rl('gallo3',a+3.4,1.0,0,1.0,1.1);rl('comida',a+4.35,.5,0,1.6,1.25);rl('gallo4',a+6.1,.9,0,1.7,1.08);rl('jadeo',a+2.4,.5,0,1.9,1.5);[put(S,a+q-.12,wh(.3),.6) for q in(2.4,3.45,4.0,4.3,6.0)]
a=I['salvuela'];put(S,a,sl(700,140,1.0),.25);put(S,a+.1,wh(1.2),.5);amb('viento',a,E['salvuela'],.3,.7);rl('gallo2',a+.9,.7,0,2.4,.6)
a=I['laisa'];rl('ronca2',a,.7,0,1.2,1.25);rl('perro',vo('laisa',1)-.12,.8);rl('perro2',vo('laisa',1)+.75,.6,0,1.0);rl('gallo3',vo('laisa',1)+1.0,.9,0,1.3,1.25);corre_(vo('laisa',1)+1.1,vo('laisa',1)+2.3,.07,.7);put(S,vo('laisa',1)+1.05,sl(300,1200,.3),.25)
a=I['entran'];tac(a+.15,1.3);rl('portazo',a+.1,.6,0,.8);[put(S,a+.5+i*.06,cris(),.14) for i in range(7)]
a=I['aceite'];seq(a+.1,a+1.2,.16,shk,.5);v=vf('aceite');put(S,v+.1,sl(420,140,.7),.28);put(S,v+.35,din(130,1.2),.4)
baile_(I['ventana'],I['ventana']+2.9,.8);stinger(S,I['ventana']+2.9,.8)
a=I['pasillo'];[(rl('paso',a+.4+i*.78,.55,0,None,.8),rl('puerta3',a+.45+i*.78,.10,(i%3)*.6,.5)) for i in range(5)];rl('ronca1',a+4.2,.65,1.0,2.0);tac(a+4.2,.6);rl('comida',a+4.9,.14,0,1.1,.85)
a=I['grito'];put(S,a+.05,crunch(),.9);rl('gallo2',a+.9,.0)
a=I['pobrecito'];rl('comida',a+.2,.35,0,3);rl('risamala',E['pobrecito']-1.9,.5,0,1.7,1.35)
cierra(ECO=('lejos','salvuela','grito'))
