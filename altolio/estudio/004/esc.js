// LA REPOSERA (usa mundo(), cam(), la2(), pelota()… de 002). Escenario: el patio de siempre, frente al cerco, entre la soga y el gallinero.
Object.assign(COLT,{mache:'#ffffff'});
const MAD='#d08a45',MAD2='#a4602e',TA='#ff8a3d',TB='#fff6e0';
// ---- la reposera es un personaje: los dos tornillos son los ojos y la ranura es la expresión
const torn=(x,y,r,ex,l,t=0)=>{const a={angry:l*28,sad:-l*28,bored:0,wide:90+t*0,mira:l*8}[ex]??0,b=ex=='wide'?1.25:1;return EL(x,y,r*b,r*b,'#eef2f8',8)+(ex=='happy'?LN(`M${x-r*.55},${y+r*.25} Q${x},${y-r*.75} ${x+r*.55},${y+r*.25}`,9):ex=='bl'?LN(`M${x-r*.6},${y} H${x+r*.6}`,6):`<g transform="translate(${x} ${y}) rotate(${a})">`+R(-r*.68*b,-5.5,r*1.36*b,11,4,K,0)+`</g>`)+EL(x-r*.4,y-r*.5,r*.16,r*.12,'#fff',0);};
const palo=(p,q,w=26,c=MAD)=>limb(`M${p[0]},${p[1]} L${q[0]},${q[1]}`,w,c);
// plegada, de frente. pies en y
function repF(x,y,k,o={}){const {W=360,H=440,ex='bored',t=0,sag=0}=o,w=W/2;let s=palo([-w,0],[-w,-H],28,MAD2)+palo([w,0],[w,-H],28,MAD2);
 const c0=-H+22,c1=-46,B=`M${-w+16},${c0} H${w-16} L${w-24},${c1} Q0,${c1+30+sag} ${-w+24},${c1}Z`,id='rf'+(boca.n=(boca.n||0)+1);
 s+=palo([-w,-40],[w,-40],20,MAD2)+`<clipPath id="${id}"><path d="${B}"/></clipPath>`+P(B,TB,0)+`<g clip-path="url(#${id})">`+[0,1,2,3].map(i=>R(-w+10+i*(W/3.6),c0-10,W/7.2,H+80,0,TA,0)).join('')+R(-w,c0,W,26,0,'rgba(60,30,10,.16)',0)+`</g>`+P(B,'none',9);
 s+=palo([-w-26,-H],[w+26,-H],30)+torn(-w*.52,-H,34,ex,1,t)+torn(w*.52,-H,34,ex,-1,t);
 return G(s,x,y,k,o.r||0);}
// abierta y otras formas, en 3/4: barras [a,b] + tela [arriba, medio, abajo]
const CF={plegada:{A:[[-30,-470],[10,0]],B:[[-10,0],[40,-440]],C:[[0,-300],[20,-100]],c:[[-30,-470],[-6,-240],[20,-60]]},
 abierta:{A:[[-320,-560],[170,0]],B:[[-190,0],[230,-200]],C:[[-150,-364],[-190,0]],c:[[-320,-560],[-40,10],[230,-200]]},
 jirafa:{A:[[70,-900],[-20,-380]],B:[[-20,-380],[-130,0]],C:[[-20,-380],[80,0]],c:[[70,-900],[-60,-620],[-20,-380]]},
 caballo:{A:[[250,-470],[110,-270]],B:[[130,-270],[190,0]],C:[[-190,-270],[-230,0]],c:[[250,-470],[60,-160],[-230,-300]]}};
