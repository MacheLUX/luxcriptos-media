"""Miércoles 30: «Las etapas de una operación». Un emoji viaja sobre el precio REAL de Bitcoin. Humor, sin voz ni cierre publicitario."""
import sys;from kit import *;import datetime as dt
from lun import emoji
K=json.load(open('../btc15.json'));mejor=None;g_=np.exp(-.5*(np.arange(-9,10)/3.0)**2)
def camino(a,b):
    p=[];[p.extend([q[1],*((q[3],q[2]) if q[4]>=q[1] else (q[2],q[3]))]) for q in K[a:b]];p=np.array(p+[K[b-1][4]]);return np.convolve(np.pad(p,9,'edge'),g_/g_.sum(),'valid')
C_=np.array([q[4] for q in K])
for ip_ in range(40,len(K)-90):
    if C_[ip_]<C_[ip_-24:ip_+60].max():continue
    ib_=ip_+int(np.argmin(C_[ip_:ip_+56]))
    if not 26<=ib_-ip_<=54:continue
    a0=ip_-22;T,Lo=C_[ip_],C_[ib_];r=T-Lo;reb=C_[ib_+1:ib_+16].max()-Lo;tl=C_[ib_+16:ib_+40].min()-Lo;sub=T-C_[a0:a0+5].mean()
    if r/T<.03 or reb/r<.35 or tl<.12*r or sub/r<.3:continue
    n=min(r/T,.08)*6+min(reb/r,.8)+min(sub/r,.6)
    if not mejor or n>mejor[0]:mejor=(n,ip_,ib_,r/T,sub/T,reb/Lo)
n_,ip,ib,caida,sub,reb=mejor;ia=ip-22;iz=ib+18;FE=dt.datetime.fromtimestamp(K[ip][0]/1000,dt.UTC);p=camino(ia,iz);N=len(p)
top=int(np.argmax(p[:(ip-ia)*3+14]));bot=top+int(np.argmin(p[top:]))
E=[(0,'😎','Esta es la buena'),(2.3,'🤑','Ya estoy mirando autos'),(4.4,'😅','Retrocede para\ntomar impulso'),(6.5,'🙂','Es normal, es normal'),(8.6,'🙈','No miro más el gráfico'),(10.6,'😭','No opero nunca más'),(13.1,'😳','No. Justo ahora no.')]
D=16.4;f=lambda q:top+(bot-top)*q
FI=max(range(bot+18,min(N-1,bot+42)),key=lambda j:p[j]);KT=[(-.6,2),(0,14),(2.2,top-9),(4.0,top+2),(4.5,f(.07)),(6.5,f(.42)),(8.6,f(.72)),(10.7,bot-2),(12.7,bot+1),(14.6,FI-8),(D,FI)]
def suav(t):   # avance con aceleraciones naturales
    ts=[k[0] for k in KT];return float(np.mean([np.interp(t+d,ts,[k[1] for k in KT]) for d in np.linspace(-.35,.35,15)]))
DX=25;ES=3000/(p.max()-p.min())*1.0;PX=lambda i:i*DX;PY=lambda v:-(v-p.min())*ES;val=lambda i:float(np.interp(i,range(N),p))
rg=np.random.default_rng(6);ST=[(rg.uniform(0,4000),rg.uniform(0,2600),rg.uniform(.15,.5),rg.uniform(1.5,5)) for _ in range(150)]
y_,x_=np.mgrid[0:H:4,0:W:4].astype(np.float32)
def fon(a,b):q=(y_/H)[...,None];im=np.array(a)*(1-q)+np.array(b)*q;g=np.exp(-(((x_-540)/620)**2+((y_-900)/600)**2))[...,None];im=im*(1+.9*g);return np.clip(cv2.resize(im.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)+rg.uniform(-1,1,(H,W,1)),0,255).astype(np.uint8)
BV,BR=fon((46,30,8),(40,16,6)),fon((26,8,36),(30,12,10))
def cam(t):   # camara con inercia
    m=sm((t-12.75)/.7);q0=suav(12.95);A=(PX(q0),PY(val(q0)));r=[(PX(suav(t+d)),PY(val(suav(t+d)))) for d in np.linspace(-.5,.45,9)];r=np.mean(r,0);return r*(1-m)+m*np.array([(PX(FI)+A[0])/2-60,(PY(p[FI])+A[1])/2+40])
