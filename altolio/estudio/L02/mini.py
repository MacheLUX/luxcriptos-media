import os
from playwright.sync_api import sync_playwright
h=open('p.html').read().replace('</script>',"""
function mini(){const t=.3;return `<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1920 1080">`+cw(960,560,1.0,mundo(3,1700,{tarde:1,sinSoga:1}))+R(0,0,1920,1080,0,'rgba(255,120,30,.18)',0)
+`<g transform="translate(1500 700) scale(-2.4 2.4) translate(-160 250)">`+claudio({t,m:.5,br:-28,e:1.1,lx:4,ly:5,tilt:6})+`</g>`
+pj('joel',{t,m:.9,e:1.5,br:36,lx:10,ly:-4,bI:[-230,-230],bD:[190,-230]},400,1580,1.9)+salero(905,560,1.5,14)
+G(T('¡CORRÉ, JOEL!',0,0,235,'#fff',40),960,275,1,-3)+`</svg>`}</script>""")
open('m.html','w').write(h)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1280,height=720));g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+os.path.abspath('m.html'));g.evaluate("document.getElementById('a').innerHTML=mini()");g.screenshot(path='mini.jpg',type='jpeg',quality=90)
