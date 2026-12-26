"""Herramientas de los videos LUX de la semana 1: texto, color, sonido y armado."""
import sys,math,subprocess,json,os,wave,numpy as np,cv2,cairocffi as C
sys.path.insert(0,'/home/claude/r/m/studio/velas');import render as R
W,H,F=1080,1920,30;SR=48000;WH=(1,1,1);GO=(1,.78,.25);UP=(.12,.82,.62);DN=(.98,.30,.34)
cl=lambda x:min(max(x,0.),1.);sm=lambda x:cl(x)**2*(3-2*cl(x));out=lambda x:1-(1-cl(x))**4;back=R.back;mez=lambda a,b,q:a+(b-a)*q
LOGO=C.ImageSurface.create_from_png('/home/claude/r/m/studio/velas/logo.png')
def lienzo(w=W,h=H):s=C.ImageSurface(C.FORMAT_ARGB32,w,h);return s,C.Context(s)
def arr(s):s.flush();return np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_width(),4)
def sobre(d,s):a=arr(s);return cv2.add(cv2.multiply(d,cv2.merge([255-a[:,:,3]]*3),scale=1/255.),a[:,:,:3].copy())
def halo(d,s,sg=14,k=1.3):b=cv2.GaussianBlur(cv2.resize(arr(s)[:,:,:3],(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),sg/2);return cv2.add(d,cv2.resize(cv2.convertScaleAbs(b,alpha=k),(W,H)))
def fnt(c,f,z):c.select_font_face(f);c.set_font_size(z)
def ancho(c,s,f,z):fnt(c,f,z);return c.text_extents(s)[4]
def txt(c,s,x,y,z,f='Anton',col=WH,a=1,al=.5,hl=GO,sombra=.0,maxw=960):
    while ancho(c,s.replace('*',''),f,z)>maxw:z-=2
    p=s.split('*');x-=ancho(c,s.replace('*',''),f,z)*al
    for i,q in enumerate(p):
        if sombra:
            c.set_source_rgba(0,0,0,sombra*a);c.set_line_width(z*.16);c.set_line_join(C.LINE_JOIN_ROUND);c.move_to(x,y);c.text_path(q);c.stroke()
        c.set_source_rgba(*(hl if i%2 else col),a);c.move_to(x,y);c.show_text(q);x+=c.text_extents(q)[4]
    c.new_path();return z
def golpe(c,s,x,y,z,t,col=WH,hl=GO,f='Anton',sal=None,**k):
    """texto que entra con golpe (t = segundos desde que aparece); sal = segundos hasta irse"""
    if t<0 or(sal and t>sal):return
    e=1+.35*(1-out(t/.22));a=cl(t/.07)*(1 if not sal else cl((sal-t)/.12));c.save();c.translate(x,y);c.scale(e,e);txt(c,s,0,0,z,f,col,a,hl=hl,**k);c.restore()
def marca(c,a=.85,x=64,y=150,col=WH,n='LUX *CHALLENGE*',hl=GO):
    k=54/LOGO.get_width();c.save();c.translate(x,y);c.scale(k,k);R.rr(c,0,0,LOGO.get_width(),LOGO.get_height(),90);c.clip();c.set_source_surface(LOGO);c.paint_with_alpha(a);c.restore();txt(c,n,x+70,y+37,28,'LuxBlack',col,a*.95,al=0,hl=hl)
# ---------- sonido
class Son:
    def __init__(s,d,seed=1):s.d=d;s.n=int(SR*d);s.o=np.zeros((s.n,2));s.r=np.random.default_rng(seed)
    def add(s,t,x,g=1,p=0):
        i=int(t*SR)
        if i<0:x=x[-i:];i=0
        x=x[:max(0,s.n-i)];s.o[i:i+len(x),0]+=x*g*(1-max(p,0));s.o[i:i+len(x),1]+=x*g*(1+min(p,0))
    T=staticmethod(lambda d:np.arange(int(SR*d))/SR)
    def ruido(s,d,lo,hi):x=s.r.normal(0,1,int(SR*d));f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(np.fft.rfft(x)/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4),len(x))
    def boom(s,t,g=.9):q=s.T(1.8);s.add(t,np.tanh(2*np.sin(2*np.pi*(36*q+10*(1-np.exp(-q*9))))*np.exp(-q*2.4))+s.ruido(1.8,60,1800)*np.exp(-q*8)*.6,g)
    def hit(s,t,g=.5,f=110):q=s.T(.5);s.add(t,np.sin(2*np.pi*(f*q+6*(1-np.exp(-q*30))))*np.exp(-q*9)+s.ruido(.5,1500,8000)*np.exp(-q*60)*.5,g)
    def ding(s,t,f=880,g=.2,p=0):q=s.T(1.2);s.add(t,sum(np.sin(2*np.pi*f*k*q)*np.exp(-q*(4+3*k))/k for k in(1,2,3.01)),g,p)
    def tick(s,t,g=.2,f=2400):q=s.T(.05);s.add(t,np.sin(2*np.pi*f*q)*np.exp(-q*110),g)
    def pop(s,t,f=700,g=.3):q=s.T(.13);s.add(t,np.sin(2*np.pi*f*q*(1+q*4))*np.exp(-q*32),g)
    def fuera(s,t,d=.45,g=.3):q=s.T(d)/d;s.add(t-d*.7,s.ruido(d,400,6000)*np.sin(np.pi*q)**2,g)
    def sube(s,t,d=1.2,g=.25):q=s.T(d);x=q/d;s.add(t-d,(np.sin(2*np.pi*np.cumsum(120*8**x)/SR)*.4+s.ruido(d,500,7000)*.5)*x**2.2,g)
    def lapiz(s,t,d,g=.12):q=s.T(d);s.add(t,s.ruido(d,2500,9000)*(.6+.4*np.sin(2*np.pi*11*q))*np.minimum(1,q*40)*np.minimum(1,(d-q)*30),g)
    def colchon(s,a,b,fs,g=.12):   # acorde oscuro sostenido
        d=b-a;q=s.T(d);e=np.minimum(1,q/.6)*np.minimum(1,(d-q)/.5)
        for j,f in enumerate(fs):
            for dt in(-.4,.4):s.add(a,np.tanh(1.5*sum(np.sin(2*np.pi*(f+dt*(j+1)*.4)*k*q+j)/k**1.7 for k in range(1,5)))*e*(.8+.2*np.sin(2*np.pi*.23*q+j)),g/len(fs),dt*1.3)
    def latido(s,t,g=.7):s.hit(t,g,46);s.hit(t+.19,g*.6,42)
    def ritmo(s,a,b,bpm,raiz=55,g=.8,arp=(2,3,4,3)):
        q=60/bpm;t=a;k=0;x=s.T(.3);kick=np.sin(2*np.pi*(46*x+6*(1-np.exp(-x*28))))*np.exp(-x*11);cp=s.ruido(.18,1000,6000)*np.exp(-s.T(.18)*24);ht=s.ruido(.05,7000,14000)*np.exp(-s.T(.05)*75);pr=(1,.84,1.19,.89)
        while t<b-.05:
            f=raiz*pr[(k//4)%4];s.add(t,kick,.6*g)
            if k%2:s.add(t,cp,.22*g)
            for j in(.5,):s.add(t+j*q,ht,.16*g,.3)
            y=s.T(q*.8);s.add(t,np.tanh(1.5*sum(np.sin(2*np.pi*f*m*y)/m for m in(1,2,3)))*np.exp(-y*4),.2*g)
            for j,m in enumerate(arp):y=s.T(.35);s.add(t+j*q/4,sum(np.sin(2*np.pi*f*4*m/2*n*y)/n**1.6*np.exp(-y*(7+3*n)) for n in(1,2,3)),.05*g,(-1)**j*.5)
            t+=q;k+=1
    def guardar(s,f):
        o=s.o*np.minimum(1,(s.d-np.arange(s.n)/SR)/.15)[:,None];o=np.tanh(o);o/=abs(o).max()*1.1
        with wave.open(f,'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes())
# ---------- armado
def _parte(a):
    f,i,n,p=a;w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-preset','veryfast','-crf','10','-pix_fmt','yuv420p',p],stdin=subprocess.PIPE)
    for k in range(i,n):w.stdin.write(cv2.cvtColor(f(k/F),cv2.COLOR_BGR2RGB).tobytes())
    w.stdin.close();assert w.wait()==0
def hoja(f,ts,ruta,cols=6):
    q=[cv2.resize(f(t),(360,640),interpolation=cv2.INTER_AREA) for t in ts];q+=[q[0]*0]*(-len(q)%cols);cv2.imwrite(ruta,np.vstack([np.hstack(q[i:i+cols]) for i in range(0,len(q),cols)]))
def armar(f,D,son,sal,portada,voz=None,musica=-16):
    import multiprocessing as mp
    os.makedirs(os.path.dirname(sal),exist_ok=True);n=int(D*F);m=n//2;b=sal[:-4]+'_tmp';P=[(f,0,m,b+'0.mp4'),(f,m,n,b+'1.mp4')];cx=mp.get_context('fork');J=[cx.Process(target=_parte,args=(p,)) for p in P];[j.start() for j in J];[j.join() for j in J];assert all(j.exitcode==0 for j in J)
    son.guardar(b+'.wav');open(b+'.txt','w').write(f"file '{P[0][3]}'\nfile '{P[1][3]}'\n");I=['-f','concat','-safe','0','-i',b+'.txt','-i',b+'.wav'];fl='[1:a]loudnorm=I=-14:TP=-1.5,aresample=48000[a]'
    if voz:I+=['-i',voz];fl='[1:a]loudnorm=I=-24:TP=-4,aresample=48000[m];[2:a]highpass=f=75,equalizer=f=3400:t=q:w=1.2:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,loudnorm=I=-15:TP=-2,aresample=48000,aformat=channel_layouts=stereo,asplit[v][w];[m][v]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=300[n];[n][w]amix=inputs=2:normalize=0,alimiter=limit=0.89,loudnorm=I=-14:TP=-1.5,aresample=48000[a]'
    subprocess.run(['ffmpeg','-v','error','-y',*I,'-filter_complex',fl,'-map','0:v','-map','[a]','-c:v','libx264','-preset','medium','-crf','19','-maxrate','4600k','-bufsize','9200k','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',f'{n/F:.3f}',sal],check=True)
    [os.remove(b+x) for x in('0.mp4','1.mp4','.wav','.txt')];cv2.imwrite(sal[:-4]+'.jpg',f(portada),[1,92]);print('ok',sal,n/F)
