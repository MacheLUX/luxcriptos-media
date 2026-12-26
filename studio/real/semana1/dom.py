"""Domingo 27: ¿Entrarías o esperarías? Ruptura REAL de Bitcoin (3/11/2026, velas de 15 min). Sin voz, sin cierre publicitario."""
import sys;from kit import *
D=15.4;M=json.load(open('nov3_1m.json'));t0=1793741400000 # 03/11 21:30 UTC
import datetime as dt;t0=int(dt.datetime(2026,11,3,21,30,tzinfo=dt.UTC).timestamp()*1000)
i0=next(i for i,q in enumerate(M) if q[0]==t0);TE=77890
# recorrido minuto a minuto: abre, extremo mas cercano, el otro, cierra
def ruta(q):o,h,l,c=q[1:5];return[o,l,h,c] if c>=o else[o,h,l,c]
VE={};VO={}
for k in range(-40,3):
    z=M[i0+k*15:i0+k*15+15];VE[k]=np.concatenate([np.interp(np.linspace(0,3,12),range(4),ruta(q)) for q in z]);VO[k]=sum(q[5] for q in z)
def px(u):k=int(math.floor(u));p=VE[k];return float(np.interp((u-k)*(len(p)-1),range(len(p)),p))
TQ=[(-32,77887),(-23,77820),(-12,77893)]
# camara: (t, vela centrada en x, precio centrado, separacion, px por dolar)
def eje(t,P):
    for a,b in zip(P,P[1:]):
        if t<b[0]:q=sm((t-a[0])/(b[0]-a[0]));return[math.exp(mez(math.log(x),math.log(y),q)) if j>1 else mez(x,y,q) for j,(x,y) in enumerate(zip(a[1:],b[1:]))]
    return P[-1][1:]
CAM=[(0,.1,77960,250,3.6),(1.45,.4,77975,215,3.2),(2.15,-30,77640,34,1.02),(7.4,-15.5,77710,27,1.02),(9.2,-4.5,77800,68,2.0),(10.2,-1.2,77850,62,1.75),(15.4,-1.6,77855,66,1.85)]
def reloj(t):   # hasta donde llego el precio
    if t<1.5:return mez(.05,.93,sm(t/1.5)*.9+.1*t/1.5)
    if t<2.15:return mez(.93,-34,sm((t-1.5)/.65))
    if t<7.5:return mez(-34,0,(t-2.15)/5.35)
    if t<9.0:return mez(0,.93,out((t-7.5)/1.5))
    return .93+.012*math.sin((t-9)*2.1)
