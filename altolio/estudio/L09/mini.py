import os
from playwright.sync_api import sync_playwright
h=open('p.html').read().replace('</script>',"""
function mini(){const t=.3;return `<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1920 1080">`+FULL('#ff5a4a')+radial(.1,'#ffd83f',26,1100,520)+gCanta(.3,190,1190,1.12,1)+caraP('uma',{sinVida:1,t:1,sobre:ANTI(-150,'',-7)+oje(1.9)+roj(0,0,1),e:1.4,br:-30,m:.35,r:.2},1390,560,2.55)+relojN(800,850,.95,'5:00',{r:-12})+ringL(800,850,175,.1)+G(T('¡DEJAME',0,0,170,'#fff',40)+T('DORMIR!',0,186,200,'#ffd83f',44),640,185,.98,-4)+`</svg>`}</script>""")
open('m.html','w').write(h)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1280,height=720));g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+os.path.abspath('m.html'));g.evaluate("document.getElementById('a').innerHTML=mini()");g.screenshot(path='mini.jpg',type='jpeg',quality=90)
