import os
from playwright.sync_api import sync_playwright
h=open('p.html').read().replace('</script>',"""
function mini(){const t=.3;return `<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1920 1080">`+FULL('#5a2fc0')+rayos(.2,'#5a2fc0','#6b3fd6',760,560)
+pj('mia',{sinVida:1,t:1,sobre:curita(90,56),e:1.4,br:32,lx:9,m:.3,r:1},270,1370,1.15)+pj('camilo',{sinVida:1,t:1,sobre:curita(86,60),e:1.4,br:34,lx:9,m:.7},90,1150,.95)
+cMalo({t,br:-34,m:.2,ly:3},1560,430,1.35,-1)+pj('joel',{sinVida:1,t:1,sobre:GAFAS,m:0,e:1,br:4,bI:[-70,60],bD:[70,60]},800,1480,1.95)
+G(T('¿QUIÉN ES PEPITO?',0,0,190,'#ffd83f',40),960,1030,1,-2)+`</svg>`}</script>""")
open('m.html','w').write(h)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1280,height=720));g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+os.path.abspath('m.html'));g.evaluate("document.getElementById('a').innerHTML=mini()");g.screenshot(path='mini.jpg',type='jpeg',quality=90)
