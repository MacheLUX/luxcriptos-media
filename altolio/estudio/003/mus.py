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

def raya(d=.16):t=tm(d);return fil(R.normal(size=len(t)),[1800,5200],'band')*np.sin(np.pi*t/d)
def agua(d=.6):t=tm(d);x=fil(R.normal(size=len(t)),[500,3800],'band');return x/abs(x).max()*np.minimum(1,t*60)*np.exp(-t*6)
def gota(f=700):t=tm(.12);return np.sin(2*np.pi*np.cumsum(f*(1+1.2*t/.12))/sr)*np.exp(-t*30)
def tripa(d=1.1):
    t=tm(d);f=62+26*np.sin(2*np.pi*2.3*t)+14*np.sin(2*np.pi*5.1*t+1);p=2*np.pi*np.cumsum(f)/sr;x=sum(np.sin(h*p)/h**.7 for h in range(1,12))*(.55+.45*np.sign(np.sin(2*np.pi*(17+6*np.sin(5*t))*t)));x=fil(x,[70,1100],'band');return x/abs(x).max()*np.sin(np.pi*t/d)**.6
def mord():t=tm(.13);return fil(R.normal(size=len(t)),[700,5200],'band')*np.exp(-t*32)*(1+.8*np.sin(2*np.pi*44*t))
def grillo():t=tm(.5);return np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*26*t)>0)*(np.sin(2*np.pi*2.4*t)>-.2)*np.sin(np.pi*t/.5)
def cascabel():t=tm(.12);return fil(R.normal(size=len(t)),7000,'high')*np.exp(-t*30)
def fiesta(a,z,bpm=150,g=1):   # cumbia-navideña propia
    b=60/bpm;AC=[(48,[64,67,72]),(48,[64,67,72]),(53,[65,69,72]),(55,[62,67,71])];ME=[76,None,79,76,84,None,83,79,81,None,79,76,77,None,79,None,81,79,77,76,77,None,74,None,79,77,76,74,72,None,79,None];k=0
    while a+k*b<z-.05:
        t=a+k*b;r,ch=AC[(k//4)%4];put(M,t,tuba(nt(r-0 if k%2==0 else r+7),.24),.40*g);put(M,t,kick(),.36*g)
        for q in(.5,.75):put(M,t+q*b,cascabel(),.20*g)
        for n in ch:put(M,t+b/2,uke(nt(n)),.13*g)
        for j in range(2):
            n=ME[(k*2+j)%32]
            if n:put(M,t+j*b/2,mar(nt(n)),.2*g);put(M,t+j*b/2,caja(nt(n+12),.4),.05*g)
        k+=1
fiesta(I['manos'],E['belen']-.1);tenso(I['torre'],E['torre']-.2,120,3)
fiesta(I['comen'],E['comen'],176);fiesta(I['pileta'],E['pelota'],160);fiesta(I['comen2'],I['comen2']+1.32,208)
fiesta(I['adentro'],E['adentro']-.1,168);cuna(I['audio'],E['audio']+.1,66,.8);fiesta(I['pillado'],I['pillado']+1.1,190);fiesta(E['pillado']-.62,E['pillado'],190);tenso(I['banos'],E['banos']-.05,176,5)
alegre(I['ocupado']+.4,E['ocupado'],140);alegre(I['llamada'],E['llamada']-.1,126)
fiesta(E['poquito']-.95,D,176)
M/=np.sqrt(np.mean(M[abs(M)>1e-4]**2))
def seq(a,z,p,f,g):
    for x in np.arange(a,z,p):put(S,x+.015*np.sin(x*37),f(),g)
for n in O[1:]:
    if n not in('silencio','poquito','nada'):put(S,I[n]-.12,wh(.26),.14)
seq(.1,I['belen'],.17,raya,.10);seq(.2,I['belen'],.31,lambda:din(2100,.18),.05);put(S,.15,din(1568,.8),.12)
a=I['torre'];z=E['torre']
for i in range(14):put(S,a+.3+i*.12,pop1(300+i*45),.26)
put(S,E['entrada']-.4,din(1760,.7),.16)
seq(I['comen']+.05,E['comen'],.13,mord,.24);seq(I['comen2']+.03,I['comen2']+1.33,.075,mord,.26)
b=I['comen2'];put(S,b+1.35,pop1(240),.9);put(S,b+1.36,sl(300,1500,.2),.3)
t=tm(.7);put(S,b+1.57,fil(R.normal(size=len(t)),[2500,11000],'band')*np.exp(-t*9),.45);put(S,b+1.57,din(2600,.5),.25);put(S,b+1.57,golpe(),.5)
p=I['pileta'];seq(p+.05,E['pelota'],.42,agua,.12);put(S,p+.25,kick(),.8);put(S,E['pileta']-.42,agua(),.4);put(S,E['pileta']-.12,kick(),1.0)
for f in(420,560):put(S,I['pelota'],grito(f)[:int(1.65*sr)],.035)
put(S,I['pelota'],sl(1250,260,1.65),.16)
q=I['barriga'];put(S,q,sl(700,250,.33),.2);put(S,q+.35,boing(150,.75),1.0);put(S,q+.35,golpe(),.6);put(S,q+.58,sl(260,1600,.42),.24);put(S,q+.95,din(2093,.8),.14)
v0=I['vuelta'];put(S,E['vuelta']-1.35,gota(900),.25);put(S,E['vuelta']-1.1,gota(700),.25);put(S,E['vuelta']-.82,wh(.2),.35)
for i,f in enumerate((523,659,784,1047)):put(S,E['vuelta']-.82+i*.04,din(f,.5),.16)
for f in(330,430,540,640):put(S,E['vuelta']-.82,grito(f)[:int(.42*sr)],.05)
m0=I['monte']
def pajarito():t=tm(.16);return np.sin(2*np.pi*np.cumsum(3000+900*np.sin(2*np.pi*14*t))/sr)*np.sin(np.pi*t/.16)
for x in(.15,.38,.85,1.08):put(S,m0+x,pajarito(),.09)
put(S,m0+1.32,tripa(1.1),1.15);put(S,m0+2.5,boing(480,.25),.16)
d0=I['adentro'];L=E['adentro']-d0
for k in range(int(L/.806)+1):put(S,d0+k*.806,pop1(330),.5)
seq(d0+.1,E['adentro'],.36,lambda:gota(520+200*R.random()),.16);put(S,d0,agua(),.25)
put(S,I['audio']+.08,din(988,.25),.18)
for x in(1.3,2.9,E['audio']-I['audio']-.5):put(S,I['audio']+x,tripa(.5),.3)
put(S,I['mache']+.02,din(1319,.3),.14);put(S,E['nada']-.55,gota(620),.16)
u0=I['ruido'];seq(u0+.08,u0+.92,.15,mord,.34);seq(E['ruido']-.2,E['ruido'],.12,mord,.2)
w0=I['pillado'];seq(w0+.03,w0+1.12,.11,mord,.42);put(S,w0+1.14,boing(620,.25),.35);t=tm(.35);put(S,w0+1.14,fil(np.sign(np.sin(2*np.pi*np.cumsum(1500-900*t)/sr)),[700,4200],'band')*np.exp(-t*6),.14)
seq(E['pillado']-.62,E['pillado'],.11,mord,.42)
for i in range(5):put(S,I['bandeja']+.05+i*.09,din(1250+i*130,.22),.17)
put(S,E['bandeja']-.5,tripa(.45),.5)
seq(I['banos'],E['banos']-.3,.09,paso,.42);put(S,I['banos']+.05,tripa(.7),.45);put(S,E['banos']-.33,golpe(),.7)
o0=I['ocupado'];put(S,o0+.1,raya(.25),.25);put(S,o0+.32,golpe(),.5);put(S,o0+.32,boing(260,.35),.3)
for x in(0,.18):put(S,I['llamada']+.02+x,din(880+x*1200,.3),.15)
for x in(.25,.95):put(S,I['silencio']+x,grillo(),.07)
put(S,I['poquito']+.15,sl(380,900,.22),.2);put(S,E['poquito']-.95,golpe(),.4)
for i,f in enumerate((523,659,784,1047,1319)):put(S,E['poquito']-.95+i*.05,din(f,.5),.13)
v=np.zeros(N)
for o in VO:
    x,q=sf.read(f'voz/{o[5]}.wav');n=int(len(x)*sr/q);put(v,o[0],np.interp(np.arange(n)/sr,np.arange(len(x))/q,x))
e=np.clip(fil(abs(v),6)/.05,0,1);o=v*1.05+M*.034*(1-.55*e)+S*.5*(1-.35*e);o*=np.minimum(1,(N-np.arange(N))/(.25*sr))
sf.write('a.wav',np.tanh(o*1.3)/1.3,sr)
