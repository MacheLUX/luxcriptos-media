import os
from playwright.sync_api import sync_playwright
h=open('p.html').read().replace('</script>',"""
function mini(){const t=.3;return `<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1920 1080">`+FULL('#120e38')+rayos(.1,'#120e38','#1d1850',1000,560)+hal(1380,560,1000,900,'255,190,80',.55)+hal(480,620,760,760,'255,216,120',.6)+reyF({sinVida:1,t:0,e:1.05,br:-30,m:.7,lx:-9,tilt:-4},1400,600,2.0,1)+cara2('joel',{sinVida:1,t:1,e:1.48,br:38,m:.6,lx:9,ly:-3,bI:[-180,-60],bD:[180,-60]},500,690,1.95)+G(T('¿QUIÉN CORTÓ LA LUZ?',0,0,186,'#ffd83f',52),945,205,.97,-1.5)+`</svg>`}</script>""")
open('m.html','w').write(h)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1280,height=720));g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+os.path.abspath('m.html'));g.evaluate("document.getElementById('a').innerHTML=mini()");g.screenshot(path='mini.jpg',type='jpeg',quality=90)
