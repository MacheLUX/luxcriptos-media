// ===== MOTOR DE VIDA: todo lo que un personaje hace sin que la toma lo tenga que pedir =====
// Se carga después de base.js y antes de LNN/esc.js. Lo que la toma pide manda; esto se suma encima.
// Para apagarlo en un personaje: {sinVida:1}. Para que no se mueva del lugar (algo dibujado encima): {quieto:1}.
let VFASE=0,POS={},POS1={},MUES=[],NQ={};
const ss=x=>{x=cl(x);return x*x*(3-2*x)};
// res: respiraciones por segundo · amp: cuánto se mueve quieto · nod: cabeceo al hablar · lad: ladeo · paso: ritmo del gesto · par: segundos entre parpadeos
// sal: saltito · ceja: levanta una sola ceja · mano: tamaño del gesto · est: gesto propio · bw/bh: ancho y apertura de boca
const PERS={
 joel:{res:.42,amp:1.3,nod:15,lad:5,paso:5.2,par:2.7,sal:12,ceja:9,mano:1.15,est:'salto',bw:1,bh:1.1},
 mia:{res:.38,amp:.9,nod:9,lad:4,paso:4.2,par:3.2,sal:3,ceja:12,mano:1,est:'senala',bw:1,bh:1},
 uma:{res:.3,amp:.25,nod:3,lad:1,paso:2,par:6.5,sal:0,ceja:14,mano:.3,est:'quieta',bw:.82,bh:.8},
 camilo:{res:.4,amp:1.2,nod:10,lad:5,paso:4.8,par:2.9,sal:9,ceja:4,mano:1,est:'salto',bw:1,bh:1},
 abiel:{res:.34,amp:.7,nod:7,lad:3,paso:3.4,par:3.4,sal:0,ceja:12,mano:.8,est:'senala',bw:.92,bh:.9},
 theo:{res:.5,amp:1.5,nod:9,lad:6,paso:4.5,par:2.3,sal:6,ceja:0,mano:.8,est:'salto',bw:.85,bh:1},
 alicia:{res:.27,amp:1.1,nod:8,lad:7,paso:3.1,par:3.6,sal:0,ceja:6,mano:1,est:'onda',bw:1,bh:1},
 oscar:{res:.23,amp:.6,nod:6,lad:2.5,paso:2.2,par:4.6,sal:0,ceja:10,mano:.7,est:'encoge',bw:.95,bh:.85},
 mache:{res:.36,amp:1.3,nod:14,lad:6,paso:4.6,par:3,sal:8,ceja:14,mano:1.3,est:'salto',bw:1.08,bh:1.12},
 sergy:{res:.25,amp:.7,nod:7,lad:4,paso:2.4,par:4.2,sal:0,ceja:7,mano:.8,est:'encoge',bw:.95,bh:.9},
 belen:{res:.36,amp:1.1,nod:12,lad:5,paso:4.4,par:2.8,sal:7,ceja:6,mano:1.15,est:'salto',bw:1.08,bh:1.05},
 brisa:{res:.33,amp:1.3,nod:9,lad:8,paso:3.8,par:2.6,sal:3,ceja:10,mano:1,est:'onda',bw:1.1,bh:1},
 pifi:{res:.35,amp:1.2,nod:10,lad:8,paso:4.6,par:2.4,sal:3,ceja:12,mano:1.1,est:'onda',bw:1.05,bh:1},
 ale:{res:.28,amp:1,nod:8,lad:6,paso:2.8,par:4,sal:0,ceja:10,mano:.8,est:'onda',bw:.95,bh:.9},
 diego:{res:.32,amp:.5,nod:13,lad:2,paso:4,par:4.4,sal:0,ceja:12,mano:1.1,est:'corta',bw:1,bh:1.05},
 rocio:{res:.24,amp:.9,nod:6,lad:6,paso:2,par:3.8,sal:0,ceja:4,mano:.9,est:'onda',bw:.95,bh:.9}};
