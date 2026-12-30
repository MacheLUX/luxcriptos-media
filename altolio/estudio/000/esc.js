function chori(x,y,r=0,k=1){return G(P('M-110,10 Q-120,-46 0,-50 Q120,-46 110,10Z','#e6a950')+P('M-128,16 Q-134,-14 -100,-14 H100 Q134,-14 128,16 Q120,34 0,34 Q-120,34 -128,16Z','#b5432a')+LN('M-90,4 q22,20 44,0 t44,0 t44,0 t44,0',11,'#6cc04a')+P('M-112,24 Q0,40 112,24 Q112,66 0,68 Q-112,66 -112,24Z','#f0bb66'),x,y,k,r);}
function cocina(t){let s=R(-300,-300,1700,2600,0,'#ffe3a8',0);for(let y=0;y<8;y++)for(let x=-2;x<10;x++)s+=R(x*150+(y%2)*75-60,560+y*110,144,104,6,(x+y)%5==0?'#8fd0b8':'#fff4d6',0);
 s+=R(90,90,360,400,10,'#fff')+R(120,120,300,340,4,'#9be0ff')+EL(330,200,46,46,'#ffd23f',0)+P('M120,400 Q200,330 290,400 T420,380 V460 H120Z','#6cc04a',0)+LN('M270,120 V460 M120,290 H420',12)+P('M80,80 H460 Q450,170 400,190 Q360,120 270,110 Q180,120 140,190 Q90,170 80,80Z','#ff6f6f')+
 R(640,110,330,34,6,'#a4602e')+R(670,10,70,100,14,'#e23b43')+T('YERBA',705,74,24,'#fff')+R(760,24,70,86,14,'#58b368')+R(850,40,70,70,14,'#2f8fe0');
 s+=R(-300,1230,1700,46,0,'#8a4f28')+R(-300,1270,1700,1000,0,'#c0793f',0);
 s+=G(P('M-110,-20 H110 V90 Q110,120 80,120 H-80 Q-110,120 -110,90Z','#d94a4a')+R(-122,-40,244,28,14,'#b03030')+EL(0,-54,18,16,K,0),900,1130)+[0,1,2].map(i=>LN(`M${860+i*40},${1050-20*((t*1.2+i*.3)%1)*4} q14,-22 0,-44 q-14,-22 0,-44`,9,'rgba(255,255,255,.8)')).join('');
 return s;}
