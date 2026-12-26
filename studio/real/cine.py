import sys,math,time,subprocess,os,numpy as np,cv2,cairocffi as C
V='/home/claude/r/m/studio/velas';sys.path.insert(0,V)
import render as R,audio;from patrones import Mercado
from concurrent.futures import ProcessPoolExecutor
W,H,F=1080,1920,30;TT='tt' in sys.argv;OUT='/tmp/r/cine_'+('tt' if TT else 'ig')
UP=(.10,.74,.62);DN=(.95,.27,.33);MU=(.50,.53,.60);TX=(.86,.88,.92);OR=(1,.80,.30);WH=(1,1,1)
ease=R.ease;back=R.back;sm=lambda x:(lambda y:y*y*(3-2*y))(min(max(x,0),1));n1=lambda v:f'{v*100:,.0f}'.replace(',','.')
def font(c,w,z):c.select_font_face({'r':'Inter','m':'Inter Medium','s':'Inter SemiBold','x':'Inter ExtraBold'}[w]);c.set_font_size(z)
def tw(c,s,w,z):font(c,w,z);return c.text_extents(s)[4]
def tx(c,s,x,y,w,z,col=TX,a=1,al=0):
    font(c,w,z);x-=c.text_extents(s)[4]*al;c.set_source_rgba(*col,a);c.move_to(x,y);c.show_text(s);c.new_path()
# ---- mercado simulado (1 unidad = 100 USD)
m=Mercado(21,[(0,948),(6,962),(11,955),(15,966),(19,958),(22,962),(24,970),(27,981),(29,976),(33,993),(36,989),(39,1004),(41,999),(43,1004),(45,997),(48,989),(50,994),(53,1013),(56,1019),(60,1024)],1.2,3.0)
VE=m.v;px=lambda u:float(np.interp((u-int(u))*59,np.arange(60),VE[int(u)]))
cl=[v[-1] for v in VE];ema=[cl[0]]
for q in cl[1:]:ema.append(ema[-1]+(q-ema[-1])*2/13)
def cruce(i0,f):
    for i in range(i0,len(VE)):
        for k,x in enumerate(VE[i]):
            if f(x):return i+k/59
eL=round(px(24.98));L=dict(t='LONG',u=25.,e=eL,sl=eL-15,tp=eL+30);eS=round(px(45.98));S=dict(t='SHORT',u=46.,e=eS,sl=eS+11,tp=eS-22)
L['x']=cruce(26,lambda v:v>=L['tp']);S['x']=cruce(47,lambda v:v>=S['sl'])
# ---- locución: cada escena dura lo que dura su frase
import json,soundfile as sf
LO=json.load(open(f"/tmp/r/voz/alex_{'tt' if TT else 'ig'}.json"))
# ---- escenas: inicio, fin, tipo, recorrido de velas, títulos, transición de entrada
A=[(0,2.9,'s1',None,('¿CANSADO DE','*MIRAR GRÁFICOS?*'),None),
 (2.9,5.3,'g',(20.4,24.6),('EL MERCADO','*NO DUERME*'),'zoom'),
 (5.3,8.7,'g',(24.6,32.6),('EL BOT ABRE','*LONG* SOLO'),'flash'),
 (8.7,11.2,'ciudad',None,('PASAN LAS HORAS','*Y SIGUE AHÍ*'),'barrido'),
 (11.2,13.7,'g',(L['x']-3.2,L['x']+1.3),('LLEGÓ AL','*OBJETIVO*'),'barrido'),
 (13.7,17.2,'g',(45.2,S['x']+.75),('ABRE SHORT','Y *TOCA EL STOP*'),'flash'),
 (17.2,19.1,'s5f',None,('TAMBIÉN PIERDE.','*POR ESO VA EL STOP*'),'golpe'),
 (19.1,21.6,'cafe',None,('MIENTRAS TANTO,','*TU DÍA SIGUE*'),'luz'),
 (21.6,25.8,'fin',None,None,'luz')]
