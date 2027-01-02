> **ESTILO VIGENTE (aprobado por el dueño el 30/12/2026):** el de `estudio/002/`, explicado al final en "ESTILO NUEVO". Si algo de más arriba lo contradice (voces Kokoro `ef_dora`/`em_alex`, narrador, base `000`/`001`, duración), vale lo del final. Le hizo gracia sobre todo el remate: cuidar siempre el final.

> El 003 (Navidad) ya está en la cola: no repetir por unas semanas Navidad, pileta ni dolor de panza.

# ALTO LÍO · canal de YouTube (@AltoLioOk)
Comedia familiar animada, un corto por día (ver RUMBO, al final). Este repo es PÚBLICO: nunca subir claves, datos ni fotos de la familia.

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
- `ninos`: se decide capítulo por capítulo con la regla de RUMBO.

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

# PLAN DE CRECIMIENTO (30/12/2026, el dueño quiere monetizar y le encarga a Claude ser el community manager)
- Meta: 1.000 suscriptores y 8.000 horas públicas en 12 meses (requisito para canales nuevos desde el 1/2/2027), o 20 millones de vistas de Shorts en 90 días.
- Un corto por día, cerca de las 18:00, y un capítulo largo horizontal de 4 a 5 minutos cada 3 días (pedido por el dueño). El día del largo, el corto es un adelanto de ese capítulo. Si un largo no está bien, se atrasa: no se publica relleno ni historias repetidas. El primero, `estudio/L01/`, gustó como guion y salió el 30/12/2026.
- La mejor escena del largo sale antes como corto y deja con ganas de ver el resto.
- Cada lunes, en el resumen: suscriptores, vistas por video, qué rindió más y qué se cambia. Nunca comprar vistas o suscriptores, hacer sub por sub ni comentar en cuentas ajenas en forma automática.

# CAPÍTULOS LARGOS (LNN) · cómo se hacen
- Horizontal 1920x1080, 3 a 5 minutos, 50 a 70 tomas. Modelo: `estudio/L01/` ("Se perdió el control remoto"). Tiene que tener varias vueltas, historias que se cruzan, un momento tierno y un remate. Nada estirado.
- Trabajar en `estudio/LNN/` copiando la estructura de L01: `guion.py` (tomas, varios que hablan por toma), `esc.js` (tomas en `TOMAS`), `render.py`, `mus.py`, `corto.py` (adelanto vertical), `mini.py` (miniatura). Orden: `guion.py`; `render.py still toma1,toma2` y mirar `h.jpg`; `render.py full k 3` en paralelo; `mus.py`; ffmpeg. El corto: lo mismo con `VERT=1` adelante (usa `fr_v`, `t_v.json` y `a_v.wav`).
- Piezas de L01 para reusar (el living es siempre igual): `living()`, `sillonB/F`, `tele(…, novela())`, `lampara`, `control`, `interro` (interrogatorio), `marco` (recuerdo), `bn` + `lluvia` (blanco y negro), `cueva` y `linterna` (atrás del sillón), `trono`, `cw()` (cámara), `cara2` (primer plano), `fachada`.
- Música de L01: `noir`, `drone`, `trem` (suspenso), `villano`, `drama` (telenovela), `rock`, `funk`, `carrera`, `cuna`, `alegre`, `tenso`, `fanf`, `stinger`. Tensión donde hace falta y silencio antes del chiste: el dueño lo pidió expresamente.
- Los subtítulos no tapan bocas: la cara va arriba de y=900 en horizontal.
- Cola: `LNN-nombre.mp4`, `.json` y `.jpg` (miniatura 1280x720), con `"desde": "AAAA-MM-DD"`. El adelanto es un corto común con `"con": "LNN-nombre.mp4"` y `{LARGO}` en la descripción donde va el link. El workflow sube los dos juntos el mismo día.
- Universo: Claudio tiene un trono atrás del sillón y es fanático de la novela "Corazón de Corral" (Rosaura y su huevito). Terminó quedándose con el cargador de Abiel.