// ---------- COMIDA
const empa=(x,y,k=1,r=0)=>G(P('M-60,20 C-60,-50 60,-50 60,20Z','#e9b45c',8)+LN('M-52,18 q8,-14 16,0 q8,-14 16,0 q8,-14 16,0 q8,-14 16,0 q8,-14 16,0 q8,-14 16,0',6,'#b97a2c'),x,y,k,r);
const pizza=(x,y,k=1)=>G(EL(0,0,130,36,'#d99a4a')+EL(0,-8,112,26,'#ffd35c',6)+[[-60,-10],[-10,-18],[46,-8],[10,0],[-30,4]].map(p=>EL(p[0],p[1],17,8,'#e23b43',4)).join('')+[[-34,-20],[70,-14]].map(p=>EL(p[0],p[1],9,5,'#4aa84a',3)).join(''),x,y,k);
const mila=(x,y,k=1,n=5)=>G([...Array(n)].map((_,i)=>P(`M${-86+rnd(i)*14},${-i*24} C-90,${-30-i*24} 80,${-34-i*24} ${88-rnd(i+4)*14},${-6-i*24} C94,${20-i*24} -80,${26-i*24} ${-86+rnd(i)*14},${-i*24}Z`,i%2?'#d9913d':'#c97f30',7)).join('')+LN('M-94,24 H94 Q80,44 0,44 Q-80,44 -94,24',8)+P('M-104,18 H104 Q84,46 0,46 Q-84,46 -104,18Z','#fff',7),x,y,k);
const fideos=(x,y,k=1)=>G(EL(0,-26,92,54,'#ffd98a')+LN('M-70,-34 q20,-26 40,0 t40,0 t40,0 M-60,-14 q20,-22 40,0 t40,0 t40,0 M-40,-54 q20,-20 40,0 t40,0',6,'#d9a540')+P('M-46,-52 C-40,-88 40,-88 46,-52 C30,-36 -30,-36 -46,-52Z','#d8392f',6)+EL(-14,-72,18,16,'#8a4a26',5)+EL(18,-70,18,16,'#8a4a26',5)+P('M-116,-10 H116 Q104,62 0,64 Q-104,62 -116,-10Z','#3aa7ff'),x,y,k);
const torta=(x,y,k=1)=>G(R(-96,-40,192,80,14,'#ffb3d1')+R(-70,-104,140,70,14,'#fff')+LN('M-96,-14 q16,26 32,0 t32,0 t32,0 t32,0 t32,0 t32,0',8,'#fff')+EL(0,-120,16,16,'#e23b43',6)+[-46,46].map(q=>EL(q,-112,12,12,'#e23b43',5)).join(''),x,y,k);
const olla=(x,y,k,t)=>G(P('M-120,-20 H120 V90 Q120,126 84,126 H-84 Q-120,126 -120,90Z','#d94a4a')+R(-134,-42,268,30,14,'#b03030')+LN('M-134,20 h-26 M134,20 h26',18)+[0,1,2].map(i=>{const a=(t*1.4+i/3)%1;return `<g opacity="${1-a}">`+EL(-50+i*50+Math.sin(t*4+i)*10,-70-a*130,24+a*20,20+a*16,'#fff',5)+`</g>`}).join(''),x,y,k);
const PILA=[[0,0,1],[230,0,2],[-230,0,3],[118,-96,0],[-118,-100,4],[0,-190,3],[190,-190,0],[-190,-200,1],[70,-292,2],[-90,-296,0],[0,-380,4]];
const plato=(i,x,y,k,t)=>[()=>G(empa(-40,10)+empa(44,12)+empa(0,-34),x,y,k),()=>pizza(x,y,k),()=>mila(x,y,k),()=>fideos(x,y-20*k,k),()=>torta(x,y,k)][i%5]();
// ---------- PATIO DE LOS ABUELOS (inventado)
function patio(t,o={}){const h=o.h||900;let s=`<defs><linearGradient id="cp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#58c4ff"/><stop offset="1" stop-color="#dff6ff"/></linearGradient></defs>`+R(-400,-400,1900,h+500,0,'url(#cp)',0)+EL(930,190,90,90,'#ffd83f')+LN('M905,180 v9 M955,180 v9 M905,212 Q930,236 955,212',8);
 [[260,170],[700,330]].forEach((p,i)=>{const x=p[0]+t*12*(i+1);s+=P(`M${x-120},${p[1]} q0,-60 60,-54 q30,-60 90,-26 q70,-20 74,40 q50,6 34,46 h-240 q-40,-2 -18,-6Z`,'#fff',7)});
 // cerco y casa
 for(let i=-3;i<16;i++)s+=P(`M${i*90},${h+30} V${h-190} l36,-34 36,34 V${h+30}Z`,i%2?'#f0c27a':'#e8b566',7);
 s+=R(-60,h-470,500,500,0,'#ef8f6a')+[...Array(8)].map((_,y)=>LN(`M-60,${h-420+y*58} H440`,4,'#d97550')+[0,1,2,3,4].map(x=>LN(`M${-10+x*105+(y%2)*52},${h-420+y*58} v58`,4,'#d97550')).join('')).join('')+P(`M-110,${h-460} L190,${h-640} L490,${h-460}Z`,'#8a3f3a')+R(60,h-360,170,150,8,'#bfeaff')+LN(`M145,${h-360} v150 M60,${h-285} h170`,9)+R(276,h-250,130,280,8,'#4aa0a8')+EL(380,h-104,9,9,'#ffd83f',5)+R(40,h-210,210,24,8,'#fff',7)+[70,120,170,220].map((x,i)=>flor(x,h-232,.62,['#ff6f91','#ffd83f','#b58cff','#fff'][i])).join('');
 s+=R(-400,h,1900,1500,0,'#7ee05e',0)+LN(`M-400,${h} H1500`,8);
 for(let i=0;i<34;i++){const x=rnd(i)*1300-100,y=h+50+rnd(i+90)*900;s+=LN(`M${x-12},${y} l-6,-26 M${x},${y} l2,-34 M${x+12},${y} l10,-24`,6,'#58bf45')}
 return s;}
