# ALTO LÍO · canal de YouTube (@AltoLioOk)
Dibujitos cortos para chicos, uno por día. Este repo es PÚBLICO: nunca subir claves, datos ni fotos de la familia.

- `cola/NNN-nombre.mp4` + `.json` (`titulo`, `descripcion`, `tags`, `ninos`): el workflow *Alto Lío diario* sube el primero que falte, uno por día, cerca de las 18:00 ARG. Lo subido queda en `publicados.txt`.
- `estudio/lib.js`: dibujos base. `estudio/001/`: capítulo completo de ejemplo (`esc.js` escenas y personajes, `voz.py` voces, `render.py` cuadros, `mus.py` música y efectos).
- Voces (las de la familia, abajo en Elenco): narradora `ef_dora`, Zapi `em_alex` (+6,5 tonos), Caracol `em_santa` (-2 tonos). Modelos (no se suben al repo, van en `estudio/modelos/`): `kokoro-v1.0.onnx` y `voices-v1.0.bin` de https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0
- Letra de los subtítulos: Anton (instalada en el sistema; si falta, está en Google Fonts).

## Hacer un capítulo
Copiar `estudio/001/` a `estudio/NNN/`, escribir la historia en `voz.py`, dibujar las escenas en `esc.js`, y desde esa carpeta: `mkdir voz; python3 voz.py`, `python3 render.py still` (mirar `h.jpg` y corregir), `python3 render.py all 0 2` y `all 1 2`, `python3 mus.py` (ajustar los tiempos de los efectos a la historia), y unir con ffmpeg a 1080x1920, 30 fps, -14 LUFS, menos de 25 MB.

## Reglas
- Historia inventada, distinta de las anteriores, 25 a 40 s: gancho en los primeros 2 s, problema, vuelta divertida y remate. Español rioplatense con voseo, frases cortas, sin mostrar carteles que inviten a suscribirse o comentar.
- Apto para chicos: sin violencia, miedo, malas palabras, burlas, retos peligrosos, marcas, compras ni personajes de otros. Nada que un chico pueda imitar y lastimarse.
- Zapi es amigable, pero en la descripción va siempre: «Los escorpiones de verdad no se tocan: ¡avisale a un grande!».
- La familia (Joel, Alicia, Mache) aparece SOLO como dibujo y por ese nombre, con permiso del dueño. Nunca apellido, edad, escuela, barrio, fotos ni voz real. Joel siempre queda bien parado: es curioso y tiene ideas, nadie se burla de él, no corre peligro y no está asustado o llorando mucho tiempo.
- `ninos: true` en todos los dibujitos.

## Elenco (ver `estudio/elenco.png`)
- **Joel**, `joel(o)`: el nene, protagonista. Todo un personaje y re inocente: se cree cualquier cosa y la cuenta exagerada, con total sinceridad. El humor sale de su lógica, nunca de burlarse de él. Voz `ef_dora`, +4 tonos, velocidad 1.0.
- **Alicia**, `alicia(o)`: la abuela. Re servicial y exagerada con los nietos: ofrece comida para veinte, abriga en pleno verano, corre a ayudar aunque nadie la llame. Voz `ef_dora`, -2,5 tonos, velocidad 0.9.
- **Mache**, `mache(o)`: jodón, le encanta jugar con los nenes y hacerles bromas buenas; casi siempre la broma le termina saliendo al revés. Voz `em_alex`, sin cambio de tono.
- **Zapi**, `esc(o)`, y **Caracol**, `cara0(o)` (están en `estudio/001/esc.js`).
- **Laisa**, `laisa(o)`: la perra dóberman de los abuelos. Grandota y buenaza, quiere cariño TODO el tiempo: se tira encima, pone la panza, mete la cabeza abajo de la mano en el peor momento. No habla: ladra, llora de mimosa y hace caras. Nunca muerde ni da miedo. Escala .8 al lado de Mache.
- **Claudio**, `claudio(o)`: el gallo blanco de los abuelos, el terror del patio. Corre y pica a todos los nenes; Joel le tiene miedo, y cada tanto también pica a los abuelos. Es humor de persecución: carreras, saltos, escondites, un piquito en la cola con ruido gracioso; nunca lastima, no hay sangre ni llanto largo, y a veces Joel le gana con una idea. No enseñar a molestar, patear ni encerrar animales. Puede hablar (`em_alex`, +2 tonos, velocidad 1.05) o solo cacarear. Escala .5. Sin cadenas ni jaulas, y nada de peleas de gallos.
- **Pepe**, `pepe(o)`, **Lulu**, `lulu(o)` y **Morita**, `morita(o)`: los tres loros de los abuelos. Gritan y repiten todo lo que escuchan, siempre en el peor momento. Escala .32 al lado de Mache. Pepe (sombrero) es el charlatán: repite todo y manda al frente a todos. Lulu (moño) es la presumida y cantora. Morita (copete violeta, ojos de sueño) es la tranquila que tira la frase justa. Voces: Pepe `em_alex` +8 tonos, Lulu `ef_dora` +7, Morita `ef_dora` +2 y velocidad .85. `vuelo:1` abre las alas. Siempre sueltos, sin jaula ni alas cortadas. Gag fijo: los loros cuentan el secreto que nadie tenía que saber.
- **Lugar fijo:** la casa de los abuelos, con patio, donde viven Laisa, Claudio y los loros. Dibujar un patio inventado, no el real.
- Si hay narrador y habla Joel o Alicia en el mismo capítulo, narrar con `em_alex` +2 tonos o no usar narrador, para que no se confundan las voces.
- Personajes nuevos: los inventa Claude (originales) o salen de fotos que manda el dueño en el chat. Se agregan acá y en `estudio/lib.js`. Las fotos nunca se suben al repo.

## Qué funciona (revisado 30/12/2026)
- Personajes fijos con personalidad: los chicos vuelven por el personaje. Que se repita el elenco, no la trama.
- Gags que se entienden sin hablar: acción clara, caras exageradas, sonido en cada golpe de humor.
- Arrancar con el lío ya pasando en el primer segundo, sin presentación.
- Vuelta inesperada al final y, si se puede, que el final enganche con el principio.
- Temas: animales, comida, rutinas (dientes, baño, dormir), escuela, compartir, escondidas, abuela y nieto. Canciones cortas propias, con melodía y letra originales.
- YouTube recomienda menos lo repetitivo, lo muy comercial y lo que no aporta nada: cada capítulo deja una idea linda (ayudar, compartir, animarse, decir la verdad) sin dar sermón.
- No copiar canales, canciones, personajes ni títulos de otros.
