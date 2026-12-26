"""Jueves 31 (respaldo si el dueño no graba): «Propósitos 2027 de un trader». Lista escrita a mano que se arruina sola. Sin voz ni publicidad."""
import sys
from kit import *
from mar import PA,PG,garabato,circ,TI,RO,AZ,MK
D=15.2;IT=[(.7,'Respetar el stop','(casi siempre)'),(3.6,'No operar a las 3 AM','salvo hoy'),(6.2,'No operar con bronca','¿y si recupero?'),(8.8,'Descansar en las fiestas','cripto no cierra')]
Y0=560;PASO=205;PZ=80
def escribir(c,s,x,y,z,q,col,al=0):   # aparece de izquierda a derecha, como escrito
    w=ancho(c,s,MK,z);x-=w*al;c.save();c.rectangle(x-20,y-z*1.3,(w+40)*cl(q),z*1.9);c.clip();txt(c,s,x,y,z,MK,col,1,al=0);c.restore();return x,w
def cuadro(t):
    s,c=lienzo();bo=int(t*8);c.set_line_width(2);c.set_source_rgba(.3,.45,.75,.20)
    for i in range(9,27):c.move_to(0,i*68.3+14);c.line_to(W,i*68.3+14);c.stroke()
    c.set_source_rgba(.85,.2,.25,.35);c.move_to(120,0);c.line_to(120,H);c.stroke()
    escribir(c,'Propósitos 2027',540,320,112,1,TI,.5);escribir(c,'de un trader',540,428,74,1,AZ,.5);garabato(c,[(170,350),(910,344)],8,RO,1,2+bo%3,3)
    for n,(a,l,r) in enumerate(IT):
        y=Y0+70+n*PASO
        if t<a-.05:continue
        z=PZ
        while ancho(c,l,MK,z)>715:z-=2
        garabato(c,[(148,y-52),(202,y-54),(204,y),(150,y+2),(148,y-54)],6,TI,1,60+n+bo%3,2,cl((t-a+.05)/.2));_,w=escribir(c,l,230,y,z,(t-a)/.75,TI)
        q=cl((t-a-1.25)/.28)
        if q>0:garabato(c,[(222,y-22),(230+w*.5,y-32),(236+w,y-20)],10,RO,.92,80+n+bo%3,3,q);golpe(c,r,985,y+82,62,t-a-1.55,RO,f=MK,al=1)
    if t>11.5:q=t-11.5;c.set_source_rgba(.95,.93,.88,.94*cl(q/.25));c.rectangle(-60,-60,W+120,H+120);c.fill();golpe(c,'¿Cuál vas a romper',540,860,104,q-.15,TI,f=MK);golpe(c,'*primero?*',540,1030,170,q-.45,TI,hl=RO,f=MK)
    im=sobre(PA,s)
    a=.010*math.sin(t*.8);k=1.03+.035*sm(t/11);k=k-.045*sm((t-11.4)/.4);g=max([math.exp(-(t-x-1.55)*11)*7 for x,_,_ in IT if t>x+1.55]+[0])
    M=cv2.getRotationMatrix2D((540,900),math.degrees(a)-.8,k);M[0,2]+=g*math.sin(t*90);M[1,2]+=g*math.cos(t*80);im=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    s,c=lienzo();txt(c,'LUX *CRIPTOS*',540,168,26,'LuxBlack',TI,.65,hl=RO);return cv2.multiply(sobre(im,s),PG,scale=1/255.)
def sonido():
    s=Son(D,12);s.ritmo(0,11.3,104,55,.5,(2,3,4,6));s.lapiz(.05,.4,.4)
    for a,_,_ in IT:s.lapiz(a,.75,.5);s.lapiz(a+1.25,.25,.6);s.hit(a+1.55,.8,85)
    s.boom(11.5,.6);s.pop(11.65,600,.4);s.pop(11.95,800,.5);s.colchon(11.3,D,(55,69.3,82.4),.12);return s
if __name__=='__main__':
    if 'hoja' in sys.argv:hoja(cuadro,[0,.4,1.5,2.4,3.0,5.4,8.0,9.4,10.8,11.9,12.6,15],'jue.png')
    else:armar(cuadro,D,sonido(),'/tmp/r/sem1/sal/2026-12-31-propositos-2027.mp4',5.4)
