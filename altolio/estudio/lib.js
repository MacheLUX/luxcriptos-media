const K='#17111f', W=1080,H=1920;
const st=(w=8)=>`stroke="${K}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const lerp=(a,b,k)=>a+(b-a)*k;
const pr=(t,a,b)=>cl((t-a)/(b-a));
const eo=x=>1-Math.pow(1-x,3);
const pop=x=>{x=cl(x);return x>=1?1:1+Math.pow(2,-9*x)*Math.sin((x*9-.75)*2.1)*-1*(x>0?1:0)-(x==0?1:0)};
const P=(d,f,w=8,x='')=>`<path d="${d}" fill="${f}" ${w?st(w):''} ${x}/>`;
const EL=(x,y,rx,ry,f,w=8,x2='')=>`<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${f}" ${w?st(w):''} ${x2}/>`;
const R=(x,y,w,h,r,f,sw=8,x2='')=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" ${sw?st(sw):''} ${x2}/>`;
const LN=(d,w=8,c=K)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const G=(s,x=0,y=0,k=1,r=0,ky=null)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${k} ${ky===null?k:ky})">${s}</g>`;
const limb=(d,w,c)=>LN(d,w+15)+LN(d,w,c);
const T=(s,x,y,z,f='#fff',sw=0,x2='')=>`<text x="${x}" y="${y}" font-family="Anton" font-size="${z}" text-anchor="middle" fill="${f}" ${sw?`stroke="${K}" stroke-width="${sw}" stroke-linejoin="round" paint-order="stroke"`:''} ${x2}>${s}</text>`;
const rnd=i=>{const s=Math.sin(i*127.1+3.7)*43758.5453;return s-Math.floor(s)};

// ---------- boca: o=apertura 0..1, r=redondez 0..1
function boca(x,y,s,o,r,op={}){
 const w=lerp(92,48,r)*s*(1-.1*o), h=(8+105*o)*s;
 if(o<.07) return op.sad?LN(`M${x-55*s},${y+12*s} Q${x},${y-22*s} ${x+55*s},${y+12*s}`,8):LN(`M${x-60*s},${y-6*s} Q${x},${y+26*s} ${x+60*s},${y-10*s}`,8);
 const d=`M${x-w},${y-h*.18} Q${x},${y-h*.42} ${x+w},${y-h*.18} Q${x+w*1.02},${y+h*.85} ${x},${y+h*.88} Q${x-w*1.02},${y+h*.85} ${x-w},${y-h*.18}Z`;
 const id='b'+(boca.n=(boca.n||0)+1);
 const tw=w*.36;
 return `<clipPath id="${id}"><path d="${d}"/></clipPath>`+P(d,'#6b1020',0)+`<g clip-path="url(#${id})">`+
  EL(x,y+h*.86,w*.75,h*.42,'#ff6f7d',0)+
  (op.gap? R(x-tw*2.4,y-h*.6,tw*1.95,h*.62+4,8,'#fff',5)+R(x+tw*.45,y-h*.6,tw*1.95,h*.62+4,8,'#fff',5)
         : R(x-w,y-h*.6,w*2,h*.58+4,6,'#fff',5))+`</g>`+P(d,'none',8);
}
const ojo=(x,y,rx,ry,lx,ly,pu,c='#6b3f1d',bl=0,piel='#f6c39a')=>{
 if(bl) return EL(x,y,rx,ry,piel)+LN(`M${x-rx},${y+6} Q${x},${y+ry*.5} ${x+rx},${y+6}`,8);
 return EL(x,y,rx,ry,'#fff')+EL(x+lx,y+ly,pu*1.7,pu*1.8,c,5)+EL(x+lx,y+ly,pu,pu*1.1,K,0)+EL(x+lx-pu*.6,y+ly-pu*.7,pu*.45,pu*.45,'#fff',0)};

