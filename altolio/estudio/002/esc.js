// EL GALLO NO ME DEVUELVE LA PELOTA
const hash=(i)=>rnd(i*3.17+1);
// LUZ: degradés compartidos (sombra blanda, resplandor del sol, volumen de copas y techos)
const LZ=`<defs><radialGradient id="lzS"><stop offset="0" stop-color="#0c2414" stop-opacity="1"/><stop offset=".55" stop-color="#0c2414" stop-opacity=".62"/><stop offset="1" stop-color="#0c2414" stop-opacity="0"/></radialGradient><radialGradient id="lzB"><stop offset="0" stop-color="#fffbe0" stop-opacity="1"/><stop offset=".18" stop-color="#ffe98a" stop-opacity=".75"/><stop offset=".5" stop-color="#ffd35c" stop-opacity=".22"/><stop offset="1" stop-color="#ffd35c" stop-opacity="0"/></radialGradient><radialGradient id="lzC" cx=".66" cy=".22" r=".85"><stop offset="0" stop-color="#fff7b0" stop-opacity=".55"/><stop offset=".42" stop-color="#fff7b0" stop-opacity="0"/><stop offset=".6" stop-color="#0b3a2a" stop-opacity="0"/><stop offset="1" stop-color="#0b3a2a" stop-opacity=".5"/></radialGradient><linearGradient id="lzP" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff0b0" stop-opacity=".38"/><stop offset=".45" stop-color="#fff0b0" stop-opacity="0"/><stop offset="1" stop-color="#2a1040" stop-opacity=".38"/></linearGradient><linearGradient id="lzR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3b8" stop-opacity=".5"/><stop offset="1" stop-color="#fff3b8" stop-opacity="0"/></linearGradient><linearGradient id="lzN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#7f9cc9" stop-opacity=".55"/></linearGradient></defs>`;
const som=(x,y,w,a=.2)=>EL(x-w*.22,y+4,w*1.35,w*.26,'url(#lzS)',0,`opacity="${Math.min(1,a*2.1)}"`);
const sombra=(x,y,w,h,a=.4)=>EL(x,y,w,h,'url(#lzS)',0,`opacity="${a}"`);
// mata de pasto con hojas afinadas y brillo; se mueve con el viento
const mata=(x,y,k,w,i)=>[-3,-2,-1,0,1,2,3].map(j=>{const h=(34+hash(i*7+j+3)*34)*k,b=x+j*9*k,q=(j*7+w)*k;return P(`M${b-5*k},${y} Q${b+q*.3},${y-h*.6} ${b+q},${y-h} Q${b+q*.45+5*k},${y-h*.5} ${b+5*k},${y}Z`,['#3f9a34','#57b843','#7fd65a','#a9ec74'][(i+j+8)%4],0)}).join('');
const cl2=(o,x,y,k,f=1,r=0,ky=1)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${k*f} ${k*ky}) translate(0 -296)">${claudio(o)}${o.gorro?calzon(152,-372,.92,-10):''}</g>`;
const la2=(o,x,y,k,f=1,r=0)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${k*f} ${k}) translate(0 -296)">${laisa(o)}</g>`;
const pelota=(x,y,k=1,r=0)=>G(EL(0,0,56,56,'#fff',8)+`<clipPath id="pe${boca.n=(boca.n||0)+1}"><circle r="54"/></clipPath><g clip-path="url(#pe${boca.n})">`+[0,72,144,216,288].map((a,i)=>P(`M${46*Math.cos(a/57.3)-16},${46*Math.sin(a/57.3)} l16,-18 18,12 -6,20 -22,2Z`,['#3aa7ff','#ff3b57','#ffd23f','#38c172','#ff8a3d'][i],5)).join('')+P('M-14,-10 L6,-18 18,0 4,16 -14,10Z','#3aa7ff',5)+`</g>`+EL(-20,-26,12,7,'rgba(255,255,255,.9)',0),x,y,k,r);
function calzon(x,y,k=1,r=0){let p='';[[-54,-16],[-16,-24],[28,-18],[62,-20],[-62,24],[-34,14],[44,16],[70,22],[-4,2]].forEach(q=>p+=EL(q[0],q[1],10,10,'#ff3b57',0));return G(P('M-92,-44 H92 L104,50 L22,60 L0,18 L-22,60 L-104,50Z','#fff')+p+P('M-94,-56 H94 V-34 H-94Z','#ff3b57',8),x,y,k,r);}
const pasto=(x,y,h,c,w=12)=>P(`M${x-w},${y} Q${x-w*.4},${y-h*.6} ${x+w*.8},${y-h} Q${x+w*.7},${y-h*.5} ${x+w},${y}Z`,c,0);
const paja=(x,y,k)=>G(EL(0,0,150,44,'#d9a441')+[...Array(26)].map((_,i)=>LN(`M${-140+i*11},${8+Math.sin(i*2)*16} l${(hash(i)-.5)*70},${-26-hash(i+3)*18}`,9,i%2?'#f2c763':'#c98d2e')).join('')+LN('M-150,2 Q0,60 150,2',8),x,y,k);
const pajaF=(x,y,k)=>G([...Array(24)].map((_,i)=>LN(`M${-138+i*12},${24+Math.sin(i*1.7)*8} l${(hash(i+9)-.5)*60},${-20-hash(i+5)*20}`,10,i%2?'#f2c763':'#d9a441')).join('')+LN('M-148,14 Q0,74 148,14',8),x,y,k);
const maceta=(x,y,k,c='#4cb354')=>G(EL(-44,-150,60,56,c)+EL(46,-160,64,60,c)+EL(0,-210,66,62,c)+EL(-10,-120,70,50,c)+[[-50,-170],[40,-200],[4,-140]].map((p,i)=>flor(p[0],p[1],.7,['#ff6f91','#ffd83f','#fff'][i]).replace(/<path d="M0,0 V46"[^>]*>/g,'')).join('')+P('M-74,-96 H74 L56,0 H-56Z','#d9713f')+R(-84,-112,168,30,10,'#e8875a'),x,y,k);
// ------ MUNDO ÚNICO: el patio de los abuelos (la distribución no cambia nunca)
const palmera=(x,y,k,t)=>G(P('M-26,0 C-10,-200 -40,-380 -8,-560 H30 C10,-380 50,-200 34,0Z','#a9713f',10)+[...Array(9)].map((_,i)=>LN(`M${-24+i*1.5},${-40-i*58} q28,16 56,0`,6,'#7f5128')).join('')+[-165,-130,-60,-15,20,-200].map((a,i)=>`<g transform="translate(10 -560) rotate(${a+Math.sin(t*1.4+i)*3})">`+P('M0,0 C90,-70 220,-60 300,40 C230,20 180,30 160,50 C130,20 90,24 70,44 C50,20 20,20 0,0Z',i%2?'#3f9f4a':'#4cb354',9)+LN('M10,-4 C100,-40 200,-20 280,30',5,'#2f7a38')+`</g>`).join('')+EL(-4,-540,20,22,'#8a5a2b',7)+EL(28,-536,20,22,'#8a5a2b',7),x,y,k);
function mundo(t,cx=1200,o={}){let s=LZ;const p1=(cx-1200)*.6,p2=(cx-1200)*.25,sy=o.tarde?330:60,V=(x)=>Math.sin(t*1.9+x*.004)*9+Math.sin(t*3.1+x*.011)*4;
 s+=`<defs><linearGradient id="mc" x1="0" y1="0" x2="0" y2="1"><stop offset=".45" stop-color="${o.tarde?'#f07a6a':'#2f9fe8'}"/><stop offset="1" stop-color="${o.tarde?'#ffd98a':'#d8f4ff'}"/></linearGradient><linearGradient id="mp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${o.tarde?'#c9b04a':'#a6e86a'}"/><stop offset=".12" stop-color="${o.tarde?'#9a9a3e':'#7ad456'}"/><stop offset=".5" stop-color="${o.tarde?'#6f7f34':'#4fa83f'}"/></linearGradient></defs>`+R(-1500,-1400,6000,2330,0,'url(#mc)',0);
 // sol con resplandor y rayos que giran despacio
 s+=`<g transform="translate(${p1} 0)">`+EL(1900,sy,900,900,'url(#lzB)',0,`opacity="${.75+.08*Math.sin(t*1.3)}"`)+[...Array(14)].map((_,i)=>{const a=i*.449+t*.05,l=700+260*hash(i),d=.05+.03*hash(i+3);return P(`M1900,${sy} L${1900+Math.cos(a-d)*l},${sy+Math.sin(a-d)*l} L${1900+Math.cos(a+d)*l},${sy+Math.sin(a+d)*l}Z`,'rgba(255,248,205,.13)',0)}).join('')+EL(1900,sy,84,84,'#fffce8',0)
 +[[700,120],[1450,-60],[2300,180],[3300,60]].map((p,i)=>{const x=p[0]+t*14*(i%3+1),d=`M${x-120},${p[1]} q0,-60 60,-54 q30,-60 90,-26 q70,-20 74,40 q50,6 34,46 h-240 q-40,-2 -18,-6Z`;return P(d,'#fff',5,'stroke-opacity=".55"')+P(d,'url(#lzN)',0)}).join('')+`</g>`;
 s+=`<g transform="translate(${p2} 0)">`+[600,900,1230,1600,1940,2320,2700].map((x,i)=>{const k=1.5+.3*hash(i),y=770-(i%2)*40;return arbol(x+V(x)*.25,y,k,i%2?'#5aae58':'#72c268')+G(EL(-62,-50,78,70,'url(#lzC)',0)+EL(62,-50,78,70,'url(#lzC)',0)+EL(0,-110,96,86,'url(#lzC)',0),x+V(x)*.25,y,k)}).join('')+`</g>`;
 if(o.nueva){for(const x of[1330,3080,1900])s+=palmera(x+V(x)*.1,900,x==1900?1.05:1.3,t);s+=R(560,650,2650,290,0,'#c46a4c',9)+[...Array(6)].map((_,y)=>LN(`M560,${698+y*46} H3210`,4,'#a4523a')+[...Array(24)].map((_,x)=>LN(`M${600+x*112+(y%2)*56},${652+y*46} v46`,4,'#a4523a')).join('')).join('')+R(550,632,2670,30,6,'#e2a184',7)}
 else for(let i=0;i<42;i++)s+=P(`M${560+i*62},930 V${742+(i%3)*6} l26,-26 26,26 V930Z`,i%2?'#f0c27a':'#e5b160',6);if(!o.nueva)s+=R(560,800,2650,20,4,'#c9923f',5);s+=R(560,730,2650,200,0,'url(#lzP)',0,'opacity=".6"')+(o.nueva?'':R(560,822,2650,10,0,'rgba(60,20,30,.25)',0));
 s+=R(-1500,920,6000,2400,0,'url(#mp)',0);
 // manchones de luz y sombra en el suelo, y sombra de una nube que pasa
 for(let i=0;i<16;i++)s+=EL(-200+hash(i+31)*3700,985+hash(i+61)*420,190+hash(i)*200,26+hash(i+4)*30,i%2?'rgba(214,255,130,.22)':'rgba(16,70,40,.16)',0);
 s+=sombra(((t*90+700)%5200)-900,1090,900,190,.34);
 // sombras largas (el sol está arriba a la derecha)
 s+=P('M640,922 H-1500 V1300 H-200 L470,1010Z','rgba(14,40,40,.30)',0)+P('M2200,936 H2530 L2300,1040 H1890Z','rgba(14,40,40,.28)',0)+sombra(2560,1090,420,74,.62)+P('M2796,1080 h52 l-190,40 h-60Z','rgba(14,40,40,.3)',0)+(o.sinSoga?'':[960,1580].map(x=>P(`M${x-10},958 h20 l-150,100 h-20Z`,'rgba(14,40,40,.28)',0)).join('')+sombra(1130,1072,230,26,.42));
 for(let i=0;i<230;i++){const y=934+Math.pow(hash(i+200),1.5)*640,x=-420+hash(i)*4700;s+=mata(x,y,.5+(y-930)/520,V(x),i)}
 for(let i=0;i<26;i++)s+=flor(200+hash(i+50)*2900,980+hash(i+77)*700,.55,['#ff6f91','#fff','#ffd83f','#b58cff'][i%4]);
 [0,1,2,3].forEach(i=>s+=sombra(550+i*130,1022+(i%2)*44,80,28,.5)+EL(560+i*130,1010+(i%2)*44,58,24,'#cfc6b8',6)+EL(570+i*130,1004+(i%2)*44,34,10,'rgba(255,255,255,.4)',0));
 // casa
 s+=R(-500,300,1140,640,0,'#ef8f6a')+[...Array(10)].map((_,y)=>LN(`M-500,${360+y*60} H640`,4,'#d97550')+[...Array(10)].map((_,x)=>LN(`M${-440+x*112+(y%2)*56},${360+y*60} v60`,4,'#d97550')).join('')).join('')+(o.nueva?R(-470,-60,1080,366,0,'#b9793f',11)+[...Array(7)].map((_,i)=>LN(`M-470,${-10+i*48} H610`,5,'#935a2a')).join('')+[-330,20,390].map(x=>R(x-14,20,188,200,8,'#fff',9)+R(x,34,160,172,3,'#bfeaff',6)+LN(`M${x+80},34 v172`,8)).join('')+R(-500,290,1140,34,4,'#7a4a26',9):'')+G(P('M-580,320 L80,40 L740,320Z','#8a3f3a')+LN('M-430,270 H590 M-250,195 H410',7,'#a85550'),0,o.nueva?-370:0)+R(120,440,190,180,8,'#bfeaff')+LN('M215,440 v180 M120,530 h190',9)+R(400,520,160,410,8,'#4aa0a8')+R(424,548,112,150,6,'#5fb9c1',6)+EL(536,740,11,11,'#ffd83f',5)+R(-500,322,1138,46,0,'rgba(60,15,40,.32)',0)+R(-500,300,1140,640,0,'url(#lzP)',0)+(o.nueva?'':P('M-580,320 L80,40 L740,320Z','url(#lzP)',0))+P('M124,616 L200,444 H250 L176,616Z','rgba(255,255,255,.45)',0)+R(380,918,200,24,6,'#cfc6b8',7);
 // gallinero
 s+=R(2200,640,330,300,6,'#b9793f')+[0,1,2,3,4].map(i=>LN(`M${2262+i*54},644 V936`,5,'#94592a')).join('')+P('M2160,650 L2365,520 L2570,650Z','#d94a4a')+R(2200,640,330,300,6,'url(#lzP)',0)+P('M2160,650 L2365,520 L2570,650Z','url(#lzP)',0)+R(2204,650,322,26,0,'rgba(40,10,20,.35)',0)+P('M2300,940 V790 Q2365,720 2430,790 V940Z','#3b2416');
 s+=G(R(-30,-10,60,330,8,'#8a4f28')+EL(-100,-90,150,130,'#38a65a')+EL(100,-90,150,130,'#38a65a')+EL(0,-190,180,150,'#46b567')+EL(-100,-90,146,126,'url(#lzC)',0)+EL(100,-90,146,126,'url(#lzC)',0)+EL(0,-190,176,146,'url(#lzC)',0)+R(-26,30,24,286,6,'rgba(30,8,20,.3)',0),2820+V(2820)*.2,700,1.2);
 // soga con ropa
 if(!o.sinSoga){s+=LN('M960,960 V500 M1580,960 V500',26)+LN('M960,960 V500 M1580,960 V500',12,'#a4602e')+LN('M960,520 Q1270,570 1580,520',7,'#fff')+LN('M960,520 Q1270,570 1580,520',3);
  const w=Math.sin(t*2.4)*3;s+=G(P('M-62,0 H62 V190 Q30,204 0,190 T-62,190Z','#5bb8f0')+LN('M-62,150 H62 M-62,40 H62',10,'#fff'),1060,540,1,w)+(o.sinCalzon?G(R(-7,-14,14,34,4,'#e8c07a',5),1210,556,1,14)+G(R(-7,-14,14,34,4,'#e8c07a',5),1330,556,1,-10):calzon(1270,612,1.0,w*1.4))+G(P('M-16,0 H24 V80 L64,104 Q72,132 40,134 L-10,116 Q-18,110 -16,90Z','#ffd23f')+LN('M-16,24 H24',9,'#ff8a3d'),1440,544,1,-w)+G(P('M-16,0 H24 V80 L64,104 Q72,132 40,134 L-10,116 Q-18,110 -16,90Z','#ffd23f')+LN('M-16,24 H24',9,'#ff8a3d'),1520,536,1,-w*1.3);}
 return s;}
