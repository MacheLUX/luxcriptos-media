"""Lunes 28: «Yo hablando con mi plan de trading». Humor en formato chat, sin voz ni cierre publicitario."""
import sys;from kit import *;from PIL import Image,ImageDraw,ImageFont
Q=[  # quien, texto, segundo en que aparece, precio despues
 ('p','Stop en 48.000.\nEse no se toca.',0,48620),('y','Obvio 😎',1.0,48410),('y','Lo bajo un poquito,\npor las dudas',3.0,47930),('p','Dijimos que no.',4.6,47640),
 ('y','Es una mecha nomás',6.1,46900),('p','Es la séptima mecha.',7.7,46210),('y','Ahora soy inversor\na largo plazo 🧘',9.9,45100),('s','Mi plan salió del chat',12.0,44880)]
D=15.0;EM={}
def emoji(ch):
    if ch not in EM:
        f=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109);im=Image.new('RGBA',(136,128));ImageDraw.Draw(im).text((0,0),ch,font=f,embedded_color=True);a=np.array(im)[:,:,[2,1,0,3]].astype(np.uint16);a[:,:,:3]=a[:,:,:3]*a[:,:,3:]//255
        s=C.ImageSurface(C.FORMAT_ARGB32,136,128);np.frombuffer(s.get_data(),np.uint8).reshape(128,-1,4)[:,:136]=a.astype(np.uint8);s.mark_dirty();EM[ch]=s
    return EM[ch]
Z=54;FU='Inter Medium';es=lambda ch:ord(ch)>0x2600
def medir(c,l):return sum(66 if es(k) else 0 for k in l)+ancho(c,''.join(k for k in l if not es(k)),FU,Z)
def linea(c,l,x,y,col):
    t=''.join(k for k in l if not es(k));fnt(c,FU,Z);c.set_source_rgba(*col);c.move_to(x,y);c.show_text(t);x+=c.text_extents(t)[4]
    for k in l:
        if es(k):c.save();c.translate(x,y-50);c.scale(60/136,60/136);c.set_source_surface(emoji(k));c.paint();c.restore();x+=66
_,cc=lienzo();B=[]
for w,t,a,p in Q:
    L=t.split('\n');h=(len(L)*70+46) if w!='s' else 70;B.append((w,L,a,max(medir(cc,l) for l in L)+76,h))