## NUEVO ESTÁNDAR (30/12/2026, pedido por el dueño: vale para cortos y largos, manda sobre lo anterior)
- **Voces naturales, nunca robóticas.** `pip install --break-system-packages qwen-tts` y, desde `estudio/`, `python3 voces/graba.py LNN [tomas]`: lee `guion.py`, graba en `voz/`, elige la toma que mejor se entiende y actualiza `v.json`. Baja solo el modelo de Hugging Face (Apache 2.0). Correrlo con `setsid nohup`. Cada personaje tiene su voz fija en `voces/ref/` (son inventadas, no copian a nadie). Para un personaje nuevo: describirlo en `voces/disena.py`. Si no se puede bajar el modelo, recién ahí usar `elenco.py`. No estirar frases: "Laaa saaal" suena mal; escribir "¡La sal!".
- **Sonidos reales** de dominio público en `largo/real/` (créditos ahí). **Claudio es un GALLO, no una gallina**: canta (`gallo1`..`gallo4`) y hace `comida`, el "co-co-co" con que un gallo llama a los pollitos; va siempre con el bailecito. No usarle `gallina1/2`, `cacareo` ni `charla`.
- **El bailecito del ala**: `bailecito(t,cx,cy,rx,k,dibujoDelMedio)`: camina de costado en círculo alrededor de alguien y arrastra un ala por el piso (`drag:1` en `claudio`). Con los grandes, tierno; a los chicos, mirada mala y picotazo.
- **Alternar siempre primera y tercera persona.** Hacer varias tomas "lo que ve Joel / Claudio / Uma" (manos adelante, `picoPOV`, `pestan`, la caja de regalo).
- **Luz y sombra**: el patio (`mundo`) ya tiene sol con rayos, sombras largas, nubes que pasan y pasto que se mueve; `solFrente` y `solVentana` para los rayos. Ir sumando de a poco.
- **Uma y Abiel son rubios** de ojos celestes.
- **Personajes nuevos (30/12):** `diego` (hijo de Alicia y Oscar, papá de Ale y Pifi): recascarrabias, abogado, protesta por todo; sin uniforme ni insignias. `rocio` (hija de Alicia y Oscar, mamá de Joel, Mía y Theo): hace velas y da talleres, dulce hasta que juega al vóley. `theo` (el más chiquito): **casi no habla, solo llora** (llanto real `bebe1/bebe2`), hace travesuras y le tiene terror al gallo; como mucho una palabra por capítulo, y que sea el remate.
- **Lugares nuevos:** `selva`, `cata` (Cataratas), `cabina` de avión, `calorM` (el Sol malo) en L05; `patioB` (casa de Belén de noche o de día, galería, pileta), `pileP`, `nada` (alguien en el agua), `dormi`, `gorroN`, `cascoteG` en L06.
- **Piezas comunes** en `largo/`: `base.js` (reemplaza copiar L01: patio con las dos casas, cocina, casa de Belén, fiesta, objetos, `linea(toma,q)` para cortar el plano cuando arranca cada frase), `gui.py`, `render.py`, `musini.py` (música y efectos; `rl('sonido',t,volumen)`), `mezcla.py`, `control.py VIDEO` (lo escucha y mide), `hacer.sh`. Modelos para copiar: `L02`, `L03` (juego de cubos `mundoJ`, `hero`, `mons`), `L04`.
- Publicar uno puntual: `bash altolio/subir.sh ARCHIVO.mp4 "mensaje"`.
- **Ya hechos:** L02 "El cruce", L03 "Abandonaron la partida", L04 "Solo chicas" (publicados el 30/12). L05 "El viaje soñado" (Cataratas) y L06 "Nochebuena" (cascote Cacho, "¡Mía!" en el vóley), también del 30/12. L07 "El audio de la abuela" (30/12, asado de Sergy, el gallo se traga el celular). El próximo largo es **L08**. Pendiente: adelantos verticales de L05 y L06 (`corto.py`) para el 5 y 6 de enero. Adelantos 006, 007 y 008 programados para el 1, 2 y 3 de enero; la reposera (004), para el 4. Los cortos nuevos se numeran desde 009.

