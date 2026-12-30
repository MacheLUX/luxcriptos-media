# Adelanto vertical, casi todo con la voz real de Joel
import guion
ORD=['gancho','apodo','escucha','perdi','llorar','aguante','ella','cai','salvo','hablo']
D={x[0]:x for x in guion.T};T=[D[n] for n in ORD]+[('tarjeta',2.8)]
CX="{gancho:960,apodo:960,escucha:(q,L)=>[1010,1010,320,1600][linea('escucha',q)+1],perdi:960,llorar:960,aguante:960,ella:960,cai:960,salvo:(q,L)=>q<vo0('salvo')-.1?1050:lerp(760,910,cl((q-vo0('salvo')-.8)/.8)),hablo:930,tarjeta:960}"
