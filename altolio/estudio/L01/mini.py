import os
from playwright.sync_api import sync_playwright
h=open('p.html').read().replace('</script>',"""
function mini(){const t=.3;return `<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1920 1080">`+rayos(.2,'#5a0f2a','#8a1a3e',960,560)
+control(960,390,1.75,16,{brillo:.2})
+`<g transform="translate(1500 500) scale(-2.15 2.15) translate(-160 250)">`+claudio({t,m:.35,br:-22,e:1.15,lx:4,ly:4,tilt:8})+`</g>`
+pj('oscar',{t,m:.85,e:1.35,br:34,ly:-6,lx:8,bI:[-240,-230],bD:[210,-60]},420,1430,1.58)
+G(T('¿QUIÉN LO ',-280,0,215,'#fff',36)+T('TIENE?',455,0,215,'#ffd83f',36),930,1010,1,-2)+`</svg>`}</script>""")
open('m.html','w').write(h)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1280,height=720));g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+os.path.abspath('m.html'));g.evaluate("document.getElementById('a').innerHTML=mini()");g.screenshot(path='mini.jpg',type='jpeg',quality=90)
