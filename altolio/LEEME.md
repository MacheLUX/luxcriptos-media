> **ESTILO VIGENTE (aprobado por el dueño el 30/12/2026):** el de `estudio/002/`, explicado al final en "ESTILO NUEVO". Si algo de más arriba lo contradice (voces Kokoro `ef_dora`/`em_alex`, narrador, base `000`/`001`, duración), vale lo del final. Le hizo gracia sobre todo el remate: cuidar siempre el final.

> El 003 (Navidad) ya está en la cola: no repetir por unas semanas Navidad, pileta ni dolor de panza.

# ALTO LÍO · canal de YouTube (@AltoLioOk)
Dibujitos cortos para chicos, uno por día. Este repo es PÚBLICO: nunca subir claves, datos ni fotos de la familia.

- `cola/NNN-nombre.mp4` + `.json` (`titulo`, `descripcion`, `tags`, `ninos`): el workflow *Alto Lío diario* sube el primero que falte, uno por día, cerca de las 18:00 ARG. Lo subido queda en `publicados.txt`.
- `estudio/lib.js`: dibujos base. `estudio/001/`: capítulo completo de ejemplo (`esc.js` escenas y personajes, `voz.py` voces, `render.py` cuadros, `mus.py` música y efectos).
- Voces (las de la familia, abajo en Elenco): narradora `ef_dora`, Zapi `em_alex` (+6,5 tonos), Caracol `em_santa` (-2 tonos). Modelos (no se suben al repo, van en `estudio/modelos/`): `kokoro-v1.0.onnx` y `voices-v1.0.bin` de https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0
- Letra de los subtítulos: Anton (instalada en el sistema; si falta, está en Google Fonts).

## Ejemplos
`estudio/001/` (Zapi y Caracol) y `estudio/000/` (toda la familia: patio, cocina, mesa, comida, corridas, voces de cada uno y canto del gallo). Se usan como base, sin repetir la trama.

## Hacer un capítulo
Copiar `estudio/001/` a `estudio/NNN/`, escribir la historia en `voz.py`, dibujar las escenas en `esc.js`, y desde esa carpeta: `mkdir voz; python3 voz.py`, `python3 render.py still` (mirar `h.jpg` y corregir), `python3 render.py all 0 2` y `all 1 2`, `python3 mus.py` (ajustar los tiempos de los efectos a la historia), y unir con ffmpeg a 1080x1920, 30 fps, -14 LUFS, menos de 25 MB.

## Reglas
- Historia inventada, distinta de las anteriores, 25 a 40 s: gancho en los primeros 2 s, problema, vuelta divertida y remate. Español rioplatense con voseo, frases cortas, sin mostrar carteles que inviten a suscribirse o comentar.
- Apto para chicos: sin violencia, miedo, malas palabras, burlas, retos peligrosos, marcas, compras ni personajes de otros. Nada que un chico pueda imitar y lastimarse.
- Zapi es amigable, pero en la descripción va siempre: «Los escorpiones de verdad no se tocan: ¡avisale a un grande!».
- La familia aparece SOLO como dibujo y por ese nombre, con permiso confirmado por el dueño (30/12/2026). Nunca apellido, edad, escuela, barrio, fotos ni voz real. Joel siempre queda bien parado: es curioso y tiene ideas, nadie se burla de él, no corre peligro y no está asustado o llorando mucho tiempo.
- `ninos: true` en todos los dibujitos.

