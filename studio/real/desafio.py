"""Desafíos LUX («¿Entras o esperas?»): python3 desafio.py <guion.json> <salida> [tt] [hoja]
Usa el armador de cine.py (gráfico filmado, transiciones, subtítulos) con velas, zona, operación, voz y títulos del guion.
Guion: mercado{semilla,puntos,fijas}, zona[lo,hi,desde,texto], pos{lado,u,e,sl,tp}, escenas[{texto,voz,tipo,titulos,ruta,trans,extra,cuenta}], cierre{ig,tt}"""
import sys,os,json,math,types,subprocess,numpy as np,soundfile as sf
from concurrent.futures import ProcessPoolExecutor
G=json.load(open(sys.argv[1]));SAL=os.path.abspath(sys.argv[2]);TT='tt' in sys.argv;HOJA='hoja' in sys.argv
AQ=os.path.dirname(os.path.abspath(__file__));src=open(AQ+'/cine.py').read()
def r(a,b,n=None):
    global src
    assert a in src,a;src=src.replace(a,b) if n is None else src.replace(a,b,n)
r('for p in(L,S):','for p in POS:')
r("    c.set_line_width(5);c.set_line_join","    EXTRA(c,X,Y,u,t)\n    c.set_line_width(5);c.set_line_join")
r("    c.restore()\n    R.rr(c,X1+8","    EXTRA2(c,X,Y,u,t)\n    c.restore()\n    R.rr(c,X1+8")
r("tx(c,'Gráfico simulado',X1-20,850,'r',27,MU,al=1)","tx(c,'Gráfico simulado',205,850,'r',27,MU)")
i=src.index("    c.set_source_rgb(.055,.068,.10);c.rectangle(0,706,CW,92)");j=src.index("    c.save();c.rectangle(0,800,X1,850);c.clip()");src=src[:i]+"    CABEZA(c,t)\n"+src[j:]
c_=types.ModuleType('cine');c_.__dict__.update(__file__=AQ+'/cine.py',POS=[],EXTRA=None);sys.modules['cine']=c_;av,sys.argv=sys.argv,['cine.py']+(['tt'] if TT else [])
exec(compile(src,'cine.py','exec'),c_.__dict__);sys.argv=av;K=c_;R=K.R;C=K.C;cv2=K.cv2
ESC=[dict(e,**(e.get('tt',{}) if TT else {})) for e in G['escenas']];NE=len(ESC)
# ---- voz neutra
VD=SAL+'/voz_'+('tt' if TT else 'ig');os.makedirs(VD,exist_ok=True);LJ=VD+'/l.json'
if not os.path.exists(LJ) or [q['texto'] for q in json.load(open(LJ))]!=[e['texto'] for e in ESC]:
    from kokoro_onnx import Kokoro
    from faster_whisper import WhisperModel
    KK=Kokoro('/tmp/r/voz/kokoro-v1.0.onnx','/tmp/r/voz/voices-v1.0.bin');WH_=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2);LO=[]
    for i,e in enumerate(ESC):
        x,f=KK.create(e.get('voz',e['texto']).replace('LUX','Lux').replace('IA','i a'),voice='em_alex',speed=1.04,lang='es-419');a=np.abs(x);k=np.where(a>.024*a.max())[0];x=x[max(0,k[0]-int(.03*f)):k[-1]+int(.08*f)];sf.write(f'{VD}/{i}.wav',x,f)
        y=np.interp(np.arange(int(len(x)*16000/f))/16000,np.arange(len(x))/f,x).astype(np.float32);w=[(q.word.strip(),round(q.start,2),round(q.end,2)) for z in WH_.transcribe(y,language='es',word_timestamps=True,beam_size=3)[0] for q in z.words]
        LO.append(dict(texto=e['texto'],dur=len(x)/f,palabras=w));print(round(len(x)/f,2),' '.join(q[0] for q in w))
    json.dump(LO,open(LJ,'w'),ensure_ascii=False)
