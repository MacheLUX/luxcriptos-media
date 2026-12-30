# Arranque común de la música: from-exec en cada LNN/mus.py. I/E = inicio/fin de cada toma; vo('toma',n) = cuándo empieza una frase.
exec(open('../largo/musbase.py').read())
import librosa as _l
_R={}
def real(n):
    if n not in _R:_R[n]=_l.load(f'../largo/real/{n}.ogg',sr=sr)[0]
    return _R[n]
def rl(n,t,g=1,a=0,d=None,rate=1,b=None,fin=.08):   # sonido real: desde a segundos, d de largo, rate cambia tono
    x=real(n)
    if rate!=1:x=_l.resample(x,orig_sr=int(sr*rate),target_sr=sr)
    x=x[int(a*sr):][:int(d*sr) if d else None].copy();n2=int(fin*sr)
    if len(x)<n2*2:n2=len(x)//3
    x[:min(240,n2)]*=np.linspace(0,1,min(240,n2));x[-n2:]*=np.linspace(1,0,n2);put(S if b is None else b,t,x,g*2.2)
def amb(n,a,z,g=.2,rate=1):   # ambiente en loop entre dos momentos
    x=real(n);L=len(x)/sr/rate;t=a
    while t<z-.2:rl(n,t,g,0,min(L,z-t),rate,fin=.35);t+=max(.5,L-.35)
class _F(dict):   # tomas que no están en este corte: caen fuera del audio
    def __missing__(s,k):return 1e7
O=J['ORD'];I=_F({k:T0[i] for i,k in enumerate(O)});E=_F({k:T0[i+1] for i,k in enumerate(O)})
def vo(k,n=0):
    v=[o for o in VO if O[o[4]]==k];return v[min(n,len(v)-1)][0] if v else I[k]
def vf(k,n=-1):v=[o for o in VO if O[o[4]]==k];return v[n][1] if v else 1e7
def baile_(a,z,g=1):   # el bailecito: "co-co-co" del gallo cuando llama a comer + ala que raspa el piso
    t=a
    while t<z-.4:rl('comida',t,.62*g,0,min(3.5,z-t));t+=3.7
    for q in np.arange(a,z-.1,.29):put(S,q,escob(.2),.10*g)
def corre_(a,z,p=.13,g=.5):
    for x in np.arange(a,z,p):put(S,x,paso(),g*1.2)
def tac(t,g=1):put(S,t,golpe(),.9*g)
def silb(f,d):t=tm(d);return (np.sin(2*np.pi*f*t+.9*np.sin(2*np.pi*5.5*t)*np.minimum(1,t*3))+.06*fil(R.normal(size=len(t)),[1500,6000],'band'))*adsr(t,d,.05,.12)
def western(a,z,bpm=84,g=1):   # duelo del oeste, melodía propia: silbido, guitarra con eco y campana
    b=60/bpm;ME=[(0,81,.45),(.5,84,.45),(1,83,1.8),(4,79,.45),(4.5,81,.45),(5,76,2.4),(8,74,.45),(8.5,76,.45),(9,79,1.4),(10.5,77,.45),(11,76,.9),(12,69,3)];k=0
    while a+k*b<z-.05:
        t=a+k*b;r=[45,45,41,43][(k//4)%4]
        for q,n in((0,r),(.5,r+12),(.75,r+7)):put(M,t+q*b,uke(nt(n+12),.8),.30*g)
        if k%4==0:put(M,t,tuba(nt(r-0),.6),.35*g)
        if k%8==0:put(M,t,din(nt(69),2.2),.10*g)
        k+=1
    o=0
    while a+o*b<z-.4:
        for q,n,d in ME:
            if a+(o+q)*b<z-.25:put(M,a+(o+q)*b,silb(nt(n),min(d*b,z-a-(o+q)*b)),.20*g)
        o+=16
def cuad(f,d,w=.25):t=tm(d);return (np.sign(np.sin(2*np.pi*f*t)-np.cos(np.pi*w)))*np.minimum(1,(d-t)*30)*np.exp(-t*1.5)
def chip(a,z,bpm=150,g=1,triste=0):   # música de jueguito, propia
    b=60/bpm;AC=[(57,60,64),(53,57,60),(55,59,62),(52,56,59)] if triste else [(60,64,67),(57,60,64),(53,57,60),(55,59,62)]
    ME=[69,None,72,71,69,None,64,None,65,None,69,67,65,None,60,None,67,None,71,69,67,None,62,None,64,None,68,None,71,None,None,None] if triste else [72,76,79,76,84,None,79,None,72,76,81,76,84,None,81,None,77,81,84,81,89,None,84,None,79,83,86,83,79,77,74,71];k=0
    while a+k*b/2<z-.05:
        t=a+k*b/2;c=AC[(k//8)%4]
        put(M,t,cuad(nt(c[k%3]+(0 if k%2 else -12)),b*.42,.5),.05*g)
        if ME[k%32]:put(M,t,cuad(nt(ME[k%32]),b*(.9 if triste else .45)),.075*g)
        if k%2==0:put(M,t,tuba(nt(c[0]-24),b*.6),.30*g)
        if not triste:put(M,t,fil(R.normal(size=1600),6000,'high')*np.exp(-np.arange(1600)/300),.10*g)
        k+=1
def bip(f1,f2,d=.12):t=tm(d);f=f1+(f2-f1)*t/d;return np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*np.exp(-t*10)*.4
def robo(a,z,bpm=112,g=1):funk(a,z,bpm,g)
_cierra=cierra
def cierra(TELE=(),ECO=()):   # la tarjeta final de los adelantos lleva fanfarria y canto de gallo
    if 'tarjeta' in I:fanf(I['tarjeta']+.03,9);rl('gallo1',I['tarjeta']+.75,.8)
    _cierra(TELE,ECO)
