const lid=(x,y,rx,ry)=>P(`M${x-rx},${y-ry*.2} A${rx},${ry} 0 0 1 ${x+rx},${y-ry*.2} Q${x},${y-ry*.45} ${x-rx},${y-ry*.2}Z`,'#8ed37a',7);
const Z=(o,x,y,k=1,r=0,f=1)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${k*f} ${k})">${esc(o)}</g>`;
const COL=['#ff3b57','#ffd23f','#3aa7ff','#38c172'];
function zapa(x,y,k=1,r=0,c=0,suelto=0,t=0){return G(P('M-46,-50 H14 C24,-28 70,-24 78,8 V26 H-52 C-58,4 -54,-30 -46,-50Z',COL[c%4])+P('M-54,12 H80 V32 Q80,38 70,38 H-44 Q-54,38 -54,32Z','#fff',7)+LN('M6,-26 L-12,-6 M26,-20 L8,2',6,'#fff')+LN('M-40,-6 L-20,-6',7,'#fff')+
 (suelto?LN(`M10,-34 q-40,${-44+Math.sin(t*18)*22} -84,${-20+Math.cos(t*15)*24} M14,-34 q-20,${-60+Math.cos(t*17)*18} -66,${-66+Math.sin(t*14)*20}`,9)+LN(`M10,-34 q-40,${-44+Math.sin(t*18)*22} -84,${-20+Math.cos(t*15)*24} M14,-34 q-20,${-60+Math.cos(t*17)*18} -66,${-66+Math.sin(t*14)*20}`,4,'#fff'):''),x,y,k,r);}
function cara0(o={}){const {t=0,m=0,q='ok',zap=0,bl=0,v=0}=o;let s='';const b=Math.sin(t*3)*4;
 if(zap)s+=[0,1,2,3].map(i=>{const p=t*v+i*1.6;return limb(`M${-130+i*84},60 L${-130+i*84+Math.cos(p)*(v?26:0)},${112-Math.max(0,Math.sin(p))*(v?46:0)}`,16,'#7fc36a')+zapa(-130+i*84+Math.cos(p)*(v?26:0),140-Math.max(0,Math.sin(p))*(v?46:0),.78,v?Math.cos(p)*-16:0,i)}).join('');
 s+=P('M-250,96 C-190,84 -170,30 -90,20 H120 C150,10 140,-60 160,-104 C176,-140 250,-136 256,-84 C262,-20 236,96 150,100 H-240Z','#8ed37a')+P('M-250,96 C-190,84 160,80 236,20 C216,80 190,98 150,100 H-240Z','#6db85b',0)+P('M-250,96 C-190,84 -170,30 -90,20 H120 C150,10 140,-60 160,-104 C176,-140 250,-136 256,-84 C262,-20 236,96 150,100 H-240Z','none');
 s+=limb(`M186,-118 Q170,-170 ${166+b},-206`,16,'#8ed37a')+limb(`M226,-116 Q240,-170 ${246+b},-200`,16,'#8ed37a');
 const g=q=='wow'?1.25:1;s+=ojo(162+b,-224,36*g,40*g,6,0,15,'#8a5cf0',bl,'#8ed37a')+ojo(250+b,-218,34*g,38*g,6,0,15,'#8a5cf0',bl,'#8ed37a');
 if(!bl&&q=='ok')s+=lid(162+b,-224,36,40)+lid(250+b,-218,34,38);
 s+=EL(170,-44,18,12,'#ff8f9b',0,'opacity=".6"')+boca(214,-52,.46,m,.4);
 s+=EL(-40,-58,142,132,'#ff9ac1')+EL(-40,-58,142,132,'none')+LN('M96,-40 C90,-160 -120,-176 -136,-60 C-146,40 20,50 26,-44 C28,-106 -76,-112 -80,-50 C-80,-14 -30,-10 -28,-42',15,'#e0518c')+EL(-104,-126,24,15,'#ffd3e4',0,'transform="rotate(-38 -104 -126)"');
 return s;}