LO=json.load(open(LJ))
# ---- mercado
from patrones import Mercado
M=G['mercado'];m=Mercado(M['semilla'],[tuple(p) for p in M['puntos']],M.get('ruido',1.2),M.get('mecha',3.),{int(k):[tuple(x) for x in v] for k,v in M.get('fijas',{}).items()})
K.m=m;K.VE=m.v;cl=[v[-1] for v in m.v];em=[cl[0]]
for q in cl[1:]:em.append(em[-1]+(q-em[-1])*2/13)
K.ema=em;P=G.get('pos')
if P:
    s_=1 if P['tp']>P['e'] else -1;P=dict(t=P['lado'],u=P['u'],e=P['e'],sl=P['sl'],tp=P['tp'],x=K.cruce(int(P['u'])+1,lambda v:s_*(v-P['tp'])>=0));K.POS=[P]
# ---- tiempos
t=0;A=[];VOZ=[]
for k,e in enumerate(ESC):
    pre=.10 if k==0 else .20;d=pre+LO[k]['dur']+(.34 if k<NE-1 else 1.7)+e.get('extra',0);VOZ.append(t+pre);A.append((t,t+d,e['tipo'],(0,0),e.get('titulos') and [(0,None)],e.get('trans')));t+=d
K.LO=LO;K.VOZ=VOZ;K.A=A;K.DUR=t;K.FIN=A[-1][0];K.SUB=K.frases();K.NOM='LUX CRIPTOS'
def cuando(k,w):
    if w=='ini':return A[k][0]-.35
    if w=='fin':return A[k][1]+.35
    if isinstance(w,(int,float)):return A[k][0]+w
    return next(b for g in K.SUB for l,b,_ in g if VOZ[k]-.01<=b<A[k][1] and w in l.lower())
RU={}
for k,e in enumerate(ESC):
    if e['tipo']=='g':
        z=[(cuando(k,w),P['x'] if v=='tp' else v) for w,v in e['ruta']];RU[k]=z;assert all(a[0]<b[0] for a,b in zip(z,z[1:])),(k,z)
    if e.get('titulos'):
        q=[(cuando(k,w)-.08 if w else 0,l) for w,l in e['titulos']];A[k]=A[k][:4]+(q,)+A[k][5:]
if P:assert True
def uu(e,t):return float(np.interp(t,*zip(*RU[next(j for j,q in enumerate(A) if q is e)])))
K.uu=uu
ZO=G['zona'];MK=G.get('marcas',[])
def extra(c,X,Y,u,t):
    lo,hi,de,tx=ZO;k=next(j for j,q in enumerate(A) if t<q[1] or j==NE-1)
    if u>=de:
        a=K.ease((u-de)/.8);ia=ESC[k].get('ia');co=(.45,.62,1) if ia else K.OR;xa=X(-30);xb=xa+(K.X1-xa)*a
        c.set_source_rgba(*co,.20 if not ia else .20+.07*math.sin(t*6));c.rectangle(xa,Y(hi),xb-xa,Y(lo)-Y(hi));c.fill();c.set_source_rgba(*co,.9);c.set_line_width(3)
        for v in(lo,hi):c.move_to(xa,Y(v));c.line_to(xb,Y(v));c.stroke()