## MOTOR DE VIDA Y VOCES EN GRUPO (30/12/2026, aprobado por el dueño: es el sistema actual)
- **Orden de trabajo de un capítulo** (dentro de `estudio/LNN`): 1) `cd .. && python3 voces/graba.py LNN [tomas]` graba las voces de a 6 (unos 8 min las 40 frases; reemplaza a `clona.py`, que queda de repuesto); 2) `python3 ../largo/render.py still` y mirar `h.jpg`; 3) `bash ../largo/hacer.sh SALIDA.mp4` hace bocas, música, cuadros y exporta, y dice cuánto tardó cada parte. Si se corrige una toma, correr `hacer.sh` de nuevo: solo vuelve a dibujar los cuadros que cambiaron (no borrar `fr/`). No correr las voces y el dibujo a la vez: se pisan y tardan el doble.
- **`voces/tono.json`**: altura de voz conocida de cada personaje. `graba.py` acerca a ella cada frase. Al sumar un personaje fijo, agregarlo.
- **`largo/vida.js`** hace solo, sin pedirlo en la toma: respiración, peso del cuerpo, parpadeo propio, mirada, la cara que gira con la mirada, cabeceo con los acentos, una ceja sola, impulso antes de hablar, gestos de manos según la personalidad (`PERS`), y el que escucha se da vuelta hacia el que habla. También suaviza los cambios bruscos de pose. Lo que la toma pide manda; esto se suma encima. **No escribir parpadeos ni balanceos a mano.** Dirigir la acción, no el relleno.
- Opciones de un personaje: `quieto:1` (algo pintado encima en coordenadas de pantalla), `sinVida:1` (foto o cuadro), `bocaLibre:1`, `sobre:` (gorro, lentes, pintura pegados a la cabeza, con el centro en 0,0; `enCab(q,x,y,k,dibujo)` convierte un dibujo de pantalla). Si no se le pasan `bI`/`bD`, las manos hablan solas; si sostiene un objeto, pasarlas.
- **Bocas por sonido** (`largo/bocas.py` + `bocaV`): alinea cada letra con el audio (modelo Apache 2.0) y usa 11 formas (A, E, I, O, U, M-B-P cerrada, F, L, S, LL-CH, R). No tocar `m:M('quien')`.
- `enI:` / `enD:` dibujan un objeto en la mano izquierda / derecha y lo mueven con ella.
- **Siempre la imaginación exagerada de Joel** (pedido del dueño): lo que él cree que pasa se ve en pantalla (la parrilla es un volcán, el audio es una bomba, el gallo gigante). Sumar misterio y emociones variadas, no solo risa.
- **Cómo habla Sergy:** a sus suegros (Alicia y Oscar) los trata de "usted, Alicia" y "usted, Oscar"; Alicia le dice "Sergio", nunca "mi amor"; a los demás les dice "guachín". Belén, y solo ella, lo llama "Hernán".
- **Hilo abierto (L07):** en la última escena, algo con ojos adentro de la parrilla se come el plato y dice "Gracias, guachín". Joel cree que es don Hernán. Se puede retomar.
- Piezas nuevas en L07: `parrilla` (con `ojos`, `noche`, `fuego`), `carne`, `chatP` (chat inventado, sin marca), `invisible`, `mesaA`, `cel`, `volcan`, `nubeR`.
- Los cortos nuevos se hacen con `largo/render.py` y `VERT=1` para tener el mismo motor.
- Para volver atrás: etiqueta `respaldo-antes-de-optimizar` o commit `c723a77`.

