import subprocess,os
from playwright.sync_api import sync_playwright
js=''.join(open(p).read() for p in('../lib.js','../001/esc.js','../000/esc.js','esc.js'))
pg="""<body style='margin:0'><div id=a></div><script>const FPS=30,ENV=[0],T0=[0,1],VO=[],ORD=['pov'];"""+js+"""
function foto(){let t=.3;return `<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">`+R(0,0,1024,1024,0,'#ffb01f',0)+rayos(.2,'#ff8a1f','#ffb01f',512,512).replace(/<rect/,'<rect')
+`<g transform="translate(690 330) rotate(6) scale(-1.75 1.75) translate(-190 250)">`+claudio({t,m:.12,br:-22,e:1.1,lx:9,ly:9,tilt:14})+`</g>`
+G(neneCabeza({t,m:.62,e:1.24,br:30,lx:11,ly:-9,tilt:0}),410,735,1.42,-7)+sudor(150,500,1.4,0)+`</svg>`}
function portada(){let t=.36;let s=`<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 2560 1440">`;
s+=`<g transform="translate(1280 720) scale(1.02) translate(-1650 -960)">`+mundo(t,1650,{sinSoga:1})+`</g>`;
s+=la2({t:.1,v:22,m:.7,e:1.15,cola:2},2300,1010,.8,-1,-4)+corazon(2120,520,1)+corazon(2210,440,.7);
s+=pj('mia',{t:.1,v:24,...sus(.1,1),bI:[-210,-190],bD:[210,-190]},290,1000,1.1,-6,-1);
s+=som(735,922,100)+som(1800,922,110);
s+=pj('joel',{t:.12,v:24,m:.9,e:1.28,br:32,lx:8,bI:[-210,-200],bD:[210,-190]},735,915,.68,-8,-1)+pelota(590,890,.62,20)+nubecita(880,905,.8,.95)+nubecita(935,912,.5,.8);
s+=cl2({t:.2,v:30,m:.7,e:1.1,br:-20,ala:-30,lx:4,tilt:10,gorro:1},1800,915,.62,-1,-6);
s+=G(T('ALTO',0,0,215,'#ffd83f',34)+T('LÍO',0,190,215,'#ff5a4d',34),1275,725,.98,-5);
return s+`</svg>`}</script>"""
open('m.html','w').write(pg)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for f,w,h,o in(('foto',1024,1024,'Foto de perfil Alto Lio.png'),('portada',2560,1440,'Portada Alto Lio 2.png')):
        g=b.new_page(viewport=dict(width=w,height=h));g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+os.path.abspath('m.html'));g.evaluate(f"document.getElementById('a').innerHTML={f}()");g.screenshot(path='/home/claude/zapi/'+o)