DUR=A[-1][1];FIN=A[-1][0]
DU=[LO[k]['dur'] for k in range(9)];T0_=[];t_=0.
for k,d in enumerate(DU):T0_.append(t_);t_+=d+(.42 if k<8 else 1.5)+(.22 if k else .12)
A=[(T0_[k],T0_[k+1] if k<8 else t_)+tuple(e[2:]) for k,e in enumerate(A)];DUR=A[-1][1];FIN=A[-1][0]
VOZ=[A[k][0]+(.22 if k else .12) for k in range(9)]   # cuándo empieza a hablar en cada escena
def frases():
    SU=[]
    for k,q in enumerate(LO):
        p=q['texto'].split();w=q['palabras']
        if len(w)==len(p):tm=[(a,b) for _,a,b in w]
        else:
            L_=np.cumsum([0]+[len(x)+1.5+(4 if x[-1] in '.,?' else 0) for x in p]);tm=[(L_[j]/L_[-1]*q['dur'],L_[j+1]/L_[-1]*q['dur']) for j in range(len(p))]
        g=[]
        for j,x in enumerate(p):
            g.append((x,VOZ[k]+tm[j][0],VOZ[k]+tm[j][1]));n_=sum(len(y[0])+1 for y in g)
            if j==len(p)-1 or (x[-1] in '.,?' and n_>9) or n_+len(p[j+1])>24:SU.append(g);g=[]
    return SU
SUB=frases()
def palabra(k,w):   # momento en que la voz dice esa palabra
    return next(b for g in SUB for l,b,c_ in g if VOZ[k]-.01<=b<A[k][1]+.1 and w in l.lower())
tAB,tOB,tSH,tST=palabra(2,'long'),palabra(4,'objetivo'),palabra(5,'short'),palabra(5,'stop');print('sincronía',[round(q,2) for q in(tAB,tOB,tSH,tST)])
CLAVE={2:[(A[2][0]-.3,23.9),(tAB-.15,24.97),(tAB+.1,25.05),(A[2][1]+.3,31.6)],4:[(A[4][0]-.3,L['x']-2.6),(tOB+.12,L['x']),(A[4][1]+.3,L['x']+.34)],5:[(A[5][0]-.3,44.3),(tSH-.05,45.97),(tSH+.15,46.05),(tST+.12,S['x']),(A[5][1]+.3,S['x']+.45)]}
def subtitulo(c,t):
    g=next((x for j,x in enumerate(SUB) if x[0][1]-.05<=t<(min(SUB[j+1][0][1]-.05,x[-1][2]+.5) if j+1<len(SUB) else x[-1][2]+.4)),None)
    if not g:return
    z=58;tot=lambda:sum(R.tw(c,x[0],'LuxBold',z) for x in g)+R.tw(c,' ','LuxBold',z)*1.0*(len(g)-1)
    sp=17
    while sum(R.tw(c,x[0],'LuxBold',z) for x in g)+sp*(len(g)-1)>880:z-=2
    w=sum(R.tw(c,x[0],'LuxBold',z) for x in g)+sp*(len(g)-1);q=ease((t-g[0][1]+.05)/.14);x0=W/2-w/2;y=1590+16*(1-q)
    R.rr(c,x0-36,y-68,w+72,104,24);c.set_source_rgba(.02,.025,.04,.84*q);c.fill()
    for l,a,b in g:R.text(c,l,x0,y,z,'LuxBold',OR if t>=a-.03 else WH,a=q,al=0);x0+=R.tw(c,l,'LuxBold',z)+sp
def uu(e,t):
    k=next(j for j,q in enumerate(A) if q is e)
    if k in CLAVE:return float(np.interp(t,*zip(*CLAVE[k])))
    x=min(max((t-e[0]+.25)/(e[1]-e[0]+.25),0),1.06);return e[3][0]+(e[3][1]-e[3][0])*(.75*x+.25*sm(x))