## Elenco (ver `estudio/elenco.png`)
- **Joel**, `joel(o)`: el nene, protagonista. Todo un personaje y re inocente: se cree cualquier cosa y la cuenta exagerada, con total sinceridad. El humor sale de su lógica, nunca de burlarse de él. Voz `ef_dora`, +4 tonos, velocidad 1.0.
- **Alicia**, `alicia(o)`: la abuela. Re servicial y exagerada con los nietos: ofrece comida para veinte, abriga en pleno verano, corre a ayudar aunque nadie la llame. Voz `ef_dora`, -2,5 tonos, velocidad 0.9.
- **Mache**, `mache(o)`: jodón, le encanta jugar con los nenes y hacerles bromas buenas; casi siempre la broma le termina saliendo al revés. Voz `em_alex`, sin cambio de tono.
- **Zapi**, `esc(o)`, y **Caracol**, `cara0(o)` (están en `estudio/001/esc.js`).
- **Laisa**, `laisa(o)`: la perra dóberman de los abuelos. Grandota y buenaza, quiere cariño TODO el tiempo: se tira encima, pone la panza, mete la cabeza abajo de la mano en el peor momento. No habla: ladra, llora de mimosa y hace caras. Nunca muerde ni da miedo. Escala .8 al lado de Mache.
- **Claudio**, `claudio(o)`: el gallo blanco de los abuelos, el terror del patio. Corre y pica a todos los nenes; Joel le tiene miedo, y cada tanto también pica a los abuelos. Es humor de persecución: carreras, saltos, escondites, un piquito en la cola con ruido gracioso; nunca lastima, no hay sangre ni llanto largo, y a veces Joel le gana con una idea. No enseñar a molestar, patear ni encerrar animales. Puede hablar (`em_alex`, +2 tonos, velocidad 1.05) o solo cacarear. Escala .5. Sin cadenas ni jaulas, y nada de peleas de gallos.
- **Pepe**, `pepe(o)`, **Lulu**, `lulu(o)` y **Morita**, `morita(o)`: los tres loros de los abuelos. Gritan y repiten todo lo que escuchan, siempre en el peor momento. Escala .32 al lado de Mache. Pepe (sombrero) es el charlatán: repite todo y manda al frente a todos. Lulu (moño) es la presumida y cantora. Morita (copete violeta, ojos de sueño) es la tranquila que tira la frase justa. Voces: Pepe `em_alex` +8 tonos, Lulu `ef_dora` +7, Morita `ef_dora` +2 y velocidad .85. `vuelo:1` abre las alas. Siempre sueltos, sin jaula ni alas cortadas. Gag fijo: los loros cuentan el secreto que nadie tenía que saber.
- **Oscar**, `oscar(o)`: abuelo medio refunfuñón, se queja de todo pero se derrite con los nietos. Claudio lo pica cada tanto y él lo reta en vano. Voz em_alex -4, vel .86. Escala 1. em_alex -4, vel .88. Escala 1.
- **Mía**, `mia(o)`: prima, un personaje, le gusta molestar a Joel (cargadas buenas, nunca crueles; son compinches). También le tiene miedo a Claudio. ef_dora +5, vel 1.08. Escala .74.
- **Uma**, `uma(o)`: la más grande de los cuatro chicos y la más seria; pone orden. ef_dora +2.5, vel .95. Escala .78.
- **Camilo**, `camilo(o)`: re cargoso, vive corriendo y haciendo monadas. ef_dora +6.5, vel 1.12. Escala .7.
- **Abiel**, `abiel(o)`: fanático de los juegos del celular y súper inteligente; resuelve el lío sin levantar la vista. em_alex +5. Escala .76.
- **Ale**, `ale(o)` (Alejandro): el más grande de los primos, juega al básquet. em_alex +1.5. Escala 1.
- **Pifi**, `pifi(o)` (Priscila): hace uñas, a cualquiera, hasta a Laisa. ef_dora +1, vel 1.05. Escala .9.
- **Brisa**, `brisa(o)`: vive haciendo bailes, videítos y pavadas (no nombrar TikTok). ef_dora +2, vel 1.1. Escala .94.
- **Sergy**, `sergy(o)`: tío galán y canchero, pareja de Belén. em_alex -1.5. Escala 1.02.
- **Belén**, `belen(o)`: consiente a todos; tiene la casa con pileta (siempre un adulto en escena cuando hay pileta). ef_dora -1. Escala .95.
- **Quién sale:** ir alternando. La mayoría de los capítulos con 2 a 5 personajes; cada tanto, uno con todos. Que todos tengan su turno de protagonista.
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


## Parentescos (dichos por el dueño, respetarlos siempre)
- Alicia y Oscar son los papás de Belén, Mache y Brisa (hermanos entre ellos) y los abuelos de todos los nenes, de Ale y de Pifi.
- Mache es el papá de Abiel y Camilo, y el tío de los demás. **Joel es su sobrino: le dice "tío", nunca "papá".** No mostrar ni nombrar por ahora al papá de Joel.
- Belén es la mamá de Uma y la tía de los demás. Sergy es la pareja de Belén. Brisa es tía, no prima.
- La comida preferida de Joel es el sanguchito de carne.