// ---------- NENE
const PN='#dc9a68',PA='#e0a478';
const parp=(x,y,rx,ry,k,piel)=>k<=0?'':P(`M${x-rx-3},${y-ry-4} H${x+rx+3} V${y-ry+2*ry*k} Q${x},${y-ry+2*ry*k-14} ${x-rx-3},${y-ry+2*ry*k}Z`,piel,0)+LN(`M${x-rx},${y-ry+2*ry*k} Q${x},${y-ry+2*ry*k-14} ${x+rx},${y-ry+2*ry*k}`,8);
const estrella=(x,y,R0,rot,f)=>{let d='';for(let i=0;i<10;i++){const a=(rot-90+i*36)/57.3,q=i%2?R0*.45:R0;d+=(i?'L':'M')+(x+q*Math.cos(a))+','+(y+q*Math.sin(a));}return `<path d="${d}Z" fill="none" stroke="${f}" stroke-width="9" stroke-linejoin="round"/>`};
function neneCabeza(o){
 const {m=0,r=0,e=1,lx=0,ly=0,bl=0,br=0}=o, piel=PN, som='#b97445', j=m*24;let s='';
 s+=EL(-212,22,46,60,piel)+LN('M-230,6 Q-200,14 -214,48',6)+EL(212,22,46,60,piel)+LN('M230,6 Q200,14 214,48',6);
 const cara=`M-196,-70 C-200,-250 200,-250 196,-70 C200,-20 232,40 214,104 C196,${176+j} 100,${214+j} 0,${214+j} C-100,${214+j} -196,${176+j} -214,104 C-232,40 -200,-20 -196,-70Z`;
 s+=P(cara,piel)+P(`M150,${166+j*.7} C216,120 214,60 200,10 C190,70 170,120 90,${180+j*.8} C110,${186+j*.8} 130,${180+j*.7} 150,${166+j*.7}Z`,som,0,'opacity=".55"');
 // costados rapados (degradé)
 s+=`<clipPath id="ca${boca.n=(boca.n||0)+1}"><path d="${cara}"/></clipPath><g clip-path="url(#ca${boca.n})">`+
  [[30,'#b0764c'],[8,'#865a3b'],[-16,'#5c402f'],[-42,'#3b2b22']].map(q=>P(`M-250,-280 H-100 L-122,-128 Q-140,-112 -150,${q[0]-26} L-250,${q[0]+8}Z M250,-280 H100 L122,-128 Q140,-112 150,${q[0]-26} L250,${q[0]+8}Z`,q[1],0)).join('')+`</g>`;
 // pelo negro cortito, pegado a la cabeza
 s+=P('M-168,-148 C-150,-200 -90,-230 0,-231 C90,-230 150,-200 168,-148 L150,-138 L140,-116 L122,-134 L106,-104 L88,-130 L66,-98 L46,-128 L22,-100 L2,-128 L-22,-98 L-44,-128 L-66,-102 L-88,-132 L-106,-108 L-122,-136 L-140,-118 L-150,-138Z','#17141b')+
  LN('M-104,-192 Q-60,-212 -10,-213 M30,-212 Q80,-206 112,-186 M-84,-168 Q-40,-184 6,-184 M44,-184 Q76,-180 104,-166',6,'#4a4656');
 // estrella de un lado, línea del otro
 s+=estrella(-158,-86,25,-10,'#f7d0a8')+LN('M142,-116 L200,-74',12,'#f7d0a8');
 s+=P(cara,'none');
 s+=EL(-134,92,48,32,'#e8704f',0,'opacity=".38"')+EL(134,92,48,32,'#e8704f',0,'opacity=".38"');
 const E=e,rx=47*Math.min(1.3,E),ry=52*E*(E>1.12?1.12:1);
 s+=ojo(-76,-8,rx,ry,lx,ly,17,'#3a2114',bl,piel)+ojo(76,-8,rx,ry,lx,ly,17,'#3a2114',bl,piel);
 s+=LN(`M${-76-rx-2},-14 l-14,-10 M${76+rx+2},-14 l14,-10`,7);
 const u=br+(E-1)*70;
 s+=P(`M-138,${-66-u*.8} Q-96,${-100-u} -28,${-78-u*.6} L-30,${-62-u*.6} Q-92,${-80-u} -136,${-56-u*.8}Z`,'#17141b',7)+P(`M138,${-66-u*.8} Q96,${-100-u} 28,${-78-u*.6} L30,${-62-u*.6} Q92,${-80-u} 136,${-56-u*.8}Z`,'#17141b',7);
 s+=P('M-30,66 C-34,44 -14,46 -10,34 Q0,24 10,34 C14,46 34,44 30,66 Q18,78 0,72 Q-18,78 -30,66Z',som,0,'opacity=".7"')+LN('M-32,62 Q-28,76 -12,70 M32,62 Q28,76 12,70 M-8,72 Q0,78 8,72',7);
 s+=boca(0,124+m*4,1.02,m,r,{});
 s+=LN(`M-104,${112+m*8} q-14,14 -6,30 M104,${112+m*8} q14,14 6,30`,6);
 return s;}
