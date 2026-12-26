import sys,math,time,subprocess,numpy as np,cv2,cairocffi as C
sys.path.insert(0,'/home/claude/r/m/studio/velas');sys.path.insert(0,'/tmp/r')
import audio;from datos import K,T0
from concurrent.futures import ProcessPoolExecutor
W,H,F=1080,1920,30;TT='tt' in sys.argv;OUT='/tmp/r/out_'+('tt' if TT else 'ig')
UP=(.149,.651,.604);DN=(.937,.325,.314);TX=(.82,.84,.88);MU=(.47,.50,.56);GOLD=(.93,.74,.30);WH=(1,1,1);BGC=(.051,.063,.086)
ease=lambda x:1-(1-min(max(x,0),1))**3
sm=lambda x:(lambda y:y*y*(3-2*y))(min(max(x,0),1))
def font(c,w,z):c.select_font_face({'r':'Inter','m':'Inter Medium','s':'Inter SemiBold','b':'Inter','x':'Inter ExtraBold','k':'Inter Black'}[w],C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if w=='b' else C.FONT_WEIGHT_NORMAL);c.set_font_size(z)
def tw(c,s,w,z):font(c,w,z);return c.text_extents(s)[4]
def tx(c,s,x,y,w,z,col=TX,a=1,al=0):
    font(c,w,z)
    if al:x-=c.text_extents(s)[4]*al
    c.set_source_rgba(*col,a);c.move_to(x,y);c.show_text(s)
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
n1=lambda v:f'{v:,.0f}'.replace(',','.')
# ---- recorrido de cada vela (real en apertura, máximo, mínimo y cierre)
def camino(i):
    o,h,l,c,_=K[i];r=np.random.default_rng(i+7);up=c>=o;a,b=sorted(r.uniform(.2,.78,2));x=np.linspace(0,1,60)
    y=np.interp(x,[0,a,b,1],[o,l if up else h,h if up else l,c]);w=np.cumsum(r.normal(0,1,60));w-=x*w[-1];y=np.clip(y+w*(h-l)*.03,l,h);y[0]=o;y[-1]=c
    y[np.argmax(y)]=h;y[np.argmin(y)]=l;return y
P=[camino(i) for i in range(len(K))]
cl=[k[3] for k in K];ema=[cl[0]]
for q in cl[1:]:ema.append(ema[-1]+(q-ema[-1])*2/21)
def px(u):i=int(u);return float(np.interp((u-i)*59,np.arange(60),P[i]))
def cruce(i0,f):
    for i in range(i0,len(K)):
        for k,v in enumerate(P[i]):
            if f(v):return i+k/59
L=dict(t='LONG',u=35.0,e=49554.,sl=49211.,tp=50240.);S=dict(t='SHORT',u=47.0,e=49729.,sl=50000.,tp=49187.)
L['x']=cruce(35,lambda v:v>=L['tp']);S['x']=cruce(47,lambda v:v>=S['sl']);print('salidas',L['x'],S['x'])
# ---- guion: tiempo -> vela
SP=5.8;FIN=23.0;DUR=27.2
TU=[(0,30.2),(SP,31.0),(8.5,35.0),(9.3,35.25),(13.4,L['x']),(14.1,45.75),(15.3,47.0),(16.0,47.15),(18.6,S['x']),(19.5,50.1),(FIN,55.2),(DUR,55.9)]
def U(t):return float(np.interp(t,*zip(*TU)))
def cuando(u):return next(a[0]+(b[0]-a[0])*(u-a[1])/(b[1]-a[1]) for a,b in zip(TU,TU[1:]) if a[1]<=u<=b[1])
tL,tLx,tS,tSx=[cuando(v) for v in (L['u'],L['x'],S['u'],S['x'])];print('tiempos',tL,tLx,tS,tSx)
TOMAS=[(0,3.35,'s1'),(3.35,SP,'s2'),(SP,8.45,'s3'),(8.45,15.45,'s4'),(15.45,19.1,'s5'),(19.1,FIN,'s3b'),(FIN,DUR,'s6')]
hora=lambda u:time.strftime('%H:%M',time.gmtime(T0+u*900-3*3600))
# ---- textos (línea 1 / línea 2 con *dorado*)
TXT=[(0,3.35,'¿Cansado de','mirar gráficos?'),(3.35,SP,'El mercado no duerme.','Vos sí deberías.'),
 (SP+.15,tL,'Mientras tanto,','el bot sigue solo.'),(tL,tLx,'Abre LONG con','stop y objetivo.'),(tLx,tS,'Llegó al objetivo','y cerró solo.'),
 (tS,tSx,'Ahora abre SHORT.','Nadie tocó nada.'),(tSx,20.9,'Tocó el stop.','También pierde.'),(20.9,FIN,'Ningún bot acierta siempre.','Por eso va el stop.')]
