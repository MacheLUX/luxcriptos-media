#!/bin/bash
# bash ../largo/hacer.sh SALIDA.mp4   (dentro de LNN): cuadros + música + video horizontal
rm -rf fr; for k in 0 1; do python3 ../largo/render.py full $k 2 & done; wait
python3 mus.py
ffmpeg -v error -y -framerate 30 -i fr/%05d.jpg -i a.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:v libx264 -preset veryfast -crf ${CRF:-22} -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "$1"
ls fr | wc -l; ls -la "$1"