function celu(x,y,k,rot,on=1){return G(R(-62,-120,124,240,26,'#2b2f3d')+R(-46,-104,50,50,16,'#4a5166',6)+EL(-30,-88,8,8,K,0)+EL(-12,-70,8,8,K,0)+(on?EL(30,-86,9,9,'#ff3b3b',0):''),x,y,k,rot);}
function nene(o){ // busto
 const {bx=0,manoY=0}=o;const piel='#dc9a68';
 let s=P('M-250,1000 L-250,560 C-250,330 -190,240 -70,215 L70,215 C190,240 250,330 250,560 L250,1000Z','#2b2d36')+P('M120,236 C200,262 250,350 250,560 L250,1000 L170,1000 L170,560 C180,420 160,300 120,236Z','#1b1c23',0)+
  P('M-70,215 Q0,275 70,215 L60,170 L-60,170Z',piel)+P('M-250,1000 L-250,560 C-250,330 -190,240 -70,215 L70,215 C190,240 250,330 250,560 L250,1000Z','none');
 s+=LN('M-66,222 Q0,284 66,222',9,'#15161c')+LN('M-78,216 Q-50,330 0,392 Q50,330 78,216',11)+LN('M-78,216 Q-50,330 0,392 Q50,330 78,216',6,'#d9dde6')+EL(-9,404,13,13,'#27b36a',5)+EL(9,404,13,13,'#27b36a',5)+EL(0,420,13,13,'#27b36a',5)+EL(0,446,17,21,'#d9dde6',6);
 s+=G(neneCabeza(o),0,0,1,o.tilt||0);
 // brazo con el teléfono en la oreja
 s+=limb(`M222,430 Q400,400 ${292},${120}`,62,piel)+P('M178,322 Q280,320 318,410 Q270,500 186,480Z','#2b2d36');
 s+=celu(232,52,.95,9,0)+[0,1,2,3].map(i=>limb(`M288,${14+i*36} L228,${20+i*36}`,24,piel)).join('')+EL(296,76,32,76,piel);
 // otra mano gesticulando
 if(o.mano!==undefined){const k=o.mano;const hx=-330+20*Math.sin(k*2),hy=250-60*Math.abs(Math.sin(k*3));
  s+=limb(`M-215,440 Q-360,480 ${hx},${hy+50}`,60,piel)+P('M-178,322 Q-270,330 -292,450 Q-230,505 -170,470Z','#2b2d36');
  [-38,-14,12,38].forEach((d,i)=>s+=limb(`M${hx+d*.6},${hy} L${hx+d*1.5},${hy-72+Math.abs(d)*.5}`,20,piel));
  s+=limb(`M${hx+20},${hy+22} L${hx+78},${hy-6}`,20,piel)+EL(hx,hy+14,46,44,piel)+EL(hx,hy+22,36,32,piel,0);}
 return s;}

