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

# --- La reposera: música por escena, con silencios antes de cada chiste
def tango(a,z,bpm=118,g=1):   # compás picaro con contrabajo y marimba
    b=60/bpm;L=[43,None,50,43,48,None,55,54];U=[67,70,74,None,72,None,70,69,67,None,66,67,69,None,62,None];k=0
    while a+k*b/2<z-.08:
        t=a+k*b/2;n=L[k%8];u=U[k%16]
        if n:put(M,t,tuba(nt(n),.22),.42*g)
        if u:put(M,t,piz(nt(u),.3),.3*g);put(M,t,mar(nt(u+12),.25),.12*g)
        if k%2:put(M,t,shk(),.10*g)
        if k%4==2:put(M,t,pal(),.13*g)
        k+=1
def crujido(d=.3,f=300):t=tm(d);p=2*np.pi*np.cumsum(f*(1+.5*t/d)+40*np.sin(2*np.pi*9*t))/sr;return fil(np.sign(np.sin(p))*(.4+.6*(np.sin(2*np.pi*31*t)>0)),[300,2600],'band')*np.sin(np.pi*t/d)
def madera(f=700):t=tm(.12);return (np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*2.7*t)+.8*fil(R.normal(size=len(t)),[700,5000],'band'))*np.exp(-t*45)
def CLAC(t,g=1):put(S,t,madera(820),.75*g);put(S,t+.045,madera(520),.8*g);put(S,t+.05,golpe(),.6*g)
def silb(d=.45):t=tm(d);return np.sin(2*np.pi*np.cumsum(2300+120*np.sign(np.sin(2*np.pi*28*t)))/sr)*np.minimum(1,t*60)*np.minimum(1,(d-t)*30)
def raya(d=.16):t=tm(d);return fil(R.normal(size=len(t)),[1800,5200],'band')*np.sin(np.pi*t/d)
def tin(t,g=1):
    for i,n in enumerate((84,88,91,96)):put(S,t+i*.07,din(nt(n),1.1),.16*g)
def ronq():t=tm(.55);return fil(R.normal(size=len(t)),[160,620],'band')*np.sin(np.pi*t/.55)*(.5+.5*np.sign(np.sin(2*np.pi*32*t)))
tenso(I['clac']+.3,E['clac'],138);alegre(I['gana']+.35,E['gana']-.1,112);tango(I['manual']+.1,E['manual']-.35)
carrera(I['jirafa']+.1,E['gol']-.45,150);tenso(I['lena'],E['lena']-.7,92);tango(I['mache'],E['mache']-.1,132);carrera(I['pelea'],E['pelea'],192)
tenso(I['miran']+2.0,I['miran']+2.0,90)
cuna(I['favor']+.1,E['favor'],92,.8);alegre(I['abre']+1.5,E['abre'],126);alegre(I['gracias'],E['gracias']-.1,126)
alegre(I['sienta']+.4,E['sienta'],126)
M/=np.sqrt(np.mean(M[abs(M)>1e-4]**2))
CLAC(.02,1.1)
for x in np.arange(.35,E['clac']-.1,.36):put(S,x,crujido(.22,240+90*np.sin(x*5)),.13)
g=I['gana'];put(S,g,sl(260,620,.25),.22);put(S,g+.34,paso(),.6);put(S,g+.4,madera(300),.3)
for x in (g+.6,g+2.3):put(S,x,ronq(),.16)
g=I['manual'];put(S,g+.1,pop1(420),.4);put(S,g+.02,raya(.28),.35);put(S,g+1.32,raya(.12),.25);put(S,E['manual']-.75,din(1568,.5),.12)
g=I['jirafa'];CLAC(g+.05);put(S,g+.1,sl(180,900,.32),.28);put(S,g+.42,boing(260,.4),.25)
g=I['caballo'];CLAC(g)
for x in np.arange(g+.12,E['caballo'],np.pi/19):put(S,x,madera(430 if int(x*19/np.pi)%2 else 560),.24)
g=I['gol'];CLAC(g);put(S,g+.35,golpe(),.5);put(S,g+.36,wh(.35),.35);put(S,g+.72,raya(.2),.4);put(S,E['gol']-.45,silb(),.12)
g=I['lena'];put(S,g,wh(.25),.2)
for x in (g+.1,g+.8,E['lena']-.75):put(S,x,fil(R.normal(size=int(.35*sr)),3000,'high')*np.exp(-tm(.35)*7)[:int(.35*sr)],.09)
for x in np.arange(E['lena']-.6,E['lena']-.05,.07):put(S,x,madera(900),.12)
g=I['mache'];put(S,g,wh(.4),.35);put(S,g+.3,golpe(),.4);put(S,E['mache']-.7,din(2093,.7),.13)
g=I['pelea']
for i,x in enumerate(np.arange(g,E['pelea']-.1,.16)):put(S,x,[paso(),madera(400),pop1(260),madera(640)][i%4],.42)
put(S,g,golpe(),.8);put(S,g+.64,boing(220,.5),.4);CLAC(g+1.28);put(S,g+1.95,crujido(.4,200),.25)
g=I['sang'];put(S,g+.02,wh(.6),.12);put(S,g+.55,din(740,.4),.07);put(S,E['sang']-.5,pop1(640),.25)
g=I['idea'];put(S,g+.05,pop1(500),.35);put(S,g+.1,din(1319,.5),.1)
g=I['miran'];put(S,g,wh(.2),.15);put(S,E['miran']-.95,wh(.25),.35);put(S,E['miran']-.6,madera(1200),.18);put(S,E['miran']-.35,madera(1200),.18)
g=I['favor'];put(S,g+1.2,boing(420,.3),.14)
g=I['abre'];put(S,g+.4,madera(1100),.14)
for x in np.arange(g+.75,g+1.33,.06):put(S,x,madera(760),.12+.25*(x-g-.75))
CLAC(g+1.35,.6);tin(g+1.4,1.3);put(S,g+1.38,sl(400,1500,.5),.16);put(S,g+1.95,golpe(),.4);put(S,g+2.2,golpe(),.4)
g=I['gracias'];put(S,g+.3,sl(900,1300,.12),.06);put(S,E['gracias']-.5,din(1568,.6),.12);put(S,E['gracias']-.42,din(2093,.6),.1)
g=I['traga'];put(S,g+.1,crujido(.5,150),.07);put(S,g+.8,boing(160,.3),.16)
g=I['sienta'];CLAC(g+.12,.5);tin(g+.16,.9);put(S,g+.8,boing(200,.35),.3)
g=I['ultimo'];put(S,g+.4,madera(1200),.22);put(S,g+.46,madera(1000),.2);put(S,g+.75,crujido(.25,180),.14);CLAC(g+1.05,1.3)
for x in (g+1.45,g+1.62,g+1.79):put(S,x,paso(),.4)
put(S,E['ultimo']-.62,din(1047,.7),.12);put(S,E['ultimo']-.5,din(1568,.7),.1)
v=np.zeros(N)
for o in VO:
    x,q=sf.read(f'voz/{o[4]}.wav');n=int(len(x)*sr/q);put(v,o[0],np.interp(np.arange(n)/sr,np.arange(len(x))/q,x))
e=np.clip(fil(abs(v),6)/.05,0,1);o=v*1.05+M*.034*(1-.55*e)+S*.5*(1-.35*e);o*=np.minimum(1,(N-np.arange(N))/(.25*sr))
sf.write('a.wav',np.tanh(o*1.3)/1.3,sr)
