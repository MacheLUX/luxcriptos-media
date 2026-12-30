// LA PANZA DE NAVIDAD  (usa mundo(), cam(), cl2(), la2()… de 002)
Object.assign(COLT,{belen:'#ffb3d1',mache:'#ffffff',sergy:'#9be8ff',zapi:'#fff',brisa:'#ffc37a'});
const PIE={joel:'#dc9a68',osc:'#d8a27a'};
// panza que crece sobre la remera (pj: pies en y, escala k)
const panza=(q,x,y,k,g,c,dy=0)=>{const kk=k*ESC[q];return G(EL(0,0,150*g,118*g,c)+EL(-44*g,-40*g,34*g,18*g,'rgba(255,255,255,.16)',0)+LN(`M-6,${34*g} q6,8 12,0`,7),x,y-(250-dy)*kk,kk)};
Object.assign(SUBY,{vuelta:1330,llamada:1838,poquito:1838});
// ---- casa de Belén y Sergy, de noche
const luces=(t,x0,x1,y,n=14)=>LN(`M${x0},${y} Q${(x0+x1)/2},${y+130} ${x1},${y}`,6)+[...Array(n)].map((_,i)=>{const u=(i+.5)/n,x=lerp(x0,x1,u),yy=y+130*2*u*(1-u),on=(i+Math.floor(t*3))%3;return EL(x,yy+16,34,34,['rgba(255,210,80,.25)','rgba(255,90,110,.22)','rgba(90,200,255,.22)'][i%3],0)+EL(x,yy+16,13,17,on?['#ffd23f','#ff5a6e','#5ac8ff'][i%3]:'#fff',5)}).join('');
const arbolito=(t,x,y,k)=>G(R(-20,-30,40,50,4,'#8a4f28')+[0,1,2].map(i=>P(`M0,${-420+i*96} L${-90-i*36},${-250+i*104} H${90+i*36}Z`,'#2f9a4d')).reverse().join('')+[[-60,-70],[50,-90],[0,-150],[-40,-210],[44,-230],[0,-310],[96,-50],[-104,-36]].map((p,i)=>EL(p[0],p[1],13,13,['#ff3b57','#ffd23f','#5ac8ff'][(i+Math.floor(t*2))%3],5)).join('')+G(estrella?P('M0,-34 L10,-10 34,-8 16,8 22,32 0,18 -22,32 -16,8 -34,-8 -10,-10Z','#ffd23f'):'',0,-430),x,y,k);
function noche(t,cx=1000,o={}){const p1=(cx-1000)*.5;let s=`<defs><linearGradient id="nc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141a4a"/><stop offset="1" stop-color="#4a3f94"/></linearGradient></defs>`+R(-1500,-1500,6000,2450,0,'url(#nc)',0);
 for(let i=0;i<70;i++)s+=EL(-900+hash(i)*4600+p1,-900+hash(i+60)*1500,3+3*Math.abs(Math.sin(t*2+i)),3+3*Math.abs(Math.sin(t*2+i)),'#fff',0);
 s+=G(EL(0,0,100,100,'rgba(255,240,180,.2)',0)+EL(0,0,74,74,'#fff1b8')+EL(-22,-14,14,12,'#ecd98c',0)+EL(24,20,18,14,'#ecd98c',0),1500+p1,120);
 for(let i=0;i<15;i++)s+=EL(-300+i*230,770+(i%2)*30,170,150,i%2?'#1f5a4a':'#26695a');
 s+=R(-1500,860,6000,2500,0,'#3f8f62',0)+LN('M-1500,860 H4500',8);
 // casa blanca con ventanal
 s+=R(-200,230,1150,650,0,'#f3ecff')+R(-260,180,1270,70,8,'#6a5acd')+R(20,380,560,480,8,'#ffd98a')+LN('M300,380 V860',9)+R(660,400,180,470,8,'#d9604f')+EL(810,650,11,11,'#ffd23f',5)+arbolito(t,160,858,.95)+luces(t,-200,950,262,13);
 s+=EL(750,480,50,50,'#2f9a4d')+EL(750,480,24,24,'#d9604f')+EL(750,524,12,12,'#ff3b57',5);
 for(let i=0;i<60;i++){const x=-300+hash(i)*3500,y=900+hash(i+200)*900;s+=LN(`M${x-12},${y} l-6,-22 M${x},${y} l2,-32 M${x+12},${y} l10,-22`,6,'#2f7a50')}
 s+=luces(t+.4,950,2700,330,18)+LN('M950,330 V880 M2700,330 V900',18);
 return s;}
// ---- comida vista desde arriba
const TOP={sang:(k)=>[[-52,-40],[52,-40],[-52,40],[52,40]].filter((_,i)=>i>=k).map((p,i)=>G(P('M-44,36 L44,36 L0,-42Z','#fff3d0',8)+LN('M-30,16 H30',10,'#6cc04a')+LN('M-20,0 H20',9,'#ff8a8a'),p[0],p[1],1,i*90)).join(''),
 pizza:(k)=>[...Array(8)].map((_,i)=>i<k?'':`<g transform="rotate(${i*45})">`+P('M0,-6 L-50,-122 Q0,-142 50,-122Z','#ffcf5a',7)+P('M-50,-122 Q0,-142 50,-122 L44,-106 Q0,-124 -44,-106Z','#d99a4a',5)+EL(-6,-70,14,14,'#e23b43',4)+EL(18,-96,9,9,'#4aa84a',3)+`</g>`).join(''),
 empa:(k)=>[...Array(6)].map((_,i)=>i<k?'':empa(-72+(i%3)*72,-34+Math.floor(i/3)*72,.62)).join(''),
 carne:(k)=>[0,1,2,3].map(i=>i<k?'':G(P('M-70,-22 Q0,-46 70,-20 Q86,8 60,24 Q0,40 -64,24 Q-90,4 -70,-22Z','#8a4326',8)+LN('M-40,-14 l12,26 M-6,-18 l12,30 M28,-16 l12,28',7,'#5a2814')+P('M66,-10 l36,-8 q16,8 0,20 l-34,4Z','#fff3e0',6),0,-84+i*54,.95)).join(''),
 flan:(k)=>k>2?'':EL(0,0,84,84,'#f2b544')+EL(0,0,52,52,'#a8551c')+EL(0,0,22,22,'#fff',6),
 pan:(k)=>k>3?'':EL(0,0,92,92,'#c97f30')+EL(0,0,70,70,'#e9b45c',0)+[[-30,-20],[24,-34],[36,20],[-14,34],[0,-4]].map((p,i)=>EL(p[0],p[1],11,11,['#e23b43','#4aa84a','#7a3a1a'][i%3],4)).join(''),
 ens:()=>EL(0,0,80,80,'#6cc04a')+[[-30,-20],[24,-34],[36,20],[-14,34]].map(p=>EL(p[0],p[1],20,20,'#ff5a4d',5)).join('')+EL(6,-2,16,16,'#fff',5)};
