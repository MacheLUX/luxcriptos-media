"""Mercados simulados: cada patrón arma sus velas (tick a tick) y dice qué se ve en cada escena.
Una escena = dict(u=vela hasta la que avanza, sp=zoom, tono n|u|d, ov=[dibujos], fx=golpe|rebobinar, ruta=[(rel,u)])"""
import numpy as np
ZG=(1,.80,.30);UP=(.06,.80,.60);DN=(1,.25,.32);AZ=(.35,.65,1)

class Mercado:
    def __init__(s,seed,pts,ruido=2.4,mecha=4.5,fijas={},vol=None):
        r=s.r=np.random.default_rng(seed);n=pts[-1][0]+3
        cl=np.interp(np.arange(n),*zip(*pts))+r.normal(0,ruido,n)
        for i,v in pts:cl[i]=v
        s.v=[];o=cl[0]-3
        for i in range(n):
            if i in fijas:
                wp=fijas[i];wp=[(0,o)]+wp;c=wp[-1][1];h=max(v for _,v in wp);l=min(v for _,v in wp);s.v.append(s.ticks(o,c,h,l,wp,.011))
            else:
                c=cl[i];h=max(o,c)+r.uniform(.15,1)*mecha;l=min(o,c)-r.uniform(.15,1)*mecha
                a,b=sorted(r.uniform(.18,.8,2));s.v.append(s.ticks(o,c,h,l,[(0,o),(a,l if c>=o else h),(b,h if c>=o else l),(1,c)],.035))
            o=c
        cuerpo=np.array([abs(p[-1]-p[0]) for p in s.v]);s.vol=np.clip(.22+cuerpo/(cuerpo.max()+1e-6)*.6+r.uniform(0,.18,n),0,1)
        for i,x in (vol or {}).items():s.vol[i]=x
    def ticks(s,o,c,h,l,wp,k,n=60):
        x=np.linspace(0,1,n);y=np.interp(x,*zip(*wp));b=np.cumsum(s.r.normal(0,1,n));b-=x*b[-1]
        y=np.clip(y+b*(h-l)*k,l,h);y[0]=o;y[-1]=c;return y
def E(u,sp=52,tono='n',ov=(),fx=None,ruta=None):return dict(u=u,sp=sp,tono=tono,ov=list(ov),fx=fx,ruta=ruta)
Z=lambda a,b,t,c=ZG:('zona',a,b,t,c)

def vela(s,g):
    m=Mercado(s,[(0,2405),(8,2432),(15,2414),(20,2428),(21,2446),(22,2447),(25,2424),(30,2404),(36,2418)],2,4,
      {21:[(.2,2416),(.6,2452),(.75,2455),(1,2446)],22:[(.45,2480),(.55,2478),(1,2447)]})
    return m,20.0,[E(21.7,92),E(21.985,118,'n',[('llave',21,2428,2446,'CUERPO')]),E(21.985,118,'n',[('llave',21,2446,2455,'MECHA'),('llave',21,2416,2428,'MECHA')]),
      E(22.985,104,'d',[('circ',22,2466),('rot',22,2486,'RECHAZO',DN)],'golpe'),E(31,46,'d')]
def tendencia(s,g):
    m=Mercado(s,[(0,2380),(8,2405),(12,2432),(15,2418),(20,2455),(23,2440),(28,2480),(31,2462),(34,2472),(39,2434),(42,2448),(47,2412),(50,2428),(53,2413),(56,2429),(59,2414),(64,2452),(67,2441),(72,2478)],1.3,3)
    return m,20.,[E(24.5),E(29,50,'u',[('zz',[(12,2435,'MÁX'),(15,2415,'MÍN'),(20,2458,'MÁX +'),(23,2437,'MÍN +'),(28,2483,'MÁX +')],UP)]),
      E(48,44,'d',[('zz',[(34,2475,'MÁX'),(39,2431,'MÍN'),(42,2451,'MÁX −'),(47,2409,'MÍN −')],DN)],'golpe'),E(60,48,'n',[Z(2428,2434,'TECHO'),Z(2408,2414,'PISO',AZ)]),E(73.5,46,'u')]
def rango(s,g):
    m=Mercado(s,[(0,2440),(6,2404),(11,2456),(16,2405),(21,2457),(26,2404),(31,2456),(36,2405),(41,2455),(45,2430),(48,2404),(52,2440)],2,3.5)
    P=Z(2396,2403,'SOPORTE',AZ);T=Z(2458,2465,'RESISTENCIA')
    return m,16.,[E(22),E(27.5,52,'u',[P,('circ',26,2402)]),E(32.5,52,'d',[T,('circ',31,2459)]),E(38,50,'n',[P,T]),E(49,40,'n',[P,T,('circ',36,2402),('circ',41,2458),('circ',48,2402)])]