const cam=(cx,cy,z,s,r=0)=>`<g transform="translate(540 900) rotate(${r}) scale(${z}) translate(${-cx} ${-cy})">${s}</g>`;
// ------ JOEL PLANTA (pies en 0,0)
function planta(o={}){const {t=0,v=0,baja=0,hoj=1}=o;const p=t*v;let s='';
 s+=[-1,1].map(q=>{const a=v?Math.sin(p+(q>0?3.14:0)):0,l=v?Math.max(0,Math.cos(p+(q>0?3.14:0)))*46:0,x=q*40+a*40;return limb(`M${q*36},-150 L${x},${-44-l}`,38,'#3b4a6b')+G(pieZ(0,0,'#ff3b57',a*14),x,-30-l,.86)}).join('');
 const y=baja*92,b=v?Math.abs(Math.sin(p))*-14:0,w=Math.sin(t*5)*3,C=['#3f9f4a','#4cb354','#59c062'];let h='';
 const bl=[[-120,-190,84],[120,-190,84],[-140,-290,80],[140,-290,80],[-96,-390,84],[96,-390,84],[0,-430,92],[-60,-140,76],[60,-140,76]];
 bl.forEach((q,i)=>h+=EL(q[0]+(i%2?w:-w),q[1],q[2],q[2]*.9,C[i%3]));
 h+=`<ellipse cx="0" cy="-286" rx="112" ry="104" fill="#1f5a2c" ${st(8)}/>`+G(neneCabeza({t,m:o.m||0,e:o.e||1,lx:o.lx||0,ly:o.ly||0,bl:o.bl,br:o.br||0}),0,-288,.44,o.tilt||0);
 [[-92,-226],[92,-226],[-40,-196],[44,-194],[0,-184]].forEach((q,i)=>h+=EL(q[0]*1.05,q[1]+8,58,40,C[(i+1)%3]));
 [[-128,-330],[120,-250],[-60,-420],[70,-440],[-110,-200]].forEach((q,i)=>h+=P(`M${q[0]},${q[1]} q22,-30 52,-20 q-10,30 -52,20Z`,'#8be368',5));
 h+=G(flor(0,0,1.1,'#ff6f91'),88,-470,1,14)+G(flor(0,0,.9,'#ffd83f'),-96,-430,1,-16);
 return s+`<g transform="translate(0 ${y+b})">${h}</g>`;}