const semilla=q=>{let h=7;for(const c of q)h=(h*31+c.charCodeAt(0))%997;return h/97};
// caída del párpado, 0 abierto .. 1 cerrado. Cada uno parpadea a su ritmo, a veces dos seguidas
function parpadea(T,q,par){const s=semilla(q),u=T+s*3.1,n=Math.floor(u/par),h=hash(n*3+Math.floor(s*50)),f=u-n*par-h*(par-.62),una=a=>a<0||a>.2?0:a<.07?ss(a/.07):a<.1?1:1-ss((a-.1)/.1);return Math.max(una(f),hash(n*7+Math.floor(s*31))>.78?una(f-.27):0)}
const enVO=(T,a,b)=>VO.find(v=>T>=v[0]-a&&T<v[1]+b);
// antes de dibujar: mira la toma un poco antes y un poco después, para suavizar los cambios bruscos de pose y saber dónde está cada uno
function vidaPaso(t){const i=Math.min(T0.filter(x=>t>=x).length-1,ORD.length-1),a=T0[i],b=T0[i+1]-.001;MUES=[];VFASE=1;
 for(const d of[-2,-1,0,1,2]){const tt=Math.max(a,Math.min(b,t+d/FPS));NQ={};POS1={};MUES.push({});boca.n=0;try{escena(tt,ENV[Math.min(ENV.length-1,Math.round(tt*FPS))])}catch(e){}if(d==0)POS=POS1}
 VFASE=0;NQ={};boca.n=0;}
const UMB={lx:3,ly:3,br:6,e:.1,tilt:5,r:.3};
function suaviza(o,key){const c=MUES.map(m=>m[key]);if(c.some(x=>!x))return o;let n=null;const prom=f=>(f(c[0])+2*f(c[1])+3*f(c[2])+2*f(c[3])+f(c[4]))/9;
 for(const p in UMB){const d=p=='e'?1:0,g=x=>x[p]===undefined?d:x[p];let j=0;for(let i=1;i<5;i++)j=Math.max(j,Math.abs(g(c[i])-g(c[i-1])));if(j>UMB[p]){n=n||{...o};n[p]=prom(g)}}
 for(const p of['bI','bD']){const bs=p=='bI'?-1:1,g=x=>x[p]||[bs*158,70];let j=0;for(let i=1;i<5;i++){const A=g(c[i]),B=g(c[i-1]);j=Math.max(j,Math.hypot(A[0]-B[0],A[1]-B[1]))}if(j>48){n=n||{...o};n[p]=[prom(x=>g(x)[0]),prom(x=>g(x)[1])]}}
 return n||o;}