def extra2(c,X,Y,u,t):
    lo,hi,de,tx=ZO;k=next(j for j,q in enumerate(A) if t<q[1] or j==NE-1);ia=ESC[k].get('ia');co=(.45,.62,1) if ia else K.OR
    if u>=de:
        a=K.ease((u-de)/.8);l=('LUX IA · ' if ia else '')+tx;w=K.tw(c,l,'x',30)+34;y=Y(lo)+12 if ZO[0]>=0 and G.get('texto_zona','abajo')=='abajo' else Y(hi)-60;R.rr(c,205,y,w,48,8);c.set_source_rgba(*co,a);c.fill();K.tx(c,l,222,y+35,'x',30,(.04,.05,.08),a)
    for q in MK:
        if q['desde']<=u<q.get('hasta',999) and not ia:
            a=K.ease((u-q['desde'])/.12);co=K.DN if q['color']=='rojo' else K.UP;x=X(q['u']);y=Y(q['v']);s=-1 if q.get('arriba',True) else 1;w=K.tw(c,q['texto'],'x',30)+34;x0=min(max(120,x-w/2),K.X1-w-6)
            R.rr(c,x0,y+s*74-24,w,48,8);c.set_source_rgba(*co,a);c.fill();c.move_to(x-12,y+s*48);c.line_to(x+12,y+s*48);c.line_to(x,y+s*28);c.close_path();c.fill();K.tx(c,q['texto'],x0+17,y+s*74+11,'x',30,K.WH,a)
K.EXTRA=extra;K.EXTRA2=extra2
def titulo(c,e,t):
    if not e[4]:return
    k=next(j for j,q in enumerate(A) if q is e);t1,T=[q for q in e[4] if q[0]<=t or q[0]==0][-1];et=(t-t1) if t1 else t-e[0]-.10
    p=C.LinearGradient(0,0,0,680)
    for a,b in((0,.80),(.7,.50),(1,0)):p.add_color_stop_rgba(a,.01,.012,.03,b)
    c.set_source(p);c.rectangle(0,0,K.W,680);c.fill();R.text(c,'LUX CRIPTOS',K.W/2,196,30,'LuxBlack',K.OR)
    hl={'rojo':K.DN,'verde':K.UP}.get(ESC[k].get('color'),K.OR)
    for j,l in enumerate(T):
        q=(et-j*.10)/.24 if (t>.5 or k) else 1
        if q<=0:continue
        z=R.entra(c,l,'LuxBlack',150,960);s=1+.45*(1-K.ease(q));c.save();c.translate(K.W/2,345+j*142);c.scale(s,s);R.text(c,l,0,0,z,'LuxBlack',a=min(1,q*1.6),stroke=18,hl=hl);c.restore()
    n=ESC[k].get('cuenta')
    if n:   # reloj 3-2-1
        fin=e[1]-.12;ini=fin-3
        if t>=ini:
            q=min(max((t-ini)/3,0),.999);f=q*3%1;x,y=G.get('reloj',[815,1310]);s=1+.25*(1-K.ease(f/.25));c.save();c.translate(x,y);c.arc(0,0,122,0,7);c.set_source_rgba(.02,.025,.04,.88);c.fill();c.set_line_width(14);c.set_source_rgba(1,1,1,.16);c.arc(0,0,106,0,7);c.stroke();c.set_source_rgb(*K.OR);c.arc(0,0,106,-math.pi/2,-math.pi/2+2*math.pi*(1-q));c.stroke();c.scale(s,s);R.text(c,str(3-int(q*3)),0,48,140,'LuxBlack');c.restore()
K.titulo=titulo
IMG=lambda f:cv2.imread('/tmp/r/lux/'+f)
def sup(im):   # imagen de OpenCV a cairo
    a=cv2.cvtColor(im,cv2.COLOR_BGR2BGRA);s=C.ImageSurface(C.FORMAT_ARGB32,a.shape[1],a.shape[0]);np.frombuffer(s.get_data(),np.uint8).reshape(a.shape[0],-1,4)[:,:a.shape[1]]=a;s.mark_dirty();return s
