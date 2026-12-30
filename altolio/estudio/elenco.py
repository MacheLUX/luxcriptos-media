from motor import *
# personaje: (motor, voz, velocidad, tono Hz, tamaño, entonación, efecto)
V={'monstruo':('sup',7,.82,74,.80,1.2,'monstruo'),'sergia':('sup',9,1.0,300,1.05,1.5,None),'rosaura':('sup',1,.95,232,1.02,1.7,None),'huevito':('sup',3,.95,430,1.42,1.2,None),
'joel':('sup',8,1.08,300,1.30,1.25,None),'camilo':('sup',5,1.12,345,1.40,1.35,None),'abiel':('sup',9,1.12,262,1.27,1.1,None),
'mia':('sup',1,1.06,318,1.20,1.3,None),'uma':('sup',4,1.0,258,1.12,.95,None),'brisa':('sup',3,1.15,262,1.07,1.35,None),'pifi':('sup',2,1.12,240,1.05,1.25,None),
'alicia':('es_AR-daniela-high',0,1.02,205,.97,1.3,None),'belen':('sup',0,1.05,212,1.0,1.2,None),
'ale':('sup',7,1.05,142,1.06,1.1,None),'mache':('sup',6,1.08,124,1.0,1.25,None),'sergy':('sup',9,.98,108,.97,1.2,None),'oscar':('sup',5,.92,98,.90,1.1,None),
'claudio':('sup',7,.98,150,1.08,1.3,'gallo'),'laisa':('sup',3,1.32,380,1.30,1.45,None),
'pepe':('sup',6,1.1,330,1.32,1.2,'loro'),'lulu':('sup',2,1.15,430,1.36,1.4,'loro'),'morita':('sup',4,.85,280,1.25,.9,'loro'),'zapi':('sup',7,1.2,250,1.30,1.3,None),'caracol':('sup',5,.72,125,.95,1.0,None)}
def efecto(x,r,e):
    t=np.arange(len(x))/r
    if e=='gallo':
        g=.62+.38*np.sign(np.sin(2*np.pi*38*t+1.5*np.sin(2*np.pi*3*t)));g=sosfilt(butter(1,240,fs=r,output='sos'),g);y=np.tanh(x/np.abs(x).max()*3.2)*g;return sosfilt(butter(2,[170,5200],'band',fs=r,output='sos'),y)
    if e=='monstruo':
        y=np.tanh(2.2*x/np.abs(x).max()*(.75+.25*np.sin(2*np.pi*27*t)));return sosfilt(butter(2,[60,3600],'band',fs=r,output='sos'),y)
    if e=='loro':
        y=x/np.abs(x).max();y=np.tanh(2.4*y*(.7+.3*np.sin(2*np.pi*62*t)));return sosfilt(butter(2,[520,5600],'band',fs=r,output='sos'),y)
    return x
def voz(q,txt,vel=1,tono=1,exp=1):
    n,s,v,f0,fo,ex,ef=V[q];x,r=crudo(n,s,txt,v*vel);x=cambia(x,r,f0*tono,fo,ex*exp);return limpia(efecto(x,r,ef),r),r
