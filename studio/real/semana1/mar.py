"""Martes 29: ¿Caíste en la trampa? Desenlace del desafío del domingo, dibujado con marcador sobre papel, con voz. Precios y volumen reales."""
import sys;from kit import *;import datetime as dt,soundfile as sf
M=json.load(open('nov3_1m.json'));t0=int(dt.datetime(2026,11,3,21,30,tzinfo=dt.UTC).timestamp()*1000);i0=next(i for i,q in enumerate(M) if q[0]==t0);TE=77890
VE={}
for k in range(-36,27):z=M[i0+k*15:i0+k*15+15];VE[k]=(z[0][1],max(q[2] for q in z),min(q[3] for q in z),z[-1][4],sum(q[5] for q in z))
VM=json.load(open('mar.json'));IN=[];t=.10
for v in VM:IN.append(t);t+=v['d']+.20
D=t+.55;I=IN+[D];pal=lambda k,w:IN[k]+next(b for l,b,_ in VM[k]['w'] if w in l.lower())
TI=(.10,.11,.15);RO=(.86,.13,.16);VR=(.05,.52,.36);AZ=(.10,.28,.78)
rg=np.random.default_rng(5);g=rg.normal(0,1,(H//2,W//2));PA=cv2.resize(cv2.GaussianBlur(g,(0,0),.8),(W,H))*5+cv2.resize(cv2.GaussianBlur(rg.normal(0,1,(H//8,W//8)),(0,0),7),(W,H))*34
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);PA=PA-26*(((xx-540)/900)**2+((yy-900)/1500)**2)
PA=np.clip(np.stack([PA+222,PA+236,PA+241],-1),0,255).astype(np.uint8)
MK='Permanent Marker'
def garabato(c,P,w,col,a=1,sd=0,am=2.2,q=1):
    """linea con pulso de mano; q = parte ya dibujada"""
    P=np.array(P,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=max(3,int(d[-1]/16));s=np.linspace(0,d[-1]*cl(q),n);r=np.random.default_rng(int(sd)%99991)
    N=np.cumsum(r.normal(0,1,(n,2)),0);N-=np.linspace(N[0],N[-1],n);X=np.interp(s,d,P[:,0])+N[:,0]*am*.45;Y=np.interp(s,d,P[:,1])+N[:,1]*am*.45
    c.set_source_rgba(*col,a);c.set_line_width(w);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.move_to(X[0],Y[0]);[c.line_to(*p) for p in zip(X[1:],Y[1:])];c.stroke()
def circ(x,y,rx,ry,v=1.12):return[(x+rx*math.cos(-2.2+w*2*math.pi*v)*(1+.03*w),y+ry*math.sin(-2.2+w*2*math.pi*v)*(1+.04*w)) for w in np.linspace(0,1,40)]
CAM=[(0,19.5,76450,95,.60),(I[1]-.12,20.3,76350,100,.60),(I[1]+.35,-6,77700,62,1.35),(pal(1,'arriba')-.2,-3.5,77820,70,1.5),(I[2]-.05,-2.6,77840,74,1.5),(pal(2,'abajo')-.1,4.5,77720,64,1.25),(pal(2,'dólares')+.1,16.5,77000,40,.43),(I[3]+.2,15.0,77000,40,.43),(pal(3,'volumen')-.15,-15.6,77560,28.5,.72),(I[4],-15.6,77560,28.5,.72),(I[5]-.15,-15.4,77560,29,.73),(D,-15.4,77560,29,.73)]
def eje(t):
    for a,b in zip(CAM,CAM[1:]):
        if t<b[0]:q=sm((t-a[0])/(b[0]-a[0]));return[mez(a[1],b[1],q),mez(a[2],b[2],q),math.exp(mez(math.log(a[3]),math.log(b[3]),q)),math.exp(mez(math.log(a[4]),math.log(b[4]),q))]
    return CAM[-1][1:]
def hasta(t):
    if t<I[1]:return mez(16.6,22.98,sm((t+.25)/1.35))
    if t<I[1]+.3:return .98
    if t<I[2]:return mez(-9,.98,sm((t-I[1]-.3)/(pal(1,'arriba')-I[1]+.05)))
    if t<I[3]:return float(np.interp(t,[I[2],pal(2,'abajo')+.1,pal(2,'dólares')],[.98,9.98,22.98]))
    if t<pal(3,'volumen')-.3:return 22.98
    return .98
def cuadro(t):
    uc,pc,sp,k=eje(t);u=hasta(t);bo=int(t*8);X=lambda q:540+(q-uc)*sp;Y=lambda p:790-(p-pc)*k;s,c=lienzo();vo=cl((t-(pal(3,'volumen')-.35))/.4) if t<I[5]+9 else 0
    c.save()
    # cuadricula de cuaderno que se mueve con la camara
    c.set_line_width(2);c.set_source_rgba(.35,.5,.75,.16);ox=(X(0))%72;oy=(Y(77000))%72
    for i in range(-1,16):c.move_to(ox+i*72,0);c.line_to(ox+i*72,H)
    for i in range(-1,28):c.move_to(0,oy+i*72);c.line_to(W,oy+i*72)
    c.stroke()
    ya=Y(TE)
    if -50<ya<1500:
        garabato(c,[(-20,ya),(W+20,ya)],9,(.93,.60,.05),.95,7+bo%3,2.5,cl((t-I[1]-.1)/.5) if I[1]<=t<I[2] else 1);txt(c,'el techo',90,ya-26,54,MK,(.80,.48,.02),1,al=0)
    ku=int(math.floor(u));an=sp*.6
    for q in range(-36,ku+1):
        x=X(q+.5)
        if not -an<x<W+an:continue
        o,hi,lo,z,v=VE[q];f=u-q if q==ku else 1
        if f<1:z=o+(z-o)*f;hi=max(o,z)+(hi-max(o,VE[q][3]))*f;lo=min(o,z)-(min(o,VE[q][3])-lo)*f
        up=z>=o;col=RO if(q>=1 and not up) else TI;sd=q*17+bo%3;y1,y2=Y(max(o,z)),Y(min(o,z));y2=max(y2,y1+5);w=max(3.5,sp*.075)
        dim=1-.72*vo;garabato(c,[(x,Y(hi)),(x,y1)],w,col,dim,sd,1);garabato(c,[(x,y2),(x,Y(lo))],w,col,dim,sd+1,1)
        if not up:   # relleno a rayones
            c.save();c.rectangle(x-an/2,y1,an,y2-y1);c.clip();c.set_source_rgba(*col,.28*dim);c.paint();n=int((y2-y1+an)/11)+1
            for j in range(n):yy=y1-an+j*11;garabato(c,[(x-an/2,yy+an),(x+an/2,yy)],3.6,col,.85*dim,sd+j,1)
            c.restore()
        garabato(c,[(x-an/2,y1),(x+an/2,y1),(x+an/2,y2),(x-an/2,y2),(x-an/2,y1-2)],w,col,dim,sd+2,1.3)
        if vo>0:   # volumen a mano
            h=v*1.0*out(vo*2.2-(q+33)*.035);b=1400;cc=RO if q==0 else AZ if q==-32 else TI;c.set_source_rgba(*cc,.75 if q in(0,-32) else .30);c.rectangle(x-an/2,b-h,an,h);c.fill();garabato(c,[(x-an/2,b),(x-an/2,b-h),(x+an/2,b-h),(x+an/2,b)],4,cc,1,sd+5,1)
    # primer toque contra ruptura
    if vo>0:
        for q_,v,col,w_,n in((-32,350,AZ,'primer',2),(0,81,RO,'cuatro',1)):
            tt=t-pal(3,w_);q=cl(tt/.4)
            if q>0:
                x,h=X(q_+.5),v*1.0;garabato(c,circ(x,1400-h/2,44,h/2+38),9,col,1,9+n+bo%3,3,q);golpe(c,'primer toque' if n==2 else 'ruptura',x+(70 if n==2 else -58),1400-h-(8 if n==2 else 74),58,tt-.15,col,f=MK,al=0 if n==2 else 1)
                golpe(c,'x4' if n==2 else '',x+76,1400-h+88,96,t-pal(3,'cuatro')-.1,col,f=MK,al=0)
    if I[1]+.3<t<I[2]+.4:   # flecha de ilusion
        q=cl((t-pal(1,'iba'))/.45);x,y=X(1.6),Y(78060)
        if q>0:P=[(x,y),(x+60,y-60),(x+110,y-190)];garabato(c,P,12,VR,1,4+bo%3,3,q)
        if q>=1:garabato(c,[(x+55,y-140),(x+112,y-196),(x+150,y-118)],12,VR,1,6+bo%3,2)
    if t<I[1]-.06 or pal(2,'terminó')<t<I[3]+.2:pass
    c.restore()
    # caida: flecha roja y cuenta
    if pal(2,'terminó')-.1<t<pal(3,'volumen')-.35:
        q=cl((t-pal(2,'terminó'))/1.0);xa,y1,y2=X(24.6),Y(78063),Y(75736);yb=mez(y1,y2,sm(q));garabato(c,[(xa,y1),(xa+6,yb)],11,RO,1,8+bo%3,3);garabato(c,[(xa-34,yb-40),(xa+6,yb+4),(xa+44,yb-42)],11,RO,1,12+bo%3,2)
        txt(c,f'-{int(2327*sm(q)):,} USD'.replace(',','.'),70,1250,104,MK,RO,1,al=0)
    if t<I[1]-.02:golpe(c,'¿Caíste en',540,1290,128,t+.3,TI,f=MK);golpe(c,'*la trampa?*',540,1440,150,t-.12,TI,hl=RO,f=MK)
    if t>I[5]-.05:   # dos casilleros
        q=t-I[5]+.05;c.set_source_rgba(.95,.93,.88,.93*cl(q/.2));c.rectangle(0,0,W,H);c.fill()
        for n,(l,w,y) in enumerate((('Entré',pal(5,'entraste'),620),('Esperé',pal(5,'esperaste'),890))):
            golpe(c,l,430,y,170,t-w+.15,TI,f=MK,al=0);qq=cl((t-w+.15)/.3)
            if qq>0:garabato(c,[(200,y-130),(345,y-134),(350,y+8),(203,y+4),(200,y-136)],11,TI,1,30+n+bo%3,3,qq)
            if int((t-pal(5,'esperaste')-.35)/.45)%2==n and t>pal(5,'esperaste')+.35:garabato(c,[(222,y-70),(262,y-20),(362,y-170)],18,RO,1,40+n+bo%3,3)
    # subtitulo de la voz
    ks=max([j for j in range(6) if t>=IN[j]-.02] or [0]);w=VM[ks]['w'];ori=VM[ks]['t'].split();L=[ori[i:i+4] for i in range(0,len(ori),4)] if len(ori)==len(w) else [ori]
    if len(ori)==len(w):
        j=max([i for i,q in enumerate(w) if t>=IN[ks]+q[1]-.05] or [0]);a=j//4*4;g_=ori[a:a+4]
        if ks and t<IN[ks]+w[-1][2]+.35 and ks<5:
            s_=' '.join(g_);z=62;an_=ancho(c,s_,'LuxBold',z)+56;R.rr(c,540-an_/2,1540,an_,96,18);c.set_source_rgba(.09,.10,.14,.93);c.fill();x=540-an_/2+28
            for i,p in enumerate(g_):txt(c,p,x,1608,z,'LuxBold',GO if a+i<=j else WH,1,al=0);x+=ancho(c,p+' ','LuxBold',z)
    marca(c,.9,64,150,TI,hl=RO);txt(c,'Bitcoin, 3 y 4 de noviembre · precios reales',64,240,26,'LuxSemi',TI,.6,al=0)
    im=sobre(PA,s);return cv2.multiply(im,PG,scale=1/255.)
PG=cv2.merge([np.uint8(np.clip(255-6*np.abs(rg.normal(0,1,(H,W))),0,255))]*3)
def sonido():
    s=Son(D,8);s.lapiz(.0,.9,.35);s.hit(.35,.8,70);s.ritmo(I[1]+.1,I[2],96,62,.55);s.fuera(I[1]+.1,.5,.4);s.lapiz(pal(1,'iba'),.5,.3);s.sube(pal(2,'abajo'),1.4,.35);s.boom(pal(2,'abajo'),.9)
    s.lapiz(pal(2,'terminó'),1,.35);s.hit(pal(2,'dólares')+.2,.9,55);s.fuera(pal(3,'volumen')-.2,.5,.4);s.lapiz(pal(3,'primer'),.5,.3);s.lapiz(pal(3,'cuatro'),.5,.35);s.hit(pal(3,'cuatro')+.3,.7,80);s.ritmo(I[3]+.6,I[5],96,62,.5);s.pop(pal(5,'entraste')-.1);s.pop(pal(5,'esperaste')-.1,560)
    for j in range(5):s.lapiz(pal(5,'esperaste')+.35+j*.45,.2,.3)
    s.colchon(0,D,(62,93,124),.08);return s
def voz(f):
    o=np.zeros(int(SR*D))
    for i,a in enumerate(IN):x,r=sf.read(f'mar{i}.wav');x=np.interp(np.arange(int(len(x)*SR/r))*r/SR,np.arange(len(x)),x);j=int(a*SR);o[j:j+len(x)]+=x[:len(o)-j]
    sf.write(f,o,SR)
if __name__=='__main__':
    print(round(D,2),[round(q,2) for q in IN])
    if 'hoja' in sys.argv:hoja(cuadro,[.02,.6,1.3,I[1]+.5,pal(1,'techo'),pal(1,'arriba')+.3,I[2]+.5,pal(2,'abajo')+.2,pal(2,'cayendo'),pal(2,'dólares')+.3,I[3]+.5,pal(3,'volumen')+.4,pal(3,'cuatro')+.5,I[4]+1,I[4]+2.6,pal(5,'entraste')+.2,pal(5,'esperaste')+.5,D-.1],'mar.png')
    else:voz('mar_voz.wav');armar(cuadro,D,sonido(),'/tmp/r/sem1/sal/2026-12-29-caiste-en-la-trampa.mp4',.9,voz='mar_voz.wav')
