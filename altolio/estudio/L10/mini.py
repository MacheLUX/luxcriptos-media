import os
from playwright.sync_api import sync_playwright
h=open('p.html').read().replace('</script>',"""
function mini(){const t=.3;return `<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1920 1080">`+FULL('#7a1530')+radial(.1,'#b8264a',24,1000,560)+cara2('joel',{sinVida:1,t:1,e:1.48,br:38,m:.5,bI:[-180,-140],bD:[180,-140]},560,640,2.0)+lagT(560,690,.35,1.9)+`<g transform="translate(800 250) scale(.62) rotate(3 900 500)">`+R(110,30,1700,1000,90,'#17111f',18)+`<clipPath id="mm"><rect x="165" y="84" width="1590" height="890" rx="52"/></clipPath><g clip-path="url(#mm)">`+galeria(1)+[['brisa',480,'#edbd98'],['mache',960,'#e5b088'],['ale',1440,'#e0a87e']].map(p=>cara2(p[0],{sinVida:1,t:1,bl:1,m:.0,sobre:TAPA(p[2])},p[1],560,1.25)).join('')+mantel(900,1,{limpia:1})+`</g></g>`+G(T('¿LLORAN POR MÍ?',0,0,190,'#ffd83f',44),960,232,.92,-2)+`</svg>`}</script>""")
open('m.html','w').write(h)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport=dict(width=1280,height=720));g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+os.path.abspath('m.html'));g.evaluate("document.getElementById('a').innerHTML=mini()");g.screenshot(path='mini.jpg',type='jpeg',quality=90)
