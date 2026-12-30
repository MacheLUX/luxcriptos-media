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
M=np.zeros(N);b=60/138;AC=[(48,[60,64,67]),(43,[59,62,67]),(45,[60,64,69]),(41,[60,65,69])];ME=[76,79,81,79,76,72,74,None,74,79,83,79,74,71,72,None,76,81,84,81,76,72,74,None,77,81,84,81,79,77,74,None]
k=0
while k*b<D-.4:
    t=k*b;ba,ch=AC[(k//4)%4]
    if not(T0[10]<=t<T0[11]):
        put(M,t,kick() if k%2==0 else pal(),.5 if k%2==0 else .16);put(M,t,mar(nt(ba-0),.4),.4 if k%2==0 else 0)
        for j in range(2):put(M,t+j*b/2,shk(),.09)
        for i,n in enumerate(ch):put(M,t+b/2+i*.012,uke(nt(n)),.13)
        for j in range(2):
            n=ME[(k*2+j)%32]
            if n:put(M,t+j*b/2,mar(nt(n)),.17)
    else:
        if k%2==0:put(M,t,mar(nt(ch[k//2%3])),.25)
    k+=1
M/=np.sqrt(np.mean(M**2))
S=np.zeros(N)
def sl(a,c,d,w=0):t=tm(d);f=a*(c/a)**(t/d)*(1+w*np.sin(2*np.pi*11*t));return np.sin(2*np.pi*np.cumsum(f)/sr)*np.minimum(1,t*80)*np.minimum(1,(d-t)*25)
def wh(d=.45):t=tm(d);x=fil(R.normal(size=len(t)),[500,4500],'band');return x/abs(x).max()*np.sin(np.pi*t/d)**2
def din(f,d=.6):t=tm(d);return (np.sin(2*np.pi*f*t)+.4*np.sin(4.02*np.pi*f*t))*np.exp(-t*7)
def paso():t=tm(.05);return fil(R.normal(size=len(t)),1800)*np.exp(-t*80)
for x in T0[1:12]:put(S,x-.15,wh(.3),.12)
put(S,.05,sl(300,900,.3),.10)
L=T0[4]-T0[3]
for i in range(3):put(S,T0[3]+i*L/3,din(660 if i<2 else 1320,.5),.22)
put(S,T0[4]-.35,wh(.7),.3)
for a,z,g in((T0[4],T0[5],.35),(T0[6],T0[8]-.5,.35),(T0[9],T0[9]+1,.35)):
    for x in np.arange(a,z,.085):put(S,x,paso(),g)
put(S,T0[5],sl(200,120,.4,.2),.18);put(S,T0[6],sl(400,1400,.5),.10);put(S,T0[8],sl(500,900,.25),.12)
for i,f in enumerate((523,659,784,1047)):put(S,T0[9]+.45+i*.11,din(f,.9),.15)
for i,f in enumerate((392,370,349,330)):put(S,T0[10]+.02+i*.09,din(f,.3),.05)
for i,f in enumerate((784,988,1175)):put(S,D-1.05+i*.1,din(f,.8),.14)
v=np.zeros(N)
for i,o in enumerate(VO):
    x,q=sf.read(f'voz/{i}.wav');n=int(len(x)*sr/q);put(v,o[0],np.interp(np.arange(n)/sr,np.arange(len(x))/q,x))
e=np.clip(fil(abs(v),6)/.05,0,1);o=v+M*.036*(1-.45*e)+S*.5;o*=np.minimum(1,(N-np.arange(N))/(.15*sr))
sf.write('a.wav',np.tanh(o*1.3)/1.3,sr)