AVA=sup(cv2.resize(IMG('luxia.jpg'),(112,112),interpolation=cv2.INTER_AREA))
def cabeza(c,t):
    c.set_source_rgb(.035,.043,.065);c.rectangle(0,690,K.CW,108);c.fill();c.set_source_rgba(*K.OR,.35);c.rectangle(0,796,K.CW,2);c.fill()
    L=K.LOGO;k=74/L.get_width();c.save();c.translate(196,707);c.scale(k,k);c.set_source_surface(L);c.paint();c.restore()
    K.tx(c,'LUX ANALYST',286,745,'x',37,K.OR);K.tx(c,'Trading & Market Analysis',287,777,'m',21,K.TX)
    R.rr(c,640,716,188,62,14);c.set_source_rgba(*K.OR,.10);c.fill_preserve();c.set_source_rgba(*K.OR,.7);c.set_line_width(2);c.stroke();K.tx(c,'BTCUSDT',734,757,'x',30,K.TX,al=.5)
    x=872
    for l in('5M','15M','1H','4H'):
        if l=='15M':R.rr(c,x-34,719,68,56,12);c.set_source_rgba(*K.OR,.22);c.fill_preserve();c.set_source_rgba(*K.OR,.8);c.stroke()
        K.tx(c,l,x,757,'s',28,K.OR if l=='15M' else K.MU,al=.5);x+=80
K.CABEZA=cabeza
f0=K.fondo;FO={}
def cubre(im,b,al):
    h,w=im.shape[:2];z=max(K.W/w,K.H/h);im=cv2.resize(im,None,fx=z,fy=z);y=(im.shape[0]-K.H)//2;x=(im.shape[1]-K.W)//2;im=im[y:y+K.H,x:x+K.W]
    return cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA),(0,0),b),(K.W,K.H)) if b else im,alpha=al)
def fondo(e,t):
    x=(t-e[0])/(e[1]-e[0])
    if e[2]=='luxia':
        if 'l' not in FO:a=IMG('luxia-arte.webp');FO['l']=(cubre(a,9,.5),a)
        b,a=FO['l'];z=.90+.07*x;M=np.float32([[z,0,540-600*z],[0,z,1080-600*z]]);o=cv2.warpAffine(a,M,(K.W,K.H),flags=cv2.INTER_LINEAR)
        if 'lm' not in FO:
            q=np.zeros((1200,1200),np.float32);q[90:-90,60:-60]=1;FO['lm']=np.uint8(255*cv2.GaussianBlur(q,(0,0),38))
        m=cv2.merge([cv2.warpAffine(FO['lm'],M,(K.W,K.H))]*3);return cv2.add(cv2.multiply(b,255-m,scale=1/255.),cv2.multiply(o,m,scale=1/255.))
    if e[2]=='celular':
        if 'c' not in FO:
            a=cv2.resize(IMG('trading-celular.webp'),(620,1272),interpolation=cv2.INTER_AREA);s_=C.ImageSurface(C.FORMAT_ARGB32,700,1352);c=C.Context(s_)
            R.rr(c,14,14,672,1324,78);c.set_source_rgb(.10,.10,.115);c.fill_preserve();c.set_source_rgb(.55,.45,.25);c.set_line_width(4);c.stroke();R.rr(c,40,40,620,1272,52);c.clip();c.set_source_surface(sup(a),40,40);c.paint();s_.flush()
            FO['c']=(cubre(IMG('autolux-velas.webp'),2.2,.55),np.frombuffer(s_.get_data(),np.uint8).reshape(1352,700,4).copy())
        b,p=FO['c'];b=K.zoom(b,1.03+.08*x);k=K.ease((t-e[0]+.1)/.55);z=.92+.05*x;ya=-.13+.15*x;q=[]
        for u,v in((0,0),(700,0),(700,1352),(0,1352)):
            dx,dy=(u-350)*z,(v-676)*z;d=1+ya*dx/900;q.append([540+dx/d,1220+260*(1-k)+dy/d])
        o=cv2.warpPerspective(p,cv2.getPerspectiveTransform(np.float32([[0,0],[700,0],[700,1352],[0,1352]]),np.float32(q)),(K.W,K.H),flags=cv2.INTER_LINEAR);m=o[:,:,3:];sh=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(270,480)),(0,0),12),(K.W,K.H))
        b=cv2.multiply(b,cv2.merge([255-cv2.convertScaleAbs(sh,alpha=.75)]*3),scale=1/255.);return cv2.add(cv2.multiply(b,cv2.merge([255-m[:,:,0]]*3),scale=1/255.),o[:,:,:3])
    return f0(e,t)
