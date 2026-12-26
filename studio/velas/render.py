#!/usr/bin/env python3
"""LUX STUDIO · video con velas simuladas en movimiento + portada + sonido.
   python3 studio/velas/render.py studio/guiones/AAAA-MM-DD.json videos/AAAA-MM-DD [--hoja]
Deja <id>.mp4, <id>.jpg (portada 1080x1920) y <id>.txt. --hoja: solo una imagen de control, sin video."""
import cairocffi as C,numpy as np,cv2,sys,subprocess,math,json,os,re,zlib,tempfile
from concurrent.futures import ProcessPoolExecutor
AQ=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,AQ)
import patrones as P,audio
from patrones import ZG as GOLD,UP,DN
W,H,FPS=1080,1920,30;WH=(1,1,1);X1,Y0=905,560
limpio=lambda s:re.sub(r'\s+',' ',re.sub(r'[^\w\s*¿?¡!.,:;%/+\-−–()"“”«»…$#=→]','',re.sub(r'<br>',' ',s or ''))).strip()

# ---------- guion -> plan
def partir(h):
    p=limpio(h).split(' ')
    if len(p)<2:return[p[0].upper(),'']
    k=min(range(1,len(p)),key=lambda i:abs(len(' '.join(p[:i]))-len(' '.join(p[i:]))));a,b=' '.join(p[:k]),' '.join(p[k:])
    if a.count('*')%2:a+='*';b='*'+b
    return[a.upper(),b.upper()]
# Gancho a la plataforma: va en el cierre de TODOS los videos. Cada guion puede poner el suyo en velas.lux
LUX=dict(reto=['AHORA','*PROBALO VOS*'],boton='Entrá sin registrarte',url='luxcriptos.com/probar')
def plan(g):
    v=dict(g.get('velas') or {})
    if g.get('_tiktok'):v.update(v.get('tiktok') or {})   # velas.tiktok: textos propios para esa red
    seed=zlib.crc32(g['id'].encode())
    esc=[s for s in g['scenes'] if not s.get('end')]
    caps=[]
    for s in esc[1:]:
        m=re.search(r"S\.cap\('(.+?)'\)",s.get('after') or '');c=s.get('cap') or (m and m.group(1))
        if c:caps.append(limpio(c))
    caps=v.get('textos') or caps
    pat=v.get('patron');pat=pat if pat in P.TODOS else P.AUTO[seed%len(P.AUTO)]
    m,u0,es=P.TODOS[pat](seed%9973,v.get('datos') or {})
    if not v.get('patron'):es=[dict(e,ov=[o for o in e['ov'] if o[0]=='ma']) for e in es]   # sin patrón elegido: solo el gráfico, sin carteles de otro tema
    heads=v.get('titulos') or [partir(next((s['hook'] for s in esc if s.get('hook')),g.get('serie','')))]+[partir('*'+(re.findall(r'\*(.+?)\*',c) or [c])[0].strip(' .:,')+'*') for c in caps]
    n=min(len(caps)+1,len(heads))
    if n>len(es):es+=[dict(es[-1],fx=None,ruta=None) for _ in range(n-len(es))]
    S=[];t=0;u=u0
    for i in range(n):
        e=dict(es[i]);cap='' if i==0 else caps[i-1]
        d=3.0 if i==0 else min(4.2,max(2.7,1.35+len(cap)/21))
        e.update(t0=t,t1=t+d,ua=u,head=heads[i],cap=cap);u=e['u'];S.append(e);t+=d
    f=v.get('final') or ['¿QUÉ HARÍAS','*VOS?*'];end=next((s['end'] for s in g['scenes'] if s.get('end')),{})
    # TikTok no permite llevar gente afuera hacia servicios financieros de riesgo: su versión cierra con la pregunta, sin web ni registro
    return dict(tt=bool(g.get('_tiktok')),g=g,v=v,m=m,S=S,fin=t,D=t+4.0,final=f,cta=v.get('cta','Contalo en comentarios'),lux={**LUX,**(v.get('lux') or {})},sub=limpio(end.get('sub','')),seed=seed)

# ---------- dibujo base
ease=lambda x:1-(1-min(max(x,0),1))**3
def back(x):x=min(max(x,0),1)-1;return 1+2.4*x**3+1.4*x*x
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def tw(c,s,f,z):c.select_font_face(f);c.set_font_size(z);return c.text_extents(s)[4]
def text(c,s,x,y,z,f='LuxBold',col=WH,a=1,al=.5,stroke=0,hl=GOLD,on=0):
    pt=s.split('*');x-=sum(tw(c,p,f,z) for p in pt)*al;pos=[]
    for i,p in enumerate(pt):pos.append((x,p,hl if (i+on)%2 else col));x+=tw(c,p,f,z)
    if stroke:
        c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(stroke);c.set_source_rgba(.01,.015,.03,a*.9);c.new_path()
        for x,p,_ in pos:c.move_to(x,y);c.text_path(p)
        c.stroke()
    for x,p,k in pos:c.set_source_rgba(*k,a);c.move_to(x,y);c.show_text(p)
    c.new_path()