const mixc=(a,b,k)=>Object.fromEntries(Object.keys(a).map(q=>[q,a[q].map((p,i)=>p.map((v,j)=>lerp(v,b[q][i][j],k)))]));
function rep(c,x,y,k,o={}){const {D=[170,-52],ex='bored',t=0,dentro=''}=o,f=p=>[p[0]+D[0],p[1]+D[1]],pt=u=>{const [a,b,d]=c.c,m=(i)=>(1-u)*(1-u)*a[i]+2*u*(1-u)*b[i]+u*u*d[i];return [m(0),m(1)]};let s='';
 ['C','B','A'].forEach(q=>s+=palo(f(c[q][0]),f(c[q][1]),24,MAD2));
 ['A','B','C'].forEach(q=>{s+=palo(c[q][1],f(c[q][1]),16,MAD2)});
 const n=14,L=(v)=>[...Array(n+1)].map((_,i)=>{const p=pt(i/n);return [p[0]+D[0]*v,p[1]+D[1]*v]}),z=(a,b)=>'M'+a.map(p=>p.join()).join(' L')+' L'+[...b].reverse().map(p=>p.join()).join(' L')+'Z';
 for(let i=0;i<7;i++)s+=P(z(L(i/7),L((i+1)/7)),i%2?TB:TA,0);s+=P(z(L(0),L(1)),'none',9);
 if(dentro)s+=palo(...c.C,26,MAD)+palo(...c.A,26,MAD);const top=()=>{
 const e=c.c[0],g=f(e),h=u=>[lerp(e[0],g[0],u),lerp(e[1],g[1],u)];s+=palo([e[0]-D[0]*.16,e[1]-D[1]*.16],[g[0]+D[0]*.16,g[1]+D[1]*.16],30)+torn(...h(.12),33,ex,1,t)+torn(...h(.88),33,ex,-1,t)};if(dentro)top();s+=dentro;(dentro?['B']:['C','B','A']).forEach(q=>s+=palo(c[q][0],c[q][1],26,MAD));if(!dentro)top();
 return G(s,x,y,k,o.r||0);}
const clac=(x,y,k,q,r=-8)=>{const a=pop(cl(q/.12));return q<0||q>.62?'':G([...Array(12)].map((_,i)=>{const g=i/12*6.283;return P(`M${Math.cos(g-.12)*150},${Math.sin(g-.12)*90} L${Math.cos(g)*(290+40*(i%2))},${Math.sin(g)*(180+30*(i%2))} L${Math.cos(g+.12)*150},${Math.sin(g+.12)*90}Z`,'#fff',7)}).join('')+T('¡CLAC!',0,52,150,'#ff3b57',26),x,y,k*a,r);};
const cart=(s,q,y,c='#7b6bd6',d=1.25)=>{const k=pop(cl(q/.2))*(1-cl((q-d)/.18));return k<=0?'':G(R(-s.length*27-50,-80,s.length*54+100,150,30,c,12)+T(s,0,36,104,'#fff',16),540,y,k,-3)};
const X0=1880,Y0=1300;
const fondo=(cx,cy,z,t,extra='',r=0)=>cam(cx,cy,z,mundo(t,cx)+extra,r);
const dormida=(t,x=2230,y=1120)=>la2({t,bl:1,cola:0},x,y,.6,-1)+[0,1].map(i=>{const a=(t*.6+i*.5)%1;return T('z',x-120-a*50,y-330-a*110,50+a*34,'#fff',11,`opacity="${1-a}"`)}).join('');
const vaso=(x,y,k,r=0)=>G(P('M-34,-60 H34 L24,56 H-24Z','#fff7b0')+P('M-31,-28 H31 L24,56 H-24Z','#ffd83f',0)+P('M-34,-60 H34 L24,56 H-24Z','none')+LN('M4,-20 L26,-112 L52,-120',10,'#ff3b57')+EL(-34,-58,24,24,'#ffe98a',6),x,y,k,r);
const pataM=(x,y,r)=>G(limb('M0,60 L0,-70',46,PT)+EL(0,-104,34,56,PT)+LN('M-34,-150 V-58',15,'#22242f')+LN('M-30,-116 Q0,-124 18,-140',9,'#22242f'),x,y,1,r);
const pataO=(x,y,r)=>G(limb('M0,-90 L0,20',60,'#6f9fd8')+zapaN(6,44),x,y,1,r);
// los dos adentro de la reposera (pies del conjunto en 0,0)
const sangu2=(t,o={})=>{const w=Math.sin(t*2.6)*2;return G(
  `<g transform="translate(-70 -500) rotate(${20+w})">`+pataM(0,-90,0)+`</g><g transform="translate(60 -500) rotate(${34-w})">`+pataM(0,-110,0)+`</g>`+
  limb('M-150,-160 Q-290,-150 -300,-20',56,'#232a45')+EL(-300,-6,36,34,PO)+limb('M150,-330 Q300,-400 330,-520',48,PT)+EL(332,-536,33,31,PT)+
  pataO(-80,-20,14)+pataO(90,-20,-14)+
  G(oscarCabeza({t,...(o.os||{})}),-305,-330,.84,-24+w)+G(tioCara('feliz',{t,...(o.ma||{})}),318,-200,1.1,30-w)+
  repF(0,-6,1.0,{W:310,H:520,ex:o.ex||'bored',sag:14,t}),0,0,1);};
