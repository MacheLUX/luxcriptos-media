# Adelanto vertical
import guion
ORD=['gancho','regla','dormida','sed','pis','ronca','hablan','cinco','giran','reloj']
D={x[0]:x for x in guion.T};T=[D[n] for n in ORD]+[('tarjeta',2.8)]
CX="{gancho:960,regla:(q,L)=>linea('regla',q)<1?960:760,dormida:(q,L)=>linea('dormida',q)>=1?980:480,sed:(q,L)=>q<vf0('sed')+.25?760:960,pis:(q,L)=>q<vf0('pis')+.35?1000:1100,ronca:(q,L)=>q<2.5?lerp(340,980,ss((q-1.2)/.5)):lerp(480,1040,ss((q-3)/.7)),hablan:(q,L)=>[980,1610,340,1610,340][linea('hablan',q)+1],cinco:(q,L)=>q<3?960:640,giran:(q,L)=>q<1.1?960:q<2.0?520:1400,reloj:960,tarjeta:960}"