def cuadro(t):
    i=suav(t);v=val(i);x,y=PX(i),PY(v);cx,cy=cam(t);cx+=70;vel=(val(i+1.5)-val(i-1.5))/3*ES;zo=1.06-.16*sm((t-4)/2)+.10*sm((t-10.4)/.5)-.26*sm((t-12.8)/.8)
    k=max(range(len(E)),key=lambda j:E[j][0] if E[j][0]<=t else -1);mal=0;TX=lambda a:540+(a-cx)*zo;TY=lambda a:960+(a-cy)*zo
    m=float(np.interp(t,[0,3.8,5.5,12.7,13.6],[0,0,1,1,0]));im=cv2.addWeighted(BV,1-m,BR,m,0);s,c=lienzo();z,b=lienzo()
    for a,q,pr,r in ST:c.arc((a-cx*pr)%1300-100,(q-cy*pr)%2200-100,r,0,7);c.set_source_rgba(1,1,1,.10+pr*.35);c.fill()
    c.set_line_width(2);c.set_source_rgba(1,1,1,.05)
    for j in range(-2,14):q=(j*190*zo-cy*zo)%(190*12*zo)-200;c.move_to(0,q);c.line_to(W,q)
    c.stroke()
    a0,a1=max(0,int(i)-40),min(N-1,int(i)+36);pts=[(TX(PX(j)),TY(PY(p[j])),j) for j in range(a0,a1+1)]
    # lo que ya paso: cinta brillante; lo que viene: apenas insinuado
    ya=[q for q in pts if q[2]<=i]+[(TX(x),TY(y),i)];fu=[(TX(x),TY(y),i)]+[q for q in pts if q[2]>i]
    c.move_to(ya[0][0],H);[c.line_to(q[0],q[1]) for q in ya];c.line_to(ya[-1][0],H);c.close_path();col=tuple(mez(a,b_,m) for a,b_ in zip((.18,.62,1),(1,.27,.38)));gr=C.LinearGradient(0,TY(y)-200,0,1700);gr.add_color_stop_rgba(0,*col,.34);gr.add_color_stop_rgba(1,*col,0);c.set_source(gr);c.fill()
    c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.set_dash([2,20]);c.set_line_width(6);c.set_source_rgba(1,1,1,.22);c.move_to(*fu[0][:2]);[c.line_to(*q[:2]) for q in fu[1:]];c.stroke();c.set_dash([])
    for cc,w,a in((b,26,.8),(c,13,1)):cc.set_line_join(C.LINE_JOIN_ROUND);cc.set_line_cap(C.LINE_CAP_ROUND);cc.set_source_rgba(*col,a);cc.set_line_width(w*zo);cc.move_to(*ya[0][:2]);[cc.line_to(*q[:2]) for q in ya[1:]];cc.stroke()
    # personaje
    tk=t-E[k][0];R_=118*zo;ang=max(-.6,min(.6,vel/90))*(-1);sq=1+.10*math.sin(t*14)*min(1,abs(vel)/60)+.35*math.exp(-tk*9)*(1 if k else 0)
    ex,ey=TX(x),TY(y)-R_*.94
    if t>10.6 and k==5:ex+=5*math.sin(t*50);ang=0
    if k==6:
        # el precio se va solo: el personaje queda en el piso
        q0=suav(12.95);ex,ey=TX(PX(q0)),TY(PY(val(q0)))-R_*.94;ang=0;e=(TX(x),TY(y));b.arc(*e,34,0,7);b.set_source_rgba(*col,.9);b.fill();c.arc(*e,20,0,7);c.set_source_rgba(1,1,1,1);c.fill()
    c.save();c.translate(ex,ey);c.rotate(ang);c.scale(2*R_/128*(2-sq if sq>1 else 1),2*R_/128*sq);c.set_source_surface(emoji(E[k][1]),-68,-64);c.get_source().set_filter(C.FILTER_BEST);c.paint();c.restore()
    im=halo(im,z,20,1.5);im=sobre(im,s);s,c=lienzo()
    # globo con lo que piensa
    L=E[k][2].split('\n');zf=66;w=max(ancho(c,l,'Inter SemiBold',zf) for l in L)+90;h=len(L)*82+56;e=back(tk/.3) if k or t>.0 else 1
    if k==0:e=1
    bx=min(max(ex,60+w/2),W-60-w/2);by=max(ey-R_-60,430+h) if k<6 else ey+R_+70+h
    c.save();c.translate(ex,by+30);c.scale(max(e,.01),max(e,.01));c.translate(-ex,-by-30);R.rr(c,bx-w/2,by-h,w,h,46);c.set_source_rgba(1,1,1,.97);c.fill();qx=min(max(ex,bx-w/2+70),bx+w/2-70);yt=by-2 if k<6 else by-h+2;c.move_to(qx-24,yt);c.line_to(qx+24,yt);c.line_to(ex,yt+(36 if k<6 else -36));c.close_path();c.fill()
    for j,l in enumerate(L):txt(c,l,bx,by-h+92+j*82,zf,'Inter SemiBold',(.06,.08,.14),1)
    c.restore()
    if 10.8<t<13.1:q=back((t-11.3)/.3);c.save();c.translate(540,1420);c.scale(max(q,.01),max(q,.01));txt(c,'Vendió en el piso',0,0,64,'LuxBlack',GO,1,sombra=.6);c.restore()
    if t>14.2:q=back((t-14.2)/.35);c.save();c.translate(540,1480);c.scale(max(q,.01),max(q,.01));txt(c,'¿En qué etapa estás hoy?',0,0,64,'LuxBlack',WH,1,sombra=.6);c.restore()
    p_=C.LinearGradient(0,0,0,430);p_.add_color_stop_rgba(0,.03,.03,.07,.92);p_.add_color_stop_rgba(.75,.03,.03,.07,.75);p_.add_color_stop_rgba(1,.03,.03,.07,0);c.set_source(p_);c.rectangle(0,0,W,430);c.fill()
    txt(c,'Las etapas de una operación',540,270,58,'LuxBlack',WH,1,sombra=.4);txt(c,f'Bitcoin, {FE.day} de {MES[FE.month-1]} · precio real',540,330,30,'Inter Medium',WH,.6);txt(c,'LUX *CRIPTOS*',540,185,26,'LuxBlack',WH,.6)
    return sobre(im,s)