// ================= TOMAS =================
Object.assign(TOMAS,{
clac(q,L,t){ // ya empieza atrapado
 const s=Math.sin(t*46)*(q<.3?14:6),tira=Math.sin(t*9);return `<g transform="translate(${s*.6} 0) translate(540 800) scale(${lerp(1.22,1.32,cl(q/L))}) translate(-540 -790)">`+fondo(1880,860,1.35,t)+atrapado(t,{enojo:1,m:M('oscar'),e:q<.45?1.32:1.08,br:q<.45?30:-10,lx:tira*9,ly:6,tilt:tira*9,ex:'angry',b:tira*30})+`</g>`+clac(540,250,1.05,q-.02)+[0,1].map(i=>sudor(250+i*600,640,1.3,t+i*.4)).join('');},
gana(q,L,t){ // plano general: la suelta y se hace el superado
 const sale=eo(cl(q/.35)),m=M('oscar'),ox=lerp(X0,X0-250,sale);let s=dormida(t,2270,1110)+som(X0+90,1300,170)+som(ox,1310,170);
 s+=repF(X0+90,Y0,.92,{ex:q>2.2&&q<3?'angry':'bored',t,r:q<.8?Math.sin(q*26)*7*(1-q/.8):0});
 s+=pj('oscar',{t,m,br:m*8-4,lx:q>1.7?9:0,ly:q>1.7?6:0,tilt:Math.sin(q*3)*4,bI:[-170,20],bD:q>1.9?[230,-150+Math.sin(q*12)*14]:[190,10]},ox,1310-Math.sin(sale*3.14)*60,.95);
 s+=som(1330,1450,110)+pj('joel',{t,e:1.1,lx:12,ly:-4,br:12,tilt:5,bl:q>1.5&&q<1.6,bI:[-60,40],bD:[80,30]},1330,1450,.95)+pelota(1470,1420,.62,q*20);
 return cam(lerp(1800,1780,cl(q/L)),1000,lerp(.86,.92,q/L),mundo(t,1880)+s);},
manual(q,L,t){ // primera persona: el manual en las manos de Oscar
 const b=Math.sin(t*1.7)*10,a=eo(cl(q/.3)),p2=q>1.25+1.55;let s=`<g transform="translate(540 1000) scale(1.7) translate(-1880 -1300)">`+mundo(t,1880)+`</g>`;
 s=R(-50,-50,1200,2100,0,'#6fd058',0)+[...Array(70)].map((_,i)=>{const x=hash(i)*1080,y=hash(i+90)*1920;return LN(`M${x-14},${y} l-8,-30 M${x},${y} l2,-42 M${x+14},${y} l12,-30`,8,'#4fae3c')}).join('')+repF(900,520,.9,{ex:'happy',t,r:14});
 let h=R(-400,-560,800,1090,16,'#fffdf4',10)+LN('M0,-556 V526',4,'#d8d2bf')+R(-340,-510,680,120,14,'#3aa7ff',8)+T('MANUAL FÁCIL',0,-420,88,'#fff',12);
 const pas=(x,n,on)=>EL(x-120,-310,52,52,on?'#ff3b57':'#cfcabb',8)+T(n,x-120,-280,82,'#fff',8);
 h+=pas(-200,1,q>1.3)+pas(200,2,p2)+G(repF(0,0,.72,{ex:'bored',t}),-200,170)+G(rep(CF.abierta,0,0,.62,{ex:'happy',t}),165,150)+LN('M-60,-40 H20 M20,-40 l-28,-26 M20,-40 l-28,26',14,'#ff3b57');
 h+=R(-330,250,660,200,20,'#fff3b8',7)+T('¡HASTA UN BEBÉ',0,335,80,K)+T('PUEDE ABRIRLA!',0,420,80,K);
 s+=G(h,540,lerp(2300,830,a)+b,1,Math.sin(t*1.3)*1.5);
 [-1,1].forEach(z=>{const x=540+z*405,y=lerp(2700,1230,a)+b;s+=limb(`M${x+z*250},${y+560} L${x+z*70},${y+120}`,150,'#232a45')+EL(x+z*50,y+60,100,110,PO)+limb(`M${x+z*40},${y+20} L${x-z*46},${y-50}`,58,PO)});
 return s+cart('DOS HORAS DESPUÉS…',q-.12,1545,'#7b6bd6',1.05);},
jirafa(q,L,t){ // desde abajo
 const k=pop(cl((q-.08)/.32)),c=mixc(CF.plegada,CF.jirafa,Math.max(0,k)),w=Math.sin(q*6)*3;let s=R(-50,-50,1200,2100,0,'#58c4ff',0)+rayos(t*.3,'#58c4ff','#79d0fb',560,1500);
 s+=[[180,330],[880,560]].map((p,i)=>P(`M${p[0]-150+q*20},${p[1]} q0,-70 74,-66 q40,-74 112,-32 q86,-24 92,50 q60,8 42,56 h-296 q-50,-2 -24,-8Z`,'#fff',8)).join('')+[...Array(9)].map((_,i)=>P(`M${-40+i*140},1700 V1390 l60,-54 60,54 V1700Z`,i%2?'#f0c27a':'#e5b160',9)).join('')+R(-50,1600,1200,500,0,'#6fd058',0)+LN('M-50,1600 H1150',9);
 s+=som(610,1640,220)+rep(c,590,1640,1.42,{ex:'mira',t,r:w})+pj('oscar',{t,e:1.35,br:32,ly:-13,lx:4,m:.35,tilt:-8,bI:[-200,-150],bD:[200,-150]},860,1790,.8);
 s+=pj('joel',{t,m:M('joel'),e:1.2,br:18,ly:-11,lx:8,tilt:-9,bI:[-110,50],bD:[215,-250+Math.sin(t*14)*16]},230,1880,1.35);
 return s+clac(480,1000,1.0,q-.04);},
caballo(q,L,t){ // seguimiento lateral
 const x=lerp(1500,2250,q/L),g=Math.sin(t*19),sal=Math.abs(g)*60,c=JSON.parse(JSON.stringify(CF.caballo));c.B[1]=[190+g*90,-Math.max(0,g)*50];c.C[1]=[-230+g*90,-Math.max(0,-g)*50];
 let s=som(x+60,1310,250)+pj('joel',{t,m:M('joel'),e:1.2,br:16,v:22,lx:12,bI:[-200,-190],bD:[210,-190]},x-480,1370-Math.abs(Math.sin(t*18))*30,1.0,6);
 const jin=G(pj('oscar',{t,e:1.35,br:30,m:.75+.2*Math.sin(t*22),r:.4,tilt:g*9,bI:[-250,-230-g*30],bD:[250,-230+g*30]},0,0,.84),-70,-30+Math.abs(g)*-26);
 s+=rep(c,x,1310-sal,.95,{ex:'happy',t,dentro:jin,r:g*6})+nubecita(x-330,1300,1.3,.9);
 return cam(x-60,900,1.02,mundo(t,x)+s,g*.8)+LINEA(t)+clac(560,420,1.0,q-.02);},
gol(q,L,t){ // fija: se volvió arco
 const k=pop(cl(q/.25)),W=lerp(360,900,k),H=lerp(440,560,k),b=cl((q-.35)/.35),in1=q>.7,red=in1?Math.sin((q-.7)*22)*Math.exp(-(q-.7)*4)*40:0;let s=fondo(1880,900,1.2,t);
 let ar=palo([-W/2,0],[-W/2,-H],30,MAD)+palo([W/2,0],[W/2,-H],30,MAD);let red0='';for(let i=0;i<10;i++){const x=lerp(-W/2,W/2,i/9);red0+=LN(`M${x},${-H} Q${x+red},${-H/2-red} ${x*.86},-40`,6,'#fff')}for(let i=1;i<7;i++)red0+=LN(`M${-W/2},${-H+i*H/7} Q0,${-H+i*H/7-30+red} ${W/2},${-H+i*H/7}`,6,'#fff');
 ar=red0+ar+R(-W/2,-H+10,W,54,0,TB,8)+[0,1,2,3,4,5].map(i=>R(-W/2+i*W/6+6,-H+14,W/12,46,0,TA,0)).join('')+palo([-W/2-24,-H],[W/2+24,-H],32)+torn(-W*.2,-H,40,in1?'happy':'mira',1)+torn(W*.2,-H,40,in1?'happy':'mira',-1);
 s+=G(ar,540,1330,1)+pj('oscar',{t,enojo:1,e:1.3,br:28,m:in1?0:.2,lx:in1?0:-6,ly:12,tilt:in1?10:-4,bI:[-260,-60],bD:[260,-60]},540,1380,.72);
 const bx=lerp(120,640,b),by=lerp(1700,1230,b)-Math.sin(b*3.14)*260;if(q>.35)s+=pelota(bx+(in1?20:0),by+(in1?Math.min(60,(q-.7)*260):0),lerp(2,.95,b),q*600);
 s+=pj('joel',{t,m:M('joel'),e:1.2,br:18,lx:9,ly:-8,bI:in1?[-300,-330]:[-160,40],bD:in1?[300,-330]:[160,40],tilt:in1?Math.sin(t*16)*8:0},235,1960-(in1?Math.abs(Math.sin(t*9))*90:0),1.35);
 return s+clac(540,440,.95,q-.02);},
lena(q,L,t){ // primer plano de Oscar, y los tornillos abajo
 const m=M('oscar'),f=q>L-.75,z=lerp(2.2,2.55,eo(cl(q/L)));return rayos(t*(f?1.4:.2),'#ff7a4d','#ff935f',540,800)+(f?radial(t,'#ffd0a8',16):'')+[-1,1].map(i=>[0,1,2].map(j=>{const a=(t*1.4+j/3)%1;return `<g opacity="${1-a}">`+EL(540+i*(430+a*110),680-a*130,34+a*44,30+a*36,'#fff',7)+`</g>`}).join('')).join('')+G(oscarCabeza({t,enojo:1,m,e:1.06,br:-18+m*4,lx:0,ly:12,r:0}),540+(f?Math.sin(t*70)*5:0),800,z,Math.sin(q*5)*3)+repF(540,2420,2.0,{W:380,H:440,ex:f?'wide':'bored',t,r:f?Math.sin(t*60)*1.5:0});},
mache(q,L,t){ // héroe desde abajo
 const k=eo(cl(q/.4)),m=M('mache');return rayos(t*.5,'#ffb01f','#ffc94d',540,1500)+[0,1,2].map(i=>{const a=(q*.5+i/3)%1;return EL(140+i*400,1700-a*1500,10,10,'#fff',0)}).join('')+`<g transform="translate(${lerp(1500,560,k)} 1270) scale(2.0)">`+tio({t,cara:'feliz',c:{m,lx:-5,ly:9},hr:Math.sin(q*3)*3,aL:'M-120,-90 Q-240,0 -128,70',hL:[-122,74],aR:'M120,-90 Q240,0 128,70',hR:[122,74]})+`</g>`+pj('oscar',{t,enojo:1,br:-12,lx:11,ly:-9,bl:q>1&&q<1.12,bI:[-60,30],bD:[60,30]},150,2060,.95)+(q>L-.75?G(P('M0,-60 L14,-14 60,0 14,14 0,60 -14,14 -60,0 -14,-14Z','#fff',7),800,470,1.1,q*250):'');},
pelea(q,L,t){ // desde arriba: nube de polvo que rueda
 const cx=540+Math.sin(q*3.1)*150,cy=900+Math.cos(q*2.4)*130;let s=R(-50,-50,1200,2100,0,'#6fd058',0)+[...Array(80)].map((_,i)=>{const x=hash(i)*1080,y=hash(i+90)*1920;return LN(`M${x-10},${y} l-6,-18 M${x},${y} l2,-24 M${x+10},${y} l8,-18`,7,'#4fae3c')}).join('')+[...Array(9)].map((_,i)=>flor(hash(i+7)*1080,hash(i+33)*1800,.7,['#ff6f91','#fff','#ffd83f'][i%3]).replace(/<path d="M0,0 V46"[^>]*>/g,'')).join('')+EL(cx+20,cy+40,440,420,'rgba(20,60,20,.25)',0);
 const n=Math.floor(q*7),ra=(i,r,g)=>`<g transform="translate(${cx} ${cy}) rotate(${i*72+q*260}) translate(${r} 0) rotate(90)">${g}</g>`;
 s+=ra(0,440+Math.sin(t*20)*30,pataM(0,40,0))+ra(1,440+Math.sin(t*23)*30,limb('M0,90 V-30',56,'#232a45')+EL(0,-56,38,36,PO))+ra(2,430,palo([0,120],[0,-110],30))+ra(3,440+Math.sin(t*19)*30,`<g transform="scale(1 -1)">`+pataO(0,0,0)+`</g>`)+ra(4,430,palo([-30,100],[30,-100],28,MAD2));
 const id=[...Array(14)].map((_,i)=>{const a=i/14*6.283+q*2.2,r=300+30*Math.sin(t*14+i*2);return [cx+r*Math.cos(a),cy+r*Math.sin(a),120+22*Math.sin(t*11+i*1.7)]});
 s+=id.map(p=>EL(p[0],p[1],p[2],p[2],'#f4e8cf',10)).join('')+EL(cx,cy,320,320,'#f4e8cf',0)+id.map(p=>EL(p[0],p[1],p[2]-6,p[2]-6,'#f4e8cf',0)).join('')+LN(`M${cx-190},${cy+210} q70,60 140,10 M${cx+60},${cy-240} q80,-30 130,40`,10,'#d9c7a0');
 const w=n%3;s+=w==0?G(oscarCabeza({t,...sus(t,0)}),cx-60,cy-20,.95,q*200%60-30):w==1?G(tioCara('grito',{t}),cx+60,cy,1.25,20-q*200%50):G(repF(0,190,.85,{ex:'angry',W:380,H:360,t}),cx,cy,1,Math.sin(t*20)*14);
 s+=[0,1,2,3].map(i=>{const a=(q*1.3+i/4)%1,g=i*1.7+n;return G(P('M0,-34 L10,-10 34,-8 16,8 22,32 0,18 -22,32 -16,8 -34,-8 -10,-10Z','#ffd23f',6),cx+Math.cos(g)*(400+a*260),cy+Math.sin(g)*(400+a*260),1.3*(1-a*.5),t*300)}).join('');
 const o=G(P('M-50,-20 Q0,-50 60,-20 Q76,10 50,24 H-46 Q-70,10 -50,-20Z','#22242f')+LN('M-10,-8 Q20,-40 34,-6',10,'#4a4e60'),lerp(560,980,q/L),lerp(820,120,eo(q/L)),1.3,q*500);
 return s+o+(q<1.9?G(T(['¡PUM!','¡TOING!','¡CLAC!'][Math.floor(q/.64)%3],0,0,170,'#ffd83f',28),[300,740,360][Math.floor(q/.64)%3],[330,400,1520][Math.floor(q/.64)%3],pop(cl((q%.64)/.15)),-8):'');},
sang(q,L,t){ // cámara fija, silencio, y la frase
 const m=M('mache');const p=q>.35;return fondo(1880,880,1.45,t)+som(540,1500,380,.25)+`<g transform="translate(535 1500) scale(1.12)">`+sangu2(t,{os:{enojo:1,bl:q>.5&&q<.62,e:1.02,lx:p?Math.sin(q*2)*8:0,ly:0,br:4},ma:{enojo:1,m,lx:q>.8&&m<.05&&q<1.1?-9:0,ly:0},ex:q>L-.55?'happy':'bored'})+`</g>`+(q<.7?`<g opacity="${1-q/.7}">`+[0,1,2,3,4,5].map(i=>EL(120+i*170,1500-(i%2)*90-q*120,110+q*60,90+q*50,'#f4e8cf',0)).join('')+`</g>`:'');},
idea(q,L,t){const m=M('joel');return fondo(1500,700,1.5,t)+pj('joel',{t,m,e:1.14,br:14+m*8,lx:6,ly:-3,tilt:-8+Math.sin(q*4)*3,bl:q>.12&&q<.22,bI:[-60,40],bD:[165,-60+Math.sin(q*8)*10]},500,1890,2.35)+vaso(815,1130,1.6,8);},
miran(q,L,t){ // primer plano de Oscar… y barrido a la cara de Mache
 const m=M('oscar'),a=q<.6,k=eo(cl((q-(L-.95))/.2)),z=1.95,cx=lerp(-250,285,k),cy=lerp(-330,-215,k);return cam(1880+cx*.4,800,2.0,mundo(t,1880))+`<g transform="translate(540 860) scale(${z}) translate(${-cx} ${-cy})">`+sangu2(t,{os:{enojo:1,m,e:1.12,br:a?16:-4+m*14,lx:a?10:0,ly:a?4:-2},ma:{enojo:1,lx:-9,ly:-3},ex:q>1.2?'mira':'bored'})+`</g>`;},
favor(q,L,t){ // Joel le habla de frente, bien educado y sin tocarla
 const m=M('joel');return fondo(1840,880,1.35,t)+som(730,1480,230,.22)+som(200,1620,160,.22)+`<g transform="translate(738 1470) scale(.74)">`+sangu2(t,{os:{enojo:1,e:1.1,br:14,lx:-9,ly:6},ma:{lx:-9,ly:3},ex:q>1.2?'wide':'bored'})+`</g>`+pj('joel',{t,m,e:1.08,br:12,lx:11,ly:-2,tilt:7+Math.sin(q*3)*3,bI:[-30,-6],bD:[34,-10]},190,1640,1.18);},
abre(q,L,t){ // silencio… tiembla… ¡se abre sola!
 const A=1.35,op=q>A,k=op?pop(cl((q-A)/.3)):0,tr=q>.75&&!op?Math.sin(t*70)*8:0;let s=op?rayos(t*.5,'#ffe07a','#fff0b0',560,1150):fondo(1840,880,1.35,t);
 if(!op)return s+som(560,1510,300,.22)+`<g transform="translate(${560+tr} 1500)">`+sangu2(t,{os:{e:q>.75?1.3:1.05,br:q>.75?26:6,lx:q>.75?6:-6},ma:{lx:q>.75?-8:-8,ly:q>.75?-4:0},ex:q>.75?'wide':q>.4&&q<.5?'bl':'bored'})+`</g>`;
 const u=q-A,v=eo(cl(u/.5));s+=R(-50,1560,1200,500,0,'#8fdc7a',0)+LN('M-50,1560 H1150',9)+som(520,1600,310,.2)+rep(mixc(CF.plegada,CF.abierta,Math.max(0,k)),480,1590,1.35,{ex:'happy',t});
 s+=G(oscarCabeza({t,...sus(t)}),lerp(560,-420,v),lerp(1000,420,v)+u*u*500,.9,-u*500)+G(tioCara('grito',{t}),lerp(560,1520,v),lerp(1000,380,v)+u*u*500,1.1,u*500);
 s+=[...Array(8)].map((_,i)=>{const a=(t*.8+hash(i))%1;return G(P('M0,-60 L14,-14 60,0 14,14 0,60 -14,14 -60,0 -14,-14Z','#fff',7),100+hash(i+3)*880,300+hash(i+6)*1000,Math.sin(a*3.14)*.9,t*100)}).join('');
 return s+G(T('¡TINNN!',0,0,190,'#ffd83f',28),540,480,pop(cl(u/.18)),-5)+(u<.14?R(-50,-50,1200,2100,0,`rgba(255,255,255,${1-u/.14})`,0):'');},
gracias(q,L,t){ // Joel instalado; los grandes, atrás, con la boca abierta
 const m=M('joel'),b=Math.sin(t*2)*4;let s=mundo(t,1880)+pj('oscar',{t,e:1.3,br:30,lx:-7,ly:8,m:.35,tilt:-6,bI:[-150,60],bD:[150,60]},2010,1130,.72)+pj('mache',{t,cara:'feliz',x:{c:{lx:-10,ly:10,m:.55},hr:-6}},2220,1140,.72);
 const j=`<g transform="translate(-10 -120) rotate(-38)">`+pj('joel',{t,m,e:1,bl:m<.05,br:14,tilt:4+b*.4,bI:[-170,-250],bD:[165,-20]},20,150,1.0)+vaso(172,-96,.9,33)+`</g>`;
 s+=som(1800,1335,290,.25)+rep(CF.abierta,1740,1330,1.12,{ex:'happy',t,dentro:j});
 return cam(lerp(1840,1860,q/L),980,lerp(1.12,1.2,q/L),s);},
traga(q,L,t){ // cara a cara con la reposera, tragándose el orgullo
 const m=M('oscar'),d=eo(cl((q-.1)/.6));return fondo(1900,820,1.7,t)+repF(810,2060,1.6,{W:330,H:640,ex:q<.8?'bored':'mira',t})+pj('oscar',{t,enojo:1,m:m*.7,e:1,br:-8+m*10,lx:q<.9?-11:11,ly:q<.9?-5:4,tilt:lerp(-6,6,d),bI:[-60,60],bD:[60,60]},lerp(190,265,d),2330,2.0,lerp(0,5,d))+sudor(520,620,1.3,t);},
sienta(q,L,t){ // se abre, se sienta y se la cree
 const k=pop(cl((q-.12)/.28)),st0=cl((q-.45)/.35),m=M('oscar'),sit=st0>=1;let s=mundo(t,1880)+som(1880,1335,300,.25);
 const os=sentado(t,{m,e:1,bl:m<.05,br:8,tilt:Math.sin(q*6)*4},st0);
 s+=pj('joel',{t,e:1.08,br:12,lx:10,tilt:4,bI:[-60,40],bD:[80,-40]},1400,1450,.92)+vaso(1472,1318,.62,6)+rep(mixc(CF.plegada,CF.abierta,Math.max(0,k)),1830,1330,1.12,{ex:sit?'mira':'happy',t,dentro:q>.45?os:''});
 return cam(1800,960,1.02,s)+(sit&&q<1.3?G(P('M0,-60 L14,-14 60,0 14,14 0,60 -14,14 -60,0 -14,-14Z','#fff',7),760,560,1.1,q*250):'');},
ultimo(q,L,t){ // cámara fija: silencio… CLAC (y vuelve al primer cuadro)
 const C=1.05;if(q<C){const f=q>.4;return cam(1810,930,1.25,mundo(t,1880)+som(1880,1335,300,.25)+rep(CF.abierta,1830,1330,1.12,{ex:f?'angry':'mira',t,dentro:sentado(t,{m:0,e:q>.75?1.25:1,bl:q<.7,br:q>.75?24:10,lx:-8,ly:-6,tilt:4},1),r:q>.75?Math.sin(t*60)*1.2:0}));}
 const u=q-C,sh=u<.25?Math.sin(t*60)*14*(1-u*4):0,en=eo(cl((u-.35)/.45)),m=M('joel');
 return `<g transform="translate(${sh} 0)">`+fondo(1880,860,1.35,t)+atrapado(t,{enojo:1,m:0,e:u<.5?1.32:1.0,br:u<.5?30:-6,lx:u>.7?-12:0,ly:u>.7?8:0,tilt:u>.7?-5:0,ex:u>.5?'happy':'angry',b:0,bl:u>1.9&&u<2.02,x:640})+`</g>`+pj('joel',{t,m,e:1.05,br:10+m*8,lx:q>L-.5?0:9,ly:0,tilt:4,bI:[-60,50],bD:[110,-40]},lerp(-300,190,en),1700,1.22)+(en>0?vaso(lerp(-300,190,en)+112,1395,.95,6):'')+clac(620,330,1.15,u);}
});
function atrapado(t,o){const x=o.x||540;return som(x,1590,330,.25)+pj('oscar',{t,enojo:o.enojo,m:o.m,e:o.e,br:o.br,lx:o.lx,ly:o.ly,tilt:o.tilt,bl:o.bl,bI:[-285,-20+(o.b||0)],bD:[285,-20-(o.b||0)]},x,1590,1.42)+repF(x,1540,1.42,{W:370,H:418,ex:o.ex,t});}
function sentado(t,o,k){return `<g transform="translate(${lerp(-150,30,k)} ${lerp(-420,-85,k)}) rotate(${lerp(0,-38,k)})">`+pj('oscar',{t,...o,bI:[-178,40],bD:[182,-30]},20,190,.86)+`</g>`;}
