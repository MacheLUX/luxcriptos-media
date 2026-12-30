import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
J=json.load(open('t.json'));T0,VO,D=J['T0'],J['VO'],J['DUR'];sr=48000;N=int(D*sr);R=np.random.default_rng(5)
fil=lambda x,f,k='low',o=2:sosfilt(butter(o,f,k,fs=sr,output='sos'),x);tm=lambda d:np.arange(int(d*sr))/sr
def put(b,t,s,g=1):
    i=max(0,int(t*sr));s=s[:max(0,N-i)];b[i:i+len(s)]+=s*g
nt=lambda n:440*2**((n-69)/12)
def uke(f,d=.5):t=tm(d);return sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(5+3*h))/h for h in(1,2,3,4))*np.minimum(1,t*400)
def mar(f,d=.45):t=tm(d);return (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*4*f*t)*np.exp(-t*20))*np.exp(-t*8)
def kick():t=tm(.2);return np.sin(2*np.pi*np.cumsum(55+90*np.exp(-t*35))/sr)*np.exp(-t*16)
def shk():t=tm(.06);return fil(R.normal(size=len(t)),6000,'high')*np.exp(-t*55)
def pal():t=tm(.12);return fil(R.normal(size=len(t)),[1100,4200],'band')*np.exp(-t*35)

O=J['ORD'];I={n:T0[i] for i,n in enumerate(O)};E={n:T0[i+1] for i,n in enumerate(O)};M=np.zeros(N);S=np.zeros(N)
def piz(f,d=.4):t=tm(d);return sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(9+4*h))/h**1.2 for h in range(1,7))*np.minimum(1,t*600)
def caja(f,d=1.3):t=tm(d);return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*3.01*f*t)*np.exp(-t*6)+.15*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*14))*np.exp(-t*3.2)
def tuba(f,d=.32):t=tm(d);return fil(sum(np.sin(2*np.pi*f*h*t)/h for h in range(1,6)),700)*np.minimum(1,t*60)*np.minimum(1,(d-t)*16)
def sl(a,c,d,w=0):t=tm(d);f=a*(c/a)**(t/d)*(1+w*np.sin(2*np.pi*11*t));return np.sin(2*np.pi*np.cumsum(f)/sr)*np.minimum(1,t*80)*np.minimum(1,(d-t)*25)
def wh(d=.45):t=tm(d);x=fil(R.normal(size=len(t)),[500,4500],'band');return x/abs(x).max()*np.sin(np.pi*t/d)**2
def din(f,d=.6):t=tm(d);return (np.sin(2*np.pi*f*t)+.4*np.sin(4.02*np.pi*f*t))*np.exp(-t*7)
def paso():t=tm(.05);return fil(R.normal(size=len(t)),1800)*np.exp(-t*80)
def pop1(f=500):t=tm(.09);return np.sin(2*np.pi*np.cumsum(f*(1+1.6*t/.09))/sr)*np.exp(-t*28)
def crunch():t=tm(.08);return fil(R.normal(size=len(t)),[900,6000],'band')*np.exp(-t*45)
def gallo():
    out=[];ph=0
    for f0,f1,d in((520,640,.13),(0,0,.05),(640,760,.13),(0,0,.05),(760,980,.22),(980,900,.55),(900,430,.28)):
        n=int(d*sr);u=np.linspace(0,1,n);f=(f0+(f1-f0)*u)*(1+.025*np.sin(2*np.pi*27*u*d))
        p=ph+2*np.pi*np.cumsum(f)/sr;ph=p[-1];x=sum(np.sin(h*p)/h**.75 for h in range(1,9)) if f0 else np.zeros(n)
        out.append(x*np.minimum(1,np.minimum(u,1-u)*14))
    x=fil(np.concatenate(out),[600,5200],'band');return x/abs(x).max()
def ladr():t=tm(.17);f=330*np.exp(-t*7)+120;p=2*np.pi*np.cumsum(f)/sr;x=np.tanh(2.5*sum(np.sin(h*p)/h for h in range(1,7)))+.4*fil(R.normal(size=len(t)),1800);return x*np.sin(np.pi*np.minimum(1,t/.17))**.7
def grito(f):t=tm(2.0);p=2*np.pi*np.cumsum(f*(1+.02*np.sin(2*np.pi*7*t+f))*(1+.08*t))/sr;return fil(sum(np.sin(h*p)/h**1.1 for h in range(1,7)),[500,3400],'band')*np.minimum(1,t*9)*np.minimum(1,(2-t)*3)
def graz():t=tm(.16);p=2*np.pi*np.cumsum(900+500*np.sin(np.pi*t/.16)+90*np.sign(np.sin(2*np.pi*70*t)))/sr;return np.tanh(2*np.sin(p))*np.sin(np.pi*t/.16)