NOM='BOT AUTOMÁTICO' if TT else 'BOT DE LUX'
Y0,Y1,X1=1010,1500,952   # área del gráfico
def plataforma(t):
    s=C.ImageSurface(C.FORMAT_RGB24,W,1060);c=C.Context(s);c.translate(0,-860);u=U(t);i0=int(u);pr=px(u);SPX=40.
    c.set_source_rgb(*BGC);c.paint()
    X=lambda i:742+(i+.5-u)*SPX
    # escala suave
    def rango(uu):
        a=max(0,int(uu-742/40));hi=max(max(K[k][1] for k in range(a,int(uu))),px(uu));lo=min(min(K[k][2] for k in range(a,int(uu))),px(uu))
        for p in(L,S):
            if p['u']-.6<=uu<=p['x']+2.2:hi=max(hi,p['tp'],p['sl']);lo=min(lo,p['tp'],p['sl'])
        return hi,lo
    R=[rango(max(31,U(t+d))) for d in np.linspace(-.45,.45,9)];hi=np.mean([r[0] for r in R]);lo=np.mean([r[1] for r in R]);m=(hi-lo)*.09;hi+=m;lo-=m
    Y=lambda v:Y0+(hi-v)/(hi-lo)*(Y1-Y0)
    # encabezado
    c.rectangle(0,860,W,64);c.set_source_rgb(.067,.08,.106);c.fill();c.new_path();c.arc(38,892,7,0,7);c.set_source_rgba(*UP,.55+.45*math.sin(t*5));c.fill()
    tx(c,NOM,58,901,'x',25,GOLD);x=58+tw(c,NOM,'x',25)+18;tx(c,'Activo',x,901,'m',22,UP);tx(c,hora(u),W-28,902,'s',25,TX,al=1);tx(c,'ARG',W-28-tw(c,hora(u),'s',25)-12,901,'r',19,MU,al=1)
    tx(c,'BTC/USDT',28,964,'b',27,WH);x=28+tw(c,'BTC/USDT','b',27)+14;tx(c,'15m',x,963,'m',21,MU);o=K[i0][0];ch=(pr/K[max(0,i0-96)][3]-1)*100 if 0 else (pr/o-1)*100
    x+=62;vis=P[i0][:int((u-i0)*59)+1]
    for l,v in(('O',o),('H',max(vis.max(),o)),('L',min(vis.min(),o)),('C',pr)):
        tx(c,l,x,963,'r',20,MU);x+=20;tx(c,n1(v),x,963,'r',20,UP if pr>=o else DN);x+=tw(c,n1(v),'r',20)+14
    c.set_line_width(1);c.set_source_rgb(.13,.15,.19);c.move_to(0,984);c.line_to(W,984);c.stroke()
    # grilla y ejes
    st=100 if hi-lo<900 else 200;v=math.ceil(lo/st)*st;c.set_line_width(1)
    while v<hi:
        yy=round(Y(v))+.5
        if yy>995:c.set_source_rgb(.09,.105,.135);c.move_to(0,yy);c.line_to(X1,yy);c.stroke();tx(c,n1(v),X1+14,yy+7,'r',20,MU)
        v+=st
    for i in range(max(0,int(u-30)),int(u)+9):
        if (i+2)%4==0:
            xx=round(X(i))+.5;c.set_source_rgb(.09,.105,.135);c.move_to(xx,985);c.line_to(xx,1590);c.stroke()
            if 20<xx<X1-20:tx(c,hora(i),xx,1616,'r',19,MU,al=.5)
    c.save();c.rectangle(0,985,X1,610);c.clip()
    # posiciones
    for p in(L,S):
        if u<p['u']:continue
        k=ease((t-cuando(p['u']))/.45);xa=X(p['u']-.5);xb=X(min(u,p['x'])-.5)if u>=p['x'] else X1;xb=max(xb,xa+4);fa=1 if u<p['x'] else max(.55,1-(t-cuando(p['x']))*.6)
        for q,co in((p['tp'],UP),(p['sl'],DN)):
            ya,yb=sorted((Y(p['e']),Y(p['e']+(q-p['e'])*k)));c.rectangle(xa,ya,xb-xa,yb-ya);c.set_source_rgba(*co,.20*fa);c.fill()
            yy=round(Y(p['e']+(q-p['e'])*k))+.5;c.set_source_rgba(*co,.9*fa);c.set_line_width(2);c.move_to(xa,yy);c.line_to(xb,yy);c.stroke()
        yy=round(Y(p['e']))+.5;c.set_source_rgba(.75,.78,.83,.9*fa);c.move_to(xa,yy);c.line_to(xb,yy);c.stroke()
        if xa<0:pass
    # volumen
    for i in range(max(0,int(u-30)),i0+1):
        f=1 if i<i0 else max(.04,(u-i0));vv=min(K[i][4],900)/900*78*f;c.rectangle(round(X(i)-SPX*.36),1592-vv,round(SPX*.72),vv);c.set_source_rgba(*(UP if (K[i][3] if i<i0 else pr)>=K[i][0] else DN),.42);c.fill()
    # media
    c.set_line_width(2.4);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(.95,.72,.25,.85)
    for i in range(max(0,int(u-30)),i0):c.line_to(X(i),Y(ema[i]))
    c.stroke()
    # velas
    for i in range(max(0,int(u-30)),i0+1):
        q=P[i] if i<i0 else P[i][:int((u-i0)*59)+1];o_,cc=q[0],(q[-1] if i<i0 else pr);h_,l_=max(q.max(),cc),min(q.min(),cc);co=UP if cc>=o_ else DN;xx=round(X(i));c.set_source_rgb(*co)
        c.rectangle(xx-1.5,Y(h_),3,Y(l_)-Y(h_));c.fill();ya,yb=sorted((Y(o_),Y(cc)));bw=round(SPX*.34);c.rectangle(xx-bw,ya,2*bw,max(2,yb-ya));c.fill()
    # línea de precio
    co=UP if pr>=K[i0][0] else DN;yp=Y(pr);c.set_dash([3,5]);c.set_line_width(1.5);c.set_source_rgba(*co,.9);c.move_to(0,yp);c.line_to(X1,yp);c.stroke();c.set_dash([])
    # etiquetas de la posición
    for p in(L,S):
        if u<p['u'] or u>p['x']+2.0:continue
        k=ease((t-cuando(p['u'])-.15)/.35)*(1-sm((u-p['x']-1.2)/.8))
        if k<=0:continue
        xa=X(p['u']-.5);ris=abs(p['e']-p['sl'])
        for q,co,l in((p['tp'],UP,f"Objetivo {n1(p['tp'])}"),(p['e'],(.33,.36,.42),f"{p['t']} {n1(p['e'])}"),(p['sl'],DN,f"Stop {n1(p['sl'])}")):
            z=20;w=tw(c,l,'s',z)+22;xx=max(16,min(xa+6,X1-w-8));yy=Y(q)
            if l.startswith('Obj') or l.startswith('Stop'):yy+=-19 if q>p['e'] else 19
            if q==p['e']:xx=max(16,xa-w-6)
            rr(c,xx,yy-16,w,32,5);c.set_source_rgba(*co,.96*k);c.fill();tx(c,l,xx+11,yy+7,'s',z,WH,k)
    c.restore()
    rr(c,X1+4,yp-19,W-X1-10,38,5);c.set_source_rgb(*(UP if pr>=K[i0][0] else DN));c.fill();tx(c,n1(pr),X1+14,yp+7,'s',21,WH)
    c.set_line_width(1);c.set_source_rgb(.13,.15,.19);c.move_to(X1+.5,985);c.line_to(X1+.5,1630);c.move_to(0,1630.5);c.line_to(W,1630.5);c.stroke()
    # registro de operaciones
    tx(c,'Registro del bot',28,1668,'s',22,WH);tx(c,'Precio real de BTC · operaciones de ejemplo',W-28,1667,'r',19,MU,al=1)
    ev=[(SP,hora(31),'Analizando el mercado',MU,''),(tL,hora(L['u']),'LONG abierto',UP,n1(L['e'])),(tLx,hora(L['x']),'Objetivo alcanzado',UP,n1(L['tp'])),(tS,hora(S['u']),'SHORT abierto',DN,n1(S['e'])),(tSx,hora(S['x']),'Stop ejecutado',DN,n1(S['sl']))]
    ev=[e for e in ev if t>=e[0]]
    for j,e in enumerate(reversed(ev[-4:])):
        k=ease((t-e[0])/.35) if j==0 else 1;yy=1708+(j-(1-ease((t-ev[-1][0])/.35)))*40 if j else 1708
        a=k*(1-.2*j);c.rectangle(0,yy-27,W,40)
        if j==0:c.set_source_rgba(*e[3],.13*max(0,1-(t-e[0])/1.6));c.fill()
        else:c.new_path()
        tx(c,e[1],28,yy,'r',21,MU,a);c.new_path();c.arc(116,yy-7,5,0,7);c.set_source_rgba(*e[3],a);c.fill();tx(c,e[2],134,yy,'m',22,TX,a);tx(c,e[4],470,yy,'r',21,TX,a)
    s.flush();return np.frombuffer(s.get_data(),np.uint8).reshape(1060,W,4)[:,:,:3].copy()