## DIRECCIÓN AUDIOVISUAL (30/12/2026, pedido por el dueño: OBLIGATORIO desde L07 y desde el próximo corto)
Referencia: L06 "Nochebuena". El estilo, los personajes y los escenarios están bien y NO se tocan. Lo que hay que mejorar es escenas, animación, cámara y ritmo. "No quiero una sucesión de dibujos hablando. Quiero que los personajes vivan aventuras."
1. **Acción.** Nadie quieto mientras habla. Caminar, agacharse, esconderse, espiar detrás de algo, entrar y salir de cuadro, agarrar y pasarse objetos, tocarse. Los que no hablan también hacen algo, y cada uno reacciona distinto.
2. **Cámara.** Nunca fija durante una conversación entera. Alternar primer plano, medio y general, desde arriba, desde abajo, seguimiento, zoom rápido para el chiste, corte a la reacción de otro, primera y tercera persona.
3. **Tomas.** No resolver con tres o cuatro imágenes repetidas. Cada situación, en varias tomas cortas, y cada toma suma algo nuevo a la historia. Modelo: Joel escucha algo / se acerca / Mía lo mira desde la puerta / él esconde algo / aparece Alicia / sale corriendo / Mía lo sigue / el abuelo sale a investigar.
4. **Grupos.** Prohibido poner a todos en fila mirando al frente. Grupos chicos que se alternan. Con toda la familia, cada uno con su acción, y no hablan todos a la vez.
5. **Humor visual.** Malentendidos, disimular, objetos que aparecen, complicación que crece, silencio incómodo, miradas, remate inesperado. No depender de carteles ni de diálogos.
6. **Animación.** Brazos, manos, cabeza, ojos, cejas, boca, desplazamiento, reacción física. Sin ciclos repetidos ni figuras pegadas sobre un fondo: anticipación antes del movimiento, rebote al frenar, peso, sombra que acompaña, objetos por delante y por detrás.
7. **Sonido.** Cada acción importante tiene su efecto. Alternar música, silencio, efectos y diálogo; cambiar de música dentro del capítulo; dejar pausas cómicas.
8. **Estructura.** Gancho, situación clara, problema, complicación, giro y remate gracioso. Cortar la escena cuando ya cumplió.
9. **No cambiar** diseños, rostros, ropa, colores, proporciones, escenarios ni identidad.
10. **Exportar** a 30 FPS: largos 1920x1080, cortos 1080x1920.

**Control antes de publicar** (si algo falla, se arregla y no sale): recorrer el video entero, no solo dos cuadros por toma; buscar escenas repetidas, saltos o movimientos rotos, errores de continuidad, diálogos cortados y personajes deformados.

# RUMBO (pedido por el dueño el 30/12/2026): comedia familiar para todo público
El modelo de tono es el final de "El gallo no me devuelve la pelota": Claudio cree que la pelota es su huevo. Vale desde el 005 y manda sobre lo de más arriba que diga "para chicos".
- **El mundo visto por los nenes.** Entienden al pie de la letra lo que dicen los grandes, sacan una conclusión disparatada y actúan con total seriedad. Lo cotidiano se vuelve una aventura enorme: una siesta es una bestia, una bolsa de bolsas es una selva.
- **Los grandes, en la suya.** No se enteran de nada o se comportan peor que los nenes.
- **Dos capas de chiste.** Una visual, y otra que entiende el adulto porque la vivió: "estoy llegando", la despedida que dura dos horas, el que opina del asado, el audio de siete minutos. El chiste principal es para el adulto que lo va a compartir con su familia.
- **Un momento tierno** cerca del final y después el remate, que cambia lo que creíamos.
- Nada de moralejas ni enseñanzas para chicos. Siempre apto para que lo vea un nene (siguen las reglas de contenido).
- Es una serie propia: no copiar personajes, diseños, tramas ni frases de ninguna serie conocida, ni nombrarlas en títulos, descripciones o etiquetas.

