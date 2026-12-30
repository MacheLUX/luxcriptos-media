# Adelanto vertical: mismas tomas, reencuadradas (CX = centro horizontal de cada toma)
import guion
ORD=['general', 'bomba', 'bombaza', 'escalera', 'dormite', 'puerta', 'pillados', 'abandono', 'seunio', 'ataque', 'aprendiste', 'nosoy']
D={x[0]:x for x in guion.T};T=[D[n] for n in ORD]+[('tarjeta',2.8)]
CX="{general:960,bomba:(q,L)=>linea('bomba',q)<1?490:1440,bombaza:960,escalera:(q,L)=>lerp(480,900,q/L),dormite:(q,L)=>q<1.35?(q<.8?640:1300):1290,puerta:(q,L)=>900,loros:(q,L)=>linea('loros',q)<1?560:1330,pillados:(q,L)=>linea('pillados',q)<1?930:1270,abandono:(q,L)=>q<2.4?520:q<4?860:1500,hola:960,seunio:(q,L)=>q<1.9?960:560,ataque:960,aprendiste:960,nosoy:960,tarjeta:960}"
