# Adelanto vertical: mismas tomas, reencuadradas (CX = centro horizontal de cada toma)
import guion
ORD=['lista', 'noticia', 'pera', 'llanto', 'paraguas', 'cordon', 'plan', 'sergia', 'caja', 'vincha']
D={x[0]:x for x in guion.T};T=[D[n] for n in ORD]+[('tarjeta',2.8)]
CX="{lista:(q,L)=>q<1.4?lerp(1250,1080,q/1.4):960,noticia:(q,L)=>q<1.6?760:1270,pera:960,llanto:960,paraguas:800,cordon:(q,L)=>linea('cordon',q)<1?770:1130,plan:(q,L)=>q<1.75?960:lerp(700,1420,cl((q-2)/.9)),sergia:(q,L)=>q<1.3?1130:960,caja:(q,L)=>q<1?1080:q<2.4?830:960,vincha:(q,L)=>q<.7?600:q<1.5?1220:1040,malvado:960,tarjeta:960}"