## RETENCIÓN PRIMERO (pedido por el dueño el 1/1/2027: las vistas son muy pocas. Manda sobre duración y ritmo de más arriba)
Todo lo que se publica busca que la gente se quede, lo vuelva a ver y lo comparta. En cada corto:
1. **Primer cuadro con el lío ya a la vista**: nada de entradas, fundidos ni presentación. Alguien habla o algo pasa antes de 0,1 s, y se entiende sin sonido.
2. **Duración 25 a 45 s** (antes eran casi todos de 50 a 61). Más solo si cada toma se lo gana. Recortar las esperas antes y después de cada frase a 0,1-0,4 s; el silencio largo se reserva para UN chiste.
3. **Una pregunta abierta en los primeros 5 s** que se contesta recién al final, y algo nuevo o más grande cada 2 a 4 s.
4. **Sorpresa a mitad de camino** (cambio de lugar, de tono o de lo que creíamos) antes del segundo 20.
5. **Final que engancha con el principio**: misma frase, mismo plano o misma sombra, para que se vuelva a ver. Sin tarjeta ni despedida.
6. **Una sola idea que se cuente en una frase** y que alguien le mande a su familia ("es igual a mi abuela").
7. **Título con curiosidad**, de hasta 60 letras, sin contar el remate y sin prometer algo que el video no muestra.
8. **Un corto por día.** No soltar muchos juntos (el 30/12 salieron 15 videos en un día y no se puede saber cuál funcionó).
Revisión antes de guardar: mirar el cuadro 0 solo, sin sonido. Si no da ganas de seguir, rehacer el arranque. Nada de engaños, vistas compradas ni `ninos` mal puesto para llegar a más gente.
- Lo de arriba es criterio, no dato medido: todavía no hay números propios. Cuando los haya, corregirlo con lo que muestren.

## LA FÓRMULA (la que más le gusta al dueño)
- **Una cosa simple de todos los días, exagerada al máximo.** Una pelota que cae en el patio termina en operativo secreto. Cuanto más chiquito el problema, más épica la reacción.
- Pasos: 1) pasa una pavada; 2) los nenes sacan la conclusión equivocada y vemos lo que ELLOS se imaginan (cámara, luz y música de película); 3) arman un plan serio; 4) se complica; 5) vemos la realidad, chiquita y tonta; 6) un remate deja la duda de que quizás tenían algo de razón.
- **El corazón es la dupla Joel y Mía en la casa de los abuelos.** No viven ahí, pero pasan mucho tiempo: es su base. Joel se lo cree todo y tiene miedo; Mía lo manda al frente y también tiene miedo. Los demás entran y salen de esa casa, y a veces la historia es de otros.
- La casa se conoce de a poco: patio, cocina, galpón, abajo de la mesa, atrás del sillón. Siempre igual de un corto a otro.
- El nombre del canal sigue siendo Alto Lío por ahora (decisión del dueño, 30/12/2026).

## CLAUDIO, EL VILLANO, Y LAISA, SU KRIPTONITA (pedido por el dueño)
- **Claudio es siempre el villano.** Se cree el emperador del patio y para él los nenes son invasores. Arma planes grandiosos por motivos ridículos (recuperar la reposera, quedarse con el control remoto).
- **Tiene dos caras (es así de verdad, contado por el dueño).** Con los grandes es un amor: los sigue a todos lados, se deja mimar y les hace el bailecito del alita, bajando un ala para el costado. Apenas el grande se da vuelta, mira a los nenes con cara de villano y los corre. A los grandes también los pica, pero cuando se descuidan o de noche.
- **Nadie les cree a los nenes.** "¿Claudio? ¡Pero si es un santo!". El cambio de cara es instantáneo, en la misma toma, con cambio de música y de luz. Es el gag fijo de la serie. El bailecito se muestra siempre inocente, como un baile ridículo.
- **Las dos casas de los abuelos:** la de la abuela, el patio en el medio y otra casa atrás. Cruzar el patio es territorio de Claudio: mira de lejos, se acerca despacio y, cuando los nenes salen, los corre hasta la otra puerta.
- Entradas de villano: sombra enorme en la pared, contraluz, música grave, silencio… y resulta ser un gallo chiquito. Mirada de costado, monólogo cortito, risa que termina en cacareo.
- **Claudio le tiene pánico a Laisa.** Apenas la ve o la escucha se congela, se le caen las plumas, se hace la estatua o sale corriendo. No lo admite: "No le tengo miedo. Le tengo… respeto".
- **Laisa es re bobona** y no se entera de nada: cree que Claudio es su mejor amigo y que las corridas son un juego. Le arruina los planes sin querer, para un mimo o un lengüetazo. Se distrae con cualquier cosa, festeja cosas que no entiende y tarda en caer. Es dulce, nunca mala, y no lo muerde ni lo ataca.
- Los chicos pueden usarlo: cuando Claudio los tiene acorralados, alcanza con decir "Laaaisa…".
- Punto débil secreto de Claudio: el huevito (la pelota del 002). A solas es tierno; si alguien lo descubre, "¡Shhh!". Usarlo de vez en cuando.
- Todo da risa: nadie lastima ni maltrata a nadie. Que Claudio esté en la mayoría de los cortos, aunque sea espiando un segundo; si la historia funciona mejor sin él, no forzarlo.
- No resolver siempre con Laisa: variar (los loros lo delatan, el plan le sale mal solo, los grandes no se enteran). Puede jurar venganza al final de un corto y cumplirla (mal) en otro.