K.fondo=fondo
def globo(c,e,t,k):
    g=ESC[k]['globo'];a=e[0]+g.get('desde',.35);q=K.back((t-a)/.35)
    if t<a:return
    z=39;ls=[];w=''
    for p in g['texto'].split():
        if R.tw(c,(w+' '+p).replace('*',''),'LuxSemi',z)>800:ls.append(w);w=p
        else:w=(w+' '+p).strip()
    ls.append(w);h=104+len(ls)*54;y=g['y'];c.save();c.translate(540,y+h/2);c.scale(max(.01,q),max(.01,q));c.translate(-540,-y-h/2)
    R.rr(c,66,y,948,h,34);c.set_source_rgba(.03,.045,.085,.95);c.fill_preserve();c.set_source_rgba(.35,.6,1,.9);c.set_line_width(3);c.stroke()
    c.save();c.arc(128,y+58,38,0,7);c.clip();c.translate(90,y+20);c.scale(76/112,76/112);c.set_source_surface(AVA);c.paint();c.restore()
    R.text(c,'LUX *IA*',184,y+72,40,'LuxBlack',K.WH,al=0,hl=(.45,.68,1));n=int((t-a-.2)*g.get('vel',34));on=0
    for j,l in enumerate(ls):
        v=l[:max(0,n)];n-=len(l)+1;R.text(c,v,100,y+134+j*54,z,'LuxSemi',al=0,hl=(.55,.75,1),on=on);on=(on+l.count('*'))%2
    c.restore()
def chips(c,e,t,k):
    for j,(l,x,y) in enumerate(ESC[k]['chips']):
        q=K.back((t-e[0]-.7-j*.28)/.35)
        if q<=0:continue
        w=R.tw(c,l,'LuxBlack',38)+64;c.save();c.translate(min(max(x,w/2+36),1044-w/2),y);c.scale(max(q,.01),max(q,.01));R.rr(c,-w/2,-42,w,84,42);c.set_source_rgba(.03,.035,.05,.94);c.fill_preserve();c.set_source_rgb(*K.OR);c.set_line_width(4);c.stroke();R.text(c,l,0,14,38,'LuxBlack',K.OR);c.restore()
def titulo2(c,e,t):
    titulo(c,e,t);k=next(j for j,q in enumerate(A) if q is e)
    if ESC[k].get('globo'):globo(c,e,t,k)
    if ESC[k].get('chips'):chips(c,e,t,k)
K.titulo=titulo2
def fin(c,t):
    et=t-K.FIN-.1;cx=K.W/2;q=K.back(et/.4);L=K.LOGO;k=300/L.get_width()*max(q,.01);Z=G['cierre']['tt' if TT else 'ig'];c.save();c.translate(cx,500);c.scale(k,k);c.set_source_surface(L,-L.get_width()/2,-L.get_height()/2);c.paint();c.restore()
    for j,l in enumerate(Z['titulo']):
        if et>.15+j*.1:z=R.entra(c,l,'LuxBlack',118,900);q=K.back((et-.15-j*.1)/.3);c.save();c.translate(cx,850+j*130);c.scale(max(q,.01),max(q,.01));R.text(c,l,0,0,z,'LuxBlack',stroke=16);c.restore()
    bt=Z['boton']
    if et>.6:q=max(.01,K.back((et-.6)/.35)*(1+.02*math.sin(t*7)));z=R.entra(c,bt,'LuxBlack',54,700);w=R.tw(c,bt,'LuxBlack',z)+110;c.save();c.translate(cx,1130);c.scale(q,q);R.rr(c,-w/2,-62,w,124,62);c.set_source_rgb(*K.OR);c.fill();R.text(c,bt,0,19,z,'LuxBlack',(.04,.04,.05));c.restore()
    a=K.ease((et-.9)/.3);R.text(c,Z['linea'],cx,1283,64 if '*' in Z['linea'] else 42,'LuxBlack',a=a)
    if Z.get('abajo'):R.text(c,Z['abajo'],cx,1350,34,'LuxSemi',a=a*.9)
    R.text(c,'Contenido educativo con gráfico y operaciones simuladas.',cx,1430,26,'LuxSemi',a=a*.7);R.text(c,'No es asesoramiento financiero. Operar conlleva riesgo.',cx,1470,26,'LuxSemi',a=a*.7)
