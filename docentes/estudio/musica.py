# Música y efectos propios (sin derechos de nadie), con la voz arriba. python3 musica.py contenido/ID.json  → tmp/ID/a.wav
# «musica» en el .json (0 a 3) cambia acordes y ritmo; si no está, sale del nombre.
import numpy as np,wave,json,sys,os,zlib
C=json.load(open(sys.argv[1],encoding='utf8'));A=os.path.dirname(os.path.abspath(__file__));D=f"{A}/tmp/{C['id']}";T=json.load(open(D+'/t.json'))
sr=44100;L=T[-1]['b'];n=int(sr*L);o=np.zeros((n,2));m=int(C.get('musica',zlib.crc32(C['id'].encode())))%4;rng=np.random.default_rng(m+5)
def add(x,t,g=1,pan=0):
    i=max(0,int(t*sr));x=x[:max(0,n-i)];o[i:i+len(x),0]+=x*g*(1-pan*.5);o[i:i+len(x),1]+=x*g*(1+pan*.5)
tt=lambda d:np.arange(int(d*sr))/sr
M=lambda k:440*2**((k-69)/12)
def tone(f,d,dec,h=(1,.3,.1)):
    t=tt(d);return sum(a*np.sin(2*np.pi*f*(k+1)*t) for k,a in enumerate(h))*np.exp(-t*dec)*np.minimum(1,t*300)
def pad(fs,d):
    t=tt(d);e=np.minimum(1,t/.3)*np.minimum(1,(d-t)/.4);return sum(np.sin(2*np.pi*f*t+k)+.4*np.sin(2*np.pi*f*1.004*t) for k,f in enumerate(fs))*e/len(fs)
def noise(d,a,b):
    x=rng.standard_normal(int(d*sr));X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);X[(f<a)|(f>b)]=0;x=np.fft.irfft(X,len(x));return x/abs(x).max()
kick=np.sin(2*np.pi*(48*tt(.3)+(1-np.exp(-tt(.3)*22))))*np.exp(-tt(.3)*13)
bpm=[104,112,96,120][m];b=60/bpm;P=[[(41,(65,69,72)),(43,(67,71,74)),(45,(64,69,72)),(48,(64,67,72))],[(45,(64,69,72)),(41,(65,69,72)),(48,(64,67,72)),(43,(62,67,71))],[(38,(62,65,69)),(43,(62,67,71)),(48,(64,67,71)),(45,(64,69,72))],[(48,(64,67,72)),(45,(64,69,72)),(41,(65,69,72)),(43,(62,67,71))]][m]
s=0;k=0
while s<L:
    r,c=P[k%4];add(pad([M(x) for x in c],4*b+.4),s,.1)
    for j in range(8):
        if k and (j*3+m)%8 not in(1,6):add(tone(M(c[(j*2+m)%3]+(12 if j%3==2 else 0)),.5,8),s+j*b/2,.07,.4 if j%2 else -.4)
    for j in range(4):
        add(kick,s+j*b,.34);add(noise(.05,6000,14000)*np.exp(-tt(.05)*90),s+j*b+b/2,.08)
        if j%2==0:add(tone(M(r),.5,5),s+j*b,.18)
    s+=4*b;k+=1
E=[]
for q in T[1:]:   # golpe suave en cada cambio de escena
    w=.4;E.append((noise(w,400,5000)*np.sin(np.pi*tt(w)/w)**2,q['a']-.2,.22));E.append((tone(M(84),.4,9),q['a']+.05,.1))
f=np.ones(n);k=int(.9*sr);f[-k:]=np.linspace(1,0,k);o*=f[:,None];o=np.tanh(o*1.4/abs(o).max());vz=D+'/voz.wav'
if os.path.exists(vz):
    w=wave.open(vz);v=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768;v=np.interp(np.arange(n)/sr,np.arange(len(v))/w.getframerate(),v,right=0)
    h=int(.12*sr);e=np.convolve(np.abs(v),np.ones(h)/h,'same');duck=1-.55*np.clip(e/.03,0,1);o=o*.17*duck[:,None]+(v/abs(v).max()*.85)[:,None]
else:o*=.8
for x,t,g in E:add(x,t,g*.6)
o*=.9/abs(o).max();w=wave.open(D+'/a.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o*32767).astype('<i2').tobytes());print('✓ sonido',round(L,1),'s')