def cuando(k):return 2.15+(k+.55+34)/34*5.35
y,x=np.mgrid[0:H:4,0:W:4].astype(np.float32);g=np.exp(-(((x-620)/760)**2+((y-820)/820)**2))
BG=np.clip(cv2.resize(np.stack([12+30*g,9+17*g,7+9*g],-1),(W,H),interpolation=cv2.INTER_CUBIC)+np.random.default_rng(2).uniform(-1,1,(H,W,1)),0,255).astype(np.uint8)
VI=np.clip(1.08-.55*(((x-540)/900)**2+((y-930)/1250)**2),0,1);VI=cv2.resize(VI,(W,H));VI3=cv2.merge([np.uint8(255*VI)]*3)
def cuadro(t):
    uc,pc,sp,k=eje(t,CAM);ue=reloj(t);tem=max(0,1-(t-9.0)/.35) if t>9.0 else 0;tem=max(tem,max([max(0,1-(t-cuando(q))/.25)*.5 for q,_ in TQ if t>=cuando(q)]+[0]))
    X=lambda u:560+(u-uc)*sp+tem*9*math.sin(t*95);Y=lambda p:800-(p-pc)*k+tem*9*math.cos(t*83)
    s,c=lienzo();z,b=lienzo()   # z = lo que brilla
    # grilla en perspectiva de fondo
    c.set_line_width(1.5);paso=200 if k<1.5 else 100
    for p in range(int(76600//paso*paso),78800,paso):
        yy=Y(p)
        if 260<yy<1400:c.set_source_rgba(1,1,1,.055);c.move_to(0,yy);c.line_to(W,yy);c.stroke();txt(c,f'{p:,}'.replace(',','.'),1000,yy-10,25,'Inter',(1,1,1),.34,al=1)
    # techo
    lt=cl((t-2.6)/.8) if t>1.6 else 1;ya=Y(TE);xa=0;xb=W*lt
    for cc,a,w in((c,.95,5),(b,.7,12)):
        cc.set_source_rgba(*GO,a);cc.set_line_width(w);cc.move_to(xa,ya);cc.line_to(xb,ya);cc.stroke()
    if 3.0<t<13:c.set_source_rgba(*GO,.07);c.rectangle(0,ya,xb,46*k);c.fill();txt(c,'TECHO  77.890',84,ya-20,40,'Anton',GO,cl((t-3)/.3),al=0,sombra=.6)
    ku=int(math.floor(ue));an=sp*.62
    for q in range(-40,ku+1):
        xx=X(q+.5)
        if not -an<xx<W+an:continue
        p=VE[q][:max(1,int((ue-q)*len(VE[q])))] if q==ku else VE[q];o,z_,hi,lo=p[0],p[-1],p.max(),p.min();al=z_>=o;v=q==ku
        col=(UP if al else DN) if v else ((.90,.93,.98) if al else (.36,.40,.48))
        for cc,a in((c,1),)+(((b,.75),) if v else ()):
            cc.set_source_rgba(*col,a);cc.set_line_width(max(2.2,sp*.055));cc.move_to(xx,Y(hi));cc.line_to(xx,Y(lo));cc.stroke();R.rr(cc,xx-an/2,min(Y(o),Y(z_)),an,max(4,abs(Y(o)-Y(z_))),min(7,sp*.06));cc.fill()
        # volumen
        c.set_source_rgba(*col,.28);h=VO[q]*.42*((ue-q) if v else 1);c.rectangle(xx-an/2,1420-h,an,h);c.fill()
    # toques
    for n,(q,p) in enumerate(TQ):
        tt=t-cuando(q)
        if tt<0 or t>9.6:continue
        a=cl((9.6-t)/.3);xx,yy=X(q+.5),Y(p)
        for cc,w in((c,5),(b,9)):
            cc.set_source_rgba(*GO,max(0,1-tt/.7)*a);cc.set_line_width(w);cc.arc(xx,yy,18+130*out(tt/.7),0,7);cc.stroke()
        e=back(tt/.3);c.save();c.translate(xx,yy-88);c.scale(max(e,.01),max(e,.01));c.arc(0,0,37,0,7);c.set_source_rgba(*GO,a);c.fill();txt(c,str(n+1),0,19,50,'Anton',(.06,.05,.03),a);c.restore()
    # caminos posibles
    if t>10.0:
        x0,y0=X(1.35),Y(px(.93));q=out((t-10.0)/1.0)
        for sg,col,l,d in((1,UP,'¿SIGUE?',0),(-1,DN,'¿VUELVE?',.45)):
            q=out((t-10.0-d)/.9)
            if q<=0:continue
            pts=[(x0+300*w,y0-sg*(215*w**1.5 if sg>0 else 270*w**1.6)-14*math.sin(w*9)) for w in np.linspace(0,q,40)]
            for cc,w,a in((c,8,.95),(b,14,.6)):
                cc.set_source_rgba(*col,a);cc.set_line_width(w);cc.set_line_cap(C.LINE_CAP_ROUND);cc.set_dash([3,20],-t*46);cc.move_to(*pts[0]);[cc.line_to(*p) for p in pts[1:]];cc.stroke();cc.set_dash([])
            golpe(c,l,850,pts[-1][1]+(-42 if sg>0 else 78),66,t-10.0-d-.55,col,sombra=.7)
    im=sobre(BG,s);im=halo(im,z,18,1.5)
    # profundidad: bordes desenfocados en los primeros planos + leve perspectiva
    m=cl((sp-70)/150)
    ya_=.10*math.sin(t*.55+.6);qd=[]
    for a_,b_ in((0,0),(W,0),(W,H),(0,H)):d=1+ya_*(a_-540)/1500;qd.append([540+(a_-540)*1.07/d,960+(b_-960)*1.07/d])
    im=cv2.warpPerspective(im,cv2.getPerspectiveTransform(np.float32([[0,0],[W,0],[W,H],[0,H]]),np.float32(qd)),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if m>.02:
        bl=cv2.resize(cv2.GaussianBlur(cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),4.5*m),(W,H));yy_,xx_=MK;im=cv2.add(cv2.multiply(im,yy_,scale=1/255.),cv2.multiply(bl,xx_,scale=1/255.))
    im=cv2.multiply(im,VI3,scale=1/255.)
    if 1.5<t<2.2:im=cv2.blur(im,(1,int(1+70*math.sin(math.pi*(t-1.5)/.7))))   # latigazo hacia atras
    s,c=lienzo()
    p=C.LinearGradient(0,1230,0,H);[p.add_color_stop_rgba(a,.02,.025,.04,v) for a,v in((0,0),(.35,.86),(1,.95))];c.set_source(p);c.rectangle(0,1230,W,H);c.fill()
    marca(c,.8,64,210);txt(c,'Bitcoin · velas de 15 min · precios reales',64,300,27,'Inter Medium',WH,.55,al=0)
    if t<1.75:
        txt(c,'¿ENTRARÍAS',540,1375,176,sombra=.5);txt(c,'*ACÁ?*',540,1555,176,sombra=.5,a=1)
    golpe(c,'EL PRECIO CHOCA',540,1415,112,t-2.6,sal=cuando(-12)-2.65);golpe(c,'CONTRA UN *TECHO*',540,1545,112,t-2.8,sal=cuando(-12)-2.85)
    n=sum(t>=cuando(q) for q,_ in TQ)
    if t<7.5 and n>1:golpe(c,f'LO TOCA *{n} VECES*',540,1480,128,t-cuando(TQ[n-1][0]))if n>2 else None
    golpe(c,'Y RECIÉN AHÍ',540,1415,112,t-7.6,sal=2.2);golpe(c,'*LO ROMPE*',540,1565,150,t-8.2,hl=UP,sal=1.6)
    golpe(c,'¿ENTRARÍAS',540,1405,140,t-10.0,sal=3.1);golpe(c,'*O ESPERARÍAS?*',540,1555,140,t-10.45,sal=2.65)
    golpe(c,'ESTO PASÓ *DE VERDAD*',540,1415,104,t-13.15);golpe(c,'EL MARTES, CÓMO TERMINÓ',540,1535,84,t-13.6)
    im=sobre(im,s)
    if 9.0<=t<9.12:im=cv2.convertScaleAbs(im,alpha=1.35,beta=18)
    return im
m=np.clip(1.35-(((x-560)/520)**2+((y-860)/620)**2),0,1);m=cv2.resize(m,(W,H));MK=(cv2.merge([np.uint8(255*m)]*3),cv2.merge([np.uint8(255-np.uint8(255*m))]*3))
def sonido():
    s=Son(D,3);s.boom(.02,.8);s.colchon(0,1.6,(55,82.4,110),.2);s.fuera(1.9,.7,.5);s.colchon(2.1,7.6,(55,82.4,130.8),.17)
    for k in np.arange(2.2,7.4,.334):s.tick(k,.12)
    for n,(q,_) in enumerate(TQ):s.hit(cuando(q),.8,90+14*n);s.ding(cuando(q),(440,494,587)[n],.16)
    s.sube(9.0,1.5,.4);s.boom(9.0,1)
    for k in np.arange(9.9,13.0,.86):s.latido(k,.75)
    s.colchon(9.2,D,(51.9,77.8,123.5),.15);s.fuera(10.2,.5,.2);s.fuera(10.7,.5,.2);s.hit(13.15,.7);s.hit(13.6,.6,80);return s
if __name__=='__main__':
    if 'hoja' in sys.argv:hoja(cuadro,[0,.7,1.4,1.8,2.8,cuando(-32)+.1,cuando(-23)+.15,cuando(-12)+.25,7.8,8.6,9.2,10.6,11.6,12.8,13.4,14.8,.03,D-.05],'dom.png')
    else:armar(cuadro,D,sonido(),'/tmp/r/sem1/sal/2026-12-27-entrarias-o-esperarias.mp4',1.0)
