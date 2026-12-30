from playwright.sync_api import sync_playwright
import os
L=open('lib.js').read()+open('esc.js').read()
logo="""`<svg xmlns="http://www.w3.org/2000/svg" width="800" height="800" viewBox="0 0 800 800">`+G(rayos(0.1,'#7a4cf0','#8f66f7',540,900),-275,-490,1.25)+P('M400,120 L452,196 L540,150 L548,244 L646,250 L606,336 L690,400 L606,464 L646,550 L548,556 L540,650 L452,604 L400,680 L348,604 L260,650 L252,556 L154,550 L194,464 L110,400 L194,336 L154,250 L252,244 L260,150 L348,196Z','#ff3b57',14)+G(T('LÍO',0,268,232,'#ffd83f',36)+T('ALTO',0,0,205,'#fff',36),400,345,1,-6)+`</svg>`"""
ban="""`<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 2560 1440">`+G(campo(3,300,{h:700}),0,0,2560/1080)+`</svg>`"""
def shot(js,w,h,out):
    open('m.html','w').write(f"<body style='margin:0'><div id=a></div><script>const FPS=30,ENV=[0],T0=[0],VO=[];{L};boca.n=0;document.getElementById('a').innerHTML={js}</script>")
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=w,height=h));g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+os.path.abspath('m.html'));g.wait_for_timeout(400);g.screenshot(path=out)
ban="""(()=>{let s=`<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 2560 1440">`+`<defs><linearGradient id="cc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#58c4ff"/><stop offset="1" stop-color="#e3f8ff"/></linearGradient></defs>`+R(0,0,2560,1440,0,'url(#cc)',0)+EL(2230,240,130,130,'#ffd83f')+LN('M2190,228 v12 M2270,228 v12 M2190,272 Q2230,312 2270,272',10);
[[200,240],[800,180],[1500,300]].forEach(p=>s+=P(`M${p[0]-120},${p[1]} q0,-60 60,-54 q30,-60 90,-26 q70,-20 74,40 q50,6 34,46 h-240 q-40,-2 -18,-6Z`,'#fff',7));
s+=P('M-100,960 Q400,560 1000,960Z','#8fdc7a')+P('M900,960 Q1500,520 2200,960Z','#8fdc7a')+P('M1900,960 Q2400,620 2800,960Z','#8fdc7a');
[130,430,2060,2400].forEach((x,i)=>s+=arbol(x,760,1.35,i%2?'#38a65a':'#5cc25a'));
s+=R(-50,880,2700,700,0,'#7ee05e',0)+LN('M-50,880 H2650',8);
for(let i=0;i<18;i++)s+=flor(60+i*150,1010+rnd(i)*330,1.3,['#ff6f91','#fff','#b58cff','#ffb02e'][i%4]);
s+=Z({t:.35,v:9,cola:.1,q:'feliz',m:.6},745,800,.98,-3)+G(cara0({t:1,q:'wow',m:.5}),1870,850,.8).replace('scale(0.8 0.8)','scale(-0.8 0.8)');
s+=G(T('LÍO',0,212,180,'#ffd83f',32)+T('ALTO',0,0,165,'#fff',32),1345,655,1,-4);
return s+`</svg>`})()"""
shot(logo,800,800,'Logo Alto Lio.png');shot(ban,2560,1440,'Portada Alto Lio.png')