const hojas=(t,x,y,n=9,dir=1)=>[...Array(n)].map((_,i)=>{const a=(t*1.7+hash(i))%1,px=x+dir*(a*420+hash(i+4)*80),py=y-Math.sin(a*3.1)*150+a*170+(hash(i+8)-.5)*200;return `<g opacity="${1-a*.7}">`+G(P('M0,0 q22,-30 52,-20 q-10,30 -52,20Z','#59c062',5),px,py,1.1,t*500+i*70)+`</g>`}).join('');
const bufa=(x,y,k,s0,f='#fff')=>P(`M${x},${y} m-150,30 a80,72 0 0 1 60,-110 a96,84 0 0 1 170,-14 a80,72 0 0 1 90,110 a70,60 0 0 1 -70,84 h-190 a70,56 0 0 1 -60,-70Z`,f,9);
const sudor=(x,y,k,t)=>G(P('M0,-30 q-24,34 0,52 q24,-18 0,-52Z','#8fd6ff',6),x,y+((t*1.4)%1)*40,k);
const radial=(t,c,n=22,cx=540,cy=900)=>{let s='';const f=Math.floor(t*15);for(let i=0;i<n;i++){const a=(i+hash(i+f)*.8)/n*6.283,q=560+hash(i+f*3)*200;s+=P(`M${cx+q*Math.cos(a)},${cy+q*1.3*Math.sin(a)} L${cx+1700*Math.cos(a-.02)},${cy+1700*Math.sin(a-.02)} L${cx+1700*Math.cos(a+.02)},${cy+1700*Math.sin(a+.02)}Z`,c,0,'opacity=".8"')}return s;};
const corazon=(x,y,k,c='#ff6f91',a=1)=>`<g opacity="${a}">`+G(P('M0,40 C-60,0 -44,-48 0,-20 C44,-48 60,0 0,40Z',c,7),x,y,k)+`</g>`;
const NIDO=[1900,1200];
const nidoCon=(t,cov=0)=>paja(NIDO[0],NIDO[1],1)+pelota(NIDO[0],NIDO[1]-50+(cov?Math.sin(t*2.2)*1.5:0),1.05)+(cov?`<g transform="translate(${NIDO[0]} ${NIDO[1]-34}) scale(.98 ${.92+.03*Math.sin(t*2.2)})">`+calzon(0,14,.86,0)+`</g>`:'')+pajaF(NIDO[0],NIDO[1],1);
// ================= TOMAS =================
const TOMAS={
pov(q,L,t){ // primera persona, a ras del pasto: la pelota rueda y frena contra unas patas; la cámara sube
 const r=eo(cl(q/1.05)),up=eo(cl((q-1.35)/.42)),Y=up*1180,sh=q>1.02&&q<1.2?Math.sin(q*150)*10:0;
 let s=`<g transform="translate(0 ${Y*.35})">`+R(-200,-900,1500,2300,0,'#58c4ff',0)+(up>0?`<g opacity="${up}">`+rayos(t*.8,'#ff7a4d','#ff9a63',560,300)+`</g>`:'')+[...Array(9)].map((_,i)=>P(`M${-40+i*136},1240 V${830} l58,-54 58,54 V1240Z`,i%2?'#f0c27a':'#e5b160',9)).join('')+`</g>`+R(-200,1220+Y,1500,1400,0,'#6fd058',0)+LN(`M-200,${1220+Y} H1300`,9);
 s+=`<g transform="translate(${sh} ${Y})">`+som(560,1440,330,.25)+cl2({t,m:up>.9&&q>2.1?.25+.2*Math.sin(q*16):0,ly:12*up,lx:-2,br:-14,e:1,tilt:up*10},470-up*235,1450,2.55)+`</g>`;
 const px=lerp(180,470,r),py=lerp(1900,1385,r)+Y,pk=lerp(4.4,1.9,r);s+=som(px,py+56*pk,60*pk,.22)+pelota(px,py-Math.abs(Math.sin(r*9))*60*(1-r),pk,r*760);
 for(let i=0;i<22;i++){const x=i*54-30,b=Math.sin(t*3+i)*14;s+=pasto(x+b,2000+Y*1.25,420+hash(i)*320,i%2?'#3f9f3a':'#52b548',30)}
 return s;},
ojos(q,L,t){const z=lerp(2.5,3.5,eo(cl(q/L))),h=q>.4;return rayos(t*.6,'#ffb01f','#ffc94d',540,900)+(h?radial(t,'#fff',16):'')+G(neneCabeza({t,m:Math.max(h?.16:0,M('joel')*.8),e:h?1.3:1.02,br:h?30:0,lx:0,ly:h?-4:-8,bl:q>.2&&q<.3}),540+(h?Math.sin(t*75)*5:0),930,z)+sudor(960,640,1.8,t)+sudor(120,760,1.3,t+.4);},
rincon(q,L,t){const k=eo(cl((q-.15)/.5));const cx=lerp(1230,820,k),cy=lerp(900,900,k),z=lerp(.6,1.5,k);
 return cam(cx,cy,z,mundo(t,cx)+paja(...NIDO,1)+pelota(NIDO[0],NIDO[1]-50)+pajaF(...NIDO,1)+cl2({t,lx:-6},2060,1190,.6,-1)+la2({t,bl:1,cola:0},1420,1010,.55)+
  pj('joel',{t,m:.14,e:1.15,br:18,lx:12,ly:2,tilt:8,bI:[-60,60],bD:[70,60]},790,1160,.92)+pj('mia',{t,m:M('mia'),e:1.05,br:M('mia')*16,lx:q>.7?-13:10,tilt:q>.7?-8:6,bI:q>.9?[-196,-20+Math.sin(t*18)*10]:[-90,60],bD:[90,60]},980,1185,.92)+maceta(700,1220,1.05)+maceta(1130,1240,1.0,'#3f9f4a')+maceta(905,1262,.78,'#59c062'));},
yo(q,L,t){const j=q>.12;return cam(560,640,1,mundo(t,560),-3)+pj('mia',{t,e:1,lx:-13,tilt:Math.sin(q*13)*7,ly:Math.sin(q*13)*7},900,1760,1.85)+pj('joel',{t,m:Math.max(j?.15:0,M('joel')),e:j?1.28:1,br:j?32:0,lx:j&&q>L-.55?14:0,tilt:j?-7:0,bI:[-26,-14],bD:[34,-6]},400,1800,2.35)+sudor(690,560,1.5,t);},
mapa(q,L,t){ // plan dibujado en la tierra, visto desde arriba
 const f=q/L,C='#fff7e0',d1=eo(cl((f-.05)/.22)),d2=eo(cl((f-.33)/.24)),d3=eo(cl((f-.58)/.16));let s=R(-50,-50,1200,2050,0,'#b98350',0);
 for(let i=0;i<90;i++)s+=EL(hash(i)*1080,hash(i+100)*1920,4+hash(i+3)*9,3+hash(i+6)*6,i%2?'#a5713f':'#cd9864',0);
 const tr=(d,k,w=14)=>`<path d="${d}" fill="none" stroke="#7d4f28" stroke-width="${w+8}" stroke-linecap="round" stroke-linejoin="round" pathLength="100" stroke-dasharray="${k*100} 200" transform="translate(5 6)"/><path d="${d}" fill="none" stroke="${C}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" pathLength="100" stroke-dasharray="${k*100} 200"/>`;
 const nene=(x,y,r=0)=>`<g transform="translate(${x} ${y}) rotate(${r})">`+tr('M-46,-70 a46,46 0 1 1 92,0 a46,46 0 1 1 -92,0 M0,-24 V70 M0,70 L-34,130 M0,70 L34,130 M-50,0 L0,14 L50,0 M-18,-78 v8 M18,-78 v8 M-16,-52 Q0,-40 16,-52',1)+`</g>`;
 s+=tr('M130,1330 L130,1000 L250,900 L370,1000 L370,1330Z M210,1330 V1200 H290 V1330',1,12);
 s+=`<g transform="translate(800 470)">`+tr('M-120,60 C-150,-40 -40,-60 10,-30 C30,-110 60,-140 90,-140 C130,-140 140,-90 110,-50 C120,30 60,100 -20,96 C-70,92 -110,90 -120,60Z M130,-100 L176,-84 L132,-72 M60,-146 l10,-34 16,24 18,-26 8,36 M-10,96 V160 M40,90 V156 M84,-104 v10 M62,-128 l30,14',1)+`</g>`+tr('M600,660 a56,56 0 1 1 112,0 a56,56 0 1 1 -112,0 M628,640 l28,-16 28,18 -10,34 -36,0Z',1,12);
 [...Array(9)].forEach((_,i)=>{if(d1>i/9)s+=EL(330+i*32+Math.sin(i)*20,1160-i*52,11,17,C,0)+EL(356+i*32+Math.sin(i)*20,1150-i*52,11,17,C,0)});
 const nx=f<.33?lerp(330,560,d1):lerp(570,300,d3),ny=f<.33?lerp(1130,760,d1):lerp(740,1120,d3);s+=nene(nx,ny+Math.sin(q*16)*6,Math.sin(q*12)*6);
 if(d2>0&&d3<=0)s+=tr('M560,560 a100,100 0 1 1 200,100 a100,100 0 1 1 -200,-10',d2,16);
 if(d3>0)s+=tr('M600,800 C760,1000 640,1240 430,1220 M430,1220 l46,-40 M430,1220 l50,30',d3,16);
 if(f>.76){const k=pop(cl((f-.76)/.1));s+=G(R(-300,-100,600,180,26,'#38c172',14)+T('¡RE FÁCIL!',0,38,140,'#fff',18),560,1490,k,-7)}
 const hx=f<.33?lerp(420,660,d1):f<.58?lerp(700,790,d2):f<.76?lerp(700,470,d3):900,hy=f<.33?lerp(1240,860,d1):f<.58?760+Math.sin(d2*6)*70:f<.76?lerp(860,1290,d3):1200;
 return s+G(limb('M0,0 L70,150',26,'#a4602e')+limb('M90,190 Q240,420 420,700',86,'#d09a68')+EL(84,170,62,56,'#d09a68')+[0,1,2].map(i=>limb(`M${60+i*10},${130+i*32} L${22+i*12},${142+i*32}`,26,'#d09a68')).join(''),hx,hy,1.15);},
puntitas(q,L,t){ // plano lateral: Joel disfrazado de planta avanza y se congela
 const x=q<1.15?lerp(1080,1290,q/1.15):q<1.95?1290:q<2.95?lerp(1290,1500,(q-1.95)):q<3.9?1500:lerp(1500,1590,cl((q-3.9)/.6)),fz=(q>=1.15&&q<1.95)||(q>=2.95&&q<3.9),n=q>=2.95?1:0,c0=n?q-2.95:q-1.15,mira=fz&&c0>.06,cerca=n&&fz;
 const cx=x+330,z=cerca?lerp(1.02,1.3,eo(cl(c0/.3))):1.02;let s=mundo(t,cx)+la2({t,bl:1,cola:0,m:0},1380,1000,.62)+[0,1].map(i=>{const a=(t*.7+i*.5)%1;return T('Z',1490+a*60,740-a*110,50+a*40,'#fff',12,`opacity="${1-a}"`)}).join('');
 s+=paja(...NIDO,1)+pelota(NIDO[0],NIDO[1]-50)+pajaF(...NIDO,1);
 const pk=mira?0:Math.max(0,Math.sin(t*9))*34;s+=som(2060,1190,120)+(mira?cl2({t,lx:cerca?2:4,br:-6,e:1.08,tilt:cerca?8+Math.sin(q*3)*3:0},2060-(cerca?70:0),1196,.86,-1):cl2({t,tilt:pk*.5},2060,1196,.86,1,pk));
 for(let i=0;i<9;i++)s+=EL(2180+hash(i)*130,1190+hash(i+4)*36,8,6,'#ffd23f',4);
 s+=som(x,1290,120)+G(planta({t,v:fz?0:9,baja:fz?eo(cl(c0/.12)):0,m:fz?.16:0,e:fz?1.25:1.05,lx:fz?0:11,br:fz?24:6,bl:0,tilt:fz?0:Math.sin(t*9)*4}),x,1290,.95);
 if(fz)s+=sudor(x+110,900,1.1,t);
 if(fz&&!n)s+=LN(`M${x-150},820 l-40,-40 M${x},770 v-56 M${x+150},820 l40,-40`,12,'#fff');
 return cam(cx,860,z*1.08,s);},
hojas(q,L,t){ // primera persona entre las hojas: la mano se acerca a la pelota
 const k=eo(cl((q-.35)/1.3)),b=Math.sin(t*9)*8;let s=`<g transform="translate(0 ${b})">`+R(-100,-100,1300,1150,0,'#6fcaf5',0)+[...Array(9)].map((_,i)=>P(`M${-60+i*140},960 V520 l60,-56 60,56 V960Z`,i%2?'#f0c27a':'#e5b160',9)).join('')+R(-100,940,1300,1200,0,'#6fd058',0)+LN('M-100,940 H1200',9)+cl2({t,tilt:0},790,1160,1.15,1,Math.max(0,Math.sin(t*9))*20)+paja(520,1330,1.9)+pelota(520,1230,2.1)+pajaF(520,1330,1.9)+`</g>`;
 const hy=lerp(2150,1500,k)+Math.sin(t*40)*5,hx=430;s+=limb(`M${hx-60},2300 Q${hx-50},${hy+260} ${hx},${hy+60}`,140,'#dc9a68')+[-66,-24,20,62].map((d,i)=>limb(`M${hx+d*.8},${hy+20} L${hx+d*1.25+10},${hy-120+Math.abs(d)*.7}`,40,'#dc9a68')).join('')+limb(`M${hx+60},${hy+70} L${hx+150},${hy+6}`,42,'#dc9a68')+EL(hx,hy+50,98,90,'#dc9a68')+EL(hx,hy+62,82,74,'#dc9a68',0);
 for(let i=0;i<30;i++){const a=i/30*6.283,r=1+.1*hash(i);s+=G(P('M0,0 C90,-90 230,-90 330,0 C230,90 90,90 0,0Z',i%3?'#2f8a3c':'#46a94f',9)+LN('M30,0 H280',6,'#8be368'),540+660*r*Math.cos(a),900+960*r*Math.sin(a),1.15,a*57.3+180+Math.sin(t*3+i)*5)}
 return s;},
ojogallo(q,L,t){const k=eo(cl((q-.25)/.3));return R(-100,-100,1300,2200,0,'#8fdc7a',0)+rayos(t*.3,'#7fd06a','#8fdc7a')+`<g transform="translate(${lerp(1010,900,k)} 1500) scale(-3.1 3.1)">`+claudio({t,m:M('claudio'),lx:lerp(-10,9,k),ly:2,br:-8,e:lerp(1,1.12,k),tilt:Math.sin(q*4)*7})+`</g>`+(k>.9?T('?',210,520,300,'#ffd83f',30,`transform="rotate(${-10+Math.sin(t*9)*6} 210 480)"`):'');},
laisa(q,L,t){ // la pesada: un corte por cada frase
 const f=(q-.2)/(L-.3),n=f<.13?0:f<.42?1:f<.62?2:f<.8?3:4,m=M('laisa');let s=cam(1700,1050,1.5,mundo(t,1700));const pl=(x,y,k,o)=>G(planta({t,...o}),x,y,k);
 const cab=(x,y,k,r,f2=1,o={})=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${k*f2} ${k}) translate(-190 218)">`+laisa({t,m,e:1.14,cola:2,...o})+`</g>`;
 if(n==0)s+=pl(360,1560,1.5,{e:1.2,br:20,lx:10})+cab(lerp(1500,800,eo(cl(q/.25))),760,1.35,-8,-1,{lx:2});
 else if(n==1)s+=pl(740,1580,1.55,{e:1.25,br:26,lx:-13})+cab(330+Math.sin(t*14)*16,820,1.5,10,1,{lx:10});
 else if(n==2)s+=pl(540,1720,1.6,{e:1.25,br:24,ly:-12})+cab(540,470,1.45,180+Math.sin(t*12)*6,1,{ly:-4});
 else if(n==3)s+=cab(540,960,2.7,Math.sin(t*10)*4,1,{e:1.2,lx:0,ly:4});
 else s+=pl(540+Math.sin(t*40)*16,1600,1.6,{bl:1,br:-10,tilt:Math.sin(t*40)*7})+cab(870+Math.sin(t*40)*30,900,1.4,-14,-1,{bl:1})+hojas(t,540,900,8);
 return s+[0,1,2].map(i=>{const a=(t*1.2+i/3)%1;return corazon(160+i*360,520-a*320,1.1,'#ff6f91',1-a)}).join('');},
