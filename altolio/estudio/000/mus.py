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
M=np.zeros(N);b=60/146;AC=[(48,[60,64,67]),(45,[60,64,69]),(41,[60,65,69]),(43,[59,62,67])];ME=[72,None,76,79,None,76,79,None,81,None,79,76,None,72,74,None,77,None,81,84,None,81,77,None,79,None,83,79,None,74,71,None]
T=T0;calma=lambda t:T[7]-.1<=t<T[9] or T[11]<=t<T[13];corre=lambda t:T[5]<=t<T[6] or T[9]<=t<T[10]
k=0
while k*b<D-.3:
    t=k*b;ba,ch=AC[(k//4)%4]
    if calma(t):
        if T[8]<=t<T[9] or t>=T[11]:
            if k%2==0:put(M,t,mar(nt(ch[k//2%3]-12)),.22)
    else:
        put(M,t,kick() if k%2==0 else pal(),.5 if k%2==0 else .17);put(M,t,mar(nt(ba if k%2==0 else ba+7),.35),.36)
        if corre(t):put(M,t+b/2,kick(),.32);put(M,t+b/2,pal(),.10)
        for j in range(2):put(M,t+j*b/2,shk(),.09)
        for i,n in enumerate(ch):put(M,t+b/2+i*.01,uke(nt(n)),.13)
        for j in range(2):
            n=ME[(k*2+j)%32]
            if n:put(M,t+j*b/2,mar(nt(n+(12 if corre(t) else 0))),.17)
    k+=1
M/=np.sqrt(np.mean(M**2))
S=np.zeros(N)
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
for x in (T[1],T[2],T[3],T[5],T[6],T[8],T[9],T[10],T[11]):put(S,x-.15,wh(.3),.13)
put(S,T[1],sl(350,1100,.3),.10)
for i,x in enumerate((T[2]+.02,T[2]+.18,T[3]-.32,T[3]-.16)):put(S,x,graz(),.10)
for i in range(11):put(S,T[3]+(1-(1-(i/11))**(1/3))*(T[4]-T[3])*.75,pop1(420+i*55),.22)
for a,z in((T[5],T[6]),(T[9],T[10])):
    for x in np.arange(a,z,.05):put(S,x,paso(),.30)
for x in (T[5]+.5,T[5]+.72,T[6]+1.5):put(S,x,ladr(),.13)
put(S,T[7]+.12,gallo(),.34);put(S,T[7],kick(),.5)
for i,f in enumerate((392,370,349)):put(S,T[8]+(T[9]-T[8])*.66+i*.14,din(f,.3),.10)
for f in (420,520,610,700):put(S,T[9]+.15,grito(f),.055)
put(S,T[9]+1.5,gallo(),.12)
for x in np.arange(T[10]+.1,T[11]-.15,.26):put(S,x,crunch(),.26);put(S,x+.12,crunch(),.18)
put(S,T[11],sl(500,250,.35,.1),.10)
for i,f in enumerate((784,988,1175)):put(S,D-.42+i*.09,din(f,.5),.13)
v=np.zeros(N)
for i,o in enumerate(VO):
    x,q=sf.read(f'voz/{i}.wav');n=int(len(x)*sr/q);put(v,o[0],np.interp(np.arange(n)/sr,np.arange(len(x))/q,x))
e=np.clip(fil(abs(v),6)/.05,0,1);o=v+M*.036*(1-.45*e)+S*.5;o*=np.minimum(1,(N-np.arange(N))/(.15*sr))
sf.write('a.wav',np.tanh(o*1.3)/1.3,sr)
