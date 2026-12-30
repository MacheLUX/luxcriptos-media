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
json.dump(dict(T0=T0,VO=VO,DUR=DUR,ORD=[x[0] for x in TT]),open(f't{X}.json','w'))
def html():
    js=''.join(open(p).read() for p in('../lib.js','../001/esc.js','../000/esc.js','../002/esc.js','../largo/base.js','esc.js'))
    ex=(f"const VERT=1,CXV={corto.CX};" if V else '')
    open(f'p{X}.html','w').write(f"<body style='margin:0'><div id=a></div><script>{ex}const FPS={FPS},ENV={json.dumps([round(float(e),3) for e in ENV])},T0={json.dumps(T0)},VO={json.dumps(VO)},ORD={json.dumps([x[0] for x in TT])};{js}</script>")
def go(fr,out):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=W,height=H));g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+os.path.abspath(f'p{X}.html'))
        for i,t in fr:
            f=f'{out}/{i:05d}.jpg'
            if out.startswith('fr') and os.path.exists(f) and os.path.getsize(f)>9000 and '--rehacer' not in sys.argv:continue
            try:g.evaluate(f"document.getElementById('a').innerHTML=cuadro({t})")
            except Exception as e:
                print('ERR',round(t,2),str(e)[:160],flush=True)
                if 'cuadro is not' in str(e):sys.exit(1)
                continue
            g.screenshot(path=f,type='jpeg',quality=92)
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