# ESTILO NUEVO (30/12/2026, aprobado)
Duración 30 a 60 s. Modelo a seguir: `estudio/002/` ("El gallo no me devuelve la pelota"). Reemplaza al estilo de `000`.
- Regla de oro: no personajes hablando, sino viviendo situaciones graciosas. Primero la historia, después las tomas, al final animar.
- Estructura: gancho en 2 s, problema, complicación, giro, remate. 2 a 4 personajes por corto; rotar elenco y tipo de historia (no siempre persecución).
- Cámaras: primera persona, primer plano, plano general, desde arriba, seguimiento lateral, cámara fija para el chiste. Una toma cada 2 a 4 s.
- El patio es siempre `mundo()` de `002/esc.js` (casa a la izquierda, soga, nido, gallinero, árbol a la derecha) y la cámara se mueve con `cam()`.
- La boca solo se mueve en quien habla (`M('nombre')`). Subtítulo con color por personaje, abajo, sin tapar caras.
- Música distinta por escena, con silencios antes del chiste; cada efecto pegado a una acción (`002/mus.py`).
- Voces: `estudio/elenco.py` (una por personaje) con `estudio/motor.py`. Necesita `pip install piper-tts sherpa-onnx pyworld librosa faster-whisper` y, en la carpeta de la variable VOCES, los modelos `sherpa-onnx-supertonic-3-tts-int8-2026-05-11` y `vits-piper-es_AR-daniela-high`, de https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/NOMBRE.tar.bz2
- Crédito obligatorio en la descripción si habla Alicia: "Voz de Alicia: Piper es_AR daniela, CC BY-SA 4.0 (modificada)".
- Orden: `guion.py` (graba voces), `render.py still` (revisar tomas), `mus.py`, `render.py full k n`, unir con ffmpeg.

## Próximas historias (usar una por día, tachar la hecha y sumar otra original)
1. La última empanada (Mache, Sergy, Oscar): los tres dicen que no la quieren y la vigilan toda la noche. Se la comió Alicia.
2. Laisa y la visita (Laisa, Belén): cada mimo que recibe la agranda, hasta que no entra por la puerta.
3. El loro sabe todo (Pepe, Joel, Alicia): Joel rompe un florero y Pepe ofrece callarse a cambio de galletitas.
4. Zapi busca la zapatilla ocho (Zapi, Caracol): Caracol la encontró hace tres días, pero recién llega a avisar.
5. El baile perfecto (Brisa, Claudio): graba veinte veces y siempre gana el gallo que baila atrás.
6. Uma la jefa (Uma, Camilo, Abiel): arma un plan para dormir la siesta y la única que se duerme es ella.
7. ~~Oscar contra la reposera (Oscar, Mache)~~ hecha en 004: se abre si se lo piden por favor.
8. Uñas frescas (Pifi, Laisa): no puede tocar nada por un minuto y justo la perra quiere mimos.
9. Un tiro más (Ale, los loros): la pelota cae en todos lados menos en el aro, hasta que emboca Morita durmiendo.
10. (esperar unas semanas: el 003 ya usa la pileta) La pileta está "tibia" (Sergy, Belén, Mía): todos fingen que no está helada.
11. El hipo de Lulu (Lulu, Pepe, Morita, Alicia): Lulu tiene hipo justo antes de cantar; todos prueban un remedio y el hipo se contagia hasta que hacen una canción a puro hipo.

## Objetos fijos
- **La reposera** (`repF()` plegada de frente, `rep()` en 3/4 y sus formas `CF`, en `004/esc.js`): tela a rayas naranja y crema, madera, y dos tornillos que son los ojos (`ex`: bored, angry, happy, wide, mira). No habla: hace ¡CLAC!. Los chicos nunca la abren ni la pliegan con las manos.
- `enojo:1` en Oscar y Mache: boca hacia abajo cuando están callados y molestos.