MES='enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
def sonido():
    s=Son(D,9);s.ritmo(0,4.2,120,58,.75,(3,4,5,4));s.pop(.02,700,.4)
    for j,(a,_,_) in enumerate(E[1:]):s.pop(a,900-90*j,.5)
    s.ding(2.35,1175,.18);s.ding(2.5,1568,.16)
    for a in(4.4,6.5,8.6):q=s.T(1.5);s.add(a,np.sin(2*np.pi*np.cumsum(520*2**(-q*1.1))/SR)*np.exp(-q*1.2)*np.minimum(1,(1.5-q)*8),.22);s.hit(a,.5,60)
    s.colchon(4.2,12.8,(49,58.3,69.3),.15)
    for a in np.arange(4.6,10.5,.7):s.latido(a,.4)
    s.boom(10.7,1);s.sube(13.6,.9,.3);s.ritmo(13.1,D,120,58,.7,(3,4,5,4));s.pop(14.2,900,.4);return s
if __name__=='__main__':
    print('caida %.1f%% suba %.1f%% rebote %.1f%%'%(caida*100,sub*100,reb*100),FE,'N',N,top,bot)
    if 'hoja' in sys.argv:hoja(cuadro,[0,1,2.2,3.2,4.2,5.2,6.4,7.4,8.4,9.6,10.5,11.6,12.8,13.3,13.9,14.6,15.4,16.2],'mie.png')
    else:armar(cuadro,D,sonido(),'/tmp/r/sem1/sal/2026-12-30-etapas-de-una-operacion.mp4',2.9)
