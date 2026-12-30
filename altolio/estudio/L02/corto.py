# Adelanto vertical: mismas tomas, reencuadradas (CX = centro horizontal de cada toma)
import guion
ORD=['doscaras', 'ida', 'parpadeo', 'cuenta', 'solo', 'vuelve', 'contando', 'ahora', 'carrera', 'salvuela']
D={x[0]:x for x in guion.T};T=[D[n] for n in ORD]+[('tarjeta',2.8)]
CX="{doscaras:(q,L)=>q>1.5&&q<2.4||q>3.5&&q<4.4||q>5.3?950:940,ida:(q,L)=>q<2?920:930,parpadeo:(q,L)=>q>4.9?1010:q>3.9?1010:930,cuenta:(q,L)=>q<L-.2?1230:620,solo:(q,L)=>q<.8?940:1090,vuelve:(q,L)=>q<1.7?860:960,contando:(q,L)=>q<1.45?640:1320,ahora:(q,L)=>linea('ahora',q)<1?500:1440,carrera:(q,L)=>q>2.4&&q<4.3?(q>3.45&&q<4?1000:760):q>4.3&&q<6?960:q>=6?960:900,salvuela:(q,L)=>q<L*.5?620:q<L*.72?1040:1500,tarjeta:960}"