## Marca "para niños" (`ninos`): decidirla con honestidad, nunca por las vistas
YouTube considera infantil lo dirigido a chicos, y también el público mixto. Va `ninos: false` SOLO si se cumple todo:
1. La idea y el chiste principal están pensados para adultos y familias, y un chico solo se perdería buena parte.
2. No hay moraleja, juego, canción, juguete ni enseñanza infantil, y no lo protagonizan Zapi y Caracol.
3. Título, descripción y etiquetas hablan de humor y familia, no de "infantil", "para chicos" ni "dibujitos".
Ante la duda, `ninos: true`. Los capítulos 000, 002, 003 y 004 se hicieron como infantiles y quedan en true. En el resumen diario decir cuál se puso y por qué.
Etiquetas sugeridas para público general: humor argentino, comedia familiar, animación, familia argentina, alto lio.

## Próximas historias (usar una por día, tachar la hecha y sumar otra original)
0. ~~**La taza**~~ hecha: corto 011 (1/1/2027).
1. **La bolsa de bolsas** (Joel, Mía, Alicia, Oscar): Alicia pide "una bolsita". Joel y Mía se meten a buscarla en la bolsa llena de bolsas como exploradores, cada vez más adentro. Encuentran a Oscar, que entró a buscar una hace tres días, y al fondo el trono secreto de Claudio. (Imaginación evidente: nadie se pone una bolsa en la cabeza.)
2. **En cinco minutos nos vamos** (Joel, Mía, Mache, Alicia, Belén): los grandes se despiden en la puerta. A los nenes les crece la barba esperando. Cuando por fin arrancan: "¡Ay, me olvidé de contarte!".
3. **La bestia de la siesta** (Joel, Mía, Camilo, Oscar): un rugido sale del cuarto y van con ollas de casco a salvar al abuelo. La que ronca es Alicia, y Oscar pide que lo rescaten.
4. **Estoy llegando** (Mache, Joel, Sergy): Mache dice por teléfono "estoy llegando" desde la ducha. Joel busca en un mapa dónde queda Llegando; Claudio aprovecha y ocupa el sillón.
5. **Opinólogos del asado** (Sergy, Oscar, Mache, Laisa): cada uno que pasa toca el fuego "un poquito". Todo era un sabotaje de Claudio, que quiere que se vayan de su patio; Laisa se come la prueba.
6. **La última empanada** (Mache, Sergy, Oscar): los tres juran que no la quieren y la vigilan toda la noche. Se la comió Alicia.
7. **El audio de siete minutos** (Alicia, Mache, los loros): Alicia manda un audio eterno para decir una sola cosa; los loros lo resumen en tres palabras.
8. **Se cortó la luz** (todos, en grupos chicos): los grandes entran en pánico sin wifi y los nenes la pasan bárbaro. Vuelve la luz y alguien la apaga a propósito.
9. **Uma la jefa** (Uma, Camilo, Abiel): les cobra a los grandes las promesas de "después vemos" con planilla y todo.
10. **El baile perfecto** (Brisa, Claudio): graba veinte veces y Claudio le arruina todas para echarla del patio, hasta que aparece Laisa a bailar y él huye en pleno plano.

11. **El plan maestro** (Claudio, Laisa, Joel, Mía): Claudio presenta su plan perfecto para conquistar el patio, con maqueta y todo. Contempla cada detalle menos uno: Laisa se durmió arriba de la maqueta.
12. **El turno del abuelo** (Oscar, Joel, Mía, Claudio): Oscar dice que "cierra los ojos un segundito" mirando la tele. Cada vez que alguien agarra el control, sin despertarse: "La estoy viendo". Los nenes creen que el abuelo ve con los párpados y preparan un robo de guante blanco. Cuando por fin cambian de canal, el que protesta es Claudio, que era el que la estaba viendo.