def lateral(s,g):
    m,_,e=rango(s,g);P=Z(2396,2403,'PISO',AZ);T=Z(2458,2465,'TECHO')
    m=Mercado(s,[(0,2440),(6,2404),(11,2456),(16,2405),(21,2457),(26,2404),(31,2456),(36,2405),(41,2455),(43,2468),(46,2482),(48,2476),(50,2490),(54,2502)],2,3.5)
    return m,16.,[E(22),E(27.5,48,'n',[P,T]),E(33,48,'d',[P,T],'golpe'),E(41.9,42,'n',[P,T]),E(50,46,'u',[P,T],'golpe')]
def posicion(s,g):
    """g: resultado stop|nada, etiquetas"""
    stop=g.get('stop','STOP LOSS');obj=g.get('objetivo','OBJETIVO');liq=g.get('liquidacion');par=g.get('parcial')
    fin=[(26,2452),(28,2444),(30,2434),(32,2424),(34,2414),(38,2404)] if g.get('sale')=='stop' else [(26,2450),(28,2436),(30,2452),(32,2447),(34,2461),(38,2456)]
    if par:fin=[(25,2450),(26,2457),(29,2446),(32,2451),(34,2462),(38,2458)]
    m=Mercado(s,[(0,2400),(8,2446),(14,2424),(20,2436),(23,2440)]+fin,1.7,3)
    b=('pos',24,2440,2425,2470,'ENTRADA',stop,obj)
    ex=[]
    if liq:ex.append(('linea',2415,liq,DN))
    if par:ex.append(('linea',2455,par,UP))
    if par:
        q=('pos',24,2440,None,2470,'STOP EN LA ENTRADA',stop,obj);return m,20.,[E(24.2,56),E(27.5,64,'u',[b]+ex,'golpe'),E(29.5,62,'n',[q]+ex),E(32.9,58,'n',[q]+ex),E(36,52,'n',[b]+ex)]
    b0=('pos',24,2440,2425,None,'ENTRADA',stop,obj);d=g.get('sale')=='stop'
    return m,20.,[E(24.2,56),E(26.5,66,'n',[b0]),E(29.5,64,'n',[b]+ex[:1]),E(32.9,60,'d' if d else 'n',[b]+ex,'golpe' if d else None),E(36,54,'n',[b]+ex)]
def volumen(s,g):
    m=Mercado(s,[(0,2410),(8,2446),(14,2425),(20,2444),(22,2446),(24,2470),(26,2476),(29,2462),(33,2450),(36,2456),(37,2463),(39,2447),(44,2430)],1.8,3,vol={i:.3 for i in range(15,23)}|{23:.9,24:1,25:.8,36:.16,37:.12,38:.2})
    return m,20.,[E(22.5,54,'n',[('volg',)]),E(23.5,60,'n',[('volg',)]),E(26,62,'u',[('volg',),('rvol',24,'VOLUMEN ALTO',UP)],'golpe'),E(38,56,'d',[('volg',),('rvol',37,'VOLUMEN BAJO',DN)]),E(44,48,'n',[('volg',)])]
def sesiones(s,g):
    n=g.get('nombres',['ASIA','LONDRES','NUEVA YORK'])
    m=Mercado(s,[(0,2430),(8,2436),(14,2431),(20,2434),(26,2430),(29,2446),(32,2440),(36,2458),(38,2482),(40,2466),(43,2492),(46,2478),(50,2486)],1.6,3.2,vol={i:.16+.03*(i%3) for i in range(26,36)} if g.get('nombres') else None)
    b=('bandas',[(14,26,n[0],AZ),(26,36,n[1],ZG),(36,50,n[2],DN)])
    return m,18.,[E(21),E(26,46,'n',[b]),E(36,46,'n',[b]),E(44,44,'u',[b],'golpe'),E(49.5,36,'n',[b])]
def fomo(s,g):
    m=Mercado(s,[(0,2404),(10,2412),(18,2408),(22,2414),(23,2458),(24,2466),(25,2455),(27,2436),(29,2440),(31,2418),(34,2410),(39,2424),(44,2418)],1.8,3,{23:[(.3,2425),(.6,2446),(1,2458)]})
    return m,19.,[E(22.98,60,'u'),E(24.4,72,'u',[('rot',24,2480,g.get('arriba','¿ENTRO YA?'),ZG)],'golpe'),E(31.5,52,'d',[('rot',24,2480,g.get('abajo','TARDE'),DN)],'golpe'),E(35,48),E(43,42)]
def caida(s,g):
    m=Mercado(s,[(0,2470),(8,2480),(16,2468),(21,2474),(23,2440),(25,2434),(27,2446),(29,2424),(31,2430),(33,2408),(37,2414),(44,2420),(50,2424)],1.6,3)
    return m,19.,[E(23.5,58,'d',(),'golpe'),E(26,56,'d'),E(33.5,50,'d',(),'golpe'),E(38,46),E(48,40)]