const arbol=(x,y,k,c='#4cb354')=>G(R(-22,-10,44,150,8,'#8a4f28')+EL(-62,-50,82,74,c)+EL(62,-50,82,74,c)+EL(0,-110,100,90,c)+EL(-30,-130,26,16,'rgba(255,255,255,.35)',0),x,y,k);
const flor=(x,y,k,c)=>G(LN('M0,0 V46',9,'#2f8a3c')+[0,72,144,216,288].map(a=>EL(17*Math.cos(a/57.3),17*Math.sin(a/57.3),13,13,c,5)).join('')+EL(0,0,11,11,'#ffd83f',4),x,y,k);
function campo(t,d=0,o={}){const h=o.h||960;let s=`<defs><linearGradient id="ci" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#58c4ff"/><stop offset="1" stop-color="#e3f8ff"/></linearGradient></defs>`+R(-400,-400,1900,h+500,0,'url(#ci)',0);
 s+=EL(880,250,110,110,'#ffd83f')+LN('M850,240 v10 M910,240 v10 M850,276 Q880,304 910,276',9);
 const w=(x,p)=>((x-d*p)%1800+1800)%1800-360;
 [[120,300],[760,470],[1300,340]].forEach(p=>{const x=w(p[0]+t*14,.12);s+=P(`M${x-120},${p[1]} q0,-60 60,-54 q30,-60 90,-26 q70,-20 74,40 q50,6 34,46 h-240 q-40,-2 -18,-6Z`,'#fff',7)});
 [[0,'#8fdc7a'],[900,'#8fdc7a']].forEach(p=>{const x=((p[0]-d*.25)%1800+1800)%1800-900;s+=P(`M${x-200},${h+40} Q${x+250},${h-330} ${x+720},${h+40}Z`,p[1])});
 [150,700,1240,1660].forEach((q,i)=>s+=arbol(w(q,.55),h-90,1+.25*rnd(i),i%2?'#38a65a':'#5cc25a'));
 s+=R(-400,h,1900,1500,0,'#7ee05e',0)+LN(`M-400,${h} H1500`,8)+R(-400,h+150,1900,360,0,'#f0c98a',0)+LN(`M-400,${h+150} H1500 M-400,${h+510} H1500`,8);
 for(let i=0;i<12;i++){const x=w(i*150,1);s+=R(x,h+318,80,16,8,'#fff',0)}
 for(let i=0;i<9;i++){const x=w(i*200+60*rnd(i),1);s+=flor(x,h+(i%2?80:590+90*rnd(i+4)),1.1,['#ff6f91','#fff','#b58cff','#ffb02e'][i%4])}
 return s;}
const conf=(t,n=50)=>[...Array(n)].map((_,i)=>{const y=((rnd(i)*2200+t*(420+rnd(i+3)*400))%2200)-150,x=rnd(i+50)*1080+Math.sin(t*3+i)*40;return `<rect x="${x}" y="${y}" width="26" height="18" rx="4" fill="${['#ff3b57','#ffd23f','#3aa7ff','#38c172','#b58cff'][i%5]}" stroke="${K}" stroke-width="4" transform="rotate(${t*300+i*40} ${x} ${y})"/>`}).join('');
const nubecita=(x,y,k,a)=>G(EL(-30,0,34,28,'#fff',6)+EL(20,-14,40,34,'#fff',6)+EL(60,6,28,24,'#fff',6),x,y,k).replace('<g ',`<g opacity="${a}" `);
const polvo=(t,x,y)=>[0,1,2,3].map(i=>{const a=(t*2.4+i/4)%1;return nubecita(x-a*330,y-a*60,.5+a*.9,1-a)}).join('');
const veloz=(t)=>[...Array(12)].map((_,i)=>{const y=140+i*125+rnd(i)*60,x=1300-((t*(2600+rnd(i)*900)+rnd(i+9)*1700)%2300);return LN(`M${x},${y} h${220+rnd(i+2)*200}`,12,'rgba(255,255,255,.75)')}).join('');
const cartel=(x,y,tx,k=1)=>G(R(-330,-20,34,560,8,'#8a4f28')+R(296,-20,34,560,8,'#8a4f28')+R(-350,-150,700,170,20,'#ff3b57')+[...Array(14)].map((_,i)=>R(-350+i*50,20,50,34,0,i%2?'#fff':K,0)).join('')+R(-350,20,700,34,0,'none',8)+T(tx,0,-18,130,'#fff',18),x,y,k);
function lazos(t){return LN('M-190,60 C-120,-40 40,120 150,-20 C220,-80 120,-120 60,-40 C-40,80 -160,-120 -60,-90 C60,-60 180,60 230,20',26)+LN('M-190,60 C-120,-40 40,120 150,-20 C220,-80 120,-120 60,-40 C-40,80 -160,-120 -60,-90 C60,-60 180,60 230,20',14,'#fff');}
const mono=(x,y,k,r=0)=>G(P('M0,0 C-50,-60 -120,-60 -110,0 C-120,60 -50,50 0,0Z','#ff6f91')+P('M0,0 C50,-60 120,-60 110,0 C120,60 50,50 0,0Z','#ff6f91')+EL(0,0,22,22,'#ff3b57'),x,y,k,r);

