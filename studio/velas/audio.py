"""Música y efectos generados por código (sin derechos de terceros)."""
import numpy as np,wave
R=48000
def T(d):return np.arange(int(R*d))/R
def crear(ruta,D,cortes,golpes,rebob,fin,seed,cuenta=0):
    n=int(R*D);o=np.zeros((n,2));r=np.random.default_rng(seed)
    def add(t,s,g=1,p=0):
        i=max(0,int(t*R));s=s[:max(0,n-i)];o[i:i+len(s),0]+=s*g*(1-max(p,0));o[i:i+len(s),1]+=s*g*(1+min(p,0))
    def filt(x,lo,hi):
        F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/R);return np.fft.irfft(F/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4),len(x))
    nz=lambda d:r.normal(0,1,int(R*d))
    t=T(.32);kick=np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*28))/1.6))*np.exp(-t*11)
    hat=filt(nz(.06),7000,14000)*np.exp(-T(.06)*70);clap=filt(nz(.2),900,6000)*np.exp(-T(.2)*24)
    def bass(f,d):t=T(d);return np.tanh(1.6*sum(np.sin(2*np.pi*f*k*t)/k for k in(1,2,3)))*np.minimum(1,t*200)*np.exp(-t*3)*np.minimum(1,(d-t)*60)
    def pluck(f):t=T(.5);return sum(np.sin(2*np.pi*f*k*t)/k**1.5*np.exp(-t*(6+3*k)) for k in range(1,6))
    def sweep(d):t=T(d);x=t/d;return(np.sin(2*np.pi*np.cumsum(180*12**x)/R)*.35+filt(nz(d),600,7000)*.5)*x**2
    t=T(1.6);boom=np.tanh(2.2*np.sin(2*np.pi*(34*t+11*(1-np.exp(-t*9))))*np.exp(-t*2.6))+filt(nz(1.6),80,2500)*np.exp(-t*7)*.6
    def pop(f):t=T(.12);return np.sin(2*np.pi*f*t*(1+t*3))*np.exp(-t*35)
    tono=2**(r.integers(-3,4)/12);b=60/r.choice([116,120,124,128]);prog=[[55,43.65,65.4,49],[55,65.4,49,43.65],[55,55,43.65,49]][r.integers(3)];arp=[(4,6,8,6),(4,5.04,6,8),(8,6,4,6)][r.integers(3)]
    callar=[(g-.12,g+.55) for g in golpes]+[(a,a+c) for a,c in rebob]
    k=0;t=0
    while t<D-.3:
        if not any(a<=t<c for a,c in callar):
            f=prog[(k//4)%4]*tono;add(t,kick,.7)
            if k%2:add(t,clap,.28)
            for j in(0,.5):add(t+j*b,hat,.2 if j else .12,.3)
            for j in(0,.5,.75):add(t+j*b,bass(f,b*(.26 if j else .44)),.25)
            for j,m in enumerate(arp):add(t+j*b/4,pluck(f*m),.07,(-1)**j*.5)
        t+=b;k+=1
    for c in cortes:add(c-.35,sweep(.35),.22);add(c,pop(900),.3)
    for i in range(3 if cuenta else 0):add(i*cuenta/3,pop(880),.45)
    for g in golpes:add(g-.8,sweep(.8),.3);add(g,boom,.8)
    for a,c in rebob:
        t=T(c);add(a,(np.sin(2*np.pi*np.cumsum(300+900*t/c+250*np.sin(2*np.pi*17*t))/R)*.22+filt(nz(c),1500,8000)*.3)*np.minimum(1,(c-t)*12))
    add(fin,boom,.45)
    for j,f in enumerate((523,659,784,1046)):add(fin+.5+j*.07,pluck(f),.2)
    o*=np.minimum(1,(D-np.arange(n)/R)/.25)[:,None];o=np.tanh(o*.9);o/=abs(o).max()*1.1
    with wave.open(ruta,'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((o*32767).astype('<i2').tobytes())
