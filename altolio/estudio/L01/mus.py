import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
import os,sys
X='_v' if os.environ.get('VERT') else ''
J=json.load(open(f't{X}.json'));T0,VO,D=J['T0'],J['VO'],J['DUR'];sr=48000;N=int(D*sr);R=np.random.default_rng(5)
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

def adsr(t,d,a=.05,r=.2):return np.minimum(1,t/a)*np.minimum(1,np.maximum(0,(d-t))/r)
def cuerda(f,d,b=1.0):   # cuerdas de telenovela
    t=tm(d);v=1+.006*np.sin(2*np.pi*5.6*t)*np.minimum(1,t*2);p=[2*np.pi*np.cumsum(f*k*v)/sr for k in(1,1.004,.996)];x=sum(sum(np.sin(h*q)/h for h in range(1,9)) for q in p)/3;return fil(x,2600*b)*adsr(t,d,.09,.25)
def organo(f,d):t=tm(d);return sum(np.sin(2*np.pi*f*h*t+.3*np.sin(2*np.pi*6*t))*g for h,g in((.5,.6),(1,1),(2,.7),(3,.35),(4,.3),(6,.15)))*adsr(t,d,.02,.12)
def contra(f,d=.5):t=tm(d);return fil(sum(np.sin(2*np.pi*f*h*t)/h**1.4 for h in range(1,7)),900)*np.exp(-t*4)*np.minimum(1,t*200)
def escob(d=.18):t=tm(d);return fil(R.normal(size=len(t)),[2500,9000],'band')*np.sin(np.pi*t/d)**.7
def vibra(f,d=1.1):t=tm(d);return np.sin(2*np.pi*f*t)*(1+.4*np.sin(2*np.pi*5*t))*np.exp(-t*3)*np.minimum(1,t*300)
def guitE(f,d=.4):t=tm(d);return fil(np.tanh(4*sum(np.sin(2*np.pi*f*h*t)/h for h in(1,1.5,2,3))),[120,3800],'band')*adsr(t,d,.005,.08)
def sax(f,d):
    t=tm(d);p=2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*5.2*t)*np.minimum(1,t*3))*(1-.05*np.exp(-t*22)))/sr;return fil(np.tanh(1.6*sum(np.sin(h*p)/h**.8 for h in range(1,9))),[180,2600],'band')*adsr(t,d,.04,.12)
def trueno(d=2.6):
    t=tm(d);x=fil(R.normal(size=len(t)),170,o=3);y=fil(R.normal(size=len(t)),[300,2500],'band')*np.exp(-t*14);return x/abs(x).max()*np.exp(-t*1.5)*(1+.5*np.sin(2*np.pi*3.1*t))+y/abs(y).max()*.5
def lluv(d):x=fil(R.normal(size=int(d*sr)),[900,7000],'band');return x/abs(x).max()*adsr(tm(d)[:len(x)],d,.3,.4)
def ronca(d=1.1):t=tm(d);u=t/d;x=fil(R.normal(size=len(t)),[140,700],'band');x/=abs(x).max();return x*np.sin(np.pi*u)*(.5+.5*np.sign(np.sin(2*np.pi*(26+8*u)*t)))
def gente(d):x=fil(R.normal(size=int(d*sr)),[500,2600],'band');t=tm(d)[:len(x)];return x/abs(x).max()*adsr(t,d,.35,.7)*(1+.3*np.sin(2*np.pi*.9*t))
def llanto(f=430,d=1.5):t=tm(d);p=2*np.pi*np.cumsum(f*(1+.16*np.sin(2*np.pi*3.4*t))*(1-.12*t))/sr;return fil(sum(np.sin(h*p)/h for h in range(1,7)),[350,2800],'band')*(.55+.45*np.sin(2*np.pi*3.4*t))*adsr(t,d,.1,.3)
def cris():t=tm(.9);return sum(np.sin(2*np.pi*f*t)*np.exp(-t*(5+i)) for i,f in enumerate((2093,2637,3136,4186)))/3
def stinger(b,t,g=1):
    for n in(38,50,53,56,59):put(b,t,organo(nt(n),1.3),.16*g)
    put(b,t,golpe(),.9*g)