def medias(s,g):
    m=Mercado(s,[(0,2470),(9,2432),(16,2404),(22,2416),(30,2456),(38,2486),(42,2480),(47,2442),(52,2420),(58,2436)],3,4)
    return m,18.,[E(24,48,'n',[('ma',)]),E(31,48,'n',[('ma',)]),E(39,44,'u',[('ma',)]),E(48,44,'d',[('ma',),('rot',42,2500,'EL PRECIO GIRA ANTES',ZG)],'golpe'),E(56,38,'n',[('ma',)])]
def rsi(s,g):
    m=Mercado(s,[(0,2430),(7,2442),(14,2420),(20,2432),(28,2482),(31,2478),(37,2434),(42,2408),(45,2414),(56,2492),(60,2498)],6,3.4)
    return m,18.,[E(22,50,'n',[('rsi',)]),E(27,50,'n',[('rsi',)]),E(42.5,42,'n',[('rsi',)]),E(57,42,'u',[('rsi',)],'golpe'),E(60,40,'n',[('rsi',)])]
def trampa(s,g):
    m=Mercado(s,[(0,2405),(8,2425),(14,2447),(19,2422),(25,2448),(31,2426),(37,2436),(40,2445),(42,2449),(43,2446.5),(44,2432),(45,2435),(46,2416),(47,2404),(48,2408),(49,2391),(52,2380)],2,3.2,
      {43:[(.12,2447),(.3,2459),(.38,2457),(.55,2474),(.62,2473),(.72,2463),(.78,2465),(.92,2445),(1,2446.5)]})
    z=Z(2450,2456,'RESISTENCIA')
    return m,39.,[E(43.02,50,'n',[z]),E(43.95,68,'d',[z],'golpe',[(0,43.02),(.42,43.6),(.6,43.62),(.85,43.95),(1,43.95)]),E(49.9,50,'d',[z]),E(43.985,110,'n',[z,('reloj',43),('solo',43)],'rebobinar',[(0,49.9),(.26,43.6),(.55,43.6),(.95,43.985),(1,43.985)]),
      E(43.985,114,'d',[z,('solo',43),('llave',43,2450,2474,'MECHA'),('circ',43,2447)])]
def pullback(s,g):
    m=Mercado(s,[(0,2390),(10,2425),(15,2415),(24,2456),(27,2446),(29,2440),(33,2466),(36,2484),(39,2474),(41,2466),(43,2438),(46,2420),(48,2424)],1.5,3)
    z=Z(2428,2436,'ZONA CLAVE',AZ)
    return m,18.,[E(24.5),E(29.9,60,'n',[('rot',27,2470,'RETROCESO',ZG)]),E(37,54,'u',[z]),E(41.5,54,'n',[z,('rot',39,2494,'PULLBACK',ZG)]),E(47,50,'d',[z,('rot',44,2462,'YA NO',DN)],'golpe')]
def noticias(s,g):
    m=Mercado(s,[(0,2436),(10,2440),(18,2437),(25,2441),(26,2478),(27,2424),(28,2466),(29,2452),(30,2420),(33,2408),(38,2430),(44,2426)],1.2,3)
    v=('vert',26,'NOTICIA')
    return m,19.,[E(25.6,56,'n',[v]),E(27.95,64,'d',[v],'golpe'),E(33,54,'d',[v],'golpe'),E(38,46,'n',[v]),E(43,42,'n',[v])]
def lista(s,g):
    m=Mercado(s,[(0,2400),(8,2430),(14,2416),(22,2452),(27,2436),(34,2470),(39,2450),(45,2480),(49,2466),(56,2494)],2.2,3.6);it=g['items']
    return m,18.,[E(24)]+[E(24+8*k,50 if k%2 else 44,'n',[('lista',it[:min(k,len(it))])]) for k in range(1,5)]
def zoom(s,g):
    m=Mercado(s,[(0,2330),(8,2362),(13,2348),(22,2392),(28,2376),(36,2420),(42,2402),(50,2440),(54,2430),(58,2446),(62,2440)],2.6,5)
    z=Z(2398,2406,'ZONA CLAVE',AZ)
    return m,48.,[E(51,26),E(53,21,'u',[('tf','1D')]),E(56,44,'n',[('tf','4H'),z]),E(59.5,96,'n',[('tf','15M')]),E(61.5,30,'n',[z])]