shh(q,L,t){const s=cam(1700,1050,1.5,mundo(t,1700));return s+`<g transform="translate(980 1010) rotate(-10) scale(-1.5 1.5) translate(-190 218)">`+laisa({t,e:1.12,ly:4,lx:6,br:8,cola:2})+`</g>`+G(planta({t,m:M('joel'),e:q<.5?.92:1.25,br:q<.5?-16:20,lx:q<.5?13:(Math.sin(q*18)>0?13:-13),tilt:Math.sin(t*20)*3}),430,1790,2.1)+(q<.7?G(limb('M-30,230 L0,40',74,'#dc9a68')+limb('M0,40 L4,-90',34,'#dc9a68')+EL(-4,50,52,46,'#dc9a68'),470,1390,1):'');},
pepe(q,L,t){const z=lerp(1,1.35,eo(cl(q/L))),m=M('pepe'),sh=m>.2?Math.sin(t*80)*7:0;return `<g transform="translate(${540+sh} 1000) scale(${z}) translate(-540 -1000)">`+R(-300,-300,1700,1700,0,'#58c4ff',0)+rayos(t,'#58c4ff','#7dd2fb',540,800)+[...Array(11)].map((_,i)=>P(`M${-160+i*140},2100 V1370 l60,-56 60,56 V2100Z`,i%2?'#f0c27a':'#e5b160',9)).join('')+G(lulu({t,m:0,e:1.2,br:18,lx:-10}),130,1130,.85)+G(morita({t,bl:Math.sin(t*2)<.6,tilt:10}),960,1130,.85)+G(pepe({t,m:Math.max(.15,m),e:1.25,br:20,vuelo:1,tilt:Math.sin(t*16)*9}),540,1010-Math.abs(Math.sin(t*13))*60,1.5)+R(-300,1370,1700,40,8,'#c9923f')+`</g>`+[0,1,2].map(i=>LN(`M${900+i*44},${470-i*36} q${50+i*12},${80+i*16} 0,${160+i*36}`,16,'#fff')).join('');},
planta(q,L,t){const k=eo(cl((q-.55)/.5)),z=lerp(2.2,3.7,cl(q/L)),b=q>.6;return rayos(t*(b?1.6:.1),b?'#d92b45':'#6bbf5a',b?'#f04a5e':'#7fd06a',540,900)+`<g transform="translate(${540+(b?Math.sin(t*60)*5:0)} 950) scale(${-z} ${z}) translate(-190 256)">`+claudio({t,m:M('claudio'),br:-22*k,e:1.05+.12*k,lx:lerp(-9,2,k),ly:2,tilt:-6+10*k})+`</g>`+(b?radial(t,'#ffb3bd',18):'');},
povgallo(q,L,t){ // primera persona del gallo: el pico abajo, la planta huyendo
 const b=Math.abs(Math.sin(t*15))*46,r=Math.sin(t*15)*2.4,d=q*1500;let s=`<g transform="translate(540 960) rotate(${r}) translate(-540 ${-960+b})">`+R(-300,-300,1700,1300,0,'#58c4ff',0);
 s+=[...Array(13)].map((_,i)=>P(`M${-300+i*140},900 V560 l60,-56 60,56 V900Z`,i%2?'#f0c27a':'#e5b160',9)).join('')+R(60,330,360,580,0,'#ef8f6a')+P('M10,350 L240,190 L470,350Z','#8a3f3a')+R(250,600,110,310,6,'#4aa0a8')+R(-300,890,1700,1500,0,'#6fd058',0)+LN('M-300,890 H1400',9);
 for(let i=0;i<16;i++){const a=((i/16)+q*1.5)%1,k=a*a,x=540+(hash(i)-.5)*2600*k,y=900+1150*k;s+=LN(`M${x-30*k*2},${y} l${-14*k*2},${-60*k*2} M${x},${y} l4,${-90*k*2} M${x+30*k*2},${y} l${20*k*2},${-60*k*2}`,4+12*k,'#4fae3c')}
 const jx=540+Math.sin(q*7)*170,jy=1360-Math.abs(Math.sin(t*20))*70;s+=som(jx,1390,170,.25)+G(planta({t,v:26,e:1.3,br:30,m:.7+.3*Math.sin(t*24),tilt:Math.sin(t*20)*10}),jx,jy,1.25,Math.sin(t*20)*7)+hojas(t,jx,jy-300,10,Math.sin(q*7)>0?-1:1)+pj('mia',{t,v:26,...sus(t,1),bI:[-210,-190],bD:[210,-190]},jx<540?880:200,1240-Math.abs(Math.sin(t*22))*50,.95)+`</g>`;
 const a=Math.sin(t*20)*90;s+=P(`M-80,${1500+a} C160,${1260+a} 330,${1420+a} 300,${1640+a} C200,${1740+a} 60,${1800+a} -80,${1990}Z`,'#fbf6e6',12)+P(`M1160,${1500-a} C920,${1260-a} 750,${1420-a} 780,${1640-a} C880,${1740-a} 1020,${1800-a} 1160,1990Z`,'#fbf6e6',12)+LN(`M20,${1560+a} q120,-60 220,10 M1060,${1560-a} q-120,-60 -220,10`,9,'#e2b85a');
 return s+radial(t,'#fff',14,540,900)+P('M360,2000 C400,1760 480,1600 540,1510 C600,1600 680,1760 720,2000Z','#f7a823',14)+LN('M540,1530 V2000',9,'#b86f10')+EL(500,1720,8,16,'#b86f10',0)+EL(580,1720,8,16,'#b86f10',0);},