CW,CH=1300,2160;NOM='BOT AUTOMÁTICO' if TT else 'BOT DE LUX'
Y0,Y1,X1=880,1500,975
def grafico(e,t):
    """Plataforma dibujada en un lienzo más grande y filmada en perspectiva, como una pantalla de verdad."""
    s=C.ImageSurface(C.FORMAT_RGB24,CW,CH);c=C.Context(s);c.set_source_rgb(.040,.050,.075);c.paint();u=uu(e,t);i0=int(u);pr=px(u);SP=60;k0=uu(e,e[0]-.3)
    X=lambda i:715+(i+.5-u)*SP
    def rango(q):
        a=max(0,int(q-715/SP));z=[VE[k] for k in range(a,int(q))]+[VE[int(q)][:int((q-int(q))*59)+1]];hi=max(x.max() for x in z);lo=min(x.min() for x in z)
        for p in(L,S):
            if p['u']-.8<=q<=p['x']+2:hi=max(hi,p['tp'],p['sl']);lo=min(lo,p['tp'],p['sl'])
        return hi,lo
    B=[rango(max(3,uu(e,t+d))) for d in np.linspace(-.5,.5,9)];hi=np.mean([b[0] for b in B]);lo=np.mean([b[1] for b in B]);g=(hi-lo)*.10;hi+=g;lo-=g
    Y=lambda v:Y0+(hi-v)/(hi-lo)*(Y1-Y0)
    st=10;v=math.ceil(lo/st)*st
    while v<=hi:
        yy=round(Y(v));c.set_source_rgb(.085,.10,.14);c.set_line_width(2);c.move_to(0,yy);c.line_to(X1,yy);c.stroke();tx(c,n1(v),X1+20,yy+10,'m',29,MU);v+=st
    for i in range(int(u)-15,int(u)+9):
        if i%4==0:
            xx=round(X(i));c.set_source_rgb(.075,.09,.125);c.move_to(xx,800);c.line_to(xx,1640);c.stroke();mi=(2*60+15+(i-25)*15)%1440;tx(c,f'{mi//60:02d}:{mi%60:02d}',xx,1685,'r',27,MU,al=.5)
    # encabezado
    c.set_source_rgb(.055,.068,.10);c.rectangle(0,706,CW,92);c.fill();c.arc(170,752,10,0,7);c.set_source_rgba(*UP,.55+.45*math.sin(t*6));c.fill();tx(c,NOM,196,765,'x',38,OR);tx(c,'BTC/USDT  15m',1130,764,'s',33,TX,al=1)
    c.save();c.rectangle(0,800,X1,850);c.clip()
    for p in(L,S):
        if u<p['u']:continue
        fresco=k0<p['u'];k=ease((u-p['u'])/1.1) if fresco else 1;xa=X(p['u']-.5);xb=max(xa+6,X(p['x']-.5)) if u>=p['x'] else X1
        for q,co in((p['tp'],UP),(p['sl'],DN)):
            z=p['e']+(q-p['e'])*k;ya,yb=sorted((Y(p['e']),Y(z)));gr=C.LinearGradient(0,ya,0,yb);far=(0 if q>p['e'] else 1);gr.add_color_stop_rgba(far,*co,.34);gr.add_color_stop_rgba(1-far,*co,.12);c.set_source(gr);c.rectangle(xa,ya,xb-xa,yb-ya);c.fill()
            c.set_source_rgb(*co);c.set_line_width(4);c.move_to(xa,Y(z));c.line_to(xb,Y(z));c.stroke()
        c.set_source_rgb(.9,.92,.96);c.move_to(xa,Y(p['e']));c.line_to(xb,Y(p['e']));c.stroke()
    for i in range(max(0,int(u-16)),i0+1):
        f=1 if i<i0 else max(.05,u-i0);h=m.vol[i]*130*f;o,k=VE[i][0],(VE[i][-1] if i<i0 else pr);c.rectangle(X(i)-SP*.34,1640-h,SP*.68,h);c.set_source_rgba(*(UP if k>=o else DN),.38);c.fill()
    c.set_line_width(5);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(1,.76,.28,.9)
    for i in range(max(0,int(u-16)),i0):c.line_to(X(i),Y(ema[i]))
    c.stroke()
    gs=C.ImageSurface(C.FORMAT_ARGB32,CW,CH);gc=C.Context(gs)
    for i in range(max(0,int(u-16)),i0+1):
        q=VE[i] if i<i0 else np.r_[VE[i][:int((u-i0)*59)+1],pr];o,k=q[0],q[-1];co=UP if k>=o else DN;xx=X(i)
        for w in((c,gc) if i==i0 else (c,)):
            w.set_source_rgb(*co);w.rectangle(xx-2.5,Y(q.max()),5,Y(q.min())-Y(q.max()));w.fill();ya,yb=sorted((Y(o),Y(k)));w.rectangle(xx-SP*.34,ya,SP*.68,max(4,yb-ya));w.fill()
    co=UP if pr>=VE[i0][0] else DN;c.set_dash([8,9]);c.set_line_width(2.5);c.set_source_rgba(*co,.9);c.move_to(0,Y(pr));c.line_to(X1,Y(pr));c.stroke();c.set_dash([])
    for p in(L,S):
        if u<p['u']+.15 or u>p['x']+3:continue
        k=ease((u-p['u']-.3)/.8) if k0<p['u'] else 1;xa=X(p['u']-.5)
        for q,co,l in((p['tp'],UP,'OBJETIVO '+n1(p['tp'])),(p['e'],(.25,.28,.36),p['t']+' '+n1(p['e'])),(p['sl'],DN,'STOP '+n1(p['sl']))):
            w=tw(c,l,'x',30)+34;xx=max(150,xa+12);yy=Y(q)+(0 if q==p['e'] else (-31 if q>p['e'] else 31))
            if q==p['e']:xx=max(150,xa-w-10)
            R.rr(c,xx,yy-24,w,48,8);c.set_source_rgba(*co,k);c.fill();tx(c,l,xx+17,yy+11,'x',30,WH,k)
    c.restore()
    R.rr(c,X1+8,Y(pr)-28,170,56,8);c.set_source_rgb(*(UP if pr>=VE[i0][0] else DN));c.fill();tx(c,n1(pr),X1+22,Y(pr)+11,'x',31,WH)
    # estado del bot
    es=('Analizando el mercado...',MU)
    for a,l,q in((L['u'],'LONG abierto · stop puesto',UP),(L['x'],'Objetivo alcanzado',UP),(L['x']+4,'Analizando el mercado...',MU),(S['u'],'SHORT abierto · stop puesto',DN),(S['x'],'Stop ejecutado',DN)):
        if u>=a:es=(l,q)
    tx(c,'Gráfico simulado',X1-20,850,'r',27,MU,al=1)
    s.flush();img=np.frombuffer(s.get_data(),np.uint8).reshape(CH,CW,4)[:,:,:3].copy();gs.flush();ga=np.frombuffer(gs.get_data(),np.uint8).reshape(CH,CW,4)[::4,::4,:3].copy();img=cv2.add(img,cv2.resize(cv2.convertScaleAbs(cv2.GaussianBlur(ga,(0,0),13),alpha=1.25),(CW,CH)))
    # cámara: perspectiva que se mueve despacio y se acerca
    x=(t-e[0])/(e[1]-e[0]);lado=1 if int(e[0]*10)%2 else -1;yaw=lado*(.085-.10*x);z=1.0+.07*x
    cx,cy=CW/2,CH/2;src=np.float32([[0,0],[CW,0],[CW,CH],[0,CH]]);dst=[]
    for a,b in src:
        dx,dy=(a-cx)*z,(b-cy)*z;d=1+yaw*dx/650;dst.append([540+dx/d,960+dy/d])
    M=cv2.getPerspectiveTransform(src,np.float32(dst));o=cv2.warpPerspective(img,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    b=cv2.resize(cv2.GaussianBlur(cv2.resize(o,(270,480),interpolation=cv2.INTER_AREA),(0,0),2.2),(W,H));al=np.clip((np.abs(np.arange(H)-1080)-560)/330,0,1);al=(al*255).astype(np.uint8)[:,None].repeat(W,1);al=cv2.merge([al]*3)
    o=cv2.add(cv2.multiply(o,255-al,scale=1/255.),cv2.multiply(b,al,scale=1/255.));return cv2.multiply(o,VIG,scale=1/255.)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);VIG=cv2.merge([np.uint8(255*np.clip(1.06-.55*(((xx-540)/780)**2*.55+((yy-1000)/1250)**2*.75),.2,1))]*3)