function vida(q,o0,x){let o=o0;NQ[q]=(NQ[q]||0)+1;const key=q+NQ[q];
 if(VFASE){POS1[q]=x;MUES[MUES.length-1][key]=o;return null}
 LID=0;VISO=null;if(o.t===0||o.sinVida)return {...o,_:{dy:0,sy:1,rot:0}};
 o={...suaviza(o,key)};const T=AHORA,P_=PERS[q]||PERS.ale,s=semilla(q),fr=Math.min(ENV.length-1,Math.round(T*FPS)),dor=o.bl===1&&!M(q),c=o.quieto?0:dor?.35:1;
 const b=Math.sin(6.283*P_.res*T+s*5),lib=!o.bI&&!o.bD;let hx=0,hy=0,gx=0,gy=0,tilt=0,br=0,ba=0,dy=0,sy=1+.0075*b,rot=0,gI=[0,0],gD=[0,0];
 // 1. quieto pero vivo: respira, se acomoda, mira
 hy-=3.2*b;tilt+=P_.amp*(1.2*Math.sin(T*.9+s*7)+.8*Math.sin(T*1.7+s*3));hx+=P_.amp*3.4*Math.sin(T*.62+s*4);rot+=P_.amp*.55*Math.sin(T*.5+s*9);gI[1]+=3.5*Math.sin(6.283*P_.res*T+s*5-.6);gD[1]+=3.5*Math.sin(6.283*P_.res*T+s*5-.9);gI[0]-=2*b;gD[0]+=2*b;
 const sac=k=>{const u=T/1.45+s*2+k*5,n=Math.floor(u),w=ss((u-n)/.06);return lerp(hash(n+k*17+Math.floor(s*40)),hash(n+1+k*17+Math.floor(s*40)),w)-.5};let lx=o.lx||0,ly=o.ly||0;if(!dor){lx+=3.4*sac(1);ly+=2*sac(2)}
 // 2. habla: cabecea con los acentos, sube las cejas y mueve las manos a su manera; antes de arrancar toma impulso
 const v=enVO(T,.16,.32),mio=v&&v[3]==q,e=ENVS[fr]||0;
 if(mio&&!dor){const u=T-v[0],in_=ss((u+.1)/.25)*(1-ss((T-v[1])/.32)),w=u*P_.paso+s;
  hy+=-P_.nod*e*in_+(P_.est=='corta'?P_.nod*1.1*e*in_:0);tilt+=P_.lad*Math.sin(w*.8)*(.35+.8*e)*in_;br+=9*e*in_;ba+=P_.ceja*Math.max(0,Math.sin(w*.55+1))*in_;hx+=4*Math.sin(w*.6)*in_;
  if(u<0)sy-=.02*Math.sin((u+.16)/.16*3.14);else sy+=.018*Math.exp(-u*7)*Math.cos(u*16)+.006*e;dy-=P_.sal*e*Math.abs(Math.sin(w))*in_;
  const A=P_.mano*in_*(lib?1:.42),k=.5+.8*e;
  if(P_.est=='salto'){gI[0]-=24*A;gD[0]+=24*A;gI[1]-=(lib?120:26)*A*k*(.75+.25*Math.sin(w*1.3));gD[1]-=(lib?120:26)*A*k*(.75-.25*Math.sin(w*1.3+.6))}
  if(P_.est=='senala'){gD[1]-=(lib?170:34)*A+30*e*A*Math.sin(w*1.6);gD[0]-=(lib?20:0)*A;if(lib){gI[0]+=62*A;gI[1]+=16*A}}
  if(P_.est=='onda'){gD[1]-=(lib?120:16)*A-30*A*Math.sin(w);gD[0]+=30*A*Math.cos(w);gI[1]-=(lib?46:10)*A+18*A*Math.sin(w+2)}
  if(P_.est=='corta'){const g=Math.pow(Math.abs(Math.sin(w*.9)),2);gD[1]-=(lib?150:40)*A*g;gD[0]-=(lib?10:0)*A;gI[0]+=(lib?40:0)*A}
  if(P_.est=='encoge'){const g=ss(Math.sin(cl(u/Math.max(.5,v[1]-v[0]))*3.14)*1.3);gI[0]-=(lib?52:16)*A*g;gD[0]+=(lib?52:16)*A*g;gI[1]-=(lib?74:22)*A*g;gD[1]-=(lib?74:22)*A*g;hy+=7*A*g}
 }
 // 3. escucha: se da vuelta hacia el que habla y reacciona al final
 else if(v&&!dor&&POS[v[3]]!==undefined&&Math.abs(POS[v[3]]-x)>40){const d=Math.sign(POS[v[3]]-x),k=ss((T-v[0]-.1-.18*hash(Math.floor(s*90)))/.24)*(1-ss((T-v[1]-.05)/.27))*(q=='uma'?.6:1);
  if(!o.lx){lx+=d*9*k;}else gx-=0;tilt+=d*2.2*k*P_.amp;gx+=(o.lx?0:d*9*k);br+=5*k*ss((T-v[1]+.25)/.2);hy+=4*k*Math.max(0,Math.sin((T-v[1]+.1)*14))*(T>v[1]-.1?1:0)}
 gx+=cl(o.lx||0,-12,12)*1.15;gy+=cl(ly,-10,10)*.7; // la cara acompaña a la mirada
 if(o.v){tilt*=.5;rot=0;dy-=7*Math.abs(Math.sin((o.t||0)*o.v))}
 if(!o.bl&&(o.e||1)<1.34)LID=parpadea(T,q,P_.par);
 // 4. boca según el sonido
 const va=enVO(T,.04,.06),V=VIS[fr];let m=o.m||0;
 if(va&&va[3]==q&&V&&(m<=ENVm+.001||m<.36)&&!o.bocaLibre){const h=V[1]*P_.bh;VISO=[V[0]*P_.bw,h,V[2],V[3],V[4],V[5]];m=Math.max(.08,h)}
 const hI=o.bI||balanceo(o,-1),hD=o.bD||balanceo(o,1);
 return {...o,m,lx,ly,br:(o.br||0)+br*(dor?0:1),ba:(o.ba||0)+ba,tilt:(o.tilt||0)+tilt*c,hx:(o.hx||0)+hx*c,hy:(o.hy||0)+hy*c,gx:cl(gx,-15,15)*c,gy:cl(gy,-8,8)*c,bI:lib&&o.v?undefined:[hI[0]+gI[0],hI[1]+gI[1]],bD:lib&&o.v||(!o.bD&&(q=='oscar'||q=='sergy')&&!(mio&&lib))?undefined:[hD[0]+gD[0],hD[1]+gD[1]],_:{dy:dy*c,sy:c?1+(sy-1)*(dor?.6:1):1,rot:rot*c}};}