def boing(a=180,d=.5):t=tm(d);return np.sin(2*np.pi*np.cumsum(a*(1+.8*t/d)*(1+.18*np.sin(2*np.pi*13*t)))/sr)*np.exp(-t*6)
def golpe():t=tm(.5);return np.sin(2*np.pi*np.cumsum(38+80*np.exp(-t*18))/sr)*np.exp(-t*6)+.3*fil(R.normal(size=len(t)),900)*np.exp(-t*22)
def coc(f=430,g=1):
    t=tm(.11);p=2*np.pi*np.cumsum(f*(1+.35*np.sin(np.pi*t/.11)))/sr;x=np.tanh(1.8*sum(np.sin(h*p)/h**.8 for h in range(1,8)));return fil(x,[380,4200],'band')*np.sin(np.pi*t/.11)*g
def coco(b,t,g):
    for i,(d,f) in enumerate(((0,400),(.16,410),(.32,420),(.5,620))):put(b,t+d,coc(f),g)
# --- música por escena (la b es negra)
def tenso(a,z,bpm=104,arriba=0):
    b=60/bpm;L=[45,None,52,None,45,None,51,50,45,None,52,None,53,52,48,47];U=[69,None,None,72,None,71,None,None,69,None,None,75,None,74,72,71];k=0
    while a+k*b/2<z-.05:
        t=a+k*b/2;n=L[k%16];u=U[k%16]
        if n:put(M,t,piz(nt(n-0)),.55)
        if u:put(M,t,piz(nt(u+arriba),.25),.26);put(M,t,mar(nt(u+12),.2),.06)
        if k%4==2:put(M,t,shk(),.10)
        k+=1