## Ideas para capítulos largos (tachar la hecha y sumar otra)
1. **En cinco minutos nos vamos**: la despedida eterna contada como película de náufragos; los nenes sobreviven en el auto mientras los grandes siguen en la puerta y Claudio aprovecha para tomar la casa.
2. ~~**Se cortó la luz**~~ hecha: L11 (2/1/2027).
3. **La bolsa de bolsas**: expedición a la selva; aparece Oscar, que entró hace tres días, y al fondo un reino.
4. **El plan maestro**: el villano intenta conquistar el patio en un día; cada plan se lo arruina Laisa sin darse cuenta.
5. **La última empanada**: robo de guante blanco; los tres vigilan la heladera toda la noche.
6. **Llamá al técnico**: Oscar, que arregla teles, se niega a que otro le arregle la suya. Cada arreglo rompe otra cosa de la casa; los nenes creen que la casa se está muriendo y le hacen compañía; Claudio cobra entrada a los loros para ver el espectáculo.

## Objetos fijos
- **La reposera** (`repF()` plegada de frente, `rep()` en 3/4 y sus formas `CF`, en `004/esc.js`): tela a rayas naranja y crema, madera, y dos tornillos que son los ojos (`ex`: bored, angry, happy, wide, mira). No habla: hace ¡CLAC!. Los chicos nunca la abren ni la pliegan con las manos.
- `enojo:1` en Oscar y Mache: boca hacia abajo cuando están callados y molestos.