def entra(c,s,f,z,ancho):
    while tw(c,s.replace('*',''),f,z)>ancho:z-=2
    return z
def surf():s=C.ImageSurface(C.FORMAT_ARGB32,W,H);return s,C.Context(s)
def arr(s):s.flush();return np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)
def over(d,s):a=arr(s);return cv2.add(cv2.multiply(d,cv2.cvtColor(255-a[:,:,3],cv2.COLOR_GRAY2BGR),scale=1/255.),a[:,:,:3].copy())
def brillo(img,gs,sg=11,k=1.25):
    b=cv2.convertScaleAbs(cv2.GaussianBlur(arr(gs)[::4,::4,:3].copy(),(0,0),sg),alpha=k);return cv2.add(img,cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR))
def fondos():
    y,x=np.mgrid[0:H:4,0:W:4].astype(np.float32);g=np.exp(-(((x-560)/620)**2+((y-900)/720)**2));B={}
    ru=np.random.default_rng(1).uniform(-.8,.8,(H,W,1)).astype(np.float32)
    for k,c in(('n',(34,26,12)),('u',(8,44,34)),('d',(56,10,18))):
        im=np.stack([7+c[2]*g*.75,8+c[1]*g*.75,8+c[0]*g*.75],-1).astype(np.float32);B[k]=np.clip(cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC)+ru,0,255).astype(np.uint8)
    return B
def suave(a,s):
    r=int(3*s);k=np.exp(-.5*(np.arange(-r,r+1)/s)**2);return np.convolve(np.pad(np.array(a,float),r,'edge'),k/k.sum(),'valid')