// ---------- ABUELA
function abuela(o){const {e=1,m=0,r=0,lx=0,ly=0,bl=0,br=0,tilt=0,susto=0}=o,piel=PA,som='#bd7c50',pelo='#d9a94e',pel2='#b07f2f',luz='#f2d183';
 let s=P('M-256,1000 L-250,600 C-256,380 -205,290 -96,250 L96,250 C205,290 256,380 250,600 L256,1000Z','#fdfcf8')+P('M150,275 C220,320 254,400 250,600 L256,1000 L186,1000 L186,600 C196,450 190,340 150,275Z','#d9d6dd',0)+
  [-150,-110,110,150].map(x=>LN(`M${x},${330+Math.abs(x)*.2} V1000`,4,'#dcd9e0')).join('')+
  P('M-104,246 L0,452 L104,246 L62,180 L-62,180Z',piel)+P('M-62,196 Q0,262 62,196 L62,232 Q0,292 -62,232Z',som,0,'opacity=".55"')+LN('M-104,246 L0,452 L104,246',12)+
  LN('M-74,250 Q-30,352 0,362 Q30,352 74,250',9)+LN('M-74,250 Q-30,352 0,362 Q30,352 74,250',4,'#ffd23f')+EL(0,368,9,10,'#ffd23f',5);
 // cola de caballo sobre el hombro
 s+=P('M-150,40 C-250,90 -262,250 -214,360 C-196,410 -210,450 -176,486 C-140,440 -112,380 -124,300 C-132,230 -128,160 -110,110Z',pelo)+LN('M-168,110 C-220,200 -200,300 -174,430 M-140,130 C-172,220 -160,300 -150,380',7,pel2)+LN('M-200,170 C-222,240 -206,300 -194,340',8,luz);
 let c='';const j=m*28;
 c+=EL(-186,30,26,42,piel)+EL(186,30,26,42,piel);
 [-1,1].forEach(q=>c+=`<ellipse cx="${q*192}" cy="92" rx="17" ry="21" fill="none" stroke="${K}" stroke-width="17"/><ellipse cx="${q*192}" cy="92" rx="17" ry="21" fill="none" stroke="#ffd23f" stroke-width="8"/>`);
 c+=P('M-190,0 C-236,-120 -206,-250 -90,-284 C-30,-304 40,-304 94,-282 C206,-250 236,-120 190,0 Q170,30 150,0 L-150,0 Q-170,30 -190,0Z',pelo);
 const cara=`M-168,-30 C-172,-140 -120,-190 0,-192 C120,-190 172,-140 168,-30 C178,50 160,${118+j*.6} 104,${172+j} C60,${212+j} -60,${212+j} -104,${172+j} C-160,${118+j*.6} -178,50 -168,-30Z`;
 c+=P(cara,piel);
 // pelo peinado hacia atrás con raya al costado
 c+=P('M-188,6 C-206,-90 -190,-190 -60,-262 L44,-206 C-40,-190 -120,-140 -140,-70 C-150,-40 -156,-10 -160,20 Q-178,24 -188,6Z',pelo)+P('M188,6 C206,-90 190,-200 60,-268 L20,-214 C70,-196 124,-140 142,-70 C152,-40 156,-10 160,20 Q178,24 188,6Z',pelo);
 c+=LN('M-172,-30 C-176,-120 -120,-190 -20,-220 M-184,-70 C-176,-160 -110,-226 -30,-250 M172,-30 C176,-120 130,-180 60,-218 M184,-80 C176,-170 130,-220 70,-246',7,pel2)+LN('M-160,-120 C-136,-180 -90,-214 -40,-232 M160,-120 C144,-170 118,-200 90,-218',8,luz)+LN('M-158,16 Q-172,60 -156,96 M160,16 Q176,56 160,88',6,pel2);
 c+=P(`M108,${168+j} C160,${112+j*.6} 178,44 166,-10 C162,60 140,112 76,${178+j}Z`,som,0,'opacity=".4"');
 // pecas y arrugas
 for(let i=0;i<30;i++){const x=(rnd(i+3)-.5)*270,y=-160+rnd(i+40)*250;if(!(Math.abs(Math.abs(x)-78)<62&&y>-70&&y<44))c+=EL(x,y,4.2,3.8,'#b06f42',0,'opacity=".75"');}
 c+=LN('M-36,-120 Q0,-128 36,-120',4,'#c08a60')+LN('M-140,10 l-14,6 M140,10 l14,6',4,'#b57b50')+LN(`M-58,84 Q-84,104 -82,${132+j*.5} M58,84 Q84,104 82,${132+j*.5}`,5,'#b57b50');
 c+=EL(-112,86,42,28,'#e8704f',0,'opacity=".35"')+EL(112,86,42,28,'#e8704f',0,'opacity=".35"');
 const rx=44*Math.min(1.35,e),ry=susto||e>1.12?52*e:40;
 [-1,1].forEach(q=>{const x=q*78;c+=ojo(x,-8,rx,ry,lx,ly,susto?10:14,'#5b3a22',bl,piel);
   if(!bl&&!susto&&e<=1.12)c+=parp(x,-8,rx,ry,.26,piel);
   if(!bl)c+=LN(`M${x-30},${-8+ry+14} Q${x},${-8+ry+24} ${x+30},${-8+ry+12}`,4,'#b57b50')+LN(`M${x+q*(rx-4)},${-8-ry*.5} l${q*20},-14 M${x+q*(rx+1)},${-8-ry*.15} l${q*21},-6`,7);});
 const u=br+(susto?14:0);
 c+=LN(`M-132,${-64-u} Q-90,${-94-u} -34,${-72-u*.8}`,10,'#8a5f36')+LN(`M34,${-72-u*.8} Q90,${-94-u} 132,${-64-u}`,10,'#8a5f36');
 c+=P('M-24,60 C-26,42 -12,40 -8,16 Q0,8 8,16 C12,40 26,42 24,60 Q12,72 0,67 Q-12,72 -24,60Z',som,0,'opacity=".45"')+LN('M-26,56 Q-22,70 -8,66 Q0,72 8,66 Q22,70 26,56',6);
 if(m<.07) c+=P('M-52,130 Q-20,'+(susto?112:120)+' 0,126 Q20,'+(susto?112:120)+' 52,130 Q0,'+(susto?122:158)+' -52,130Z','#dd5f6b',6)+(susto?'':LN('M-52,130 Q0,140 52,130',5)); else c+=boca(0,132,.88,m,r,{});
 return s+G(c,0,0,1,tilt);}