rg=np.random.default_rng(3);PR=[];v=0
KP=[(-3,48900)]+[(a+.55,p) for _,_,a,p in Q]+[(D,44760)]
def precio(t):return float(np.interp(t,[k[0] for k in KP],[k[1] for k in KP]))+55*math.sin(t*7.3)+38*math.sin(t*17.1+1)+24*math.sin(t*31)
y_,x_=np.mgrid[0:H:4,0:W:4].astype(np.float32);g=np.exp(-(((x_-900)/700)**2+((y_-300)/800)**2));g2=np.exp(-(((x_-100)/600)**2+((y_-1500)/700)**2))
BG=np.clip(cv2.resize(np.stack([26+52*g+16*g2,16+24*g+6*g2,11+10*g+8*g2],-1),(W,H),interpolation=cv2.INTER_CUBIC)+rg.uniform(-1,1,(H,W,1)),0,255).astype(np.uint8)
def cuadro(t):
    s,c=lienzo();z,b=lienzo()
    # tarjeta del precio en vivo
    p=precio(t);cae=p<48000;R.rr(c,60,430,960,250,44);c.set_source_rgba(.05,.07,.12,.82);c.fill_preserve();c.set_source_rgba(1,1,1,.09);c.set_line_width(2);c.stroke()
    ts=np.linspace(t-3,t,90);v=[precio(q) for q in ts];hi,lo=max(v+[48080]),min(v+[47900]);yy=lambda q:655-(q-lo)/(hi-lo+1)*190;xx=lambda i:400+i*6.4
    c.set_dash([10,10]);c.set_source_rgba(*GO,.8);c.set_line_width(3);c.move_to(400,yy(48000));c.line_to(985,yy(48000));c.stroke();c.set_dash([]);txt(c,'stop',410,yy(48000)-12 if yy(48000)>500 else yy(48000)+34,28,'Inter SemiBold',GO,.95,al=0)
    col=DN if cae else UP
    for k,w,a in((c,6,1),(b,12,.6)):
        k.set_source_rgba(*col,a);k.set_line_width(w);k.set_line_join(C.LINE_JOIN_ROUND);k.move_to(xx(0),yy(v[0]));[k.line_to(xx(i),yy(q)) for i,q in enumerate(v)];k.stroke();k.arc(xx(89),yy(v[-1]),10+3*math.sin(t*12),0,7);k.fill()
    txt(c,'Bitcoin · ejemplo',104,506,30,'Inter Medium',WH,.55,al=0);txt(c,f'{p:,.0f}'.replace(',','.'),104,592,74,'Inter ExtraBold',col,1,al=0,maxw=270);txt(c,'▼ cayendo' if cae else 'ahora',104,644,30,'Inter SemiBold',col,.95,al=0)
    # burbujas: las viejas suben
    LIM=1480;vis=[(k,m) for k,m in enumerate(B) if t>=m[2]];y=0;Y=[]
    for k,m in vis:e=out((t-m[2])/.28) if m[2]>0 else 1;Y.append((y,e));y+=(m[4]+24)*e
    base=760+min(0,LIM-760-y)
    c.save();c.rectangle(0,700,W,900);c.clip()
    for (k,(w,L,a,an,h)),(yo,e) in zip(vis,Y):
        y0=base+yo;f=back((t-a)/.3) if a>0 else 1;al=cl((y0-690)/70)
        if w=='s':
            ww=an+40;c.save();c.translate(540,y0+44);c.scale(max(f,.01),max(f,.01));R.rr(c,-ww/2,-38,ww,76,38);c.set_source_rgba(*DN,.20);c.fill();txt(c,L[0],0,16,44,'Inter SemiBold',(1,.62,.62),1);c.restore();continue
        me=w=='y';x0=W-60-an if me else 60;c.save();ax=x0+an if me else x0;c.translate(ax,y0+h);c.scale(max(f,.01),max(f,.01));c.translate(-ax,-y0-h);R.rr(c,x0,y0,an,h,40)
        c.set_source_rgba(*((.16,.40,.98) if me else (.16,.19,.27)),al);c.fill()
        for i,l in enumerate(L):linea(c,l,x0+38,y0+76+i*70,(1,1,1,al))
        c.restore()
    # escribiendo...
    nx=next((m for m in B if m[2]>t),None)
    if nx and nx[0]!='s' and nx[2]-t<.8 and nx[2]>1.2:
        y0=base+y;me=nx[0]=='y';x0=W-60-150 if me else 60;R.rr(c,x0,y0,150,84,40);c.set_source_rgba(*((.16,.40,.98) if me else (.16,.19,.27)),.9);c.fill()
        for i in range(3):c.arc(x0+45+i*30,y0+42-7*max(0,math.sin(t*13-i*.9)),8,0,7);c.set_source_rgba(1,1,1,.85);c.fill()
    c.restore()
    txt(c,'Yo hablando con',540,250,72,'LuxBlack',WH,1);txt(c,'mi plan de trading',540,340,84,'LuxBlack',GO,1)
    txt(c,'LUX *CRIPTOS*',540,168,26,'LuxBlack',WH,.6)
    if t>13.0:q=back((t-13.0)/.35);c.save();c.translate(540,1575);c.scale(max(q,.01),max(q,.01));txt(c,'¿A qué amigo le pasa esto?',0,0,58,'LuxBlack',WH,1,sombra=.6);c.restore()
    im=halo(BG,z,14,1.2);im=sobre(im,s);z_=1+.012*sum(math.exp(-(t-a)*9) for _,_,a,_ in Q if t>=a>0)+.018*sm(t/D);im=cv2.warpAffine(im,np.float32([[z_,0,540*(1-z_)],[0,z_,960*(1-z_)]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
    return im
def sonido():
    s=Son(D,4);s.pop(.02,520,.5);s.ritmo(.0,9.4,92,49,.42,(2,2.4,3,2.4));s.colchon(9.6,D,(49,58.3,73.4),.12)
    for w,L,a,_,_ in B[1:]:
        if w=='s':s.boom(a,.7);s.ding(a+.05,220,.25)
        else:
            s.pop(a,760 if w=='y' else 520,.55)
            for k in np.arange(a-.75,a-.08,.11):s.tick(k,.10,1700)
    s.hit(4.0-.45,.0);s.sube(9.9,.9,.25);s.pop(13.0,900,.4);return s
if __name__=='__main__':
    if 'hoja' in sys.argv:hoja(cuadro,[0,.6,1.3,2.7,3.4,5.0,6.5,8.1,9.6,10.4,12.4,14.2],'lun.png')
    else:armar(cuadro,D,sonido(),'/tmp/r/sem1/sal/2026-12-28-yo-y-mi-plan.mp4',.4)