LUZ=np.stack([np.exp(-((xx-1000)/520)**2-((yy-500)/900)**2)*q for q in(70,150,255)],-1)+np.stack([np.exp(-((xx-60)/360)**2-((yy-1500)/700)**2)*q for q in(40,95,230)],-1);LUZ=np.uint8(np.clip(LUZ,0,255))
del xx,yy
GR=[cv2.resize(np.random.default_rng(k).normal(0,1,(960,540)).astype(np.float32),(W,H)) for k in range(6)]
LE={}
def clip(n,k):
    if n not in LE:LE[n]=[cv2.VideoCapture(f'/tmp/r/{n}.mp4'),-1,None]
    q=LE[n];k=max(0,min(k,int(q[0].get(7))-1))
    if q[1]!=k:
        if k!=q[1]+1:q[0].set(cv2.CAP_PROP_POS_FRAMES,k)
        ok,f=q[0].read()
        if ok:q[1],q[2]=k,f
    return q[2]
def zoom(f,z,cx=540,cy=900,dx=0,dy=0):return cv2.warpAffine(f,np.float32([[z,0,(1-z)*cx+dx],[0,z,(1-z)*cy+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
LOGO=C.ImageSurface.create_from_png(V+'/logo.png')
def fondo(e,t):
    x=(t-e[0])/(e[1]-e[0])
    if e[2]=='g':return grafico(e,t)
    if e[2]=='fin':
        f=clip('cafe',60);return cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f,(135,240),interpolation=cv2.INTER_AREA),(0,0),7),(W,H)),alpha=.36)
    f=zoom(clip(e[2],int(round((t-e[0]+.32)*F))),1.02+.09*x,540,800 if e[2]!='s5f' else 1150);f=cv2.multiply(f,VIG,scale=1/255.)
    f=f.astype(np.float32)+(GR[int(t*F)%6]*3.4)[...,None];return np.uint8(np.clip(f,0,255))
