import os
from playwright.sync_api import sync_playwright
h=open('p.html').read().replace('</script>',"""
function mini(){const t=.3;return `<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1920 1080">`+rayos(.2,'#ff5fa5','#ff82bb',960,560)+brilli(1,40,2)
+patova({t,br:-8},1010,1290,1.5)+listaP(1330,830,1.25,10)
+pj('sergy',{t,m:.6,e:1.35,br:34,lx:9,ly:2,bI:[-120,-40],bD:[190,-140]},330,1560,1.75)+peluca(330,1560-622*1.75*1.02+8,1.62)
+claudia({t,br:-24,m:.3,lx:0,ly:4},1690,1290,1.15,-1)
+G(T('¡ES MI CASA!',0,0,230,'#fff',42),1080,255,1,-3)+`</svg>`}</script>""")
open('m.html','w').write(h)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1280,height=720));g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+os.path.abspath('m.html'));g.evaluate("document.getElementById('a').innerHTML=mini()");g.screenshot(path='mini.jpg',type='jpeg',quality=90)