// apoya los pies en y; k = tamaño general. o.sobre: dibujo pegado a la cabeza (gorro, lentes, pintura), con el centro de la cabeza en 0,0
function pj(q,o0,x,y,k,r=0,f=1){const kk=k*ESC[q],o=vida(q,o0,x);if(!o)return'';let s;const V=o._,Y=q=='mache'?380:326,cab=622-Y;
 if(q=='mache'){const t=o.t||0,v=o.v||0,a=v?Math.sin(t*v)*60:0,b=v?-a:0,up=o0.bI&&o.bI&&o.bI[1]<-100&&!(o.bI[1]>-60),br=(h,g)=>h?{['a'+(g<0?'L':'R')]:`M${g*120},-90 Q${(g*120+h[0]*1.06)/2+g*34},${(-90+h[1]-54)/2+34} ${h[0]*1.06},${h[1]-54}`,['h'+(g<0?'L':'R')]:[h[0]*1.06,h[1]-54]}:{};
  s=tio({t,cara:o.cara||'feliz',hx:(o.hx||0),hy:-262+(o.hy||0),hr:o.tilt||0,c:{lx:o.lx||0,ly:o.ly||0,m:o.m||0,br:o.br||0,ba:o.ba||0,bl:o.bl||0,e:o.e||1,gx:o.gx||0,gy:o.gy||0},lL:`M-65,150 Q${-80+a*.4},240 ${-70+a},${340-Math.max(0,a)*.5}`,fL:[-70+a,345-Math.max(0,a)*.5],lR:`M65,150 Q${80+b*.4},240 ${70+b},${340-Math.max(0,b)*.5}`,fR:[70+b,345-Math.max(0,b)*.5],
   ...(up?{aL:`M-120,-90 Q-270,-110 -240,${-260+o.bI[1]+160}`,hL:[-240,-275+o.bI[1]+160],aR:`M120,-90 Q270,-110 240,${-260+(o.bD||o.bI)[1]+160}`,hR:[240,-275+(o.bD||o.bI)[1]+160]}:{...br(o.bI,-1),...br(o.bD,1)}),...(o.x||{})})}
 else s=FN[q](o);
 { // objetos en la mano: o.enI / o.enD se dibujan con el centro en la mano y la siguen
  const h=(b,g)=>{const z=b||[g*142,84];return q!='mache'?z:o0.bI&&o.bI[1]<-100?[g*240,-275+z[1]+160]:[z[0]*1.06,z[1]-54]};
  for(const [e,b,g] of[[o.enI,o.bI,-1],[o.enD,o.bD,1]])if(e){const z=h(b,g);s+=G(e,z[0],z[1])}}
 LID=0;VISO=null;if(o.sobre)s+=`<g transform="translate(${o.hx||0} ${-cab+(o.hy||0)}) rotate(${o.tilt||0})">${o.sobre}</g>`;
 return `<g transform="translate(${x} ${y-Y*kk}) rotate(${r}) scale(${kk*f} ${kk})"><g transform="translate(0 ${Y+V.dy}) rotate(${V.rot}) scale(${1-(V.sy-1)*.5} ${V.sy}) translate(0 ${-Y})">${s}</g></g>`;}
// pasa un dibujo hecho en coordenadas de la pantalla a la cabeza de un personaje (para usar en o.sobre)
const enCab=(q,x,y,k,s)=>{const kk=k*ESC[q];return `<g transform="scale(${1/kk}) translate(${-x} ${-(y-622*kk)})">${s}</g>`};
// el gallo mueve la cabeza a golpecitos, como los gallos de verdad; la perra respira y menea
function vidaM(q,o){if(VFASE||o.t===0||o.sinVida)return o;const T=AHORA,u=T*(q=='claudio'?2.1:.8),n=Math.floor(u),w=ss((u-n)/(q=='claudio'?.16:.7)),g=j=>lerp(hash(n+j),hash(n+1+j),w)-.5,b=Math.sin(T*3+1);
 return {...o,tilt:(o.tilt===undefined&&q=='laisa'?-4:o.tilt||0)+g(3)*(q=='claudio'?7:9)+b*.6,lx:(o.lx===undefined?4:o.lx)+g(9)*4,ala:(o.ala||0)+b*1.5}}