function escena(t,m){const S=T0,n=S.filter(x=>t>=x).length-1,q=t-S[n],L=S[n+1]-S[n],bl=(t%2.6)<.11,ez=eo(cl(q/.3));
 if(n==0){return rayos(t,'#ffb01f','#ffc94d',540,900)+Z({t,v:14,cola:.25*Math.sin(t*5),bl,q:q>1.4?'pillo':'feliz',m:.5+.3*Math.sin(t*6)},470,980-Math.abs(Math.sin(t*7))*90,1.5*(.5+.5*pop(cl(q/.5))),Math.sin(t*3.5)*5)+[0,1,2,3,4].map(i=>{const a=(t*.9+i*.2)%1,x=140+i*200;return `<path d="M${x},${1330-a*560} l12,30 32,4 -24,22 6,32 -26,-16 -28,16 8,-32 -24,-22 32,-4Z" fill="#fff" ${st(6)} opacity="${1-a}"/>`}).join('');}
 if(n==1){return campo(t)+cartel(540,640,'LARGADA',1.35)+G(cara0({t,bl}),820,1130,1,0).replace('scale(1 1)','scale(-1 1)')+Z({t,v:3,cola:.15*Math.sin(t*4),bl,m,q:'pillo'},300,1230,1.12,m*-5)}
 if(n==2){return rayos(t*.4,'#7ad0a4','#92dfb8',540,900)+G(cara0({t,m,bl:q%1.6<.25}),430,1080,2.1*(1+.05*q),0)}
 if(n==3){const k=Math.min(2,Math.floor(q/(L/3)));return campo(t)+cartel(540,640,'LARGADA',1.35)+G(cara0({t,q:'ok'}),300,1130,.9)+Z({t,v:k==2?26:7,cola:-.3,q:'pillo',m:0},400+(k==2?Math.pow(q-L*2/3,2)*4200:-Math.sin(q*9)*12),1330,1.15,-4)+[0,1,2].map(i=>EL(340+i*200,330,84,84,i<=k?['#ff3b57','#ffd23f','#38c172'][i]:'#4a4656',10)+(i<=k?EL(318+i*200,304,20,14,'rgba(255,255,255,.7)',0):'')).join('')}
 if(n==4){const f=q>L*.58;return campo(t,q*2600,{h:900})+veloz(t)+polvo(t,250,1390)+Z({t,v:34,suelto:1,cola:-.5,q:f?'feliz':'pillo',m:.6},520+Math.sin(t*5)*50,1190-Math.abs(Math.sin(t*17))*30,1.45,-6)}
 if(n==5){return rayos(t*2,'#ff5d73','#ff7f8f',540,900)+zapa(520+Math.sin(t*60)*6,980,5.2*(1+.12*eo(q/L)),-6,0,1,t)+G(T('!',0,0,340,'#ffd83f',30),900,560,pop(cl(q/.35)),14)}
 if(n==6){const k=eo(cl(q/1.1));return campo(t,q*900,{h:900})+Z({t,v:30,zap:0,cola:.4*Math.sin(t*20),q:'susto',m:Math.max(m,.25)},330,1110-Math.abs(Math.sin(t*14))*40,1.25,Math.sin(t*16)*5)+[0,1,2,3].map(i=>zapa(560+k*170+i*95+Math.sin(t*9+i)*14,1370-Math.abs(Math.sin(t*16+i*1.3))*110,1.05,Math.sin(t*16+i)*22,i,1,t+i)).join('')+polvo(t,540,1400)}
 if(n==7){const f=pr(q,L*.55,L*.9);return campo(t,q<L*.55?q*1500:L*.55*1500,{h:900})+G(cara0({t,q:f>.2?'wow':'ok',bl:0}),lerp(1500,800,eo(f)),1210,1.1).replace(/scale\(1\.1 1\.1\)/,'scale(-1.1 1.1)')+[0,1,2,3].map(i=>zapa(lerp(400,190,f)+i*lerp(130,105,f)+Math.sin(t*9+i)*14,1370-Math.abs(Math.sin(t*(f>=1?3:16)+i*1.3))*(f>=1?20:130),1.15,Math.sin(t*16+i)*(f>=1?4:22),i,1,t+i)).join('')+(f<.6?polvo(t,340,1400):'')}
 if(n==8){return rayos(t,'#8a5cf0','#a07bf7',540,900)+G(cara0({t,m,q:'wow',zap:1}),470,1010-Math.abs(Math.sin(t*8))*46,1.85*(.7+.3*pop(cl(q/.4))),0)}
 if(n==9){const x=lerp(-500,560,eo(cl(q/.6)));return campo(t,q*500,{h:900})+cartel(560,560,'¡META!',1.35)+polvo(t,x-260,1370)+G(cara0({t,q:'wow',m:.7,zap:1,v:30}),x,1180-Math.abs(Math.sin(t*12))*70,1.35,-5)+conf(t)+(q>.5?G(P('M-70,-90 H70 C70,20 40,50 14,58 V90 H46 V122 H-46 V90 H-14 V58 C-40,50 -70,20 -70,-90Z','#ffd23f')+LN('M-70,-66 C-130,-70 -120,10 -52,14 M70,-66 C130,-70 120,10 52,14',14)+T('1',0,30,96,'#fff',12),190,900,pop(cl((q-.5)/.4))*1.5,-8):'')}
 if(n==10){return campo(t,0,{h:900})+Z({t,v:0,zap:0,cola:.9,q:'triste',ly:8,lx:-4,m:0},470,1190,1.5,Math.sin(t*2)*2)+G(lazos(t),420,1270,1.25)}
 // remate
 const fin=q>L-1.0;
 return rayos(t,'#2bb3a3','#45c7b7',540,900)+Z({t,v:fin?14:3,zap:0,cola:.35*Math.sin(t*6),q:fin?'risa':'susto',m:fin?.75:m},460,1040-(fin?Math.abs(Math.sin(t*9))*60:0),1.62,m*-4)+G(lazos(t),380,1150-(fin?Math.abs(Math.sin(t*9))*60:0),1.3)+mono(655,735-(fin?Math.abs(Math.sin(t*9))*60:0),1.25,Math.sin(t*5)*10);
}
function subt(t){const i=VO.findIndex(v=>t>=v[0]&&t<v[1]);if(i<0)return'';const v=VO[i],n=v[2].length;const tot=v[2].reduce((a,b)=>a+b.length+4,0);let a=v[0],j=0;for(;j<n;j++){const d=(v[1]-v[0])*(v[2][j].length+4)/tot;if(t<a+d||j==n-1)break;a+=d}
 const s=v[2][j],c={n:'#fff',z:'#ffd83f',c:'#b6ff9e'}[v[3]],z=Math.min(150,1500/s.length*1.42);return G(T(s,0,0,z,c,28),540,1690,.75+.25*pop(cl((t-a)/.22)),0);}
function cuadro(t){boca.n=0;const m=ENV[Math.min(ENV.length-1,Math.round(t*FPS))];return `<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">${escena(t,m)}${subt(t)}</svg>`;}