LEER={}
def toma(n,k):
    b=n.replace('s3b','s2')
    if n not in LEER:LEER[n]=[cv2.VideoCapture(f'/tmp/r/{b}.mp4'),-1,None]
    q=LEER[n];tot=int(q[0].get(7));k=min(k,tot-1)
    if q[1]!=k:
        if k!=q[1]+1:q[0].set(cv2.CAP_PROP_POS_FRAMES,k)
        ok,f=q[0].read()
        if ok:q[2]=f;q[1]=k
    return q[2]
GR=[np.random.default_rng(k).normal(0,1,(960,540)).astype(np.float32) for k in range(6)]
GR=[cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR) for g in GR]
def grad():
    y=np.linspace(0,1,860)[:,None];return y
LOGO=C.ImageSurface.create_from_png('/home/claude/r/m/studio/velas/logo.png')
def zoom(f,z,cx=.5,cy=.45):
    h,w=f.shape[:2];M=np.float32([[z,0,(1-z)*w*cx],[0,z,(1-z)*h*cy]]);return cv2.warpAffine(f,M,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def cuadro(n):
    t=n/F;a,b,nm=next(q for q in TOMAS if q[0]<=t<q[1] or q is TOMAS[-1]);k=int(round((t-a)*F));f=toma(nm,k if nm!='s6' else 4);z=1.0+.05*(t-a)/(b-a)
    out=np.zeros((H,W,3),np.uint8)
    if t<SP:out[:]=zoom(f,z)
    elif t<FIN:
        g=f if f.shape[0]==900 else f[770:1670];g=zoom(g,z);d=ease((t-SP+.04)/.34)
        yb=int(1920-(1920-860)*d);top=g[20:880]
        if d<1:out[:]=(22,16,13);out[:860]=top
        else:out[:860]=top
        if yb<H:out[yb:]=plataforma(t)[:H-yb]
        # borde de luz fino entre los dos mundos
        cv2.line(out,(0,yb),(W,yb),(70,150,200),2)
        # reflejo de la pantalla del bot sobre la mesa
    else:
        g=cv2.resize(cv2.GaussianBlur(cv2.resize(f,(180,320),interpolation=cv2.INTER_AREA),(0,0),6),(W,H));out[:]=cv2.convertScaleAbs(zoom(g,1.02+.03*(t-FIN)),alpha=.42)
    gr=GR[n%6]*(3.6 if t<SP or t>=FIN else 0)
    if t<SP or t>=FIN:out=np.uint8(np.clip(out.astype(np.float32)+gr[...,None],0,255))
    else:out[:860]=np.uint8(np.clip(out[:860].astype(np.float32)+(GR[n%6][:860]*3.6)[...,None],0,255))
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H);c=C.Context(s)
    full=t<SP
    if t<FIN:
        # degradado para que el texto se lea sobre el video
        base=1500 if full else 860;c.rectangle(0,base-460,W,460 if not full else H-base+460);p=C.LinearGradient(0,base-460,0,base);p.add_color_stop_rgba(0,0,0,0,0);p.add_color_stop_rgba(1,.01,.015,.03,.86);c.set_source(p);c.fill()
        c.rectangle(0,0,W,260);p=C.LinearGradient(0,0,0,260);p.add_color_stop_rgba(0,.01,.015,.03,.65);p.add_color_stop_rgba(1,0,0,0,0);c.set_source(p);c.fill()
        # marca y hora
        tx(c,'LUX CRIPTOS',60,176,'x',28,GOLD);uu=U(t)
        hh=time.strftime('%H:%M:%S',time.gmtime(T0+uu*900-3*3600));tx(c,hh,W-60,176,'s',28,WH,.85,al=1);xq=W-60-tw(c,hh,'s',28)-18;c.new_path();c.arc(xq,167,6,0,7);c.set_source_rgba(.95,.25,.25,.5+.5*math.sin(t*6));c.fill()
        e=next((q for q in TXT if q[0]<=t<q[1]),None)
        if e:
            et=t-e[0];z=92 if full else 62;w=max(tw(c,q,'x',z) for q in e[2:4]);z*=min(1,(W-120)/w)
            yb=1395 if full else 762
            for j,l in enumerate(e[2:4]):
                q=ease((et-j*.10)/.32) if e[0]>0 else ease((et+.4-j*.05)/.32)
                y=yb+j*z*1.13+26*(1-q);c.save();c.rectangle(0,yb+j*z*1.13-z*1.05,W,z*1.42);c.clip();tx(c,l,60,y,'x',z,GOLD if j else WH,q);c.restore()
    else:
        import render as R
        et=t-FIN;cx=W/2;OR=(1,.80,.30);q=R.back(et/.4);k=300/LOGO.get_width()*max(q,.01);c.save();c.translate(cx,500);c.scale(k,k);c.set_source_surface(LOGO,-LOGO.get_width()/2,-LOGO.get_height()/2);c.paint();c.restore()
        FR=('¿LO DEJARÍAS','*OPERAR SOLO?*') if TT else ('CONOCÉ EL','*BOT DE LUX*');bt='Comentá SÍ o NO' if TT else 'Mirá cómo funciona'
        for j,l in enumerate(FR):
            if et>.15+j*.1:z=R.entra(c,l,'LuxBlack',118,900);q=R.back((et-.15-j*.1)/.3);c.save();c.translate(cx,850+j*130);c.scale(max(q,.01),max(q,.01));R.text(c,l,0,0,z,'LuxBlack',stroke=16);c.restore()
        if et>.6:q=max(.01,R.back((et-.6)/.35)*(1+.02*math.sin(t*7)));z=R.entra(c,bt,'LuxBlack',54,700);w=R.tw(c,bt,'LuxBlack',z)+110;c.save();c.translate(cx,1130);c.scale(q,q);R.rr(c,-w/2,-62,w,124,62);c.set_source_rgb(*OR);c.fill();R.text(c,bt,0,19,z,'LuxBlack',(.04,.04,.05));c.restore()
        a_=ease((et-.9)/.3)
        if TT:R.text(c,'Seguinos para aprender más',cx,1285,42,'LuxBold',a=a_)
        else:R.text(c,'*luxcriptos.com*',cx,1280,64,'LuxBlack',a=a_);R.text(c,'¿Lo dejarías operar solo? Comentá SÍ o NO',cx,1350,34,'LuxSemi',a=a_*.9)
        R.text(c,'Precio real de BTC. Operaciones de ejemplo, no resultados del bot.',cx,1430,26,'LuxSemi',a=a_*.7);R.text(c,'No es asesoramiento financiero. Operar conlleva riesgo.',cx,1470,26,'LuxSemi',a=a_*.7)
    s.flush();A=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)
    return cv2.add(cv2.multiply(out,cv2.cvtColor(255-A[:,:,3],cv2.COLOR_GRAY2BGR),scale=1/255.),A[:,:,:3].copy())