const bandejaT=(q,x,y,k,n,r=0)=>G(EL(8,12,168,168,'rgba(0,0,0,.18)',0)+EL(0,0,164,164,'#fff')+EL(0,0,136,136,'#e9f1ff',5)+TOP[q](n),x,y,k,r);
// ---- caritas para la comida
const carita=(x,y,k,o={})=>{const {m=0,t=0,e=1,br=0,lx=0,ly=0}=o;return G(EL(-24,0,20*e,23*e,'#fff',7)+EL(24,0,20*e,23*e,'#fff',7)+EL(-24+lx,ly,9,10,K,0)+EL(24+lx,ly,9,10,K,0)+(m>.1?P(`M-20,30 Q0,36 20,30 Q18,${40+m*34} 0,${42+m*34} Q-18,${40+m*34} -20,30Z`,'#7a1226',6):LN('M-18,32 Q0,48 18,32',7)),x,y,k)};
const brz=(d)=>LN(d,13);
const sangu=(o)=>brz(o.a)+P('M-86,56 L86,56 L0,-96Z','#fff3d0')+P('M-66,30 H66 L56,10 H-56Z','#6cc04a',6)+P('M-50,8 H50 L42,-8 H-42Z','#ff8a8a',6)+carita(0,-8,.92,o);
const porc=(o)=>brz(o.a)+P('M-84,-60 Q0,-92 84,-60 L0,104Z','#ffcf5a')+P('M-90,-62 Q0,-104 90,-62 L80,-38 Q0,-72 -80,-38Z','#d99a4a')+EL(-34,-20,13,13,'#e23b43',5)+EL(30,14,12,12,'#e23b43',5)+carita(0,-2,.82,o);
const empac=(o)=>brz(o.a)+G(P('M-60,20 C-60,-50 60,-50 60,20Z','#e9b45c',6)+LN('M-52,18 q8,-14 16,0 q8,-14 16,0 q8,-14 16,0 q8,-14 16,0 q8,-14 16,0 q8,-14 16,0',5,'#b97a2c'),0,20,1.55)+carita(0,-10,.86,o);
const flanc=(o)=>brz(o.a)+P('M-60,-56 H60 L88,70 H-88Z','#f2b544')+P('M-62,-58 H62 L68,-26 q-14,22 -28,2 q-14,28 -34,2 q-18,24 -36,0 q-20,18 -34,-4Z','#a8551c',7)+carita(0,8,.88,o);
// sanguchito de carne (el preferido de Joel)
const sancar=(x,y,k,r=0)=>G(P('M-190,0 C-200,-96 -110,-110 0,-110 C110,-110 200,-96 190,0Z','#e2a04c')+LN('M-110,-76 l34,26 M-34,-88 l34,28 M44,-88 l34,28',10,'#b8742a')+EL(-90,-84,40,12,'rgba(255,255,255,.35)',0)+P('M-200,2 q25,-26 50,0 t50,0 t50,0 t50,0 t50,0 t50,0 t50,0 t50,0 V26 H-200Z','#6cc04a',8)+[-120,-20,90].map(q=>EL(q,22,52,17,'#ff5a4d',7)).join('')+P('M-206,30 Q-190,14 -120,26 T0,24 T120,26 T208,32 Q214,78 150,74 T0,78 T-150,76 Q-214,80 -206,30Z','#8a4326')+LN('M-150,44 l24,22 M-80,42 l24,24 M-6,44 l24,24 M70,42 l24,24 M136,44 l20,20',8,'#5a2814')+P('M-190,76 H190 Q188,140 120,142 H-120 Q-188,140 -190,76Z','#e2a04c'),x,y,k,r);
// ---- celular grande
const cama=(t)=>R(-100,-100,1300,2200,0,'#3a4f8f',0)+[...Array(30)].map((_,i)=>EL(hash(i)*1080,hash(i+30)*1920,7,7,'#5670bd',0)).join('');
const venta=(x,y,k=1)=>G(R(-130,-150,260,300,8,'#fff')+R(-108,-128,216,256,4,'#9be0ff')+EL(50,-60,36,36,'#ffd23f',0)+LN('M0,-128 V128 M-108,0 H108',10)+P('M-150,-170 H-60 Q-70,40 -150,150Z M150,-170 H60 Q70,40 150,150Z','#ff8a5c'),x,y,k);
const cuarto=(t,c1='#ffe0a3',c2='#ffd183')=>R(-300,-300,1700,1900,0,c1,0)+[...Array(12)].map((_,i)=>R(-100+i*120,-300,60,1900,0,c2,0)).join('')+R(-300,1420,1700,900,0,'#b9793f',0)+R(-300,1390,1700,46,0,'#fff');
const burb=(t,x,y,k,b)=>G(R(-330,-90,660,180,60,'#38c172',10)+P('M-26,-34 L36,0 L-26,34Z','#fff',0,`transform="translate(-262 0)"`)+[...Array(22)].map((_,i)=>{const h=14+Math.abs(Math.sin(i*1.9))*46*(i/22<b?1:.75);return LN(`M${-196+i*20},${-h/2} v${h}`,9,i/22<b?'#fff':'#a8f0c4')}).join('')+EL(272,0,40,40,'#fff',7)+P('M260,-22 h24 v28 a12,12 0 0 1 -24,0Z','#38c172',5),x,y,k);
const mapaSuelo=(c1,c2)=>[...Array(8)].map((_,i)=>[...Array(10)].map((_,j)=>R(-60+i*150,j*150-60,150,150,0,(i+j)%2?c1:c2,3)).join('')).join('');
const inodoro=(x,y,k)=>G(R(-120,-330,240,170,24,'#fff')+EL(0,-292,16,16,'#cfd8ff',6)+P('M-140,-150 H140 Q130,10 60,40 V110 H-60 V40 Q-130,10 -140,-150Z','#fff')+EL(0,-152,146,38,'#eef3ff'),x,y,k);
const panel=(id,x,y,w,h,c,s)=>`<clipPath id="${id}"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="0"/></clipPath><g clip-path="url(#${id})">${c}${s}</g>`+R(x,y,w,h,0,'none',16);
const agua=(y,t,a=.9,c='#38b6ff')=>{let d=`M-1200,${y}`;for(let i=0;i<60;i++)d+=` q35,${(i%2?-1:1)*(16+5*Math.sin(t*5+i))} 70,0`;return P(d+` V${y+1400} H-1200Z`,c,9,`fill-opacity="${a}"`)};
const salpi=(x,y,k,a)=>`<g opacity="${1-a}">`+[...Array(9)].map((_,i)=>{const g=-3.14*(i+.5)/9,r=60+a*170;return G(P('M0,-26 q-20,28 0,42 q20,-14 0,-42Z','#bfeaff',6),x+Math.cos(g)*r*k,y+Math.sin(g)*r*1.3*k+a*a*150,k)}).join('')+`</g>`;
const playa=(x,y,k=1,r=0)=>G(EL(0,0,60,60,'#fff')+`<clipPath id="py${boca.n=(boca.n||0)+1}"><circle r="56"/></clipPath><g clip-path="url(#py${boca.n})">`+[0,60,120,180,240,300].map((a,i)=>i%2?'':P(`M0,0 L${90*Math.cos(a/57.3)},${90*Math.sin(a/57.3)} L${90*Math.cos((a+60)/57.3)},${90*Math.sin((a+60)/57.3)}Z`,['#ff3b57','','#ffd23f','','#38c172'][i],5)).join('')+`</g>`+EL(0,0,12,12,'#fff',5)+EL(-24,-28,12,7,'rgba(255,255,255,.8)',0),x,y,k,r);
const cartelH=(s,q,y=250,c='#ff3b57')=>{const k=pop(cl(q/.22))*(1-cl((q-1.5)/.2));return k<=0?'':G(R(-s.length*30-50,-82,s.length*60+100,150,30,c,12)+T(s,0,38,104,'#fff',16),540,y,k,-4)};
// ===== comer a cámara: tira diagonal con tres bocas
const come=(q,t,x,y,k,f,g,col,op={})=>{const c=t*(op.v||9)+x,ab=Math.max(0,Math.sin(c));return pj(q,{t,m:ab*.95,e:1.1+.12*ab,br:10*ab,lx:0,ly:8,tilt:Math.sin(c*.5)*7,bI:[-54,-6-60*Math.max(0,Math.sin(c+.8))],bD:[54,-6-60*Math.max(0,Math.sin(c+2.4))]},x,y,k)+panza(q,x,y,k,g,col)+f(x+Math.sin(c*.5)*20,y-((op.h||300)+90*Math.max(0,Math.sin(c+1)))*k*ESC[q],k*.62)+[0,1,2,3].map(i=>{const a=(t*2.2+i*.25)%1;return EL(x+(hash(i)-.5)*260*k,y-430*k*ESC[q]+a*260*k,7,6,'#e9b45c',4,`opacity="${1-a}"`)}).join('')};
const tresTiras=(t,v,g)=>{const c=[['oscar','#c98d4a','#dba561',(x,y,k)=>G(sangu({a:'',e:.01}).replace(/<g transform="translate\(0 -8\).*$/,''),x,y,k*1.0),'#8b8f9c'],['brisa','#7b6bd6','#9285e6',(x,y,k)=>G(P('M-84,-60 Q0,-92 84,-60 L0,104Z','#ffcf5a')+P('M-90,-62 Q0,-104 90,-62 L80,-38 Q0,-72 -80,-38Z','#d99a4a')+EL(-24,-14,15,15,'#e23b43',5)+EL(22,18,13,13,'#e23b43',5),x,y,k),0],['joel','#2fae7a','#48c492',(x,y,k)=>empa(x,y,k*1.7),'#2b2d36']];
 return c.map((q,i)=>panel('ti'+i,0,i*640,1080,640,R(0,i*640,1080,640,0,q[1],0)+`<g transform="translate(${-((t*90)%120)} 0)">`+[...Array(12)].map((_,j)=>P(`M${j*120},${i*640} h60 l-120,640 h-60Z`,q[2],0)).join('')+`</g>`,come(q[0],t+i*.3,540,i*640+(q[0]=='joel'?1010:q[0]=='oscar'?1200:1120),q[0]=='joel'?1.75:1.5,q[3],q[4]?g:g*.001,q[4]||'#fff',{v,h:q[0]=='joel'?290:q[0]=='oscar'?410:400}))).join('');};
// ================= TOMAS =================
Object.assign(TOMAS,{
manos(q,L,t){ // mesa desde arriba: nadie espera
 const B=[['sang',270,330,1.15],['pizza',800,360,1.2],['carne',250,800,1.1],['pan',560,640,.95],['empa',840,860,1.15],['flan',540,1010,.95],['ens',250,1260,.95],['pizza',800,1360,1.15],['sang',420,1600,1.1]];
 let s=R(-100,-100,1300,2200,0,'#d93b4c',0)+[...Array(20)].map((_,i)=>[...Array(12)].map((_,j)=>(i+j)%2?R(j*100-50,i*100-20,100,100,0,'#f3f0e6',0):'').join('')).join('');
 const H=[[0,-150,300,'#dc9a68','#2b2d36'],[1,1250,300,'#c98a5e','#ff4aa0'],[2,-150,900,'#d8a27a','#28304f'],[4,1250,980,'#e0a77c','#fff'],[3,540,-150,'#dba070','#ffd23f'],[7,1250,1500,'#c98a5e','#3aa7ff'],[8,-120,1750,'#e0a77c','#38c172'],[5,640,2060,'#dc9a68','#ff8a3d'],[6,-150,1400,'#c98a5e','#b58cff']];
 const n=(i)=>H.filter(h=>h[0]==i).length?Math.floor((q*1.5+i*.31+.45)):0;B.forEach((b,i)=>s+=bandejaT(b[0],b[1],b[2],b[3],n(i),i*13));
 H.forEach((h,j)=>{const b=B[h[0]],u=(q*1.5+h[0]*.31)%1,k=Math.sin(Math.PI*cl(u*1.05)),x=lerp(h[1],b[1],k),y=lerp(h[2],b[2],k),a=Math.atan2(b[2]-h[2],b[1]-h[1])*57.3,lle=u>.52;
  s+=limb(`M${h[1]-(b[1]-h[1])*.5},${h[2]-(b[2]-h[2])*.5} L${x-Math.cos(a/57.3)*40},${y-Math.sin(a/57.3)*40}`,70,h[3])+limb(`M${h[1]-(b[1]-h[1])*.5},${h[2]-(b[2]-h[2])*.5} L${x-Math.cos(a/57.3)*230},${y-Math.sin(a/57.3)*230}`,96,h[4])+(lle?({sang:()=>G(P('M-44,36 L44,36 L0,-42Z','#fff3d0',8)+LN('M-30,16 H30',10,'#6cc04a'),x,y,1.2),pizza:()=>G(P('M0,60 L-50,-52 Q0,-72 50,-52Z','#ffcf5a',8)+EL(0,-16,14,14,'#e23b43',4),x,y,1.2),empa:()=>empa(x,y,1)}[b[0]]||(()=>EL(x,y,40,32,'#c97f30')))():'')+`<g transform="translate(${x} ${y}) rotate(${a})">`+[-36,-13,12,36].map((d,i)=>limb(`M0,${d*.8} L${lle?26:58-Math.abs(d)*.3},${d*(lle?.8:1.15)}`,24,h[3])).join('')+EL(-14,0,52,50,h[3])+EL(-20,0,44,42,h[3],0)+`</g>`});
 return `<g transform="translate(540 900) scale(${lerp(1.12,1.0,q/L)}) translate(-540 -900)">`+s+`</g>`+cartelH('NOCHEBUENA',q-.15,960,'#2f9a4d');},
belen(q,L,t){const m=M('belen');return cam(420,760,1.0,noche(t,420))+pj('belen',{t,m,e:1.12,br:16,bl:q<.12,tilt:Math.sin(q*7)*5,bI:[-240,-170+Math.sin(q*9)*20],bD:[240,-170-Math.sin(q*9)*20]},540,1560,1.75)+R(-60,1440,1200,600,0,'#d93b4c')+[...Array(13)].map((_,i)=>P(`M${-60+i*96},1440 h48 v600 h-48Z`,'#f3f0e6',0)).join('')+LN('M-60,1440 H1140',10)+[[130,4],[360,1],[600,0],[830,2],[1000,4]].map((p,i)=>plato(p[1],p[0],1420+(i%2)*26,1.05,t)).join('');},
torre(q,L,t){ // la cámara sube por la torre de comida
 const u=eo(cl((q-.2)/(L-.5))),Y=u*1500,m=M('mache');let s=`<g transform="translate(0 ${Y})">`+cam(500,-100,1.0,noche(t,500));
 s=`<g transform="translate(0 ${Y*.35})">`+cam(500,560,1.0,noche(t,500))+`</g><g transform="translate(0 ${Y})">`;
 let to='';for(let i=0;i<20;i++)to+=plato([2,0,1,3,4,0,2,1][i%8],620+Math.sin(i*1.3+t*2.4)*(6+i*2.2),1190-i*106,1.12,t);
 return s+pj('joel',{t,e:.95,lx:0,ly:-10,bI:[-20,-66],bD:[150,-90]},520,1780,1.7)+to+`</g>`+`<g transform="translate(${lerp(-60,190,eo(cl(q/.4)))} ${1330}) scale(1.32)">`+tio({t,cara:'feliz',c:{m,lx:12,ly:-6-10*u},hr:-6-8*u,aR:'M120,-90 Q210,-120 230,-190',hR:[232,-206]})+`</g>`;},
entrada(q,L,t){const m=M('joel');return cam(700,620,1.15,noche(t,700),2)+plato(2,150,1880,1.5,t)+pj('joel',{t,m,e:1.12,br:m*16+4,lx:0,ly:-6,tilt:-5+Math.sin(q*6)*3,bl:q>L-.32,bI:[-70,-20],bD:[190,-120+Math.sin(q*14)*8]},540,1900,2.5)+(q>L-.4?`<g opacity="${cl((q-L+.4)/.1)}">`+G(P('M0,-60 L14,-14 60,0 14,14 0,60 -14,14 -60,0 -14,-14Z','#fff',7),820,740,1.3,q*200)+`</g>`:'');},
comen(q,L,t){return tresTiras(t,11,.55)+cartelH('¡ÑAM!',q-.2,640,'#ff8a3d')+(q>1.25?cartelH('¡ÑAM!',q-1.25,1280,'#ff3b57'):'');},
pileta(q,L,t){ // plano general: vóley de noche, la pelota va y viene
 const m=M('sergy'),X=540,u=q/L,sal=q>L-.55;let s=noche(t,1900);const F=[['mache',1450,.78],['belen',1690,.78],['sergy',1930,.86],['ale',2170,.78],['oscar',2390,.8]],N=[['camilo',1530,.9],['mia',1730,.9],['joel',1935,.9],['uma',2130,.9],['abiel',2320,.9]];
 s+=R(1180,880,1500,900,40,'#e9e2ff')+R(1230,930,1400,1200,30,'#1f8fd9');
 const bx=lerp(1540,1960,cl(u*1.25)),by=420-Math.sin(cl(u*1.25)*3.14)*-120+0;
 F.forEach((p,i)=>{const h=p[0]=='sergy',b=Math.sin(t*4+i)*10,j=h&&sal?-130*Math.sin(cl((q-L+.55)/.55)*3.14*.6):0;s+=pj(p[0],{t,m:h?m:.3+.2*Math.sin(t*6+i),e:1.1,br:12,lx:(bx-p[1])/40,ly:-9,cara:'feliz',bI:h?[-200,-230]:[-210,-150-30*Math.sin(t*8+i)],bD:h?[200,-230]:[210,-150+30*Math.sin(t*8+i)]},p[1],1330+b+j,p[2])});
 s+=agua(1085,t,.86,'#2fa8f5');
 N.forEach((p,i)=>{const b=Math.sin(t*5+i*1.4)*14;s+=pj(p[0],{t,m:.35+.3*Math.sin(t*7+i),e:1.14,br:14,lx:(bx-p[1])/40,ly:-9,bI:[-220,-190-40*Math.sin(t*9+i)],bD:[220,-190+40*Math.sin(t*9+i)]},p[1],1505+b,p[2])});
 s+=agua(1370,t+.5,.9,'#45b8ff')+[0,1,2,3,4,5].map(i=>LN(`M${1290+i*230},${1450+(i%2)*70} q30,-16 60,0 t60,0`,8,'#bfeaff')).join('')+R(1100,1640,1700,60,10,'#e9e2ff')+[...Array(18)].map((_,i)=>R(1110+i*96,1700,90,60,4,i%2?'#5ac8ff':'#fff',5)).join('')+R(1100,1764,1700,600,0,'#3f8f62',0);
 s+=salpi(1930,1090,1.1,(q*1.4)%1)+salpi(1500,1380,1,(q*1.4+.5)%1)+playa(bx,by,1.15,q*300);
 return cam(1930+Math.sin(q)*20,1010,lerp(.98,1.08,u),s);},
pelota(q,L,t){ // primera persona: así ve la pelota
 const u=q/L,z=lerp(.62,2.1,u*u),r=q*70-30;let s=R(-2000,-2000,5000,5000,0,'#3f8f62',0)+R(-120,-60,1320,1920,60,'#e9e2ff',12)+R(-50,10,1180,1780,40,'#2fa8f5',10);
 for(let i=0;i<26;i++)s+=LN(`M${20+hash(i)*980},${70+hash(i+40)*1640} q30,-18 60,0 t60,0`,8,'#8fdcff');
 const C=[['oscar',540,900,1.0],['joel',250,640,.9],['mia',830,620,.9],['sergy',200,1180,1.0],['belen',860,1190,1.0],['camilo',540,380,.85],['ale',540,1420,1.0]];
 C.forEach((c,i)=>{const [x,y]=[c[1],c[2]],h=c[0]=='oscar';s+=EL(x,y+20,150,150,'none',8,'opacity=".35"')+EL(x,y+20,200+20*Math.sin(t*5+i),200+20*Math.sin(t*5+i),'none',6,'opacity=".2"');s+=`<g transform="translate(${x} ${y}) scale(${c[3]*.62}) translate(-${x} -${y})">`+pj(c[0],{t,m:.8,e:1.3,br:26,ly:-6,lx:(540-x)/30,bI:[-230,-250+Math.sin(t*12+i)*26],bD:[230,-250-Math.sin(t*12+i)*26]},x,y+470,1.25)+EL(x,y+330,260,150,'#2fa8f5',0)+LN(`M${x-230},${y+232} q38,-26 76,0 t76,0 t76,0 t76,0 t76,0 t76,0`,9,'#bfeaff')+`</g>`});
 return R(-50,-50,1200,2050,0,'#2f7a50',0)+`<g transform="translate(540 900) rotate(${r}) scale(${z}) translate(-540 -880)">`+s+`</g>`+radial(t,'#fff',18)+T('AAAAAH',540,240,150,'#ffd83f',24,`transform="rotate(${Math.sin(t*30)*3} 540 240)"`);},
barriga(q,L,t){ // rebota en la panza de Oscar
 const g=q<.35?0:q<.6?Math.sin((q-.35)/.25*3.14):0,hab=q>1.25,w=q>.35&&q<1.2?Math.sin(q*40)*(1.2-q)*22:0,by=q<.35?lerp(-200,1190,(q/.35)**1.6):q<.6?1190+g*60:lerp(1190,-500,eo((q-.6)/.4)),bx=q<.6?640:lerp(640,900,(q-.6)/.4);
 let s=cam(2100,760,1.15,noche(t,2100));s+=pj('oscar',{t,m:M('oscar'),e:q<.6?1.25:1,br:q<.35?24:hab?8:0,lx:hab?0:4,ly:q<.35?-12:0,bl:q>.38&&q<.58,tilt:hab?-5:w*.3,bI:hab?[-190,-40]:[-230,-160],bD:hab?[190,-40]:[230,-160]},560,1830,1.8)+`<g transform="translate(${w} ${g*18})">`+panza('oscar',560,1830,1.8,.86-g*.12,'#8b8f9c')+`</g>`;
 s+=agua(1580+Math.abs(w)*.5,t,.92,'#38b6ff')+[0,1,2,3].map(i=>LN(`M${60+i*270},${1700+(i%2)*80} q40,-20 80,0 t80,0`,10,'#bfeaff')).join('');
 if(q<1.1)s+=playa(bx,by,1.9*(1-g*.1),q*400);
 if(q>.35&&q<.85)s+=G(T('¡BOING!',0,0,190,'#ffd83f',28),540,430,pop(cl((q-.35)/.16)),-8)+[0,1,2,3,4,5].map(i=>LN(`M${560+Math.cos(i*1.05)*330},${1330+Math.sin(i*1.05)*260} l${Math.cos(i*1.05)*90},${Math.sin(i*1.05)*90}`,14,'#fff')).join('');
 if(q>.95&&q<1.5)s+=`<g opacity="${1-cl((q-1.3)/.2)}">`+G(P('M0,-60 L14,-14 60,0 14,14 0,60 -14,14 -60,0 -14,-14Z','#fff',7),880,170,1.1,q*300)+`</g>`;
 return s;},
vuelta(q,L,t){ // silencio... y todos levantan la mano
 const a=M('belen'),up=pop(cl((q-(L-.82))/.18)),ya=q>L-.82;let s=cam(700,700,1.12,noche(t,700))+pj('belen',{t,m:a,e:1.12,br:14,bI:[-150,-40],bD:[150,-40]},540,1270,1.25)+torta(540,960,1.5)+R(330,1000,420,30,12,'#fff');
 const F=[['oscar',150,1890,1.15,'#8b8f9c'],['brisa',420,1930,1.15],['joel',690,1900,1.35,'#2b2d36'],['camilo',930,1910,1.3]];
 F.forEach((p,i)=>{const kk=p[3]*ESC[p[0]];s+=pj(p[0],{t,m:ya?.75:0,e:ya?1.25:1,br:ya?24:0,ly:-10,lx:(540-p[1])/50,bl:!ya&&q>.4+i*.12&&q<.5+i*.12,bI:ya&&i%2==0?[-265,lerp(0,-430,up)]:undefined,bD:ya&&i%2?[265,lerp(0,-430,up)]:undefined},p[1],p[2]+200-(ya?40*up:0),p[3])+[0,1,2].map(j=>{const b=(t*1.1+j*.33+i*.2)%1;return G(P('M0,-26 q-20,28 0,42 q20,-14 0,-42Z','#8fd6ff',6),p[1]+(j-1)*90*p[3],p[2]-330*p[3]+b*300,.6)}).join('')});
 return s+(ya?G(T('¡YO!',0,0,190,'#ffd83f',28),175,900,up,-12)+G(T('¡YO!',0,0,190,'#ff8a5c',28),900,860,up,10)+G(T('¡YO!',0,0,130,'#9be8ff',24),860,1080,up,-6):'');},
comen2(q,L,t){ // más rápido, más panza; a Oscar se le vuela el botón contra la cámara
 const b=q>1.35,u=cl((q-1.35)/.22);let s=tresTiras(t,b?.01:19,lerp(.75,1.12,cl(q/1.3)));if(b){s=R(-50,-50,1200,2050,0,'#c98d4a',0)+rayos(t*.6,'#c98d4a','#dba561')+pj('oscar',{t,e:1.35,br:34,ly:10,m:.15,bI:[-220,-90],bD:[220,-90]},540,1950,2.0)+panza('oscar',540,1950,2.0,1.2,'#8b8f9c');
  const k=lerp(.3,5.2,u*u),x=lerp(540,600,u),y=lerp(1560,800,u);s+=G(EL(0,0,60,60,'#ffd23f',10)+EL(0,0,42,42,'#e0aa1c',6)+[[-14,-14],[14,-14],[-14,14],[14,14]].map(p=>EL(p[0],p[1],8,8,K,0)).join(''),x+(u>=1?Math.sin(q*60)*8*(L-q):0),y+(u>=1?Math.max(0,q-1.95)*900:0),k,u*400);if(u>=1)s+=LN('M600,800 L380,520 330,560 210,330 M600,800 L860,600 900,640 1060,470 M600,800 L420,1100 470,1160 330,1400 M600,800 L800,1080 760,1150 930,1390 M600,800 L590,480 640,420 600,200',9,'rgba(255,255,255,.95)')}
 return s;},
monte(q,L,t){ // al otro día: la panza parece un cerro
 const r=q>1.35&&q<2.35?Math.sin(t*60)*9:0,e=q>1.35?1.3:.0,b=q<1.3;let s=cuarto(t,'#bfe3ff','#aed8fa')+venta(230,480,1.15)+venta(880,480,1.15)+R(-60,1420,1200,140,20,'#a4602e')+R(120,880,840,560,40,'#8a4f28')+EL(540,1080,330,150,'#fff')+G(neneCabeza({t,m:q>1.35?.2:0,bl:b,e:b?1:1.3,br:b?0:30,lx:0,ly:q>1.35?13:0}),540,1010+(b?Math.sin(t*2.4)*5:0),1.15);
 const h=720+(b?Math.sin(t*2.4)*16:0)+Math.abs(r)*2;s+=P(`M-60,2000 V1690 Q120,1660 200,1500 C290,${1900-h} 790,${1900-h} 880,1500 Q960,1660 1140,1690 V2000Z`,'#ff7a59')+[...Array(18)].map((_,i)=>{const x=60+hash(i)*960,y=1560+hash(i+20)*330;return G(P('M0,-34 L10,-10 34,-8 16,8 22,32 0,18 -22,32 -16,8 -34,-8 -10,-10Z','#ffd23f',6),x+r,y,.8,i*30)}).join('')+[0,1,2].map(i=>G(P('M0,-34 L10,-10 34,-8 16,8 22,32 0,18 -22,32 -16,8 -34,-8 -10,-10Z','#ffd23f',6),430+i*110+r,1420+Math.abs(i-1)*50-(h-720),.8,i*30)).join('');
 if(r)s+=T('GRRROOOAR',540+r,820-0*q,150,'#fff',26,`transform="rotate(${-4+r*.4} 540 800)"`)+LN(`M150,1390 q-50,-60 0,-120 M930,1390 q50,-60 0,-120`,14,'#fff');
 return `<g transform="translate(${r*.6} 0) translate(540 1200) scale(${lerp(1,1.08,q/L)}) translate(-540 -1200)">`+s+`</g>`+cartelH('AL OTRO DÍA…',q-.1,240,'#7b6bd6');},
adentro(q,L,t){ // ¡adentro de la panza también hay pileta!
 const u=(q*.62)%1,bx=u<.5?lerp(230,850,u*2):lerp(850,230,(u-.5)*2),by=760-Math.sin(((u*2)%1)*3.14)*330,m=M('zapi');let s=R(-50,-50,1200,2050,0,'#c93f5e',0);
 for(let i=0;i<9;i++)s+=LN(`M-60,${120+i*170} Q${270+Math.sin(t*2+i)*30},${40+i*170} 540,${130+i*170} T1140,${110+i*170}`,26,i%2?'#d95571':'#b7324f');
 s+=EL(540,900,700,960,'none',0)+P('M-60,-60 H1140 V600 C1000,120 80,120 -60,600Z','#9e2744')+[0,1,2,3].map(i=>P(`M${190+i*210},${170+Math.abs(i-1.5)*30} q26,${90+20*Math.sin(t*4+i)} 52,0Z`,'#9e2744',8)).join('')+luces(t,60,1020,330,11);
 const a1=Math.sin(t*9)*16,o=(d,br=0)=>({t,lx:(bx-d)/46,ly:-6,e:1.12,m:.4+.3*Math.sin(t*9+d)});
 const Q=[[porc,840,1050,1.45,'M-60,-10 L-150,-120 M60,-10 L150,-120'],[empac,300,1000,1.25,'M-80,10 L-170,-90 M80,10 L170,-90']];Q.forEach((p,i)=>s+=G(p[0]({...o(p[1]),a:p[4]}),p[1],p[2]+Math.sin(t*5+i)*16,p[3],Math.sin(t*4+i)*7));
 s+=agua(1130,t,.85,'#ffb347');
 s+=LN('M540,860 V1420',22)+LN('M540,860 V1420',10,'#fff');
 s+=G(sangu({t,lx:4,ly:-6,e:1.2,m,a:'M-50,0 L-150,-130 M50,0 L150,-130'}),290,1380+Math.sin(t*5)*16-(m>.1?50:0),1.75,-5+a1*.3)+G(flanc({...o(800),a:'M-70,0 L-150,-110 M70,0 L150,-110'}),800,1390+Math.sin(t*5+2)*16,1.45,Math.sin(t*4)*6);
 s+=agua(1480,t+.6,.93,'#ffc364')+[0,1,2,3].map(i=>EL(90+i*290,1640+(i%2)*90,30,30,'#ffe3a8',7)).join('')+G(EL(0,0,62,62,'#7da83a')+EL(20,-6,20,20,'#e23b43',6)+EL(-24,-26,14,9,'rgba(255,255,255,.7)',0),bx,by,1.15,q*300)+salpi(290,1490,1.2,(q*1.3)%1);
 return `<g transform="translate(540 960) scale(${1.02+.03*Math.sin(t*6)}) translate(-540 -960)">`+s+`</g>`+(q<.95?G(R(-420,-70,840,130,30,'#fff',10)+T('ADENTRO DE LA PANZA',0,34,92,'#c93f5e'),540,250,pop(cl(q/.2)),0):'');},
audio(q,L,t){ // desde arriba, en la cama, casi sin poder hablar
 const m=M('joel'),r=Math.sin(q*2.6)*7+Math.sin(t*50)*.9;return `<g transform="translate(540 760) scale(${lerp(.94,1.1,q/L)}) translate(-540 -760)">`+cama(t)+R(90,150,900,620,90,'#fff')+LN('M150,230 q60,40 40,110 M930,230 q-60,40 -40,110',9,'#cfd8ff')+P('M330,900 C300,1100 300,1500 340,2000 H760 C800,1500 780,1100 750,900Z','#2b2d36')+G(neneCabeza({t,m:Math.min(1,Math.max(.17,m*1.9)),e:.9+.25*m,bl:q%1.5<.34&&m<.25,br:26+m*8,lx:Math.sin(q*2)*8,ly:-9+Math.sin(q*3)*4,tilt:r*1.6}),540,610,1.75,r)+EL(540,1350,330,300,'#2b2d36')+EL(440,1230,80,40,'rgba(255,255,255,.12)',0)+LN(`M330,1300 q-60,50 0,100 M750,1300 q60,50 0,100`,12,'#fff')+limb('M300,1050 Q150,1190 330,1330',72,'#dc9a68')+EL(350,1335,56,50,'#dc9a68')+limb('M770,1040 Q960,960 850,790',72,'#dc9a68')+celu(840,730,1.25,-16)+EL(850,815,54,48,'#dc9a68')+[0,1,2].map(i=>{const a=(t*.9+i/3)%1;return `<g opacity="${1-a}">`+LN(`M${760-a*60},${560-a*20} q-20,40 0,80`,11,'#ffd23f')+`</g>`}).join('')+sudor(250,430,1.6,t)+sudor(850,400,1.3,t+.4)+sudor(400,340,1.1,t+.2)+`</g>`;},
mache(q,L,t){const m=M('mache');return cuarto(t,'#cfe8c9','#bddfb5')+venta(860,470,1.1)+`<g transform="translate(470 1330) scale(1.75)">`+tio({t,cara:'feliz',c:{m,lx:9,ly:9},hr:5,aR:'M120,-90 Q230,0 175,-60',hR:[172,-70],frente:celu(176,-130,.8,8)+EL(176,-62,34,28,PT)})+`</g>`+burb(t,540,1500,1.0,cl(q/L));},
nada(q,L,t){const m=M('joel'),fin=q>L-.8;return cama(t)+R(-60,60,1200,900,120,'#fff')+G(neneCabeza({t,m:fin?0:Math.min(1,Math.max(.15,m*1.7)),e:fin?1.05:1,br:fin?14:10,lx:fin?(Math.sin((q-L)*9)>0?14:-14):0,ly:fin?-4:0,tilt:0}),540,830,2.55,-4)+G(celu(0,0,1.3,-10),930,1330)+limb('M900,1950 Q1000,1700 930,1470',84,'#dc9a68')+EL(930,1440,64,54,'#dc9a68');},
bandeja(q,L,t){ // corte: la evidencia
 const m=M('joel');let s=cama(t);s=rayos(t*.4,'#ffb01f','#ffc94d',540,900);[[-1,240,430],[0,840,430],[1,240,840],[2,840,840],[3,540,640]].forEach((p,i)=>{const k=pop(cl((q-.05-i*.09)/.16));s+=G(EL(0,0,168,168,'#fff')+EL(0,0,140,140,'#e9f1ff',5)+EL(-40,20,9,7,'#e9b45c',4)+EL(36,-30,8,6,'#e9b45c',4)+EL(20,46,10,7,'#c97f30',4)+LN('M-60,-20 q20,-20 40,-10',7,'#cfd8ff'),p[1],p[2],k*1.12,i*20)});
 return s+pj('joel',{t,m,e:1.15,br:m*14+12,ly:4,lx:0,tilt:4,bI:[-60,60],bD:[60,60]},540,1990,2.05)+panza('joel',540,1990,2.05,.95,'#2b2d36',14);},
ruido(q,L,t){ // algo suena del otro lado del teléfono
 const m=M('mache'),r=q<.95||q>L-.2;return cuarto(t,'#cfe8c9','#bddfb5')+venta(860,470,1.1)+`<g transform="translate(400 1500) scale(2.25)">`+tio({t,cara:'feliz',c:{m,lx:13,ly:3},hr:r?10+Math.sin(t*22)*2:6,aR:'M120,-90 Q250,0 200,-150',hR:[196,-168],frente:celu(200,-225,.86,10)+EL(200,-160,34,28,PT)})+`</g>`+(r?[0,1,2].map(i=>{const a=(t*1.7+i/3)%1;return `<g opacity="${1-a*a}">`+T('ÑAM',800+(i-1)*110,860-a*420,110+a*50,'#ffd83f',22,`transform="rotate(${(i-1)*12} 800 700)"`)+`</g>`}).join(''):'')+(r?LN('M960,960 q40,-50 0,-110 M1010,1000 q70,-90 0,-190',13,'#fff'):'');},
pillado(q,L,t){ // Joel: el dolor de panza no le sacó el hambre
 const m=M('joel'),c=q<1.12||q>L-.62,fz=!c,ch=c?Math.max(0,Math.sin(t*28)):0,z=fz&&q<1.75?1.12:1;return `<g transform="translate(540 900) scale(${z}) translate(-540 -900)">`+cuarto(t,'#bfe3ff','#aed8fa')+venta(230,420,1.1)+venta(880,420,1.1)+R(120,900,840,900,40,'#8a4f28')+EL(540,1100,400,180,'#fff')+pj('joel',{t,m:c?.25+.7*ch:Math.max(.12,m),bl:c&&Math.sin(t*3)>-.6,e:fz?1.32:1.05,br:fz?34:12,lx:0,ly:fz?0:8,tilt:c?Math.sin(t*14)*5:0,bI:[-150,-40],bD:[150,-40]},540,1800,2.3)+sancar(540,1270-(c?ch*46:0),1.35,c?Math.sin(t*14)*5:-3)+[-1,1].map(d=>EL(540+d*235,1290-(c?ch*46:0),62,54,'#dc9a68')+limb(`M${540+d*205},${1275-(c?ch*46:0)} l${-d*50},-14`,26,'#dc9a68')+limb(`M${540+d*205},${1310-(c?ch*46:0)} l${-d*54},4`,26,'#dc9a68')).join('')+[...Array(9)].map((_,i)=>{const a=(t*2+i/9)%1;return c?EL(540+(hash(i)-.5)*420,1080+a*420,10,8,i%3?'#e9b45c':'#6cc04a',4,`opacity="${1-a}"`):''}).join('')+P('M-60,2000 V1640 Q540,1500 1140,1640 V2000Z','#ff7a59')+`</g>`+(fz&&q<1.75?radial(t,'#fff',16):'')+(fz?sudor(860,560,1.5,t):'');},
banos(q,L,t){ // pantalla partida: cada uno en su casa, misma urgencia
 const x=lerp(-200,820,cl(q/(L-.35))),pu=(y,c)=>R(850,y+150,300,740,8,c)+EL(890,y+540,18,18,'#ffd23f')+G(R(-70,-40,140,80,12,'#fff',8)+T('BAÑO',0,24,60,K),1000,y+270);
 const a=panel('mitadA',0,0,1080,955,R(0,0,1080,960,0,'#9ad9c4',0)+[...Array(8)].map((_,i)=>EL(80+i*150,140+(i%2)*110,20,20,'#83c9b2',0)).join('')+R(0,870,1080,100,0,'#a4602e'),pu(0,'#4aa0a8')+pj('oscar',{t,v:30,m:.3+.3*Math.sin(t*20),e:1.3,br:28,lx:10,bI:[-70,70],bD:[70,70],tilt:8},x,880-Math.abs(Math.sin(t*24))*26,1.02,8)+nubecita(x-250,880,1.2,.9)+G(R(-190,-34,380,68,16,'#fff',7)+T('CASA DE OSCAR',0,20,50,K),230,90));
 const b=panel('mitadB',0,965,1080,955,R(0,965,1080,960,0,'#ffb3cf',0)+[...Array(8)].map((_,i)=>P(`M${80+i*150},${1090+(i%2)*110} l10,24 24,2 -18,16 6,26 -22,-14 -22,14 6,-26 -18,-16 24,-2Z`,'#ff9dc0',0)).join('')+R(0,1790,1080,160,0,'#b9793f'),pu(925,'#d9604f')+pj('brisa',{t,v:32,m:Math.max(.2,M('brisa')),e:1.3,br:30,lx:10,bI:[-60,70],bD:[60,70],tilt:9},x+20,1690-Math.abs(Math.sin(t*26))*26,1.05,9)+nubecita(x-230,1690,1.2,.9)+G(R(-190,-34,380,68,16,'#fff',7)+T('CASA DE BRISA',0,20,50,K),230,1055));
 return a+b;},
ocupado(q,L,t){ // Oscar abre la puerta… Laisa llegó antes
 const m=M('laisa'),ab=eo(cl((q-.12)/.18));let s=mapaSuelo('#d7f5ec','#bdeadd')+R(-60,1400,1200,700,0,'#8fc9bb',8)+inodoro(500,1420,2.05);
 s+=EL(500,1000,190,250,'#24232b')+EL(500,960,90,70,'#c4703a',0)+limb('M390,1190 Q350,1290 380,1400',74,'#24232b')+limb('M610,1190 Q650,1290 620,1400',74,'#24232b')+EL(372,1440,70,42,'#c4703a')+EL(628,1440,70,42,'#c4703a');
 const id='lz';s+=`<clipPath id="${id}"><path d="M-200,-175 H200 V60 Q120,95 70,165 H-70 Q-120,95 -200,60Z"/></clipPath><g transform="translate(500 700) scale(1.62) rotate(${Math.sin(t*8)*3})"><g clip-path="url(#${id})"><g transform="translate(-190 218)">`+laisa({t,m,e:1.15,lx:4,ly:2,br:m*8})+`</g></g></g>`;
 s+=G(R(-230,-150,230,300,8,'#ffd23f')+R(0,-150,230,300,8,'#ffe27a')+T('MIMOS',-115,-70,62,'#ff3b57')+EL(-115,40,60,54,'#8a5a3a',6)+T('HOY',115,-70,62,K),500,1130,.95,-3)+EL(290,1130,46,42,'#c4703a')+EL(712,1120,46,42,'#c4703a');
 s+=`<g transform="translate(${lerp(0,1130,ab)} 0)">`+(ab<1?R(-60,-60,1200,2100,0,'#4aa0a8')+R(100,260,880,1400,20,'#5fb9c1',10):'')+`</g>`;
 return s+(ab>=1?pj('oscar',{t,e:1.35,br:34,lx:-13,ly:2,m:.15,tilt:6},1010,2050,1.35,-4):'');},
llamada(q,L,t){return grilla(q,L,t,0)},silencio(q,L,t){return grilla(q,L,t,1)},poquito(q,L,t){return grilla(q,L,t,2)}
});
function grilla(q,L,t,f){ // videollamada de toda la familia
 const mb=M('belen'),mj=M('joel'),fz=f==1,up=f==2?pop(cl((q-.12)/.22)):0,mir=f==2&&q>L-1.0;let s=R(-50,-50,1200,2050,0,'#1c2036',0);
 const W=505,H=640,ti=(id,x,y,w,h,c,g,n)=>panel(id,x,y,w,h,R(x,y,w,h,0,c,0),g)+G(R(-88,-28,176,56,14,'rgba(20,24,44,.85)',0)+T(n,0,16,42,'#fff'),x+108,y+h-44);
 const cara=(i)=>({t,e:f==0?1:fz?1.12:1,br:f==0?6:18,bl:fz&&q>.5+i*.22&&q<.62+i*.22,lx:mir?(i==0?-9:i==1?-12:9):0,ly:mir?9:0,m:mir?0:.15,tilt:fz?0:Math.sin(t*2+i)*3});
 s+=ti('g1',25,70,W,H,'#9ad9c4',pj('oscar',{...cara(0),bI:[-90,60],bD:[90,60]},277,1010,1.15)+panza('oscar',277,1010,1.15,1.05,'#8b8f9c'),'OSCAR');
 s+=ti('g2',550,70,W,H,'#ffb3cf',pj('brisa',{...cara(1),bI:[-60,60],bD:[60,60]},802,985,1.15),'BRISA');
 s+=ti('g3',25,735,W,H,'#ffe0a3',(()=>{const u=f==2&&!mir;return pj('joel',{...cara(2),m:Math.max(f==2?.0:.15,mj),e:f==2?1.1:cara(2).e,lx:0,ly:0,bI:[-60,60],bD:f==2?[262,lerp(60,-330+Math.sin(q*16)*14,up)]:[60,60]},215,1600,1.25)+panza('joel',215,1600,1.25,1.0,'#2b2d36',10)})(),'JOEL');
 s+=ti('g4',550,735,W,H,'#cfe8c9',`<g transform="translate(802 1190) scale(1.0)">`+tio({t,cara:fz||f==2?(f==2?'tira':'feliz'):'feliz',c:{lx:mir?-11:0,ly:mir?4:0}})+`</g>`,'MACHE');
 const bel=pj('belen',{t,m:mb,e:f==0?1.15:1.05,br:f==0?16:20,lx:f==2?-8:0,ly:f==2?-10:0,tilt:Math.sin(t*3)*3,bI:[-150,-30],bD:[150,-30]},540,2110,1.05)+sancar(165,1800,.62,-5)+sancar(185,1690,.55,4)+sancar(910,1800,.62,5)+sancar(890,1690,.55,-4);
 s+=panel('g5',25,1400,1030,480,R(25,1400,1030,480,0,'#b9a7ff',0),`<g transform="translate(0 ${-0})">`+bel+`</g>`);
 if(f==2){const k=1-cl((q-.1)/.3)*0;s+=R(25,735,W,H,0,'none',0)+`<rect x="25" y="735" width="${W}" height="${H}" fill="none" stroke="#38f08a" stroke-width="${14+4*Math.sin(t*10)}"/>`;}
 const z=f==2?lerp(1,1.0,q/L):fz?lerp(1,1.05,q/L):1;return `<g transform="translate(540 900) scale(${z}) translate(-540 -900)">`+s+`</g>`;}
