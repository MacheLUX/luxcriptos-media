import sys,json,numpy as np,os,subprocess,soundfile as sf
from playwright.sync_api import sync_playwright
from guion import T,tiempos
FPS=30;T0,VO=tiempos();DUR=T0[-1];n=int(DUR*FPS);ENV=np.zeros(n+2)
for v in VO:
    x,r=sf.read(f'voz/{v[4]}.wav')
    for i in range(int(v[0]*FPS),min(n,int(v[1]*FPS)+1)):
        c=int((i/FPS-v[0])*r);y=x[max(0,c-900):c+1300];ENV[i]=min(1,(np.sqrt(np.mean(y**2)) if len(y) else 0)/.2)
json.dump(dict(T0=T0,VO=VO,DUR=DUR,ORD=[x[0] for x in T]),open('t.json','w'))
def html():
    js=''.join(open(p).read() for p in('../lib.js','../001/esc.js','../000/esc.js','../002/esc.js','esc.js'))
    open('p.html','w').write(f"<body style='margin:0'><div id=a></div><script>const FPS={FPS},ENV={json.dumps([round(float(e),3) for e in ENV])},T0={json.dumps(T0)},VO={json.dumps(VO)},ORD={json.dumps([x[0] for x in T])};{js}</script>")
def go(fr,out):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1080,height=1920));g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+os.path.abspath('p.html'))
        for i,t in fr:g.evaluate(f"document.getElementById('a').innerHTML=cuadro({t})");g.screenshot(path=f'{out}/{i:04d}.jpg',type='jpeg',quality=92)
if __name__=='__main__':
    html()
    if sys.argv[1]=='still':
        subprocess.run('rm -rf st;mkdir st',shell=True);fr=[];sel=sys.argv[2].split(',') if len(sys.argv)>2 else None
        for i in range(len(T)):
            if sel and T[i][0] not in sel:continue
            for f in ((.3,.75) if not sel else (.12,.3,.5,.7,.93)):fr.append((len(fr),T0[i]+(T0[i+1]-T0[i])*f))
        go(fr,'st');c=8 if not sel else 5;subprocess.run(f"ffmpeg -v error -y -i st/%04d.jpg -vf scale=240:-1,tile={c}x{-(-len(fr)//c)} -frames:v 1 h.jpg",shell=True);print(round(DUR,1))
    else:
        k,N=int(sys.argv[2]),int(sys.argv[3]);os.makedirs('fr',exist_ok=True);go([(i,i/FPS) for i in range(n) if i%N==k],'fr')