# ---- músicas nuevas
def noir(a,z,bpm=92,g=1,s=1):
    b=60/bpm;L=[45,48,50,51,52,50,48,43,41,45,48,50,52,47,44,40];ME=[(0,69,1.4),(2,72,.5),(2.5,71,.5),(3,67,1.6),(6,64,1.5),(8,65,1.4),(10,69,.5),(10.5,68,.5),(11,64,2.4)];k=0
    while a+k*b<z-.05:
        t=a+k*b;put(M,t,contra(nt(L[k%16]),.6),.75*g)
        put(M,t,escob(.2),.10*g);put(M,t+b*.66,escob(.09),.08*g)
        if k%8 in(1,5):
            for n in([57,60,64,67] if k%16<8 else [56,62,65,68]):put(M,t+b*.66,vibra(nt(n),.8),.09*g)
        k+=1
    if s:
        o=0
        while a+o*b<z-.3:
            for q,n,d in ME:
                if a+(o+q)*b<z-.3:put(M,a+(o+q)*b,sax(nt(n),min(d*b,z-a-(o+q)*b)),.15*g)
            o+=16
def drone(a,z,n=38,g=1):
    d=z-a;t=tm(d);x=sum(np.sin(2*np.pi*nt(n)*h*t+np.sin(2*np.pi*.13*h*t))/h for h in range(1,7))*(.7+.3*np.sin(2*np.pi*.5*t))*adsr(t,d,.5,.3);put(M,a,fil(x,700),.30*g)
    for q in np.arange(a+.5,z-.5,1.0):put(M,q,kick(),.28*g);put(M,q+.22,kick(),.16*g)
def trem(a,z,n=57,g=1):   # cuerdas temblorosas que suben
    d=z-a;t=tm(d);f=nt(n)*2**(t/d*.5);p=2*np.pi*np.cumsum(f)/sr;put(M,a,fil(sum(np.sin(h*p)/h for h in range(1,8)),2400)*(.5+.5*np.sign(np.sin(2*np.pi*11*t)))*np.minimum(1,t/d*1.3)*np.minimum(1,(d-t)*20),.24*g)
