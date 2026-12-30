#!/bin/bash
# bash altolio/subir.sh ARCHIVO.mp4 "mensaje" : guarda en GitHub y publica ese archivo de la cola ahora
cd "$(dirname "$0")/.."; git add -A; git commit -qm "$2"; git pull -q --rebase origin main; git push -q origin HEAD:main || exit 1
gh api -X POST repos/MacheLUX/luxcriptos-media/actions/workflows/altolio-diario.yml/dispatches -f ref=main -f "inputs[video]=$1"
for i in $(seq 25); do sleep 12; git pull -q --rebase --autostash origin main; grep -F "$1" altolio/publicados.txt && exit 0; done; echo "no salió: revisar la corrida"
