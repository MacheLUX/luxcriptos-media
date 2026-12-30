import os
from playwright.sync_api import sync_playwright
h=open('p.html').read().replace('</script>',"""
function mini(){const t=.3;return `<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1920 1080">`+FULL('#e0263f')+rayos(.2,'#e0263f','#f03c52',1200,560)
+claF({sinVida:1,t:1,m:.95,e:1.35,br:26,tilt:-6},1330,470,1.5,1)+G(EL(0,0,150,130,'#fbf6e6',12)+G(cel(.95,14,{s:audioW(1)}),0,0),1105,735,1)
+ondaV(1500,520,.33,1,'#ffd83f',1)+pj('joel',{sinVida:1,t:1,sobre:OLLA,m:.9,e:1.42,br:36,lx:9,ly:-3,bI:[-170,-150],bD:[170,-150]},470,1500,1.95)
+G(T('¡SE COMIÓ A LA ABUELA!',0,0,168,'#ffd83f',36),960,1035,1,-2)+`</svg>`}</script>""")
open('m.html','w').write(h)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1280,height=720));g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+os.path.abspath('m.html'));g.evaluate("document.getElementById('a').innerHTML=mini()");g.screenshot(path='mini.jpg',type='jpeg',quality=90)
