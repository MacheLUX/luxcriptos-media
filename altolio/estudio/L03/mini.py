import os
from playwright.sync_api import sync_playwright
h=open('p.html').read().replace('</script>',"""
function mini(){const t=.3;return `<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1920 1080">`+rayos(.2,'#b3122a','#d92840',960,560)
+`<g transform="translate(60 0)">`+cara2('alicia',{t,m:.7,e:1.15,br:-22,lx:-6,ly:2},1390,690,2.0)+auri(1390,690,2.05,'#2b2f3d','#ff9ac1')+`</g>`
+camacha({t,m:.35,br:34,e:1.4,cara:'grito',bI:[-250,-200],bD:[250,-200]},460,720,1.65)
+G(T('¡NO ERA JOEL!',0,0,225,'#fff',40),800,265,1,-3)+`</svg>`}</script>""")
open('m.html','w').write(h)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1280,height=720));g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+os.path.abspath('m.html'));g.evaluate("document.getElementById('a').innerHTML=mini()");g.screenshot(path='mini.jpg',type='jpeg',quality=90)