// ---------- TÍO de cuerpo entero (centro de la panza 0,0)
const PT='#e6b189';
function tioCara(f,o={}){const piel=PT,som='#c98a60',t=o.t||0,N='#17141b',sc=f=='grito',d=sc?76:0;let s='';
 s+=EL(-120,8,24,36,piel)+LN('M-130,-4 Q-112,2 -120,22',5)+EL(120,8,24,36,piel)+LN('M130,-4 Q112,2 120,22',5);
 const cara=`M-116,-50 C-120,-160 120,-160 116,-50 C122,20 114,${76+d*.8} 72,${116+d} C38,${142+d} -38,${142+d} -72,${116+d} C-114,${76+d*.8} -122,20 -116,-50Z`;
 const id='tc'+(boca.n=(boca.n||0)+1);
 s+=P(cara,piel)+`<clipPath id="${id}"><path d="${cara}"/></clipPath><g clip-path="url(#${id})">`+
  [[14,'#b98560'],[-6,'#866047'],[-26,'#54402f'],[-46,'#2e2422']].map(q=>P(`M-160,-180 H-78 L-88,-96 Q-98,-84 -102,${q[0]-12} L-160,${q[0]+4}Z M160,-180 H78 L88,-96 Q98,-84 102,${q[0]-12} L160,${q[0]+4}Z`,q[1],0)).join('')+
  // barba corta
  P(`M-130,14 L-106,18 C-102,46 -92,58 -72,58 C-54,56 -46,${54} -28,54 Q0,46 28,54 C46,54 54,56 72,58 C92,58 102,46 106,18 L130,14 V${190+d} H-130Z`,'#3c2d27',0,'opacity=".72"')+
  [...Array(46)].map((_,i)=>{const x=(rnd(i+11)-.5)*210,y=66+rnd(i+70)*(66+d);return LN(`M${x},${y} l2,7`,3,'#17141b')}).join('')+`</g>`+P(cara,'none');
 // jopo
 if(sc) s+=P('M-112,-92 '+[...Array(9)].map((_,i)=>{const x=-104+i*26,k=Math.abs(i-4)/4;return `L${x*1.35+Math.sin(t*50+i)*6},${-268+k*62-16*rnd(i)} L${x+13},${-150+k*36}`}).join(' ')+' L112,-92 L92,-104 Q0,-124 -92,-104Z',N,7);
 else s+=P('M-112,-86 C-122,-126 -112,-152 -94,-164 L-96,-192 L-70,-176 L-66,-210 L-40,-186 L-28,-222 L-6,-190 L16,-226 L28,-190 L54,-214 L60,-180 L88,-196 L88,-164 C110,-150 122,-126 112,-86 L94,-102 Q60,-114 30,-108 L14,-118 L-4,-108 Q-60,-114 -94,-102Z',N,7)+LN('M-60,-140 Q-52,-164 -44,-172 M-22,-140 Q-16,-172 -8,-180 M16,-140 Q24,-168 32,-178 M52,-138 Q64,-158 70,-166',5,'#565164');
 // cejas y ojos
 const ce=(dy,ang)=>[-1,1].map(q=>G(P('M-40,8 L-34,-9 Q0,-22 40,-4 L38,10 Q0,-4 -40,8Z',N,5),q*54,dy,1,q*ang).replace('scale(1 1)',`scale(${-q} 1)`)).join('');
 if(sc) s+=ojo(-50,-28,48,62,Math.sin(t*60)*4,0,8,'#4a2c1a')+ojo(52,-30,52,68,Math.sin(t*60)*4,0,8,'#4a2c1a')+ce(-108,-6);
 else if(f=='dormir'||f=='angel') s+=LN(f=='angel'?'M-82,-14 Q-50,-40 -20,-14 M20,-14 Q50,-40 82,-14':'M-82,-20 Q-50,4 -20,-20 M20,-20 Q50,4 82,-20',9)+ce(-60,0);
 else {s+=ojo(-48,-20,36,34,o.lx||0,o.ly||0,12,'#4a2c1a')+ojo(48,-20,36,34,o.lx||0,o.ly||0,12,'#4a2c1a')+parp(-48,-20,36,34,.2,piel)+parp(48,-20,36,34,.2,piel)+ce(-70,f=='tira'?16:0);}
 if(f=='comer') s+=EL(-86,52+4*Math.sin(t*18),36,34,piel,0)+EL(88,52-4*Math.sin(t*18),40,36,piel,0)+LN('M-60,34 Q-48,56 -62,84 M62,34 Q48,56 64,86',6)+EL(-88,54,24,18,'#e8704f',0,'opacity=".35"')+EL(90,54,24,18,'#e8704f',0,'opacity=".35"');
 // bigote corto
 s+=P('M-46,72 Q-30,52 0,56 Q30,52 46,72 Q24,66 0,68 Q-24,66 -46,72Z','#241a18',5);
 if(sc) s+=boca(0,104,1.08,.95+.05*Math.sin(t*50),.35);
 else if(f=='comer') s+=P('M-30,88 Q0,'+(80+8*Math.sin(t*18))+' 30,88 Q0,'+(104+8*Math.sin(t*18))+' -30,88Z','#c9705f',6)+EL(40,98,6,5,'#f0c98a',0)+EL(-34,104,5,5,'#f0c98a',0);
 else if(f=='dormir') s+=boca(4,88,.46,.25+.2*Math.sin(t*3),.7);
 else if(f=='tira') s+=R(-42,76,84,30,11,'#fff',7)+LN('M-14,76 V106 M14,76 V106 M-42,91 H42',5);
 else s+=P('M-38,84 Q0,92 38,82 Q0,116 -38,84Z','#c9705f',6);
 // nariz
 s+=P('M-24,40 C-28,24 -12,22 -8,-6 Q0,-12 8,-6 C12,22 28,24 24,40 Q12,54 0,48 Q-12,54 -24,40Z',som,0,'opacity=".45"')+LN('M-27,36 Q-24,52 -9,47 Q0,54 9,47 Q24,52 27,36',6);
 return s;}
