#!/bin/bash
# bash ../largo/hacer.sh SALIDA.mp4   (dentro de LNN, con las voces ya grabadas): bocas + cuadros + música + video. Dice cuánto tardó cada parte.
# Si se corrige algo, correrlo de nuevo: solo vuelve a dibujar los cuadros que cambiaron.
a=$(date +%s); python3 ../largo/bocas.py 2>/dev/null | tail -1; python3 mus.py >/dev/null; b=$(date +%s)
python3 ../largo/render.py full 0 2 & sleep .5; python3 ../largo/render.py full 1 2 & wait; c=$(date +%s)
python3 - <<'P'
import json,glob,os;n=int(json.load(open('t.json'))['DUR']*30);f={os.path.basename(x) for x in glob.glob('fr/*.jpg')};m=[i for i in range(n) if f'{i:05d}.jpg' not in f];print('cuadros',n,'faltan',len(m))
for x in f:
    if int(x[:5])>=n:os.remove('fr/'+x)
P
ffmpeg -v error -y -framerate 30 -i fr/%05d.jpg -i a.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:v libx264 -preset veryfast -crf ${CRF:-22} -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "$1"; d=$(date +%s)
echo "bocas, música y mezcla $((b-a)) s | dibujar $((c-b)) s | exportar $((d-c)) s | total $((d-a)) s"; ls -la "$1"