const conLid=(q,o,f)=>{const a=LID,v=VISO;VISO=null;LID=!VFASE&&o.t!==0&&!o.bl&&(o.e||1)<1.34?parpadea(AHORA,q,q=='claudio'?3.1:2.6):0;const s=f(vidaM(q,o));LID=a;VISO=v;return s};
function claudio(o={}){return conLid('claudio',o,claudio0)}
function laisa(o={}){return conLid('laisa',o,laisa0)}
// ojo con el párpado a medio bajar
function ojoP(x,y,rx,ry,lx,ly,pu,c,k,piel){if(k>.8)return EL(x,y,rx+4,ry+4,piel,0)+LN(`M${x-rx},${y+ry*.3} Q${x},${y+ry*.85} ${x+rx},${y+ry*.3}`,9);boca.n=(boca.n||0)+1;const id='pp'+boca.n,Y=y-ry+2*ry*k;return EL(x,y,rx,ry,'#fff',0)+`<clipPath id="${id}"><ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}"/></clipPath><g clip-path="url(#${id})">`+EL(x+lx,y+ly,pu*1.7,pu*1.8,c,5)+EL(x+lx,y+ly,pu,pu*1.1,K,0)+EL(x+lx-pu*.6,y+ly-pu*.7,pu*.45,pu*.45,'#fff',0)+P(`M${x-rx-8},${y-ry-8} H${x+rx+8} V${Y} Q${x},${Y+ry*.28} ${x-rx-8},${Y}Z`,piel,8)+`</g>`+EL(x,y,rx,ry,'none',8)}
// boca por sonido: V=[ancho, apertura, redondez, dientes de arriba, dientes de abajo, lengua]
function bocaV(x,y,s,V,op){const [w0,h,r,ds,di,le]=V,w=w0*s;
 if(h<.075)return P(`M${x-w},${y+3*s} Q${x-w*.45},${y-7*s} ${x},${y-1*s} Q${x+w*.45},${y-7*s} ${x+w},${y+3*s} Q${x},${y+15*s} ${x-w},${y+3*s}Z`,'#b9545c',7);
 const H=112*h*s,yt=H*lerp(.2,.42,r),yb=H*lerp(.8,.58,r),yc=y+4*s,a=lerp(.62,.78,r),b=lerp(.98,.8,r),d=`M${x-w},${yc} C${x-w*a},${yc-yt*1.33} ${x+w*a},${yc-yt*1.33} ${x+w},${yc} C${x+w*b},${yc+yb*1.33} ${x-w*b},${yc+yb*1.33} ${x-w},${yc}Z`;boca.n=(boca.n||0)+1;const id='b'+boca.n,tw=w*.36,y0=yc-yt,ly=lerp(yc+yb*1.02,yc-yt*.1,le);
 return `<clipPath id="${id}"><path d="${d}"/></clipPath>`+P(d,'#6b1020',0)+`<g clip-path="url(#${id})">`+EL(x,ly,w*lerp(.74,.5,le),Math.max(10*s,H*lerp(.4,.34,le)),'#ff6f7d',0)+
  (di>.05?R(x-w,yc+yb-H*di,w*2,H,6,'#fff',5):'')+(ds>.03?(op.gap?R(x-tw*2.4,y0-20*s,tw*1.95,H*ds+20*s,8,'#fff',5)+R(x+tw*.45,y0-20*s,tw*1.95,H*ds+20*s,8,'#fff',5):R(x-w,y0-20*s,w*2,H*ds+20*s,6,'#fff',5)):'')+`</g>`+P(d,'none',8)+(r>.6?LN(`M${x-w*.5},${yc+yb+13*s} Q${x},${yc+yb+19*s} ${x+w*.5},${yc+yb+13*s}`,5,'rgba(120,50,40,.55)'):'')}