soga(q,L,t){ // seguimiento lateral hacia la izquierda; Claudio atraviesa la soga
 const x=lerp(1780,560,q/L),cx=x+150,cx2=x+470,go=cx2<1270;const s0=mundo(t,cx,{sinCalzon:go});let s=s0;
 s+=hojas(t,x+60,1120,8,1)+polvo(t,x+330,1330).replace(/scale\(/g,'scale(')+pj('mia',{t,v:24,...sus(t,2),bI:[-210,-190],bD:[210,-190]},x-170,1235-Math.abs(Math.sin(t*20))*30,.9,-7,-1)+`<g transform="translate(${x} ${1330-Math.abs(Math.sin(t*22))*36}) rotate(-8) scale(-.95 .95)">`+planta({t,v:26,e:1.3,br:28,m:.6+.35*Math.sin(t*21)})+`</g>`;
 s+=som(cx2,1330,120)+cl2({t,v:30,m:.7,e:1.1,br:go?20:-16,ala:-34*Math.abs(Math.sin(t*22)),gorro:go,tilt:12,lx:go?0:4},cx2,1330-Math.abs(Math.sin(t*24))*40,.9,-1,-8);
 s+=la2({t,v:22,m:.6,e:1.15,cola:2},x+900,1290-Math.abs(Math.sin(t*18))*40,.72,-1,-4)+corazon(x+760,880-((t*2)%1)*80,.8);
 return cam(cx+60,850,1.04,s,Math.sin(t*12)*.6)+LINEA(t).replace(/M(-?[\d.]+),/g,(a,b)=>`M${1080-(+b)},`);},
quieto(q,L,t){ // se frena en seco: ¡la pelota!
 const p=q>.55,ir=cl((q-1.42)/.25);let s=cam(760,1000,1.25,mundo(t,760,{sinCalzon:1}));s+=`<g transform="translate(${690+ir*1500} 1640) rotate(${ir*12})  scale(-1.9 1.9) translate(0 -296)">`+claudio({t,e:p?1.28:1,br:p?28:-8,lx:p?-9:3,ly:p?-6:0,tilt:p?-10:0,m:p?.35:0})+calzon(152,-372,.92,-10)+`</g>`;
 if(p&&ir<=0){const k=pop(cl((q-.55)/.2));s+=EL(560,620,18*k,16*k,'#fff',7)+EL(620,540,30*k,26*k,'#fff',8)+G(bufa(0,0,1)+pelota(20,-14,1.25,-10),760,330,k*1.25)}
 return s+(ir>0?nubecita(420,1560,3,1-ir)+LN(`M${500+ir*700},1250 H${200+ir*500} M${520+ir*700},1390 H${160+ir*500}`,16,'#fff'):'');},
nido(q,L,t){ // vuelve corriendo, arropa la pelota
 const a=eo(cl(q/.6)),ab=cl((q-.75)/.35),z=lerp(1.25,1.95,eo(cl((q-.7)/2.6)));const x=lerp(1250,NIDO[0]-150,a);let s=mundo(t,1900,{sinCalzon:1,tarde:1})+paja(...NIDO,1.05)+pelota(NIDO[0],NIDO[1]-50+Math.sin(t*2.2)*1.5,1.08);
 const c=ab>=1;s+=cl2({t,v:a<1?26:0,m:M('claudio')*.8,bl:c&&(Math.sin(t*1.7)>-.2),lx:7,ly:12,br:c?16:10,e:1.05,tilt:c?20+Math.sin(t*2)*3:4,gorro:ab<=0},x,1230-(a<1?Math.abs(Math.sin(t*24))*30:0),.92,1,a<1?6:0);
 if(ab>0)s+=`<g transform="translate(${lerp(NIDO[0]+20,NIDO[0],ab)} ${lerp(NIDO[1]-420,NIDO[1]-22,eo(ab))}) rotate(${(1-ab)*30}) scale(1 ${.95+.03*Math.sin(t*2.2)})">`+calzon(0,0,.9)+`</g>`;
 s+=pajaF(...NIDO,1.05)+(c?[0,1,2,3].map(i=>{const b=(t*.5+i/4)%1;return corazon(NIDO[0]-150+i*110,NIDO[1]-190-b*260,.55+.2*(i%2),'#ff8fab',Math.sin(b*3.14))}).join(''):'');
 return cam(lerp(1700,NIDO[0]-60,eo(cl(q/.8))),950,z*.95,s)+R(-50,-50,1200,2050,0,`rgba(255,150,90,${c?.12:.04})`,0);},
caras(q,L,t){const m=M('joel');return cam(880,900,1.35,mundo(t,880,{sinCalzon:1,tarde:1}))+pj('mia',{t,e:1.12,br:14,lx:q<.5?12:-10,tilt:6,bI:[-50,56],bD:[50,56]},790,1610,1.85)+pj('joel',{t,m,e:1.18,br:q<.5?20:(m*20+6),lx:q<.5?12:9,tilt:-8,bI:[-50,56],bD:[50,56]},330,1600,1.95)+[[250,560,-20],[400,520,30],[330,600,80]].map(p=>G(P('M0,0 q22,-30 52,-20 q-10,30 -52,20Z','#59c062',6),p[0],p[1],1.7,p[2])).join('')+maceta(150,1800,2.0)+maceta(560,1860,1.9,'#3f9f4a')+maceta(960,1810,2.0,'#59c062')+(q<.5?T('¿?',560,480,200,'#ffd83f',26):'');},
papa(q,L,t){const k=eo(cl(q/L));return rayos(t*.25,'#ffb3cf','#ffc4da',540,900)+[0,1,2,3,4,5].map(i=>{const a=(t*.45+i/6)%1;return corazon(90+i*180,1500-a*1200,1.0+.5*(i%2),i%2?'#ff6f91':'#ff3b57',Math.sin(a*3.14))}).join('')+pj('joel',{t,e:1.05,br:22,bl:q>L*.7,tilt:-14,lx:10,ly:6,bI:[-30,-6],bD:[40,-6]},250,1800,1.9)+pj('mia',{t,m:M('mia'),e:1.16,br:22,tilt:Math.sin(t*2)*5,lx:0,ly:-6,bI:[-26,-10],bD:[26,-16]},650,1780,2.15+.12*k)+EL(560,1010+0,0,0,'#fff',0);},
oscar(q,L,t){ // Oscar en la soga; atrás, chiquito, Claudio con la evidencia
 const m=M('oscar'),w=q<.55;return cam(1500,940,1.12,mundo(t,1500,{sinCalzon:1,tarde:1})+cl2({t,lx:-2,e:w?1:1.2,br:w?0:22,tilt:w?18:0},1790,1190,.62)+nidoCon(t,1))+pj('oscar',{t,m,br:m*10-6,bl:q>.25&&q<.35,lx:w?-10:(Math.sin(q*5)>0?10:-10),ly:w?-9:0,tilt:w?-6:Math.sin(q*3)*6,bI:[-240,-190],bD:[200,-60]},370,1880,1.72)+G(R(-12,-26,24,60,6,'#e8c07a',8)+LN('M-12,2 H12',6),78,1010,1.6,20);},
fin(q,L,t){const f=q>L-1.05;if(!f)return rayos(t*.2,'#7b6bd6','#8a7ae0',540,900)+`<g transform="translate(560 1000) scale(2.7) translate(-190 250)">`+claudio({t,m:M('claudio'),br:-16,e:1.12,lx:0,ly:0,tilt:4+Math.sin(t*3)*2})+`</g>`+G(P('M-60,240 C-90,80 -60,-40 0,-120 C50,-40 90,80 60,240Z','#fbf6e6',10)+LN('M0,-60 V200',7,'#e2b85a'),790,1180,1.25,-16);
 const k=eo(cl((q-(L-1.05))/.9)),o={bD:[10,-150],e:1.1,br:14};let s=mundo(t,1900,{sinCalzon:1,tarde:1})+pj('oscar',{t,...o,br:20},2190,1130,.86)+la2({t,bl:1,cola:0},1560,1090,.62)+nidoCon(t,1)+cl2({t,bl:1,tilt:20},1748,1236,.72)+pj('joel',{t,...o},1660,1420,.9)+pj('mia',{t,...o},2110,1420,.9)+[0,1].map(i=>{const a=(t*.6+i*.5)%1;return T('z',1930+a*70,1040-a*170,60+a*50,'#fff',12,`opacity="${1-a}"`)}).join('');return cam(1910,1000,lerp(1.6,1.3,k),s)+R(-50,-50,1200,2050,0,'rgba(90,60,150,.16)',0);}
};
let AHORA=0,ENVm=0;const M=(p)=>{const v=VO.find(v=>AHORA>=v[0]&&AHORA<v[1]);return v&&v[3]==p?ENVm:0};
function escena(t,m){AHORA=t;ENVm=m;const n=T0.filter(x=>t>=x).length-1,i=Math.min(n,ORD.length-1);return TOMAS[ORD[i]](t-T0[i],T0[i+1]-T0[i],t);}
const SUBY={};const COLT={joel:'#ffd83f',mia:'#ff9ad0',claudio:'#ff8a6b',laisa:'#c9b6ff',pepe:'#b6ff9e',oscar:'#cfd8ff'};
function subt(t){const v=VO.find(v=>t>=v[0]&&t<v[1]+.12);if(!v)return'';const n=v[2].length,tot=v[2].reduce((a,b)=>a+b.length+4,0);let a=v[0],j=0;for(;j<n;j++){const d=(v[1]-v[0])*(v[2][j].length+4)/tot;if(t<a+d||j==n-1)break;a+=d}
 const s=v[2][j],z=Math.min(128,1430/s.length*1.36);return G(T(s,0,0,z,COLT[v[3]]||'#fff',26),540,SUBY[ORD[v[4]]]||1735,.8+.2*pop(cl((t-a)/.2)),0);}
function cuadro(t){boca.n=0;const m=ENV[Math.min(ENV.length-1,Math.round(t*FPS))];return `<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">${escena(t,m)}${subt(t)}</svg>`;}