const sus=(t,i=0)=>({e:1.25+.05*Math.sin(t*20+i),br:26,m:.7+.25*Math.sin(t*22+i*2),r:.5});
const QUIEN=['joel','mia','camilo','uma','abiel','ale','pifi','brisa','belen','sergy','alicia','oscar','mache'];
const FN={joel,mia,camilo,uma,abiel,ale,pifi,brisa,belen,sergy,alicia,oscar,diego,rocio,theo};
const ESC={joel:.74,mia:.74,camilo:.7,uma:.78,abiel:.76,ale:1,pifi:.9,brisa:.94,belen:.95,sergy:1.02,alicia:.95,oscar:1,mache:1,diego:1.03,rocio:.94,theo:.62};
// versión simple para los cortos viejos; largo/vida.js la reemplaza cuando está cargado
// apoya los pies en y; k = tamaño general
function pj(q,o,x,y,k,r=0,f=1){const kk=k*ESC[q];if(q=='mache'){const t=o.t||0,v=o.v||0,a=v?Math.sin(t*v)*60:0,b=v?-a:0,up=o.bI&&o.bI[1]<-100;
  return `<g transform="translate(${x} ${y-380*kk}) rotate(${r}) scale(${kk*f} ${kk})">`+tio({t,cara:o.cara||'feliz',c:{lx:o.lx||0},lL:`M-65,150 Q${-80+a*.4},240 ${-70+a},${340-Math.max(0,a)*.5}`,fL:[-70+a,345-Math.max(0,a)*.5],lR:`M65,150 Q${80+b*.4},240 ${70+b},${340-Math.max(0,b)*.5}`,fR:[70+b,345-Math.max(0,b)*.5],...(up?{aL:'M-120,-90 Q-270,-110 -240,-260',hL:[-240,-275],aR:'M120,-90 Q270,-110 240,-260',hR:[240,-275]}:{}),...(o.x||{})})+`</g>`;}
 return `<g transform="translate(${x} ${y-326*kk}) rotate(${r}) scale(${kk*f} ${kk})">`+FN[q](o)+`</g>`;}
const loros=(t,x,y,k,o={})=>[pepe,lulu,morita].map((f,i)=>{const h=o.salto?Math.abs(Math.sin(t*9+i))*30:0;return G(f({t:t+i*.3,m:o.m!==undefined&&(i==0||o.coro)?o.m*(1-.2*i):0,vuelo:o.vuelo?1:0,e:o.e||1,br:o.br||0,tilt:Math.sin(t*5+i)*7}),x+i*300*k,y-296*k-h,k)}).join('');
const LINEA=(t)=>[...Array(12)].map((_,i)=>{const y=140+i*125+rnd(i)*60,x=1300-((t*(2600+rnd(i)*900)+rnd(i+9)*1700)%2300);return LN(`M${x},${y} h${220+rnd(i+2)*200}`,12,'rgba(255,255,255,.75)')}).join('');
function mesaTodos(t,o={}){let s='';const at=['oscar','alicia','sergy','belen','mache','ale','pifi','brisa'],ad=['joel','mia','uma','abiel','camilo'];
 const ex=(q,i)=>o.susto?{...sus(t,i),cara:'grito',lx:6}:{m:o.habla==q?o.m:(o.feliz&&(i*7+Math.floor(t*4))%5==0?.45:0),bl:((t+i*.37)%2.8)<.11,tilt:Math.sin(t*3+i)*3,cara:o.habla==q&&o.m>.3?'feliz':'feliz'};
 at.forEach((q,i)=>s+=pj(q,{t,...ex(q,i)},96+i*127,1090+(i%2)*26-(o.susto?Math.abs(Math.sin(t*20+i))*14:0),.52));
 ad.forEach((q,i)=>s+=pj(q,{t,...ex(q,i+8)},150+i*196,1262-(o.susto?Math.abs(Math.sin(t*22+i))*16:0),.60));
 return s;}
