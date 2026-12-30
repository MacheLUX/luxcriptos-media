import os
from playwright.sync_api import sync_playwright
h=open('p.html').read().replace('</script>',"""
function mini(){const t=.3;return `<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1920 1080">`+rayos(.2,'#ff8a2a','#ffa84a',960,560)+calorM(1560,330,1.25,1.3,.8,{lx:-10})
+colorado(pj('oscar',{t:1,m:.7,e:1.1,br:34,lx:8,ly:-4,tilt:-6,bI:[-200,60],bD:[190,-170]},430,1530,1.75)+pj('alicia',{t:1,m:.5,e:1.05,br:34,lx:9,ly:-5,tilt:6},1050,1500,1.6))+transp(430,500,560,520,1.2,16)+transp(1050,520,480,480,2.1,14)+ojotaG(800,560,.75,24,{rota:1})
+G(T('¡43 GRADOS!',0,0,225,'#fff',40),700,250,1,-3)+`</svg>`}</script>""")
open('m.html','w').write(h)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1280,height=720));g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+os.path.abspath('m.html'));g.evaluate("document.getElementById('a').innerHTML=mini()");g.screenshot(path='mini.jpg',type='jpeg',quality=90)
