#!/usr/bin/env bash
# Hace el video del guion: bash studio/generar.sh <guion.json> <carpeta de salida>
# Formato normal: velas simuladas + portada. Con "formato": "plataforma" en el guion, graba la plataforma LUX.
set -e
if [ "$(node -p "JSON.parse(require('fs').readFileSync(process.argv[1],'utf8')).formato||''" "$1")" = "plataforma" ]; then
  node studio/studio.mjs "$1" "$2"
else
  python3 studio/velas/render.py "$1" "$2"
fi