const mesa=(y,t,q=1)=>P(`M-60,${y} H1140 L1200,${y+150} H-120Z`,'#fff')+[...Array(9)].map((_,i)=>P(`M${-40+i*140},${y} h70 l${(i-4)*7},150 h-82Z`,'#ff6f6f',0,'opacity=".85"')).join('')+LN(`M-60,${y} H1140 M-120,${y+150} H1200`,9)+[...Array(12)].map((_,i)=>P(`M${-110+i*112},${y+150} q56,70 112,0Z`,i%2?'#ff6f6f':'#fff',7)).join('')+(q?[[70,40,1],[250,46,0],[440,52,3],[640,46,2],[830,44,1],[1010,42,4]].map(p=>plato(p[2],p[0],y+p[1],.72,t)).join(''):'');
const copa=(x,y,k,c)=>G(EL(-150,10,150,110,c)+EL(150,10,150,110,c)+EL(0,30,170,110,c)+EL(-60,-10,40,20,'rgba(255,255,255,.3)',0),x,y,k);
function escena(t,m){const S=T0,n=S.filter(x=>t>=x).length-1,q=t-S[n],L=S[n+1]-S[n],bl=(t%2.6)<.11,z=eo(cl(q/L));
 if(n==0)return cocina(t)+pj('joel',{t,m,bl,e:1.12,br:12,ly:-6,tilt:-4+m*4,bI:[-60,56],bD:[60,56]},540,1560,2.0+.12*z);
 if(n==1){const a=q<L*.36;return (a?rayos(t*3,'#ff5d73','#ff7f8f',540,820)+pj('alicia',{t,m,e:1.32,br:34,susto:1,bI:[-240,-220],bD:[240,-220]},540+Math.sin(t*70)*7,1650,2.1):cocina(t)+pj('alicia',{t,m,e:1.12,br:16,tilt:Math.sin(t*6)*5,bI:[-120,-10],bD:[230,-190]},480,1600,1.75)+olla(880,1500,1,t))}
 if(n==2)return patio(t,{h:1180})+LN('M-40,1100 H1120',30)+LN('M-40,1100 H1120',16,'#a4602e')+loros(t,210,1092,1.08,{m,coro:1,salto:1,vuelo:1,e:1.15,br:12});
 if(n==3||n==4){const k=n==3?Math.min(11,Math.ceil(eo(cl(q/(L*.75)))*11)):11;let s=cocina(t)+pj('oscar',{t,m:n==3?m:0,bl,br:-10,lx:n==3?10:10,tilt:n==3?-3:3,bI:[-60,30],bD:[70,30]},220,1600,1.42)+pj('alicia',{t,m:n==4?m:0,e:1.1,br:14,lx:-6,bI:[-230,-190],bD:[230,-200],tilt:Math.sin(t*6)*5},850,1600,1.34);
  s+=R(180,1370,720,60,16,'#a4602e')+R(230,1430,50,260,6,'#8a4f28')+R(800,1430,50,260,6,'#8a4f28');for(let i=0;i<k;i++){const p=PILA[i];s+=plato(p[2],540+p[0]*.86,1330+p[1]*1.06+(i==k-1&&n==3?-20*Math.abs(Math.sin(q*12)):0)+Math.sin(t*3+i)*2,.86,t)}return s;}
 if(n==5){let s=patio(t,{h:880});const fila=[['mache',0,1130],['sergy',190,1110],['belen',400,1140],['ale',-210,1120],['brisa',-420,1140],['pifi',-600,1110]],f2=[['camilo',420,1500],['mia',150,1530],['joel',-110,1500],['uma',-360,1530],['abiel',-600,1500]];const d=lerp(-300,900,q/L);
  fila.forEach((p,i)=>s+=pj(p[0],{t:t+i*.2,v:18,e:1.1,m:.5+.3*Math.sin(t*10+i),bI:[-200,-150],bD:[200,-150]},p[1]+d,p[2]-Math.abs(Math.sin(t*16+i))*22,.78,5));
  s+=G(laisa({t,v:18,m:.6,e:1.15}),d+800,1160-Math.abs(Math.sin(t*14))*30,.62);
  f2.forEach((p,i)=>s+=pj(p[0],{t:t+i*.17,v:20,e:1.12,m:p[0]=='camilo'?m:.4+.3*Math.sin(t*11+i),bI:[-210,-150],bD:[210,-150]},p[1]+d,p[2]-Math.abs(Math.sin(t*18+i))*30,.98,6));return s+polvo(t,d-560,1500);}
 if(n==6)return patio(t,{h:760})+LN('M560,520 H1120',26)+LN('M560,520 H1120',12,'#a4602e')+loros(t,660,514,.52)+mesaTodos(t,{habla:'sergy',m,feliz:1})+mesa(1140,t)+G(laisa({t,m:.5,ly:-8,e:1.1}),500,1500,.66);
 if(n==7){const k=eo(cl(q/.5));return rayos(t*3,'#ffb01f','#ffd05c',540,900)+G(claudio({t,m:.4+.6*Math.abs(Math.sin(q*7)),e:1.1,ala:-26*Math.abs(Math.sin(t*18)),tilt:-12}),470,1060+(1-k)*900,2.0)+[0,1,2].map(i=>LN(`M${960+i*36},${420-i*30} q${40+i*10},${90+i*20} 0,${180+i*50}`,14,'#fff')).join('')}
 if(n==8)return patio(t,{h:900})+pj('sergy',{t,e:1.2,br:20,m:0,lx:-8},940,1430,.92)+pj('uma',{t,e:1.2,br:18,lx:-8},740,1560,1.0)+`<g transform="translate(400 1130) scale(1.55)">`+tio({t,cara:m>.12&&Math.sin(t*26)>0?'comer':'feliz',aL:'M-120,-90 Q-230,-20 -112,60',hL:[-108,62],aR:'M120,-90 Q230,-20 112,60',hR:[108,62],c:{lx:4}})+`</g>`+(q>L*.62?G(claudio({t,m:0,e:1.1,br:-10}),lerp(-420,30,eo(pr(q,L*.62,L*.85))),1300,.95):'');
 if(n==9){const w=(q*900);let s=patio(t,{h:860});s+=LINEA(t);const X=x=>x+lerp(120,520,q/L);const f1=['alicia','oscar','belen','sergy','ale','brisa','pifi'],f2=['joel','camilo','abiel','uma','mia'];
  s+=f1.map((p,i)=>pj(p,{t:t+i*.21,v:24,...sus(t,i),susto:p=='alicia'?1:0,bI:[-220,-190],bD:[220,-190]},X(40+i*150-60),1100-Math.abs(Math.sin(t*20+i))*26,.66,8)).join('');
  s+=pj('mache',{t,v:26,cara:'grito',bI:[0,-200]},X(860),1400-Math.abs(Math.sin(t*22))*34,.9,10);
  s+=f2.map((p,i)=>pj(p,{t:t+i*.17,v:26,...sus(t,i+3),...(p=='mia'?{m:Math.max(m,.3)}:{}),bI:[-230,-190],bD:[230,-190]},X(-20+i*178),1510-Math.abs(Math.sin(t*22+i))*32,.86,9)).join('');
  return s+G(claudio({t,v:28,m:.9,e:1.15,ala:-30*Math.abs(Math.sin(t*24)),tilt:14}),X(-330),1440-Math.abs(Math.sin(t*20))*50,.86);}
 if(n==10)return patio(t,{h:760})+LN('M560,520 H1120',26)+LN('M560,520 H1120',12,'#a4602e')+loros(t,660,514,.52,{salto:0})+G(laisa({t:t*.6,m:.35+.35*Math.abs(Math.sin(t*12)),bl:1}),230,1130,1.05)+`<g transform="translate(850 1090) scale(-1.12 1.12)">`+claudio({t,m:.25+.25*Math.sin(t*14),bl:q<1.2,lx:0,tilt:Math.sin(t*7)*5})+P('M86,-196 L230,-176 L150,-70Z','#fff',8)+LN('M110,-180 L206,-166 M126,-150 L186,-142',7,'#ff6f6f')+`</g>`+mesa(1210,t)+T('ÑAM ÑAM',540,1600,190,'#ffd83f',24,`transform="rotate(${-4+Math.sin(t*8)*3} 540 1600)"`);
 // arriba del árbol
 const hab={11:'oscar',12:'joel',13:'alicia'}[n],fx=n==11?1.0:1;let s=patio(t,{h:1500});
 s+=P('M430,1960 L470,900 H640 L690,1960Z','#8a4f28')+copa(540,470,2.4,'#38a65a')+copa(540,950,2.6,'#38a65a');
 const F=[[['ale',210],['sergy',430],['belen',650],['mache',870]],[['pifi',130],['oscar',400],['alicia',690],['brisa',950]],[['mia',110],['camilo',320],['joel',560],['uma',790],['abiel',990]]],Y=[700,1030,1360];
 F.forEach((f,j)=>{f.forEach((p,i)=>{const h=p[0]==hab,b=Math.sin(t*4+i+j)*4;s+=pj(p[0],{t,m:h?m:0,bl:((t+i*.4+j)%2.7)<.11,e:h?1.12:1,br:h?10:0,lx:h?0:(hab=='oscar'?0:4),ly:h?0:6,tilt:b*.6,cara:p[0]=='mache'?(n==11?'tira':'feliz'):undefined,...(n==13&&h?{bI:[-230,-210],bD:[230,-210],e:1.2}:{})},p[1],Y[j]+150+b,(j==2?.86:.72)*(h?1.14:1))});
  s+=[...Array(6)].map((_,i)=>EL(20+i*210,Y[j]+118+(i%2)*26,150,86,j%2?'#4cb354':'#5cc25a')+EL(-20+i*210,Y[j]+92+(i%2)*26,34,15,'rgba(255,255,255,.3)',0)).join('')});
 s+=loros(t,430,236,.35);
 s+=G(claudio({t,m:n==12?0:.2,e:1.05,lx:0,ly:-12,tilt:-14}),880,1700,.72)+G(laisa({t,m:.4,ly:-12,tilt:-12}),190,1740,.62);
 return s;
}
const COLS={joel:'#ffd83f',alicia:'#ffb3d1',pepe:'#b6ff9e',oscar:'#cfd8ff',camilo:'#9be8ff',sergy:'#fff',mache:'#fff',mia:'#ff9ad0','':'#ffd83f'};
function subt(t){const i=VO.findIndex(v=>t>=v[0]&&t<v[1]);if(i<0||!VO[i][2].length)return'';const v=VO[i],n=v[2].length,tot=v[2].reduce((a,b)=>a+b.length+4,0);let a=v[0],j=0;for(;j<n;j++){const d=(v[1]-v[0])*(v[2][j].length+4)/tot;if(t<a+d||j==n-1)break;a+=d}
 const s=v[2][j],z=Math.min(160,1500/s.length*1.42);return G(T(s,0,0,z,COLS[v[3]],30),540,1760,.75+.25*pop(cl((t-a)/.22)),v[3]==''?Math.sin(t*40)*2:0);}
function cuadro(t){boca.n=0;const m=ENV[Math.min(ENV.length-1,Math.round(t*FPS))];return `<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">${escena(t,m)}${subt(t)}</svg>`;}