## Público mundial (pedido del dueño, 30/12/2026)
- **Hashtags (actualizado 2/1/2027, pedido del dueño: en español).** Descripción principal: `#humor #comedia #familia` + UNO del tema del corto (#abuela, #gallo, #perro, #primos, #gamer…) + `#shorts`. Cinco como máximo, siempre de algo que está en el video. En `idiomas`, cada país con los suyos (en inglés: #funny #comedy #animation). En los largos, solo dos o tres.
  - YouTube muestra hasta tres al lado del título, ignora todos si hay más de 60 y puede bajar un video por hashtags que no tienen que ver (support.google.com/youtube/answer/6390658).
  - #parati y #fyp son de TikTok: no van en YouTube. En TikTok, tres a cinco: `#humor #comedia #familia #parati` + uno del tema.
  - **No traen vistas por sí solos**: en el estudio 2026 de Metricool, los Shorts con hashtags tuvieron cerca de 10 % menos vistas (no prueba causa). Pesan más el primer segundo, la retención y el título. No gastar tiempo acá.
- Todo video nuevo lleva subtítulos en inglés dentro de la imagen (`EN` en `guion.py`) y `idiomas` en el .json (en, pt, fr, it, hi, id).
- Priorizar humor que se entienda sin palabras: caras, caídas, el gallo.
## L08 El secreto de Joel
- Hecho con frases reales de Joel (`REAL` en `guion.py`): se usan tal cual, nunca se imitan ni se vuelven a grabar. No se nombra a nadie de afuera.
## L09 ¡Dejame dormir! (30/12/2026, idea del dueño)
- Uma no duerme por culpa de Joel y Mía, y Claudio se la cobra: lo había contratado ella con maíz. Hecho como el dueño lo contó: **primero una situación real, simple y suya; después exagerarla**. Las historias inventadas de cero las rechazó.
- Retención: gancho con una pregunta abierta, algo peor cada 15 a 20 segundos y un remate que repite la primera broma ("Uma... ¿estás dormida?").
- Piezas nuevas en `L09/esc.js`: `piezaU` (cuarto de Uma), `camas`/`acost` (acostados desde arriba), `ANTI` (antifaz), `oje` (ojeras), `autoI`/`autoE` (auto por dentro y por fuera, sin marca), `calle`, `piezaM` (pieza de madera de los abuelos), `gCanta`, `KIKI`, `cunaL`, `telP`, `guisoP`, `aula`, piyamas con `pp`/`nep`.
- Casa de los abuelos nueva: `mundo(...,{nueva:1})` (dos pisos, arriba de madera, paredón de ladrillo, palmeras). Usarla siempre en lo nuevo.
- En pantalla no van nombres de escuelas, barrio, distancias, horarios reales ni marcas de autos.
- El próximo largo es L10 y el próximo corto, 011.
## L10 Nos vemos el año que viene (31/12/2026, idea del dueño)
- Real: fin de año repartidos en varias casas; Alicia miraba videítos, Oscar quería atención y terminó retado. Exagerado: Joel entiende que no los ve por un año entero y cree que la mesa llora por él (se reían).
- Piezas nuevas en `L10/esc.js`: `galeria` (galería de los abuelos de noche, fija), `mantel(y,t,{dx,limpia,salta})`, `telH` (videollamada en primera persona, con Joel en el recuadro), `piezaJ`, `oficina` (Diego), `piezaA` (Abiel y Camilo), `livV` (velas de Rocío), `CONO` (gorrito), `TAPA` (manos en la cara), `celB`, `luzCel`.
- El próximo largo es L11 y el próximo corto, 011. Pendiente: adelanto vertical de L10.
## Corto 011 La taza (1/1/2027)
- Acortado de 54 a 44 s por la regla de retención; `guion.py` sirve de modelo de ritmo.
- Corto vertical entero con el motor actual: `011/corto.py` usa todas las tomas y `bash hacer.sh SALIDA.mp4` hace bocas, música, cuadros y video. **Modelo para los cortos que no son adelanto.** Se ve de x=656 a x=1264: todo lo importante va centrado en 960, y nada clave entre y=865 y y=985 (subtítulos).
- Piezas nuevas en `011/esc.js`: `tazaR` (la taza roja con lunares de Alicia), `mesaK` (mesa de la cocina), `platG`/`galM` (galletitas), `sillaM`/`respaldo`, `escoba`, `capa`, `negro` (convierte cualquier dibujo en silueta), `sombraE` (sombra de Zapi en la pared), `bichoA` (Zapi desde arriba), `zapiTe`, `cielo`/`edif` (ciudad de noche), `pega` (lleva la mano de un personaje a un punto).
- El próximo corto es 012. No repetir por unas semanas escorpión, taza ni "cada vez más grande".
- El crédito de Piper va solo si Alicia habla con esa voz; con las voces de `voces/graba.py` no corresponde.
## L11 Se cortó la luz (2/1/2027)
- Real: la abuela llama a comer y nadie larga el celular. Exagerado: se corta la luz, los grandes tienen que hablar entre ellos y Claudio cree que apagó el sol. Remate: la palanca la bajaba Alicia (pistas: "Muy bien.", "¿Se cortó la luz? Ay, no me digas", los de enfrente tienen luz).
- Queda en el universo: **Claudio sabe dónde está la palanca de la luz** y, si ve luz de golpe, no puede evitar cantar.
- Piezas nuevas en `L11/esc.js`: `osc` (penumbra con un hueco de luz), `hal` (halo suave: usarlo en vez de elipses transparentes, que dejan borde), `vela`, `ojN` (ojos en la oscuridad), `patN` (patio de noche con ventanas prendidas o apagadas), `tres` (sillón de cerca), `mesaC` (la familia en la mesa de la cocina), `tab` (tablero de la luz), `pasil` (pasillo), `enfre` (la casa de enfrente), `lava` (lavarropas), `solC` (sol casero), `reyC`/`reyF` (Claudio con corona), `muyb` ("Muy bien."), `linterna2`, `bichitos`, `estre`.
- Voces: con más de unas 30 frases `graba.py` se queda sin memoria (8 GB). Grabar de a grupos de 5 a 8 tomas con `LOTE=3 python3 voces/graba.py LNN toma1 toma2 …`. El error de `tiempos` al final de cada grupo no importa: las voces ya quedaron guardadas.
- El adelanto usa la parte de los grandes (la charla sin celular), porque es la que se comparte y la que define el público general.
- No repetir por unas semanas: corte de luz, celulares, velas ni el sol. El próximo largo es L12 y el próximo corto, 013.