function tio(o){const piel=PT;const {aL='M-120,-90 Q-210,-20 -170,70',aR='M120,-90 Q210,-20 170,70',lL='M-65,150 Q-80,240 -70,340',lR='M65,150 Q80,240 70,340',hL=[-170,70],hR=[170,70],fL=[-70,345],fR=[70,345],cara='feliz',hx=0,hy=-262,hr=0,t=0}=o;let s=o.atras||'';
 const pie=(p,q)=>EL(p[0]+q*16,p[1]+12,54,24,piel)+LN(`M${p[0]-36+q*16},${p[1]+36} L${p[0]+52+q*16},${p[1]+36}`,16,'#22242f')+LN(`M${p[0]-10+q*16},${p[1]+30} Q${p[0]+q*20},${p[1]-14} ${p[0]+20+q*16},${p[1]+30}`,9,'#22242f');
 const tramo=(d,w,c,a,b)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" pathLength="100" stroke-dasharray="0 ${a} ${b-a} 200"/>`;
 const brazo=(d,tat)=>limb(d,48,piel)+(tat?tramo(d,48,'#17141b',40,52)+tramo(d,20,'#3a3f52',58,61)+tramo(d,14,'#3a3f52',64,66)+tramo(d,18,'#3a3f52',69,71):'')+(()=>{const p=d.match(/M(-?[\d.]+),(-?[\d.]+)/);return EL(+p[1],+p[2],42,42,K,0)+tramo(d,84,K,0,41)+EL(+p[1],+p[2],34.5,34.5,'#fbfbff',0)+tramo(d,69,'#fbfbff',0,38);})();
 s+=limb(lL,52,piel)+limb(lR,52,piel)+pie(fL,o.pL||-1)+pie(fR,o.pR||1);
 s+=P('M-116,84 L116,84 L124,214 L16,218 L0,176 L-16,218 L-124,214Z','#33415e')+LN('M0,100 V170 M-108,190 H-24 M24,190 H108',5,'#1f2a40');
 s+=P('M-46,-150 V-200 H46 V-150Z',piel);
 const rem='M-112,-146 C-140,-100 -120,0 -118,112 Q0,136 118,112 C120,0 140,-100 112,-146 Q80,-162 52,-164 Q0,-92 -52,-164 Q-80,-162 -112,-146Z';
 s+=P('M-52,-168 Q0,-92 52,-168Z',piel,0)+P(rem,'#fbfbff')+P('M70,-158 C100,-100 96,20 88,124 L118,112 C120,0 140,-100 112,-146Z','#d5d8ea',0)+LN('M-52,-164 Q0,-92 52,-164',12)+LN('M-60,-160 Q0,-80 60,-160',4,'#b9bdd2')+LN('M-60,60 Q-20,76 10,66 M-70,90 Q-40,100 -14,96',5,'#c3c7da')+P(rem,'none')+
  LN('M-20,-142 v10 M-12,-142 v10 M-4,-141 v10 M4,-141 v10 M12,-142 v10 M20,-142 v10',4,'#2a2d3a');
 const mano=(p)=>EL(p[0],p[1],33,31,piel);
 s+=brazo(aL,1)+mano(hL);
 s+=G(tioCara(cara,{t,...(o.c||{})}),hx,hy-14,1,hr);
 s+=brazo(aR,0)+mano(hR)+(o.frente||'');
 return s;}