def titulo(c,e,t):
    if not e[4]:return
    T=e[4];et=t-e[0]-.10
    if e is A[2]:
        if t<tAB-.1:T=('ASÍ TRABAJA','*UN BOT*') if TT else ('CREAMOS UN BOT','*QUE OPERA SOLO*')
        else:et=t-tAB+.1
    if e is A[4] and t<tOB-.1:T=('LA POSICIÓN','*SIGUE ABIERTA*')
    elif e is A[4]:et=t-tOB+.1
    if e is A[5]:
        if t<tST-.1:T=('AHORA ABRE','*SHORT*')
        else:T=('TOCA','EL *STOP*');et=t-tST+.1
    p=C.LinearGradient(0,0,0,680);p.add_color_stop_rgba(0,.01,.012,.03,.80);p.add_color_stop_rgba(.7,.01,.012,.03,.50);p.add_color_stop_rgba(1,0,0,0,0);c.set_source(p);c.rectangle(0,0,W,680);c.fill()
    R.text(c,'LUX CRIPTOS',W/2,196,30,'LuxBlack',OR)
    jt=''.join(T);hl=DN if e[2]=='g' and ('STOP' in jt or 'SHORT' in jt) else UP if any(q in jt for q in('LONG','OBJETIVO')) else OR
    for j,l in enumerate(T):
        q=(et-j*.10)/.24 if e[0] else 1
        if q<=0:continue
        z=R.entra(c,l,'LuxBlack',150,960);k=1+.45*(1-ease(q));a=min(1,q*1.6);c.save();c.translate(W/2,345+j*142);c.scale(k,k);R.text(c,l,0,0,z,'LuxBlack',a=a,stroke=18,hl=hl);c.restore()
    if e[2]=='ciudad':
        x=sm((t-e[0])/(e[1]-e[0]));mi=int(2*60+30+x*140);l=f'{mi//60:02d}:{mi%60:02d}';R.text(c,l,W/2,1130,250,'LuxBlack',a=ease(et/.3)*.96,stroke=14)
