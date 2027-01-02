# Adelanto vertical: los grandes se quedan sin celular y tienen que hablar. Corta con la cara de Alicia: ¿quién cortó la luz?
import guion
ORD=['gancho','yavoy','muybien','ojos','enfrente','uno','entierro','hola','alto','barba','nomedigas']
D={x[0]:x for x in guion.T};T=[D[n] for n in ORD]+[('tarjeta',2.6)]
def c(n,a,b):x=D[n];T[ORD.index(n)]=(n,x[1],a,b,x[4])
c('muybien',1.0,.6);c('ojos',.7,1.3);c('uno',1.1,.6);c('entierro',1.3,.7);c('hola',1.6,.6);c('nomedigas',.5,1.5)
CX="{gancho:960,yavoy:960,muybien:960,ojos:(q,L)=>linea('ojos',q)<1?520:q<vf0('ojos')+.4?620:965,enfrente:(q,L)=>linea('enfrente',q)<1?620:960,uno:960,entierro:(q,L)=>lerp(800,1480,ss((q-vo0('entierro')+.35)/.3)),hola:(q,L)=>linea('hola',q)<0?960:linea('hola',q)<1?1070:640,alto:(q,L)=>linea('alto',q)<1?lerp(1540,820,ss((q-.75)/.35)):1040,barba:(q,L)=>linea('barba',q)<1?1180:960,nomedigas:960,tarjeta:960}"