K.fin=fin
if __name__=='__main__':
    print('dur',round(K.DUR,2),[round(e[0],2) for e in A],'pos',P);N=int(K.DUR*K.F);nom=G['id'];D=SAL+('/tiktok' if TT else '');os.makedirs(D,exist_ok=True)
    if HOJA:
        ts=[x for e in A for x in(e[0]+(e[1]-e[0])*.30,e[0]+(e[1]-e[0])*.86)];q=[cv2.resize(K.cuadro(int(x*K.F)),(300,533),interpolation=cv2.INTER_AREA) for x in ts];q+=[q[0]*0]*(-len(q)%9);cv2.imwrite(SAL+f'/hoja{"_tt" if TT else ""}.png',np.vstack([np.hstack(q[i:i+9]) for i in range(0,len(q),9)]));sys.exit()
    w=VD;mm=N//2;q=[(0,mm,w+'/0.mp4'),(mm,N,w+'/1.mp4')]
    import multiprocessing as mp
    if 'mezcla' not in sys.argv:   # mezcla: reusa las imágenes ya hechas y solo rearma el audio
      with ProcessPoolExecutor(2,mp_context=mp.get_context('fork')) as ex:list(ex.map(K.tramo,q))
    open(w+'/l.txt','w').write(''.join(f"file '{x[2]}'\n" for x in q));K.audio.crear(w+'/a.wav',K.DUR,[e[0] for e in A[1:] if e[5]!='golpe'],[e[0] for e in A if e[5]=='golpe'],[],K.FIN,M['semilla'],0)
    vz=np.zeros(int(48000*K.DUR)+96000)
    for k in range(NE):
        x,f=sf.read(f'{w}/{k}.wav');x=np.interp(np.arange(int(len(x)*48000/f))*f/48000,np.arange(len(x)),x);a=int(VOZ[k]*48000);vz[a:a+len(x)]+=x
        if ESC[k].get('cuenta'):   # tic del reloj
            for j in range(3):
                a=int((A[k][1]-3.12+j)*48000);tt=np.arange(4800)/48000;vz[a:a+4800]+=.22*np.sin(2*np.pi*(1250+250*(j==2))*tt)*np.exp(-tt*55)
    sf.write(w+'/voz.wav',vz[:int(48000*K.DUR)],48000)
    i=src.index("fl='[1:a]")+4;fl=src[i:src.index("'\n",i)]
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',w+'/l.txt','-i',w+'/a.wav','-i',w+'/voz.wav','-filter_complex',fl,'-map','0:v','-map','[a]','-c:v','libx264','-preset','medium','-crf','20','-maxrate','4300k','-bufsize','8600k','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',f'{N/K.F:.3f}',f'{D}/{nom}.mp4'],check=True)
    cv2.imwrite(f'{D}/{nom}.jpg',K.cuadro(int(G.get('portada',1.2)*K.F)),[1,92]);open(f'{D}/{nom}.txt','w').write(G['texto_tt' if TT else 'texto'].strip()+'\n');print('ok',N/K.F)
