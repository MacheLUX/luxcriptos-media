import sys,json,numpy as np,os,subprocess,soundfile as sf
from playwright.sync_api import sync_playwright
FPS=30;J=json.load(open('v.json'))
pre=[.2,.15,.2,.35,.1,.15,.35,.1,.25,.2,.1,.4,.35,.1];post=[.3,.3,.15,.3,.45,.7,.45,.1,.6,1.9,.2,.45,.3,.45]
T0=[0];VO=[]
for v,a,b in zip(J,pre,post):
    VO.append([T0[-1]+a,T0[-1]+a+v['dur']+.05,v['s'],v['q']]);T0.append(T0[-1]+a+v['dur']+b)
DUR=T0[-1];n=int(DUR*FPS);ENV=np.zeros(n+2)
for k,(v,o) in enumerate(zip(J,VO)):
    if v['q']=='n':continue
    x,r=sf.read(f'voz/{k}.wav')
    for i in range(int(o[0]*FPS),min(n,int(o[1]*FPS)+1)):
        c=int((i/FPS-o[0])*r);y=x[max(0,c-600):c+900];ENV[i]=min(1,(np.sqrt(np.mean(y**2)) if len(y) else 0)/.2)
json.dump(dict(T0=T0,VO=VO,DUR=DUR),open('t.json','w'))
if __name__=='__main__':
    open('p.html','w').write(f"<html><body style='margin:0'><div id=a></div><script>const FPS={FPS},ENV={json.dumps([round(float(e),3) for e in ENV])},T0={json.dumps(T0)},VO={json.dumps(VO)};{open('../lib.js').read()}{open('../001/esc.js').read()}{open('esc.js').read()}</script></body></html>")
    def go(fr,out):
        with sync_playwright() as p:
            b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1080,height=1920));g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+os.path.abspath('p.html'))
            for i,t in fr:g.evaluate(f"document.getElementById('a').innerHTML=cuadro({t})");g.screenshot(path=f'{out}/{i:04d}.jpg',type='jpeg',quality=92)
    if sys.argv[1]=='still':
        subprocess.run('rm -rf st;mkdir st',shell=True);go([(i,T0[i]+(T0[i+1]-T0[i])*.62) for i in range(14)],'st');print(DUR)
        subprocess.run("montage st/*.jpg -tile 7x2 -geometry 330x586+4+4 h.jpg || ffmpeg -v error -y -i st/%04d.jpg -vf scale=330:-1,tile=7x2 -frames:v 1 h.jpg",shell=True)
    else:
        k,N=int(sys.argv[2]),int(sys.argv[3]);os.makedirs('fr',exist_ok=True);go([(i,i/FPS) for i in range(n) if i%N==k],'fr')
