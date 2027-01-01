#!/bin/bash
# corto vertical entero: bash hacer.sh SALIDA.mp4 (con las voces ya grabadas; ver ../voces/graba.py)
python3 ../largo/bocas.py 2>/dev/null | tail -1; export VERT=1; python3 mus.py
python3 ../largo/render.py full 0 2 & sleep .5; python3 ../largo/render.py full 1 2 & wait
ffmpeg -v error -y -framerate 30 -i fr_v/%05d.jpg -i a_v.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:v libx264 -preset slow -crf ${CRF:-21} -maxrate 3400k -bufsize 7M -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "$1"