def drama(a,z,bpm=76,g=1):   # telenovela
    b=60/bpm;AC=[(45,57,60,64),(41,57,60,65),(38,57,62,65),(40,56,59,64)];ME=[76,81,80,81,77,81,79,77,74,77,76,74,71,76,74,71];k=0
    while a+k*b<z-.1:
        t=a+k*b;d=min(b*4.1,z-t)
        if k%4==0:
            for n in AC[(k//4)%4]:put(M,t,cuerda(nt(n),d),.10*g)
        put(M,t,cuerda(nt(ME[k%16]),min(b*1.05,z-t),1.3),.17*g);put(M,t,uke(nt(AC[(k//4)%4][1+k%3]+12),.6),.12*g);put(M,t+b/2,uke(nt(AC[(k//4)%4][1+(k+1)%3]+12),.5),.08*g);k+=1
def villano(a,z,bpm=100,g=1):
    b=60/bpm;L=[38,38,41,38,44,43,41,37];ME=[62,None,65,None,68,67,65,61,62,None,None,69,68,None,65,None];k=0
    while a+k*b/2<z-.05:
        t=a+k*b/2
        if k%2==0:put(M,t,organo(nt(L[(k//2)%8]),b*.8),.17*g);put(M,t,tuba(nt(L[(k//2)%8]),.3),.3*g)
        if ME[k%16]:put(M,t,organo(nt(ME[k%16]),b*.45),.10*g);put(M,t,piz(nt(ME[k%16]+12),.3),.14*g)
        k+=1
def rock(a,z,bpm=146,g=1):
    b=60/bpm;R4=[40,40,43,45,40,40,47,45];ME=[64,67,69,None,71,69,67,None,64,67,69,71,74,71,69,67];k=0
    while a+k*b/2<z-.05:
        t=a+k*b/2;r=R4[(k//4)%8]
        put(M,t,guitE(nt(r+12),b*.42),.12*g);put(M,t,tuba(nt(r),b*.4),.25*g)
        if k%4==0:put(M,t,kick(),.7*g)
        if k%4==2:put(M,t,pal(),.55*g)
        put(M,t,shk(),.16*g)
        if ME[k%16]:put(M,t,guitE(nt(ME[k%16]+12),b*.4),.09*g)
        k+=1
def funk(a,z,bpm=118,g=1):
    b=60/bpm;L=[40,None,40,52,None,50,47,None];k=0
    while a+k*b/2<z-.05:
        t=a+k*b/2;n=L[k%8]
        if n:put(M,t,tuba(nt(n),b*.4),.5*g)
        if k%2==0:put(M,t,kick(),.6*g)
        else:put(M,t,pal(),.3*g)
        put(M,t+b/4,shk(),.15*g)
        if k%8 in(3,6):
            for q in(64,67,71,74):put(M,t,uke(nt(q),.18),.18*g)
        k+=1
def fanf(t,g=1):
    for i,(n,d) in enumerate(((67,.14),(67,.14),(67,.14),(72,.7))):
        for h in(0,-5,-8):put(M,t+i*.15,cuerda(nt(n+h),d+.1,2),.16*g)
seq=lambda a,z,p,f,g:[put(S,x+.012*np.sin(x*37),f(),g) for x in np.arange(a,z,p)]
H=lambda *n:all(q in I for q in n)
E0=lambda n:E[n]-I[n]
def tr(a,z,f,*k,**w):   # música de la toma a a la toma z, si existen en este corte
    if H(a,z):f(I[a],E[z],*k,**w)
# ===== MÚSICA =====
if H('noche','nopuede'):noir(I['noche']+.3,E['nopuede']-.15,84);trem(I['nopuede'],E['nopuede'],57,.8)
if H('grito'):stinger(M,I['grito']+.1,1.2)
if H('tv1'):drama(I['tv1'],E['tv1']+.1,82,1.1)
if H('titulo'):fanf(I['titulo']+.15);alegre(I['titulo']+.75,E['titulo'],150)
tr('nadie','nadie',noir,96,.55,0)
if H('culpable'):trem(I['culpable'],I['culpable']+1.2,52,.5);tenso(I['culpable']+.3,E['culpable']-.05,118)
if H('anota'):alegre(E['anota']-1.7,E['anota'],150)
tr('i_oscar','i_oscar',noir,96,.62);tr('i_oscar2','i_oscar2',noir,96,.5,0);tr('i_alicia','i_alicia',noir,96,.62);tr('i_mache','i_mache',noir,96,.62);tr('i_brisa','i_brisa',noir,96,.6,0);tr('i_pifi','i_pifi',noir,96,.6,0)
tr('v_oscar','v_oscar',cuna,80,.9);tr('v_alicia','v_alicia',carrera,196);tr('heladera','heladera',tenso,96,3);tr('v_mache','v_mache',rock);tr('v_brisa','v_brisa',funk);tr('v_pifi','v_pifi',alegre,126)
if H('pizarra','hilo'):tenso(I['pizarra'],E['hilo']-.7,128,-2);drone(I['pizarra'],E['pizarra'],38,.6)
tr('camilo','camilo',carrera,200)
if H('planta'):cuna(I['planta'],I['planta']+1.9,66,.6)
if H('morita','miran'):drone(I['morita'],E['miran'],38,1.0);trem(I['miran'],E['miran']-.1,57,.9);stinger(M,I['miran']+1.0,.9)
if H('valiente'):tenso(I['valiente'],E['valiente'],92,-3)
if H('cueva'):drone(I['cueva'],E['cueva'],36,1.1);tenso(I['cueva']+.5,E['cueva'],80,3)
if H('sombra'):trem(I['sombra'],E['sombra'],50,1.3);drone(I['sombra'],E['sombra'],35,1.2)
if H('espero'):stinger(M,I['espero']+.5,1.1);villano(I['espero']+1.0,E['espero'],92,.7)
if H('fui'):villano(I['fui'],E['fui'],132,1.15);stinger(M,E['fui']-2.3,.8)
if H('plan'):villano(I['plan'],I['plan']+2.55,112,.75)
if H('correla','dosdias'):noir(I['correla'],I['respeto']+3.1,84,.4,0);cuna(I['dosdias'],E['dosdias'],70,.7)
if H('tv2'):drama(I['tv2'],E['tv2'],84,1.1);trem(I['tv2'],E['tv2'],62,.4)
if H('grita_tv'):trem(I['grita_tv'],E['grita_tv'],60,.9)
if H('frio','llegan'):drama(I['frio']+.1,E['llegan']-.05,66,.62)
if H('tv3'):trem(I['tv3'],I['tv3']+1.25,57,.7);cuna(I['tv3']+1.35,E['tv3'],80,1.1)
if H('abrazo'):drama(I['abrazo'],I['abrazo']+3.4,88,1.25)
if H('vuelta'):alegre(I['vuelta'],I['vuelta']+1.5,140);fanf(I['vuelta']+1.75,.9)
if H('duda'):fanf(I['duda']+.1);cuna(I['duda']+1.5,E['duda'],70,.8)
if H('esconde'):alegre(I['esconde']+.2,E['esconde'],118)
if H('bateria'):trem(I['bateria']+1.0,E['bateria'],57,.8);drone(I['bateria']+.9,E['bateria'],38,.7)
if H('grito2'):stinger(M,I['grito2']+.1,1.2)
if H('fin'):villano(I['fin']+.4,E['fin']-.6,120,1.0);fanf(E['fin']-.62,1)
M/=np.sqrt(np.mean(M[abs(M)>1e-4]**2))
# ===== EFECTOS =====
OSC=('noche','mano','grito','vuelan','grito2','vuelan2')
for n in O:
    if n in OSC:put(S,I[n],lluv(E0(n)),.10)
for n,x in(('noche',2.0),('grito',.2),('grito',1.1),('miran',1.0),('espero',.5),('grito2',.2),('grito2',1.1)):
    if H(n):put(S,I[n]+x,trueno(),.75)
if H('mano'):
    a=I['mano'];seq(a+.1,a+4.2,.21,raya,.16)
    for x,f in((.95,300),(1.95,240),(2.95,1700)):put(S,a+x,pop1(f) if f<1000 else din(f,.4),.35)
if H('nopuede'):seq(I['nopuede'],E['nopuede'],.62,kick,.9)
for n,fs in(('grito',(330,)),('grito2',(430,))):
    if H(n):put(S,E[n]-1.1,grito(fs[0])[:int(1.1*sr)],.05)
for n in('vuelan','vuelan2'):
    if H(n):seq(I[n]+.02,E[n],.17,graz,.15);seq(I[n],E[n],.085,lambda:wh(.1),.12)
if H('tv1'):put(S,I['tv1'],din(1500,.1),.1)
if H('titulo'):put(S,I['titulo']+.2,golpe(),.6);put(S,I['titulo']+.65,golpe(),.8);put(S,I['titulo']+.65,cris(),.12)
if H('nadie'):
    a=I['nadie'];[put(S,a+x,din(f,.12),.09) for x,f in((.05,880),(.16,1100),(.3,990),(.45,1320),(.6,1180))];put(S,a+.95,wh(.3),.3);put(S,a+1.38,golpe(),.7)
if H('llueve'):[put(S,E['llueve']-.62+x,grillo(),.05) for x in(0,.3)]
if H('culpable'):seq(I['culpable']+.4,E['culpable']-.3,.52,wh,.09);put(S,E['culpable']-.25,golpe(),.5)
if H('anota'):seq(I['anota']+.2,I['anota']+1.2,.11,raya,.14);put(S,E['anota']-1.75,wh(.2),.3);put(S,E['anota']-1.5,boing(320,.4),.25)
for n in('i_oscar','i_alicia','i_mache','i_brisa','i_pifi'):
    if H(n):put(S,I[n]+.02,golpe(),.45);put(S,I[n]+.05,din(180,.4),.12)
for n in('v_oscar','v_alicia','v_mache','v_brisa','v_pifi'):
    if H(n):put(S,I[n]-.1,sl(400,1300,.35,.03),.10);put(S,I[n]-.05,cris(),.05)
if H('v_oscar'):
    a=I['v_oscar'];[put(S,a+x,ronca(1.0),.55) for x in(.1,1.75)];[put(S,a+1.15+k*1.7,sl(900,500,.45),.06) for k in(0,1)];seq(a+.42,a+3.2,.415,lambda:pop1(420),.30)
if H('i_oscar2'):put(S,E['i_oscar2']-.55,din(1900,.4),.1)
if H('v_alicia'):a=I['v_alicia'];put(S,a,wh(3.3),.5);seq(a+.1,a+3.2,.19,lambda:pop1(300+500*R.random()),.22);seq(a,a+3.3,.4,lambda:wh(.35),.25)
if H('heladera'):a=I['heladera'];put(S,a+.12,raya(.35),.3);put(S,a+.15,sl(90,130,.4),.2);t=tm(E0('heladera'));put(S,a+.2,np.sin(2*np.pi*100*t)*.5+np.sin(2*np.pi*200*t)*.2,.03);put(S,a+2.6,cris(),.16)
if H('v_mache'):a=I['v_mache'];put(S,a,gente(E0('v_mache')),.17);put(S,E['v_mache']-1.2,gente(1.2),.40);[put(S,a+.4,grito(f)[:int(1.6*sr)],.035) for f in(262,330)]
if H('v_brisa'):seq(I['v_brisa']+.1,E['v_brisa'],.5,lambda:coc(480),.12);put(S,I['v_brisa'],din(1800,.12),.12)
if H('v_pifi'):[put(S,I['v_pifi']+x,cris(),.10) for x in(.3,.95,1.7)]
if H('pizarra'):a=I['pizarra'];seq(a+.3,a+1.6,.118,lambda:pop1(700),.22);seq(a+.32,a+1.6,.118,raya,.10);put(S,a,wh(1.4),.2)
if H('hilo'):put(S,I['hilo']+.1,boing(200,.6),.25);[put(S,E['hilo']-.7+x,grillo(),.05) for x in(0,.33)]
if H('camilo'):a=I['camilo'];seq(a,a+1.3,.085,paso,.5);put(S,a+.72,raya(.5),.6);put(S,a+1.25,golpe(),1.0);put(S,a+1.3,boing(140,.5),.3)
if H('planta'):a=I['planta'];[put(S,a+1.95+x,grillo(),.075) for x in(0,.55)]
if H('pepe'):seq(I['pepe']+.05,I['pepe']+.35,.12,graz,.15);seq(I['pepe']+.3,E['pepe'],.12,lambda:wh(.1),.10)
if H('morita'):put(S,I['morita']+.55,din(330,1.2),.10)
if H('miran'):put(S,I['miran']+.35,wh(.2),.45);put(S,I['miran']+.38,raya(.12),.3);seq(I['miran']+1.2,E['miran'],.42,kick,.9)
if H('valiente'):seq(I['valiente'],E['valiente'],.75,kick,.5)
if H('cueva'):a=I['cueva'];seq(a+.1,E['cueva'],.71,lambda:gota(480+200*R.random()),.13);seq(a+.2,E['cueva'],.72,crunch,.22)
if H('sombra'):a=I['sombra'];seq(a,E['sombra'],.36,kick,1.0);seq(a+.5,a+2.6,.7,golpe,.55);put(S,a+2.1,coc(260),.35)
if H('espero'):put(S,I['espero']+.45,raya(.15),.3);seq(E['espero']-.5,E['espero'],.13,mord,.22)
if H('fui'):
    a=E['fui']-2.3;[put(S,a+k*.24,coc(330+30*k+20*(k%2)),.55) for k in range(6)];put(S,E['fui']-.95,gallo()[:int(.95*sr)],.42);put(S,I['fui']+.02,golpe(),.6)
if H('nose'):[put(S,I['nose']+x,grillo(),.07) for x in(.15,.75)];put(S,I['nose']+.85,sl(700,300,.5,.05),.10);put(S,E['nose']-.9,gota(620),.25)
if H('plan'):a=I['plan'];seq(a+.1,a+1.8,.35,lambda:piz(nt(84),.1),.10);put(S,a+.4,cris(),.08);put(S,a+2.55,sl(900,200,.35),.22);put(S,a+2.9,golpe(),1.2);put(S,a+2.92,boing(120,.6),.5);[put(S,a+3.5+k*1.2,ronca(.9),.35) for k in range(2)]
if H('respeto'):
    a=I['respeto'];x=[v[0] for v in VO if v[5]=='respeto_1'][0];put(S,x-.05,sl(300,900,.25),.2);put(S,x+.45,raya(.1),.4);put(S,x+.45,coc(700),.4);[put(S,x+.9+k*.4,grillo(),.06) for k in(0,1)];seq(x+.5,x+1.5,.16,lambda:wh(.12),.10)
if H('dosdias'):[put(S,I['dosdias']+x,raya(.14),.3) for x in(.15,.4)]
if H('grita_tv'):seq(I['grita_tv'],E['grita_tv'],.14,lambda:wh(.12),.18);put(S,E['grita_tv']-.5,coc(620),.35)
if H('frio'):put(S,E['frio']-.9,llanto(300,.8),.10)
if H('llegan'):a=I['llegan'];[put(S,a+x,pop1(280+40*i),.4) for i,x in enumerate((.0,.5,1.0,1.5,1.9))];[put(S,a+x,llanto(f,1.4),.06) for x,f in((.8,420),(1.7,520),(2.4,360))]
if H('tv3'):a=I['tv3'];[put(S,a+x,crunch(),.8) for x in(.6,.72,.9,1.1,1.28)];put(S,a+1.32,cris(),.25)
if H('abrazo'):
    a=I['abrazo'];[put(S,a+x,llanto(f,1.7),.10) for x,f in((0,440),(.2,250),(.35,560),(1.0,380),(1.2,500))];put(S,a+3.45,raya(.15),.5);put(S,a+3.47,golpe(),.8);put(S,a+3.5,coc(760),.5);put(S,a+4.0,grillo(),.07)
if H('vuelta'):a=I['vuelta'];put(S,a+1.5,sl(500,900,.4),.18);put(S,a+1.95,golpe(),.6);put(S,a+1.8,cris(),.3);put(S,a+2.2,cris(),.2)
if H('duda'):a=I['duda'];put(S,a+.1,cris(),.2);[put(S,a+x,wh(.18),.2) for x in(1.5,3.1,3.8,4.35)];put(S,a+2.2,gota(700),.2)
if H('esconde'):a=I['esconde'];put(S,a+.1,raya(.5),.18);put(S,a+.8,pop1(260),.5);[put(S,E['esconde']-1.05+k*.17,din(f,.3),.10) for k,f in enumerate((1568,1760,1976,1568,2093))]
if H('bateria'):a=I['bateria'];[put(S,a+x,din(988,.18),.2) for x in(.15,.35,.7,.9)];put(S,a+1.05,sl(700,120,.4),.25);put(S,a+1.5,golpe(),.7);seq(a+1.6,E['bateria'],.55,kick,.9)
if H('fin'):a=E['fin']-1.7;put(S,I['fin']+.35,golpe(),.6);[put(S,a+k*.2,coc(330+30*k),.55) for k in range(5)];put(S,E['fin']-.6,sl(900,200,.5),.15);put(S,E['fin']-.12,golpe(),.8)
for n in O[1:]:
    if n[:2] not in('v_','i_') and n not in('nose','planta','duda','nopuede','bateria','grito','grito2'):put(S,I[n]-.1,wh(.22),.10)
v=np.zeros(N)
for o in VO:
    x,q=sf.read(f'voz/{o[5]}.wav');n=int(len(x)*sr/q);x=np.interp(np.arange(n)/sr,np.arange(len(x))/q,x)
    w=O[o[4]]
    if w[:2]=='tv':x=fil(x,[330,3600],'band')*1.25        # suena por la tele
    put(v,o[0],x)
    if w in('sombra','cueva','espero','fui','donde','nose','respeto','v_mache','fin','grito','grito2'):
        for d,g in((.09,.22),(.19,.14),(.31,.08)):put(v,o[0]+d,fil(x,2600),g)   # eco del lugar
e=np.clip(fil(abs(v),6)/.05,0,1);o=v*1.08+M*.036*(1-.55*e)+S*.5*(1-.35*e);o*=np.minimum(1,(N-np.arange(N))/(.25*sr))
sf.write(f'a{X}.wav',np.tanh(o*1.3)/1.3,sr);print('audio',round(N/sr,1))
