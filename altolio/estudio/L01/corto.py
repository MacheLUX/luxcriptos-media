# Adelanto vertical del capítulo: mismas tomas, reencuadradas (CX = centro horizontal de cada toma)
import guion
ORD=['grito','morita','valiente','cueva','sombra','espero','fui','donde','nose','plan','correla','respeto','dosdias']
D={x[0]:x for x in guion.T};T=[D[n] for n in ORD]+[('tarjeta',2.9)]
CX="{grito:960,morita:960,valiente:(q,L)=>q<2.25?1480:940,cueva:(q,L)=>q<2.9?lerp(900,1250,q/2.9):1380,sombra:960,espero:1020,fui:1010,donde:950,nose:1040,plan:(q,L)=>q<1.9?lerp(1330,1130,q/1.9):q<2.9?1000:1130,correla:860,respeto:(q,L)=>q<3.2?780:1010,dosdias:920,tarjeta:960}"
