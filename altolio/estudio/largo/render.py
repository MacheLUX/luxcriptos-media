import sys,json,numpy as np,os,subprocess,soundfile as sf
from playwright.sync_api import sync_playwright
sys.path.insert(0,os.getcwd());import guion
FPS=30;V=os.environ.get('VERT')
if V:
    import corto;TT=corto.T
else:TT=guion.T
T0,VO=guion.tiempos(T=TT);DUR=T0[-1];n=int(DUR*FPS);ENV=np.zeros(n+2);W,H=(1080,1920) if V else (1920,1080);X='_v' if V else ''
for v in VO:
    x,r=sf.read(f'voz/{v[5]}.wav')
    for i in range(int(v[0]*FPS),min(n,int(v[1]*FPS)+1)):
        c=int((i/FPS-v[0])*r);y=x[max(0,c-900):c+1300];ENV[i]=min(1,(np.sqrt(np.mean(y**2)) if len(y) else 0)/.2)
# acentos (volumen suavizado, parejo entre frases) y forma de la boca en cada cuadro
FORMA=dict(A=(76,.92,.12,.24,0,.12),E=(84,.58,0,.36,0,.3),I=(90,.36,0,.5,.2,.3),O=(50,.74,1,.1,0,.1),U=(31,.44,1,0,0,.1),M=(50,0,0,0,0,0),F=(58,.26,0,.78,0,.1),L=(68,.42,.1,.3,0,.85),S=(78,.26,0,.46,.42,0),Y=(56,.36,.5,.42,.34,0),R=(66,.44,.15,.24,0,.4),_=(52,0,0,0,0,0))
ENVS=np.zeros(n+2);VIS=[None]*(n+2);BO=json.load(open('bocas.json')) if os.path.exists('bocas.json') else {}
for v in VO:
    a,b=int(v[0]*FPS),min(n,int(v[1]*FPS)+1);e=ENV[a:b+1];pk=max(1e-3,np.percentile(e,95));k=np.hanning(9);ENVS[a:b+1]=np.maximum(ENVS[a:b+1],np.convolve(np.pad(np.minimum(1,e/pk),4,'edge'),k/k.sum(),'valid'))
    if v[5] not in BO:continue
    Q=240;d=v[1]-v[0];N=int(d*Q)+2;C=np.zeros((N,6));C[:]=FORMA['_'];mm=np.zeros(N,bool)
    for s0,s1,c in BO[v[5]]['seg']:C[int(s0*Q):int(s1*Q)+1]=FORMA[c]
    g=np.hanning(int(.075*Q)|1);g/=g.sum();S_=np.stack([np.convolve(np.pad(C[:,j],len(g)//2,'edge'),g,'valid') for j in range(6)],1)
    for s0,s1,c in BO[v[5]]['seg']:   # las M, B y P cierran del todo aunque duren un cuadro
        if c=='M':m0=(s0+s1)/2;S_[int(max(0,m0-.026)*Q):int((m0+.026)*Q)+1,1]=0
    for i in range(a,b+1):
        q=min(N-1,max(0,int((i/FPS-v[0]+.03)*Q)));f=S_[q].copy();f[1]*=.72+.42*min(1,ENV[min(n,i)]/pk);VIS[i]=[round(float(z),2) for z in f]
json.dump(dict(T0=T0,VO=VO,DUR=DUR,ORD=[x[0] for x in TT]),open(f't{X}.json','w'))
def html():
    js=''.join(open(p).read() for p in('../lib.js','../001/esc.js','../000/esc.js','../002/esc.js','../largo/base.js','../largo/vida.js','esc.js'))
    ex=(f"const VERT=1,CXV={corto.CX};" if V else '')
    open(f'p{X}.html','w').write(f"<body style='margin:0'><div id=a></div><script>{ex}const FPS={FPS},ENV={json.dumps([round(float(e),3) for e in ENV])},ENVS={json.dumps([round(float(e),3) for e in ENVS])},VIS={json.dumps(VIS)},T0={json.dumps(T0)},VO={json.dumps(VO)},ORD={json.dumps([x[0] for x in TT])},ENG={json.dumps(getattr(guion,'EN',{}))};{js}</script>")
def go(fr,out):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=W,height=H));g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+os.path.abspath(f'p{X}.html'))
        nue=sal=0
        for i,t in fr:
            f=f'{out}/{i:05d}.jpg'
            try:
                h=g.evaluate(f"(()=>{{const s=cuadro({t});let h=5381;for(let i=0;i<s.length;i++)h=(h*33^s.charCodeAt(i))|0;window.S_=s;return h+':'+s.length}})()");nue+=1;hue=f[:-3]+'h'
                if out.startswith('fr') and os.path.exists(hue) and open(hue).read()==h and os.path.exists(f) and os.path.getsize(f)>9000:sal+=1;continue
                g.evaluate("document.getElementById('a').innerHTML=S_")
            except Exception as e:
                print('ERR',round(t,2),str(e)[:160],flush=True)
                if 'cuadro is not' in str(e):sys.exit(1)
                continue
            g.screenshot(path=f,type='jpeg',quality=92)
            if out.startswith('fr'):open(hue,'w').write(h)
        if out.startswith('fr'):print('dibujados',nue-sal,'reusados',sal)
if __name__=='__main__':
    html()
    if sys.argv[1]=='still':
        subprocess.run('rm -rf st;mkdir st',shell=True);sel=sys.argv[2].split(',') if len(sys.argv)>2 else None;fr=[]
        for i in range(len(TT)):
            if sel and TT[i][0] not in sel:continue
            for f in ((.35,.8) if not sel else (.12,.4,.65,.92)):fr.append((len(fr),T0[i]+(T0[i+1]-T0[i])*f))
        go(fr,'st');c=(8 if V else 6) if not sel else 4;subprocess.run(f"ffmpeg -v error -y -i st/%05d.jpg -vf scale={'200' if V else '400'}:-1,tile={c}x{-(-len(fr)//c)} -frames:v 1 h.jpg",shell=True);print(round(DUR,1),len(fr))
    else:
        k,N=int(sys.argv[2]),int(sys.argv[3]);a,b=(float(sys.argv[4]),float(sys.argv[5])) if len(sys.argv)>5 else (0,DUR);os.makedirs('fr'+X,exist_ok=True);go([(i,i/FPS) for i in range(int(a*FPS),min(n,int(b*FPS))) if i%N==k],'fr'+X)