def ordenes(s,g):
    m=Mercado(s,[(0,2460),(8,2440),(15,2466),(22,2456),(25,2462),(29,2448),(31,2438),(35,2456),(41,2476),(46,2470)],1.6,3)
    L=('linea',2436,'LIMIT: ESPERA ACÁ',ZG)
    return m,19.,[E(23),E(25,64,'n',[('rot',24,2480,'A MERCADO: YA',UP)],'golpe'),E(31.9,56,'n',[L]),E(38,50,'n',[('linea',2424,'NO LLEGÓ',DN)]),E(45,44)]
def senales(s,g):
    """Indicador de ejemplo que marca LONG y SHORT; la segunda marca falla a propósito (ningún indicador acierta siempre)."""
    m=Mercado(s,[(0,2392),(7,2424),(12,2410),(18,2440),(24,2424),(25,2432),(30,2456),(32,2450),(36,2480),(38,2468),(41,2461),(44,2480),(47,2478),(51,2506),(54,2494),(60,2520)],1.5,3)
    L=('senal',25,'LONG');S=('senal',38,'SHORT');M=('ma',);C=('ind',g.get('nombre','INDICADOR LUX')+' · EJEMPLO')
    return m,19.,[E(24.95,62,'n',[C,M]),E(35.5,46,'u',[C,M,L],'golpe'),E(40.9,60,'d',[C,M,S]),E(50.5,40,'d',[C,M,S],'golpe'),
      E(41.9,34,'u',[C,S,('zz',[(24,2421,'MÍN'),(36,2483,''),(41,2458,'MÍN MÁS ALTO')],UP)],'rebobinar',[(0,50.5),(.26,38.9),(.55,41.9),(1,41.9)]),E(57,34,'n',[C,M,S])]
def bot(s,g):
    """Un bot automático abre LONG y SHORT con entrada, stop y objetivo. La primera llega al objetivo y la segunda toca el stop."""
    m=Mercado(s,[(0,2392),(7,2424),(12,2410),(18,2440),(24,2424),(25,2432),(30,2456),(32,2450),(36,2480),(38,2468),(41,2461),(44,2478),(46,2474),(51,2506),(54,2494),(60,2520)],1.5,3)
    def cruce(i0,f):
        for i in range(i0,len(m.v)):
            for k,x in enumerate(m.v[i]):
                if f(x):return i+k/59
    a,b=25,38;ea,eb=float(m.v[a][30]),float(m.v[b][30]);t1=cruce(a+1,lambda x:x>=ea+30);t2=cruce(b+1,lambda x:x>=eb+16)
    L=('senal',a,'LONG');S=('senal',b,'SHORT');M=('ma',);C=('ind','INDICADOR LUX CRIPTOS · EJEMPLO')
    PL=('pos',a+.5,ea,ea-15,ea+30,'ENTRADA','STOP','OBJETIVO');PS=('pos',b+.5,eb,eb+16,eb-32,'ENTRADA','STOP','OBJETIVO')
    B=lambda *e:('bot',e)
    return m,19.,[E(24.95,62,'n',[C,M,B((0,'Analizando el gráfico...',ZG))]),
      E(max(35.5,t1+1),42,'u',[C,M,PL,L,B((0,'Analizando el gráfico...',ZG),(a+.5,'LONG abierto · riesgo 1%',UP),(t1,'Cerró en el objetivo',UP))],'golpe'),
      E(41.9,50,'d',[C,M,PS,S,B((0,'Analizando el gráfico...',ZG),(b+.5,'SHORT abierto · riesgo 1%',DN))]),
      E(max(48.5,t2+1.2),40,'d',[C,M,PS,S,B((0,'SHORT abierto · riesgo 1%',DN),(t2,'Cerró en el stop',DN))],'golpe'),
      E(41.9,50,'n',[C,M,PS,S,B((0,'Rebobinando...',ZG),(38.6,'Stop puesto desde el inicio',UP))],'rebobinar',[(0,max(48.5,t2+1.2)),(.26,37.6),(.6,41.9),(1,41.9)]),
      E(57,34,'u',[C,M,B((0,'Analizando el gráfico...',ZG))])]
def objetivos(s,g):
    m=Mercado(s,[(0,2430),(7,2476),(14,2430),(20,2436),(23,2440),(27,2454),(29,2447),(33,2466),(36,2458),(40,2463)],1.6,3)
    z=Z(2472,2479,'PRÓXIMA ZONA');b=('pos',24,2440,2425,2471,'ENTRADA','STOP LOSS','OBJETIVO');c=('pos',24,2440,2425,2448,'ENTRADA','STOP LOSS','MUY CERCA')
    return m,20.,[E(24.2,46,'n',[z]),E(27.5,48,'n',[z,b]),E(29.5,56,'d',[c]),E(34,50,'n',[z,b]),E(39,46,'n',[z,b])]
TODOS={k:v for k,v in globals().items() if callable(v) and k.islower() and k not in('np',)}
AUTO=['rango','tendencia','fomo','pullback','lateral','medias']   # para guiones viejos o sin patrón
