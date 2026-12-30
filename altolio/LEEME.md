# ALTO LÍO · canal de YouTube (@AltoLioOk)
Dibujitos cortos para chicos, uno por día. Este repo es PÚBLICO: nunca subir claves, datos ni fotos de la familia.

- `cola/NNN-nombre.mp4` + `.json` (`titulo`, `descripcion`, `tags`, `ninos`): el workflow *Alto Lío diario* sube el primero que falte, uno por día, cerca de las 18:00 ARG. Lo subido queda en `publicados.txt`.
- `estudio/lib.js`: dibujos base. `estudio/001/`: capítulo completo de ejemplo (`esc.js` escenas y personajes, `voz.py` voces, `render.py` cuadros, `mus.py` música y efectos).
- Voces: narradora `ef_dora`, Zapi `em_alex` (+6,5 tonos), Caracol `em_santa` (-2 tonos). Modelos (no se suben al repo, van en `estudio/modelos/`): `kokoro-v1.0.onnx` y `voices-v1.0.bin` de https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0
- Letra de los subtítulos: Anton (instalada en el sistema; si falta, está en Google Fonts).

## Hacer un capítulo
Copiar `estudio/001/` a `estudio/NNN/`, escribir la historia en `voz.py`, dibujar las escenas en `esc.js`, y desde esa carpeta: `mkdir voz; python3 voz.py`, `python3 render.py still` (mirar `h.jpg` y corregir), `python3 render.py all 0 2` y `all 1 2`, `python3 mus.py` (ajustar los tiempos de los efectos a la historia), y unir con ffmpeg a 1080x1920, 30 fps, -14 LUFS, menos de 25 MB.

## Reglas
- Historia inventada, distinta de las anteriores, 25 a 40 s: gancho en los primeros 2 s, problema, vuelta divertida y remate. Español rioplatense con voseo, frases cortas, sin mostrar carteles que inviten a suscribirse o comentar.
- Apto para chicos: sin violencia, miedo, malas palabras, burlas, retos peligrosos, marcas, compras ni personajes de otros. Nada que un chico pueda imitar y lastimarse.
- Zapi es amigable, pero en la descripción va siempre: «Los escorpiones de verdad no se tocan: ¡avisale a un grande!».
- No usar al hijo del dueño, ni su cara, nombre o voz, salvo que él lo pida para ese video.
- `ninos: true` en todos los dibujitos.