def carrera(a,z,bpm=176):
    b=60/bpm;AC=[(45,[57,60,64]),(45,[57,60,64]),(41,[57,60,65]),(40,[56,59,64])];ME=[69,71,72,74,76,74,72,71,69,72,76,81,80,76,74,71,77,76,74,72,69,72,77,81,80,77,76,74,71,68,71,76];k=0
    while a+k*b<z-.05:
        t=a+k*b;r,ch=AC[(k//4)%4];put(M,t,tuba(nt(r if k%2==0 else r+7),.2),.42);put(M,t,kick(),.5);put(M,t+b/2,pal(),.24)
        for n in ch:put(M,t+b/2,uke(nt(n),.2),.14)
        for j in range(2):put(M,t+j*b/2,mar(nt(ME[(k*2+j)%32]+12),.2),.22);put(M,t+j*b/2,shk(),.12)
        k+=1
def cuna(a,z,bpm=84,g=1):
    b=60/bpm;ME=[76,None,79,84,None,83,79,None,76,81,None,79,77,None,74,None];AC=[[48,55,64],[45,52,60],[41,53,60],[43,50,59]];k=0
    while a+k*b/2<z-.1:
        t=a+k*b/2;n=ME[k%16]
        if n:put(M,t,caja(nt(n)),.34*g)
        if k%2==0:put(M,t,caja(nt(AC[(k//4)%4][k//2%2+0]+12),1.0),.17*g);put(M,t,uke(nt(AC[(k//4)%4][2]),.6),.08*g)
        k+=1
def alegre(a,z,bpm=132):
    b=60/bpm;AC=[(48,[60,64,67]),(43,[59,62,67]),(45,[60,64,69]),(41,[60,65,69])];ME=[79,None,76,79,81,None,79,None,74,None,79,None,83,None,79,None];k=0
    while a+k*b<z-.05:
        t=a+k*b;r,ch=AC[(k//2)%4];put(M,t,tuba(nt(r if k%2==0 else r+7),.25),.36);put(M,t+b/2,pal(),.14)
        for n in ch:put(M,t+b/2,uke(nt(n)),.13)
        for j in range(2):
            n=ME[(k*2+j)%16]
            if n:put(M,t+j*b/2,mar(nt(n)),.2)
        k+=1
tenso(I['rincon'],E['yo']-.35);alegre(I['mapa'],E['mapa']-.1)
p=I['puntitas'];tenso(p,p+1.12,112);tenso(p+1.95,p+2.92,112,1);tenso(I['hojas'],E['hojas']-.1,120,2)
alegre(I['laisa'],E['laisa'],168);carrera(I['povgallo'],E['soga']);cuna(I['nido']+.75,E['papa']-.05);cuna(E['fin']-1.6,D,84,.9)
M/=np.sqrt(np.mean(M[abs(M)>1e-4]**2))
# --- efectos ligados a la acción
for i in range(5):put(S,.12+i*.19*(1+.1*i),pop1(190+i*14),.45)
put(S,1.05,pop1(300),.6);put(S,1.38,sl(140,420,.42),.25);put(S,1.82,golpe(),1.0);coco(S,2.05,.2)
put(S,I['ojos'],wh(.25),.18);put(S,I['ojos']+.4,boing(520,.35),.28)
put(S,I['rincon'],wh(.6),.16);put(S,I['yo']+.12,boing(300,.4),.22);put(S,E['yo']-.5,din(1250,.25),.08)
def raya(d=.16):t=tm(d);return fil(R.normal(size=len(t)),[1800,5200],'band')*np.sin(np.pi*t/d)
m0,m1=I['mapa'],E['mapa']
for i in range(9):put(S,m0+(m1-m0)*(.05+i*.024),raya(.08),.13)
put(S,m0+(m1-m0)*.34,raya(.5),.13);put(S,m0+(m1-m0)*.58,raya(.4),.13);put(S,m0+(m1-m0)*.77,pop1(520),.4);put(S,m0+(m1-m0)*.78,din(1568,.6),.14)
for a,z in((p,p+1.15),(p+1.95,p+2.95),(p+3.9,E['puntitas'])):
    for x in np.arange(a+.1,z,.35):put(S,x,crunch(),.14);put(S,x,piz(nt(84),.12),.05)
for x in (p+.45,p+2.35):coco(S,x,.09)
for x in (p+1.17,p+2.97):put(S,x,boing(620,.22),.2);put(S,x+.02,raya(.12),.2)
put(S,p+3.35,coc(330),.22);put(S,p+3.62,coc(350),.18)
def ronq():t=tm(.55);return fil(R.normal(size=len(t)),[160,620],'band')*np.sin(np.pi*t/.55)*(.5+.5*np.sign(np.sin(2*np.pi*32*t)))
put(S,p+1.25,ronq(),.35)
for x in np.arange(I['hojas']+.1,E['hojas']-.2,.34):put(S,x,kick(),.45);put(S,x+.12,kick(),.28)
put(S,I['hojas']+.05,raya(.35),.16);put(S,I['ojogallo'],wh(.3),.2);put(S,E['ojogallo']-.35,din(740,.3),.12)
L0,L1=I['laisa'],E['laisa'];f=lambda q:L0+.2+q*(L1-L0-.3)
put(S,L0+.03,sl(260,900,.22),.2);put(S,L0+.22,ladr(),.2)
for q in(.13,.42,.62,.8):put(S,f(q)-.08,wh(.2),.2);put(S,f(q),pop1(620),.3)
for x in np.arange(L0+.1,L1,.13):put(S,x,crunch(),.05)
for x in np.arange(f(.8),L1,.09):put(S,x,crunch(),.18)
for i in range(3):put(S,I['pepe']+.02+i*.11,graz(),.14)
put(S,E['pepe']-.1,graz(),.12)
P0=I['planta'];put(S,P0+.02,golpe(),.7);put(S,P0+.12,din(196,.9),.1);put(S,E['planta']-.62,golpe(),.9);put(S,E['planta']-.55,gallo()[:int(.9*sr)],.24)
c0,c1=I['povgallo'],E['soga']
for x in np.arange(c0,c1,.105):put(S,x,paso(),.4)
for x in np.arange(c0+.1,c1,.31):put(S,x,coc(520+80*np.sin(x*9)),.2)
put(S,c0,wh(.4),.3);put(S,I['soga']+.9,ladr(),.16);put(S,I['soga']+1.15,ladr(),.16)
go=I['soga']+(1780+470-1270)/1220*3.0;put(S,go,raya(.2),.45);put(S,go+.04,boing(240,.45),.35)
Q=I['quieto'];t=tm(.45);put(S,Q,fil(np.sign(np.sin(2*np.pi*np.cumsum(1500-900*t)/sr)),[700,4200],'band')*np.exp(-t*5),.16);put(S,Q+.55,pop1(700),.35);put(S,Q+.6,din(1047,.7),.16);put(S,Q+1.4,sl(500,1300,.25),.2)
Nn=I['nido']
for x in np.arange(Nn,Nn+.6,.105):put(S,x,paso(),.35)
put(S,Nn+.75,wh(.35),.3);put(S,Nn+1.08,pop1(260),.35);coco(S,E['nido']-.5,.07)
put(S,I['oscar'],wh(.3),.16);put(S,I['oscar']+.12,boing(200,.4),.25)
put(S,I['fin'],golpe(),.45);put(S,E['fin']-1.05,wh(.3),.14);put(S,E['fin']-.85,ronq(),.16)
v=np.zeros(N)
for o in VO:
    x,q=sf.read(f'voz/{o[4]}.wav');n=int(len(x)*sr/q);put(v,o[0],np.interp(np.arange(n)/sr,np.arange(len(x))/q,x))
e=np.clip(fil(abs(v),6)/.05,0,1);o=v*1.05+M*.034*(1-.55*e)+S*.5*(1-.35*e);o*=np.minimum(1,(N-np.arange(N))/(.25*sr))
sf.write('a.wav',np.tanh(o*1.3)/1.3,sr)
