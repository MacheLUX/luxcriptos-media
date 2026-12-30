import os
from playwright.sync_api import sync_playwright
h=open('p.html').read().replace('</script>',"""
function mini(){const t=.3;return `<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1920 1080">`+FULL('#141a55')+rayos(.2,'#141a55','#1d2470',960,600)+fuegos(1.1,7,60,1860,60,420)+brilli(1,20,1.6)
+conG('joel',{t:1,m:0,e:1.4,br:32,lx:8,ly:8,bI:[-150,-20],bD:[170,-30]},540,1430,1.75)+cascoteG(1120,820,1.35,8,{mono:1})
+conG('theo',{t:1,m:.9,r:.4,bl:1,br:34},1620,1420,1.75)+[-1,1].map(g=>EL(1620+g*132,868,112,86,'#eebd97',11)).join('')+lagr(1500,790,.3,1.0)+lagr(1740,790,.7,1.0)
+G(T('¿UN CASCOTE?',0,0,225,'#fff',40),1000,235,1,-3)+`</svg>`}</script>""")
open('m.html','w').write(h)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1280,height=720));g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+os.path.abspath('m.html'));g.evaluate("document.getElementById('a').innerHTML=mini()");g.screenshot(path='mini.jpg',type='jpeg',quality=90)