def fin(c,t):
    et=t-FIN-.1;cx=W/2;q=back(et/.4);k=300/LOGO.get_width()*max(q,.01);c.save();c.translate(cx,500);c.scale(k,k);c.set_source_surface(LOGO,-LOGO.get_width()/2,-LOGO.get_height()/2);c.paint();c.restore()
    FR=('¿LO DEJARÍAS','*OPERAR SOLO?*') if TT else ('CONOCE EL','*BOT DE LUX*');bt='Comenta SÍ o NO' if TT else 'Mira cómo funciona'
    for j,l in enumerate(FR):
        if et>.15+j*.1:z=R.entra(c,l,'LuxBlack',118,900);q=back((et-.15-j*.1)/.3);c.save();c.translate(cx,850+j*130);c.scale(max(q,.01),max(q,.01));R.text(c,l,0,0,z,'LuxBlack',stroke=16);c.restore()
    if et>.6:q=max(.01,back((et-.6)/.35)*(1+.02*math.sin(t*7)));z=R.entra(c,bt,'LuxBlack',54,700);w=R.tw(c,bt,'LuxBlack',z)+110;c.save();c.translate(cx,1130);c.scale(q,q);R.rr(c,-w/2,-62,w,124,62);c.set_source_rgb(*OR);c.fill();R.text(c,bt,0,19,z,'LuxBlack',(.04,.04,.05));c.restore()
    a=ease((et-.9)/.3)
    if TT:R.text(c,'Síguenos para aprender más',cx,1285,42,'LuxBold',a=a)
    else:R.text(c,'*luxcriptos.com*',cx,1280,64,'LuxBlack',a=a);R.text(c,'¿Lo dejarías operar solo? Comenta SÍ o NO',cx,1350,34,'LuxSemi',a=a*.9)
    R.text(c,'Contenido educativo con gráfico y operaciones simuladas.',cx,1430,26,'LuxSemi',a=a*.7);R.text(c,'No es asesoramiento financiero. Operar conlleva riesgo.',cx,1470,26,'LuxSemi',a=a*.7)
def escena(e,t):
    b=fondo(e,t);s,c=R.surf()
    fin(c,t) if e[2]=='fin' else titulo(c,e,t)
    if e[2]!='fin':subtitulo(c,t)
    return R.over(b,s)