class Video:
    def __init__(s,p):
        s.p=p;s.S=p['S'];s.V=p['m'].v;s.vol=p['m'].vol;s.N=int(round(p['D']*FPS));s.BG=fondos();s.logo=C.ImageSurface.create_from_png(AQ+'/logo.png')
        s.rsi=any(o[0]=='rsi' for e in s.S for o in e['ov']);s.volg=any(o[0]=='volg' for e in s.S for o in e['ov']);s.Y1=1130 if s.rsi else 1290 if s.volg else 1390
        cl=np.array([v[-1] for v in s.V]);s.ma=np.array([cl[max(0,i-8):i+1].mean() for i in range(len(cl))]);s.cl=cl
        d=np.diff(cl,prepend=cl[0]);s.R=[50.]*len(cl)
        for i in range(8,len(cl)):
            w=d[i-7:i+1];up=w[w>0].sum();dn=-w[w<0].sum();s.R[i]=100*up/(up+dn+1e-6)
        s.R=suave(s.R,.7);s.cam()
    def esc(s,t):return next((e for e in s.S if t<e['t1']),s.S[-1])
    def u(s,t):
        e=s.esc(t);x=(t-e['t0'])/(e['t1']-e['t0'])
        if t>=s.S[-1]['t1']:return min(e['u']+(t-e['t1'])*.25,len(s.V)-1.02)
        if e['ruta']:return float(np.interp(x,*zip(*e['ruta'])))
        x=min(x/.88,1);k=.55*x+.45*(1-(1-x)**2);return e['ua']+(e['u']-e['ua'])*k
    def px(s,u):i=int(u);v=s.V[i];return float(np.interp((u-i)*(len(v)-1),np.arange(len(v)),v))
    def cam(s):
        cx,mi,rg,sp=[],[],[],[]
        for n in range(s.N):
            t=n/FPS;e=s.esc(t);u=s.u(t);z=e['sp'];i=int(u);a=max(0,int(u-660/z));q=[s.V[k] for k in range(a,i)]+[s.V[i][:int((u-i)*59)+1]]
            hi=max(c.max() for c in q);lo=min(c.min() for c in q)
            for o in e['ov']:
                if o[0]=='zona':hi=max(hi,o[2]+3);lo=min(lo,o[1]-3)
                if o[0]=='pos':q3=[x for x in o[2:5] if x];hi=max(hi,max(q3)+4);lo=min(lo,min(q3)-4)
                if o[0]=='linea':hi=max(hi,o[1]+3);lo=min(lo,o[1]-3)
                if o[0]=='rot':hi=max(hi,o[2]+6)
            cx.append(u);mi.append((hi+lo)/2);rg.append(max(34,(hi-lo)*1.2));sp.append(z)
        s.CX=suave(cx,4);s.MI=suave(mi,6);s.RG=suave(rg,6);s.SP=suave(sp,7)
    def tono(s,t):
        im=s.BG['n']
        for k in'ud':
            a=0
            for e in s.S:
                if e['tono']==k:a=max(a,min(1,max(0,(t-e['t0'])/.35))*min(1,max(0,(e['t1']-t)/.2)) if e['t0']<=t<e['t1'] else 0)
            if a>0:im=cv2.addWeighted(im,1-a,s.BG[k],a,0)
        return im
    def cuadro(s,n):
        t=n/FPS;p=s.p;e=s.esc(t);et=t-e['t0'];u=s.u(t);i0=int(u);pr=s.px(u);end=ease((t-p['fin'])/.4);sh=0
        for q in s.S:
            if q['fx']=='golpe' and 0<=t-q['t0']<.7:sh+=20*(1-(t-q['t0'])/.7)**2
        sx,sy=sh*math.sin(n*2.9),sh*math.cos(n*3.7);sp=s.SP[n];Y1=s.Y1
        X=lambda i:655+sx+(i-s.CX[n])*sp
        Y=lambda v:(Y0+Y1)/2+sy-(v-s.MI[n])*(Y1-Y0)/s.RG[n]
        ov=e['ov'];solo=[o[1] for o in ov if o[0]=='solo'];sc,c=surf();gs,gc=surf()
        st=next(k for k in(5,10,20,25,50,100) if s.RG[n]/k<13);v=math.ceil((s.MI[n]-s.RG[n]*.55)/st)*st;c.set_line_width(1.5)
        while v<s.MI[n]+s.RG[n]*.55:
            c.set_source_rgba(1,1,1,.055);c.move_to(0,Y(v));c.line_to(X1,Y(v));c.stroke()
            if abs(Y(v)-Y(pr))>48:text(c,f'{v:,.0f}',X1+18,Y(v)+9,26,'LuxSemi',a=.42,al=0)
            v+=st
        a=ease(et/.35) if e is not s.S[0] else 1
        # debajo de las velas
        for o in ov:
            if o[0]=='bandas':
                for x0,x1,nm,co in o[1]:
                    q0,q1=max(0,X(x0-.5)),min(X1,X(min(x1,u+.5)-.5 if x1>u else x1-.5))
                    if q1>q0:
                        c.rectangle(q0,Y0-40,q1-q0,Y1-Y0+130);c.set_source_rgba(*co,.13);c.fill();z=30
                        if q1-q0>tw(c,nm,'LuxBlack',z)+16:text(c,nm,(q0+q1)/2,Y0-2,z,'LuxBlack',co,stroke=8)
            if o[0]=='zona':
                c.rectangle(0,Y(o[2]),X1*a,Y(o[1])-Y(o[2]));c.set_source_rgba(*o[4],.17+.05*math.sin(t*7));c.fill();c.set_source_rgba(*o[4],.85);c.set_line_width(2.5)
                for z in o[1:3]:c.move_to(0,Y(z));c.line_to(X1*a,Y(z));c.stroke()
            if o[0]=='vert' and X(o[1])>0:
                x=min(X(o[1]),2000);c.set_dash([10,10]);c.set_source_rgba(*GOLD,.8);c.set_line_width(4);c.move_to(x-sp*.5,Y0-30);c.line_to(x-sp*.5,Y1+90);c.stroke();c.set_dash([])
                if x<X1+60:text(c,o[2],min(x-sp*.5,X1-90),Y0-44,32,'LuxBlack',GOLD,stroke=9)
            if o[0]=='pos':
                _,ic,en,sl,tp,l0,l1,l2=o;x=max(0,X(ic-.5));w=(X1-x)*a*ease((u-ic)/.5)
                for lo,co in((sl,DN),(tp,UP)):
                    if lo:y0,y1=sorted((Y(en),Y(lo)));c.rectangle(x,y0,w,y1-y0);c.set_source_rgba(*co,.2);c.fill()
        lim=int(u)
        vh=250 if s.volg else 110
        for i in range(max(0,int(s.CX[n]-680/sp)),i0+1):
            q=s.V[i] if i<i0 else np.r_[s.V[i][:int((u-i)*59)+1],pr];o_,cc,h,l=q[0],q[-1],q.max(),q.min();col=UP if cc>=o_ else DN;x=X(i);bw=sp*.66
            if x>X1+30:continue
            dim=.33 if solo and i not in solo else 1;vv=s.vol[i]*vh*(min(1,.12+(u-i)) if i==i0 else 1)
            c.set_source_rgba(*col,(.6 if s.volg else .2)*dim);c.rectangle(x-bw/2,1480-vv,bw,vv)
            if not s.rsi:c.fill()
            c.new_path()
            for k in((c,gc) if i==i0 or i in solo else(c,)):
                k.set_source_rgba(*col,dim);k.set_line_width(max(2.5,sp*.075));k.move_to(x,Y(h));k.line_to(x,Y(l));k.stroke();yt,yb=Y(max(o_,cc)),Y(min(o_,cc));hh=max(4,yb-yt);rr(k,x-bw/2,yt,bw,hh,min(4,hh/2));k.fill()
        def clamp(x,m=40):return min(max(x,m),X1-m)
        for o in ov:
            k=o[0]
            if k=='ma':
                c.set_line_width(7);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgb(*GOLD);xs=[i for i in range(max(8,int(s.CX[n]-700/sp)),i0)]
                for i in xs:c.line_to(X(i),Y(s.ma[i]))
                f=u-i0;c.line_to(X(u),Y(s.ma[i0-1]*(1-f)+(s.ma[i0-1]*8+pr)/9*f));c.stroke()
            if k=='rsi':
                a0,a1=1190,1480;R=lambda v:a1-(a1-a0)*v/100;c.rectangle(0,a0,X1,a1-a0);c.set_source_rgba(1,1,1,.035);c.fill()
                for v,co in((70,DN),(30,UP)):
                    c.set_dash([9,9]);c.set_line_width(2.5);c.set_source_rgba(*co,.8);c.move_to(0,R(v));c.line_to(X1,R(v));c.stroke();c.set_dash([]);text(c,str(v),X1+18,R(v)+9,30,'LuxBold',co,al=0)
                text(c,'RSI',28,a0+38,30,'LuxBlack',GOLD,al=0);c.set_line_width(6);c.set_source_rgb(*GOLD);c.set_line_join(C.LINE_JOIN_ROUND)
                for i in range(max(0,int(s.CX[n]-700/sp)),i0+1):c.line_to(X(i),R(s.R[i]))
                rv=float(np.interp(u,range(len(s.R)),s.R));c.line_to(X(u),R(rv));c.stroke();c.arc(X(u),R(rv),11,0,7);c.fill()
            if k=='zona':text(c,o[3],28,Y(o[2])-14,27,'LuxBold',o[4],a=a,al=0,stroke=8)
            if k=='linea':c.set_dash([16,8]);c.set_line_width(5);c.set_source_rgba(*o[3],a);c.move_to(0,Y(o[1]));c.line_to(X1*a,Y(o[1]));c.stroke();c.set_dash([]);text(c,o[2],28,Y(o[1])-14,31,'LuxBlack',o[3],a=a,al=0,stroke=9)
            if k=='pos':
                _,ic,en,sl,tp,l0,l1,l2=o
                for v,l,co in((en,l0,WH),(sl,l1,DN),(tp,l2,UP)):
                    if v and u>=ic:c.set_line_width(4);c.set_source_rgba(*co,a);c.move_to(max(0,X(ic-.5)),Y(v));c.line_to(X1,Y(v));c.stroke();text(c,l,28,Y(v)+11,31,'LuxBlack',co,a=a,al=0,stroke=10)
            if k=='zz':
                pts=[q for q in o[1] if q[0]<=u];c.set_line_width(6);c.set_source_rgba(*o[2],.9);c.set_line_join(C.LINE_JOIN_ROUND)
                for i,v,_ in pts:c.line_to(X(i),Y(v))
                c.stroke()
                for i,v,l in pts:
                    if X(i)>50:c.arc(X(i),Y(v),9,0,7);c.set_source_rgb(*WH);c.fill();text(c,l,clamp(X(i),70),Y(v)+(-24 if 'MÁX' in l else 48),30,'LuxBlack',o[2],stroke=9)
            if k=='llave' and X(o[1])>0:
                q=ease((et-.15)/.35);x=X(o[1])+sp*.33+22;ya,yb=Y(max(o[2:4])),Y(min(o[2:4]));c.set_line_width(6);c.set_source_rgb(*WH);c.move_to(x,ya);c.line_to(x+18,ya);c.line_to(x+18,ya+(yb-ya)*q);c.line_to(x,ya+(yb-ya)*q);c.stroke();text(c,o[4],x+34,(ya+yb)/2+13,38,'LuxBlack',a=q,al=0,stroke=10)
            if k=='circ' and u>=o[1]+.35 and X(o[1])>30:
                q=back((et-.2)/.3);c.new_path();c.arc(X(o[1]),Y(o[2]),max(1,(max(34,sp*.6)+4*math.sin(t*8))*max(q,0)),0,7);c.set_source_rgb(*WH);c.set_line_width(6);c.stroke()
            if k=='bot':
                ud,tx,co=[q for q in o[1] if u>=q[0]][-1];nm='BOT AUTOMÁTICO' if p['tt'] else 'BOT DE LUX · AUTOMÁTICO'
                rr(c,60,1384,810,124,28);c.set_source_rgba(.03,.035,.05,.97);c.fill_preserve();c.set_source_rgba(*co,.95);c.set_line_width(4);c.stroke()
                rr(c,86,1412,76,66,18);c.set_source_rgb(*GOLD);c.fill();c.rectangle(121,1398,6,14);c.fill();c.arc(124,1397,7,0,7);c.fill()
                pe=.12 if (t%2.4)<.12 else 1;c.set_source_rgb(.03,.035,.05)
                for ex in(108,140):c.save();c.translate(ex,1438);c.scale(1,pe);c.arc(0,0,8,0,7);c.restore();c.fill()
                rr(c,106,1458,36,7,3);c.fill()
                text(c,nm,186,1432,36,'LuxBlack',GOLD,al=0);text(c,tx,186,1483,38,'LuxBold',WH if tuple(co)==(1,.80,.30) else co,al=0)
                c.arc(836,1420,9,0,7);c.set_source_rgba(*UP,.55+.45*math.sin(t*6));c.fill()
            if k=='ind':
                w=tw(c,o[1],'LuxBold',26)+66;rr(c,60,Y0-34,w,50,25);c.set_source_rgba(.03,.035,.05,.85);c.fill();c.arc(88,Y0-9,8,0,7);c.set_source_rgba(*UP,.55+.45*math.sin(t*5));c.fill();text(c,o[1],110,Y0,26,'LuxBold',al=0)
            if k=='senal' and u>=o[1]+.5 and X(o[1])>-60:
                lg=o[2]=='LONG';co=UP if lg else DN;i=o[1];v=s.V[i] if i<i0 else s.V[i][:int((u-i)*59)+1];y=Y(v.min())+26 if lg else Y(v.max())-26;d=1 if lg else -1;z=max(24,min(40,sp*.62))
                q=back((u-i-.5)/.5);w=tw(c,o[2],'LuxBlack',z)+36;h=z*1.6;c.save();c.translate(X(i),y);c.scale(max(q,.01),max(q,.01))
                c.new_path();c.move_to(0,0);c.line_to(-16,24*d);c.line_to(16,24*d);c.close_path();c.set_source_rgb(*co);c.fill();rr(c,-w/2,22 if lg else -22-h,w,h,12);c.fill();text(c,o[2],0,(22+h*.72) if lg else (-22-h*.28),z,'LuxBlack',(.03,.035,.05));c.restore()
            if k=='rot' and u>=o[1]+.2:
                z=36;w=tw(c,o[3],'LuxBlack',z)+44;x=clamp(X(o[1]),w/2+24);y=max(Y(o[2]),Y0+20);q=back((et-.1)/.3)
                c.save();c.translate(x,y);c.scale(max(q,.01),max(q,.01));rr(c,-w/2,-34,w,62,31);c.set_source_rgb(*o[4]);c.fill();text(c,o[3],0,10,z,'LuxBlack',(.03,.035,.05));c.restore()
            if k=='rvol' and u>=o[1]:
                w=tw(c,o[2],'LuxBlack',34);text(c,o[2],clamp(X(o[1]),w/2+30),1480-s.vol[o[1]]*vh-22,34,'LuxBlack',o[3],a=a,stroke=10)
            if k=='tf':
                q=back(et/.3);c.save();c.translate(130,Y0+60);c.scale(max(q,.01),max(q,.01));rr(c,-95,-62,190,124,28);c.set_source_rgb(*GOLD);c.fill();text(c,o[1],0,26,74 if len(o[1])<3 else 60,'LuxBlack',(.03,.035,.05));c.restore()
            if k=='lista':
                for j,l in enumerate(o[1]):
                    nw=j==len(o[1])-1;q=ease(et/.3) if nw else 1;y=Y0+70+j*118;z=entra(c,l,'LuxBlack',46,640);c.save();c.translate(-60*(1-q),0)
                    rr(c,60,y-52,790,98,24);c.set_source_rgba(.03,.035,.05,.9*q);c.fill_preserve();c.set_source_rgba(*GOLD,(.95 if nw else .3)*q);c.set_line_width(4 if nw else 2);c.stroke()
                    c.arc(112,y-3,28,0,7);c.set_source_rgba(*(GOLD if nw else UP),q);c.fill();text(c,str(j+1),112,y+11,38,'LuxBlack',(.03,.035,.05),a=q);text(c,l,162,y+z*.33,z,'LuxBlack',a=q,al=0);c.restore()
        col=UP if pr>=s.V[i0][0] else DN;c.set_dash([9,9]);c.set_source_rgba(*col,.8);c.set_line_width(2.5);c.move_to(0,Y(pr));c.line_to(X1,Y(pr));c.stroke();c.set_dash([])
        rr(c,X1+4,Y(pr)-40,166,80,10);c.set_source_rgb(*[k*.8 for k in col]);c.fill();lf=0 if u-i0>=.984 else int((1-(u-i0))*900);tm=f'{lf//60:02d}:{lf%60:02d}'
        text(c,f'{pr:,.1f}',X1+87,Y(pr)-3,33,'LuxBold');text(c,tm,X1+87,Y(pr)+29,26,'LuxSemi',a=.9)
        r=16+10*((t*2)%1);c.arc(X(i0),Y(pr),r,0,7);c.set_source_rgba(*col,.5*(1-(t*2)%1));c.set_line_width(4);c.stroke()
        for o in ov:
            if o[0]=='reloj' and et>1.1:
                q=back((et-1.1)/.35);kk=DN if lf<120 else GOLD;c.save();c.translate(260,Y1-150);c.scale(max(q,.01),max(q,.01));rr(c,-175,-85,350,170,26);c.set_source_rgba(.03,.035,.05,.95);c.fill_preserve();c.set_source_rgb(*kk);c.set_line_width(5);c.stroke();text(c,'FALTAN PARA CERRAR',0,-38,24,'LuxBold',a=.8);text(c,tm,0,50,92,'LuxBlack',kk);c.restore()
        img=over(brillo(s.tono(t),gs),sc)
        for q in s.S:
            if q['fx']=='golpe' and 0<=t-q['t0']<.35:
                k=.5*(1-(t-q['t0'])/.35)**2;img=cv2.addWeighted(img,1-k,np.full_like(img,(60,40,255) if q['tono']=='d' else (120,220,60)),k,0)
            if q['fx']=='rebobinar' and 0<=t-q['t0']<1:
                for j in range(5):y=int((t*2300+j*430)%H);h=26+j*9;img[y:y+h]=cv2.convertScaleAbs(np.roll(img[y:y+h],50-j*22,1),alpha=1.35,beta=12)
                img[:,:,2]=np.roll(img[:,:,2],9,1);img[:,:,0]=np.roll(img[:,:,0],-9,1)
        if end>0:
            b=cv2.resize(cv2.GaussianBlur(cv2.resize(img,(W//6,H//6),interpolation=cv2.INTER_AREA),(0,0),5),(W,H));img=cv2.addWeighted(img,1-end,cv2.convertScaleAbs(b,alpha=.42),end,0)
        sc,c=surf()
        if end<1:
            pr0=e is s.S[0];c.push_group();rr(c,60,150,300,56,28);c.set_source_rgba(.03,.035,.05,.8);c.fill_preserve();c.set_source_rgba(*GOLD,.8);c.set_line_width(2);c.stroke();text(c,'LUX CRIPTOS' if pr0 or p['tt'] else 'LUXCRIPTOS.COM',210,188,29 if pr0 or p['tt'] else 26,'LuxBlack',GOLD);text(c,'Gráfico simulado',905,187,25,'LuxSemi',a=.6,al=1)
            hl={'n':GOLD,'u':UP,'d':DN}[e['tono']]
            for j,l in enumerate(e['head']):
                q=1 if pr0 else back((et-j*.09)/.24)
                if not l or(not pr0 and et<j*.09):continue
                z=entra(c,l,'LuxBlack',128,845);c.save();c.translate(60,338+j*126);c.scale(max(q,.01),max(q,.01));text(c,l,0,0,z,'LuxBlack',al=0,stroke=16,hl=hl);c.restore()
            if pr0 and '?' in ''.join(e['head']):   # desafío: cuenta regresiva para que el espectador se juegue una respuesta
                d=e['t1']/3;k=3-int(min(t/d,2.99));f=(t/d)%1;rr(c,60,1510,610,150,75);c.set_source_rgba(.03,.035,.05,.93);c.fill();c.set_line_width(11)
                c.arc(135,1585,54,0,7);c.set_source_rgba(1,1,1,.14);c.stroke();c.arc(135,1585,54,-math.pi/2,-math.pi/2+2*math.pi*(1-f));c.set_source_rgb(*GOLD);c.stroke()
                z=70*(1+.3*(1-ease(f*4)));text(c,str(k),135,1585+z*.36,z,'LuxBlack');text(c,p['v'].get('cuenta','Pensá tu *respuesta*'),222,1600,40 if 'cuenta' not in p['v'] else 36,'LuxBold',al=0)
            if e['cap']:
                L=['']
                for w in e['cap'].split(' '):
                    if tw(c,(L[-1]+' '+w).replace('*',''),'LuxBold',42)>800 and L[-1]:L.append(w)
                    else:L[-1]=(L[-1]+' '+w).strip()
                q=ease(et/.2);mw=max(tw(c,l.replace('*',''),'LuxBold',42) for l in L);y=1540+30*(1-q);rr(c,60,y-22,mw+62,24+56*len(L),22);c.set_source_rgba(.03,.035,.05,.93*q);c.fill();c.rectangle(60,y,7,56*len(L)-20);c.set_source_rgba(*GOLD,q);c.fill();on=0
                for j,l in enumerate(L):text(c,l,90,y+30+j*56,42,'LuxBold',a=q,al=0,on=on);on+=l.count('*')
            x=t/p['fin'];c.rectangle(0,0,W*x,8);c.set_source_rgb(*GOLD);c.fill();c.pop_group_to_source();c.paint_with_alpha(1-end)
        if end>0:
            et=t-p['fin'];cx=W/2;q=back(et/.4);k=300/s.logo.get_width()*max(q,.01);c.save();c.translate(cx,500);c.scale(k,k);c.set_source_surface(s.logo,-s.logo.get_width()/2,-s.logo.get_height()/2);c.paint();c.restore()
            for j,l in enumerate(p['final'] if p['tt'] else p['lux']['reto']):
                if et>.15+j*.1:z=entra(c,l,'LuxBlack',118,900);q=back((et-.15-j*.1)/.3);c.save();c.translate(cx,850+j*130);c.scale(q,q);text(c,l,0,0,z,'LuxBlack',stroke=16);c.restore()
            bt=p['cta'] if p['tt'] else p['lux']['boton']
            if et>.6:z=entra(c,bt,'LuxBlack',54,700);q=back((et-.6)/.35)*(1+.02*math.sin(t*7));w=tw(c,bt,'LuxBlack',z)+110;c.save();c.translate(cx,1130);c.scale(q,q);rr(c,-w/2,-62,w,124,62);c.set_source_rgb(*GOLD);c.fill();text(c,bt,0,19,z,'LuxBlack',(.04,.04,.05));c.restore()
            a=ease((et-.9)/.3)
            if p['tt']:text(c,'Seguinos para aprender más',cx,1285,42,'LuxBold',a=a)
            else:text(c,'*'+p['lux']['url']+'*',cx,1275,58,'LuxBlack',a=a);text(c,re.sub(r'\w',lambda m:m[0].upper(),limpio(' '.join(p['final'])).replace('*','').lower(),count=1).replace('rsi','RSI').replace('fomo','FOMO')+' '+p['cta'],cx,1350,34,'LuxSemi',a=a*.9)
            text(c,'Contenido educativo con gráfico simulado.',cx,1420,27,'LuxSemi',a=a*.65);text(c,'No es asesoramiento financiero. Operar conlleva riesgo.',cx,1460,27,'LuxSemi',a=a*.65)
        return over(img,sc)
    def portada(s,ruta):
        """Portada 1080x1920; lo importante queda en el centro 3:4 que muestra la grilla de Instagram."""
        p=s.p;v=p['v'];L=v.get('portada') or s.S[0]['head'];e=max(s.S,key=lambda e:abs(s.V[int(e['u'])].max()-s.V[max(0,int(e['ua']))].min()));u=v.get('vela',int(e['u']));a=max(0,u-6);q=s.V[a:u+1]
        hi=max(x.max() for x in q);lo=min(x.min() for x in q);lo=min(lo,q[0][-1]-(hi-q[0][-1])*.5) if v.get('caja') else lo;Y=lambda v:1470-(v-lo)/(hi-lo)*680
        up=q[-1][-1]>=q[0][0];col=UP if up else DN;img=cv2.addWeighted(s.BG['u' if up else 'd'],1,s.BG['n'],.5,0);c0,c=surf();gs,gc=surf()
        for k in range(12):c.set_source_rgba(1,1,1,.05);c.set_line_width(2);c.move_to(0,740+k*70);c.line_to(W,740+k*70);c.stroke()
        if v.get('caja'):   # portada con el dibujo de la posición
            en,tp=q[0][-1],hi;sl=en-(tp-en)*.45
            for z0,z1,cc in((tp,en,UP),(en,sl,DN)):c.rectangle(165,Y(z0),W-165,Y(z1)-Y(z0));c.set_source_rgba(*cc,.2);c.fill()
            for z0,cc,l in((tp,UP,''),(en,WH,'ENTRADA'),(sl,DN,'STOP')):
                c.set_source_rgb(*cc);c.set_line_width(5);c.move_to(165,Y(z0));c.line_to(W,Y(z0));c.stroke()
                if l:text(c,l,W-40,Y(z0)+(46 if l=='STOP' else -16),38,'LuxBlack',cc,al=1,stroke=10)
        for i,x in enumerate(q):
            o,k,h,l=x[0],x[-1],x.max(),x.min();cc=UP if k>=o else DN;X=90+i*150
            for g in((c,gc) if i>=len(q)-3 else(c,)):
                g.set_source_rgb(*cc);g.set_line_width(11);g.move_to(X,Y(h));g.line_to(X,Y(l));g.stroke();y0,y1=Y(max(o,k)),Y(min(o,k));hh=max(12,y1-y0);rr(g,X-49,y0,98,hh,6);g.fill()
        img=over(brillo(img,gs,16,1.4),c0);c0,c=surf();text(c,'LUX CRIPTOS',W/2,318,38,'LuxBlack',GOLD,stroke=10);zs=[entra(c,l,'LuxBlack',178,940) if l else 0 for l in L];y=335
        for l,z in zip(L,zs):
            if l:y+=z*.97;text(c,l,W/2,y,z,'LuxBlack',stroke=26,hl=GOLD if '*' in l and not up else (UP if up else DN))
        b=v.get('gancho') or 'Miralo en 20 segundos';z=entra(c,b,'LuxBlack',44,760);w=tw(c,b,'LuxBlack',z)+100;rr(c,W/2-w/2,1530,w,100,50);c.set_source_rgb(*GOLD);c.fill();text(c,b,W/2,1595,z,'LuxBlack',(.04,.04,.05));cv2.imwrite(ruta,over(img,c0),[cv2.IMWRITE_JPEG_QUALITY,93])

def tramo(a):
    g,n0,n1,o=a;v=Video(plan(g));cv2.setNumThreads(1)
    P_=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {o}'.split(),stdin=subprocess.PIPE)
    for n in range(n0,n1):P_.stdin.write(cv2.cvtColor(v.cuadro(n),cv2.COLOR_BGR2RGB).tobytes())
    P_.stdin.close()
    if P_.wait():raise RuntimeError('ffmpeg falló')
def main():
    g=json.load(open(sys.argv[1],encoding='utf8'));hacer(g,sys.argv[2])
    if '--hoja' not in sys.argv or '--tiktok' in sys.argv:hacer(dict(g,_tiktok=True),sys.argv[2]+'/tiktok')
def hacer(g,out):
    os.makedirs(out,exist_ok=True);p=plan(g);v=Video(p);b=f"{out}/{g['id']}"
    if '--hoja' in sys.argv:
        ts=[e['t0']+(e['t1']-e['t0'])*.85 for e in p['S']]+[p['D']-.3];v.portada(b+'.jpg');f=[v.cuadro(int(t*FPS)) for t in ts]+[cv2.imread(b+'.jpg')];cv2.imwrite(b+'_hoja.jpg',np.hstack([cv2.resize(x,(360,640),interpolation=cv2.INTER_AREA) for x in f]));print(g['id'],round(p['D'],1),'s');return
    v.portada(b+'.jpg');k=max(1,os.cpu_count() or 1);lim=np.linspace(0,v.N,k+1).astype(int)
    with tempfile.TemporaryDirectory() as d:
        ar=[(g,int(lim[i]),int(lim[i+1]),f'{d}/{i}.mp4') for i in range(k)]
        with ProcessPoolExecutor(k) as ex:list(ex.map(tramo,ar))
        open(d+'/l.txt','w').write(''.join(f"file '{a[3]}'\n" for a in ar))
        audio.crear(d+'/a.wav',p['D'],[e['t0'] for e in p['S'][1:]],[e['t0'] for e in p['S'] if e['fx']=='golpe'],[(e['t0'],1.0) for e in p['S'] if e['fx']=='rebobinar'],p['fin'],p['seed'],p['S'][0]['t1'] if '?' in ''.join(p['S'][0]['head']) else 0)
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',d+'/l.txt','-i',d+'/a.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-b:a','160k','-movflags','+faststart','-t',f"{v.N/FPS:.3f}",d+'/f.mp4'],check=True)
        subprocess.run(['mv',d+'/f.mp4',b+'.mp4'],check=True)
    q=dict(g.get('post') or {})
    if p['tt'] and p['v'].get('caption'):q['caption']=p['v']['caption']
    if p['tt']:q['caption']='\n\n'.join(x for x in q.get('caption','').split('\n\n') if 'luxcriptos.com' not in x)
    open(b+'.txt','w',encoding='utf8').write('\n'.join([q.get('caption',''),'',' '.join('#'+h.lstrip('#') for h in q.get('hashtags',[])),'','Contenido educativo con gráfico simulado. No es asesoramiento financiero.']).strip()+'\n')
    print(f"✓ Video {b}.mp4 ({v.N/FPS:.1f} s) + portada")
if __name__=='__main__':main()