// ---------- ESCORPIÓN (mira a la derecha; ancho ~420)
function esc(o={}){const {t=0,v=8,cola=0,lentes=0,ojos='malo',zap=1}=o;const c='#c47a35',c2='#8a4d20',c3='#eaa85c';let s='';
 // cola
 let x=-130,y=-10,a=-150+cola*14,seg=[];for(let i=0;i<7;i++){seg.push([x,y,a]);a+=30+cola*6+5*Math.sin(t*5);x+=50*Math.cos(a/57.3);y+=50*Math.sin(a/57.3);}
 const pts=[];x=-140;y=-20;a=195;for(let i=0;i<7;i++){pts.push([x,y,44-i*3]);x+=50*Math.cos(a/57.3);y+=50*Math.sin(a/57.3);a+=26+cola*7+3*Math.sin(t*6);}
 const u=pts[6];s+=G(P('M-20,-30 C10,-50 46,-30 48,0 C70,14 84,40 70,66 C56,44 30,40 6,34 C-24,24 -34,-6 -20,-30Z','#3b2010'),u[0],u[1],1.05,a-26+20);
 for(let i=6;i>=0;i--)s+=EL(pts[i][0],pts[i][1],pts[i][2],pts[i][2]*.88,i%2?c:c3);
 // patas atrás/adelante
 for(let i=0;i<4;i++){const bx=-90+i*62,ph=t*v+i*1.6,l=Math.max(0,Math.sin(ph))*26,dx=Math.cos(ph)*18;
  const d=`M${bx},20 Q${bx-20+dx},${-14-l*.5} ${bx-8+dx},${96-l}`;s+=limb(d,14,c2);if(zap)s+=zapa(bx+2+dx,106-l,.66,v>1?Math.cos(ph)*-10:0,i,o.suelto,t+i);}
 s+=P('M-150,-4 C-150,-64 -40,-84 60,-72 C140,-66 176,-34 172,4 C168,44 60,60 -40,54 C-120,50 -150,34 -150,-4Z',c)+LN('M-90,-52 Q-70,0 -92,46 M-34,-66 Q-14,-4 -34,52 M24,-70 Q44,-6 24,52',7)+P('M-130,-20 C-110,-56 -10,-70 70,-62 C30,-52 -80,-44 -130,-20Z',c3,0);
 // pinzas
 const pz=(x,y,k,r)=>G(P('M-40,0 C-44,-44 10,-60 44,-44 C70,-32 84,-14 96,6 C70,-4 54,-4 40,4 C54,14 66,22 72,40 C40,44 -36,44 -40,0Z',c3),x,y,k,r);
 const w=Math.sin(t*9)*10;
 s+=limb('M130,30 Q200,70 226,16',24,c2)+pz(250,4,1.05,-28+w)+limb('M172,-22 Q200,-40 222,-58',24,c2)+pz(246,-76,.95,-42-w);
 // cara de Zapi
 const q=o.q||'feliz',mm=o.m||0,ab=q=='susto'?1.22:1,lx=o.lx===undefined?8:o.lx,ly=o.ly||0;
 s+=EL(56,2,24,15,'#ff8f6b',0,'opacity=".55"')+EL(188,4,18,14,'#ff8f6b',0,'opacity=".55"');
 s+=limb('M84,-50 V-84',16,c)+limb('M156,-48 V-80',16,c);
 s+=ojo(80,-104,46*ab,52*ab,lx,ly,q=='susto'?12:18,'#2fa84f',o.bl||q=='risa',c)+ojo(164,-100,44*ab,50*ab,lx,ly,q=='susto'?12:18,'#2fa84f',o.bl||q=='risa',c);
 s+=q=='triste'?LN('M44,-158 L104,-182 M142,-180 L202,-154',12):q=='pillo'?LN('M42,-178 L108,-160 M138,-158 L206,-172',12):LN(`M44,${-172-(ab-1)*90} Q76,${-190-(ab-1)*90} 108,${-172-(ab-1)*90} M138,${-170-(ab-1)*90} Q168,${-186-(ab-1)*90} 200,${-166-(ab-1)*90}`,12);
 s+=q=='triste'&&mm<.1?LN('M92,30 Q124,6 156,28',9):boca(124,8,.62,mm,.35)+(mm<.07?'':'');
 return s;}