D2={'zoom':.30,'flash':.12,'barrido':.20,'golpe':.10,'luz':.32}
def cuadro(n):
    t=n/F;i=next(k for k,e in enumerate(A) if t<e[1] or k==len(A)-1)
    # ¿estamos cerca de un corte?
    for k in(i,i+1):
        if 0<k<len(A):
            T=A[k][0];d=D2[A[k][5]]
            if abs(t-T)<d:
                x=(t-T+d)/(2*d);tp=A[k][5];a,b=A[k-1],A[k]
                if tp=='zoom':
                    e=x**2.4
                    if x<.62:
                        f=fondo(a,t);z=1+9*e;o=np.mean([zoom(f,z*q,770,420).astype(np.float32) for q in(1,1.07,1.14)],0).astype(np.uint8);return cv2.addWeighted(o,1,np.full_like(o,(70,45,20)),.6*e,0)
                    f=escena(b,t);y=(x-.62)/.38;return zoom(f,1.5-.5*ease(y),540,960)
                if tp=='barrido':
                    e=sm(x);w=int(1+240*math.sin(math.pi*x));u=escena(a,t) if x<.5 else escena(b,t);dx=-W*1.15*(e*1.0) if x<.5 else W*1.15*(1-e);u=zoom(u,1.0,540,960,dx=dx);return cv2.blur(u,(w|1,1))
                f=escena(a if x<.5 else b,t);g=1-abs(2*x-1)
                if tp=='flash':return cv2.addWeighted(zoom(f,1+.10*g),1,np.full_like(f,(190,225,255)),.75*g,0)
                if tp=='golpe':return zoom(cv2.convertScaleAbs(f,alpha=1+.6*g),1+.16*g,540,960,dx=26*math.sin(n*2.7)*g,dy=20*math.cos(n*3.3)*g)
                m_=sm(x);o=cv2.addWeighted(escena(a,t),1-m_,escena(b,t),m_,0);return cv2.addWeighted(o,1,LUZ,1.0*g,0)
    f=escena(A[i],t)
    if A[i][5]=='golpe' and t-A[i][0]<.5:q=1-(t-A[i][0])/.5;f=zoom(f,1+.05*q,540,960,dx=14*q*math.sin(n*2.7),dy=11*q*math.cos(n*3.1))
    return f
def tramo(q):
    a,b,o=q;cv2.setNumThreads(1);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {F} -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {o}'.split(),stdin=subprocess.PIPE)
    for n in range(a,b):p.stdin.write(cv2.cvtColor(cuadro(n),cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close();assert p.wait()==0
if __name__=='__main__':
    print('L',L,'S',S)
    if 'hoja' in sys.argv:
        ts=[A[0][0]+1.4]+[A[k][0]+(A[k][1]-A[k][0])*q for k in range(1,9) for q in(.25,.8)]+[tAB+.5];print([round(e[0],2) for e in A],DUR);q=[cv2.resize(cuadro(int(x*F)),(300,533),interpolation=cv2.INTER_AREA) for x in ts];cv2.imwrite('/tmp/r/cine.png',np.vstack([np.hstack(q[:9]),np.hstack(q[9:])]));sys.exit()
    os.makedirs(OUT,exist_ok=True);N=int(DUR*F);mm=N//2;q=[(0,mm,OUT+'/0.mp4'),(mm,N,OUT+'/1.mp4')]
    with ProcessPoolExecutor(2) as ex:list(ex.map(tramo,q))
    open(OUT+'/l.txt','w').write(''.join(f"file '{x[2]}'\n" for x in q));audio.crear(OUT+'/a.wav',DUR,[e[0] for e in A[1:] if e[5]!='golpe'],[A[6][0]],[],FIN,11,0)
    vz=np.zeros(int(48000*DUR)+48000)
    for k in range(9):
        x,fr=sf.read(f"/tmp/r/voz/alex_{'tt' if TT else 'ig'}_{k}.wav");x=np.interp(np.arange(int(len(x)*48000/fr))*fr/48000,np.arange(len(x)),x);a0=int(VOZ[k]*48000);vz[a0:a0+len(x)]+=x
    sf.write(OUT+'/voz.wav',vz[:int(48000*DUR)],48000)
    fl='[1:a]loudnorm=I=-23:TP=-3,aresample=48000[mu];[2:a]highpass=f=75,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3400:t=q:w=1.2:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,loudnorm=I=-15:TP=-2,aresample=48000,aformat=channel_layouts=stereo,asplit[v1][v2];[mu][v1]sidechaincompress=threshold=0.03:ratio=7:attack=15:release=320[m2];[m2][v2]amix=inputs=2:normalize=0,alimiter=limit=0.89,loudnorm=I=-14:TP=-1.5,aresample=48000[a]'
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',OUT+'/l.txt','-i',OUT+'/a.wav','-i',OUT+'/voz.wav','-filter_complex',fl,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',f'{N/F:.3f}',OUT+'/v.mp4'],check=True);print('ok',N/F)