def tramo(q):
    a,b,o=q;cv2.setNumThreads(1);p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {F} -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {o}'.split(),stdin=subprocess.PIPE)
    for n in range(a,b):p.stdin.write(cv2.cvtColor(cuadro(n),cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close();assert p.wait()==0
if __name__=='__main__':
    if 'hoja' in sys.argv:
        ts=[.9,2.6,4.8,6.1,7.6,9.2,12.2,14.0,15.9,17.6,19.4,21.8,25.6];cv2.imwrite('/tmp/r/hoja.png',np.vstack([np.hstack([cv2.resize(cuadro(int(x*F)),(378,672),interpolation=cv2.INTER_AREA) for x in q]) for q in(ts[:5],ts[5:10],ts[10:]+[0,0])]));sys.exit()
    import os;os.makedirs(OUT,exist_ok=True);N=int(DUR*F);m=N//2;q=[(0,m,OUT+'/0.mp4'),(m,N,OUT+'/1.mp4')]
    with ProcessPoolExecutor(2) as ex:list(ex.map(tramo,q))
    open(OUT+'/l.txt','w').write(''.join(f"file '{x[2]}'\n" for x in q))
    audio.crear(OUT+'/a.wav',DUR,[3.35,SP,tL,tLx,tS,20.9],[tSx],[],FIN,11,0)
    subprocess.run(f'ffmpeg -v error -y -f concat -safe 0 -i {OUT}/l.txt -i {OUT}/a.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 160k -movflags +faststart -t {N/F:.3f} {OUT}/v.mp4'.split(),check=True);print('ok',N/F)