function rayos(t,c1,c2,cx=540,cy=850){let s=R(-400,-400,1900,2800,0,c1,0);for(let i=0;i<18;i++){const a=i*20/57.3+t*.5,b=a+10/57.3;s+=P(`M${cx},${cy} L${cx+2400*Math.cos(a)},${cy+2400*Math.sin(a)} L${cx+2400*Math.cos(b)},${cy+2400*Math.sin(b)}Z`,c2,0);}return s;}

// ================= ELENCO DE LA FAMILIA (cuerpo entero; centro en la cintura; alto aprox. 760) =================
// o = {t, m (boca 0..1), r, e (ojos 1..1.3), lx, ly, bl, br, tilt, v (velocidad de caminata, 0 quieto), bI/bD (mano izq/der: [x,y] relativo)}
const pieZ=(x,y,c,r=0)=>G(P('M-34,-30 H12 C22,-14 56,-10 62,14 V26 H-40 C-44,4 -42,-20 -34,-30Z',c,7)+P('M-42,14 H64 V30 Q64,36 56,36 H-34 Q-42,36 -42,30Z','#fff',6),x,y,1,r);
const patas=(o,pant,zap,sep=52)=>{const p=(o.t||0)*(o.v||0);return [-1,1].map(q=>{const a=o.v?Math.sin(p+(q>0?3.14:0)):0,l=o.v?Math.max(0,Math.cos(p+(q>0?3.14:0)))*34:0,x=q*sep+a*40;return limb(`M${q*sep},90 Q${q*sep+a*10},180 ${x},${268-l}`,54,pant)+pieZ(x,296-l,zap,a*14)}).join('')};
const brazoM=(x0,y0,h,piel,manga)=>{const mx=(x0+h[0])/2+(x0<0?-26:26),my=(y0+h[1])/2+22;return limb(`M${x0},${y0} Q${mx},${my} ${h[0]},${h[1]}`,44,piel)+limb(`M${x0},${y0} Q${lerp(x0,mx,.5)},${lerp(y0,my,.5)} ${lerp(x0,mx,.62)},${lerp(y0,my,.72)}`,58,manga)+EL(h[0],h[1],32,30,piel)};
const balanceo=(o,q)=>o.v?[q*150+Math.sin((o.t||0)*o.v+(q>0?0:3.14))*50,60]:[q*158,70];
function joel(o={}){const hI=o.bI||balanceo(o,-1),hD=o.bD||balanceo(o,1);
 return patas(o,'#3b4a6b','#ff3b57')+P('M-118,-96 C-138,-20 -130,60 -124,116 Q0,140 124,116 C130,60 138,-20 118,-96 Q60,-122 0,-122 Q-60,-122 -118,-96Z','#2b2d36')+P('M70,-112 C108,-40 100,60 92,124 L124,116 C130,60 138,-20 118,-96Z','#1b1c23',0)+LN('M-46,-116 Q0,-76 46,-116',9)+
  brazoM(-112,-74,hI,PN,'#2b2d36')+brazoM(112,-74,hD,PN,'#2b2d36')+G(neneCabeza(o),0,-300,.98,o.tilt||0);}
function alicia(o={}){const hI=o.bI||balanceo(o,-1),hD=o.bD||balanceo(o,1),id='al'+(boca.n=(boca.n||0)+1);
 const busto=`<clipPath id="${id}"><rect x="-420" y="-420" width="840" height="650"/></clipPath><g clip-path="url(#${id})">${abuela({...o,tilt:o.tilt||0})}</g>`;
 return patas(o,'#5b6f9c','#b58cff',50)+P('M-130,-90 C-150,0 -136,80 -130,124 Q0,150 130,124 C136,80 150,0 130,-90Z','#fdfcf8')+[-80,-40,0,40,80].map(x=>LN(`M${x},-60 V128`,4,'#dcd9e0')).join('')+
  G(P('M-150,40 C-250,90 -262,250 -214,360 C-196,410 -210,450 -176,486 C-140,440 -112,380 -124,300 C-132,230 -128,160 -110,110Z','#d9a94e')+LN('M-168,110 C-220,200 -200,300 -174,430 M-140,130 C-172,220 -160,300 -150,380',7,'#b07f2f'),0,-262,.74)+G(busto,0,-262,.74)+brazoM(-128,-44,hI,PA,'#fdfcf8')+brazoM(128,-44,hD,PA,'#fdfcf8');}
// Tamaños relativos en una misma escena: Mache 1, Alicia .95, Joel .74 (es un nene: siempre más bajo).
// Mache = tio(o) (ya es de cuerpo entero): caras feliz, comer, dormir, angel, grito, tira.
const mache=o=>tio(o);
