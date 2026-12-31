# LUX DOCENTES · Redes (@lux.docentes en Instagram y TikTok)

Objetivo: que los docentes de CABA nos sigan porque encuentran información útil todos los días, y que terminen usando www.luxdocentes.com.
Este repositorio es PÚBLICO: nada de claves, datos personales, ni nombres de cuentas ajenas en archivos, mensajes de commit o publicaciones.

## Reglas que no se negocian
1. **Exactitud.** Fechas, puntajes, normas y trámites: sólo si se comprobaron en la fuente OFICIAL original (Ministerio de Educación de la Ciudad, Boletín Oficial, documentos IF/DI/RESOL). Una nota de prensa, un sindicato u otra cuenta sirven como pista, nunca como prueba. Si no se puede comprobar, no se publica.
2. Decir a quién alcanza (CABA, nivel, si es para titulares, interinos…). Nunca mezclar con Provincia de Buenos Aires.
3. Nada vencido como si fuera nuevo. Todo lo informativo lleva `vence`.
4. Escribir desde cero. No copiar textos, diseños, fotos ni videos de nadie. No nombrar otras cuentas ni personas.
5. **Prohibido promocionar cursos, postítulos, talleres o servicios de otros, y poner enlaces externos.** La única dirección permitida es www.luxdocentes.com. Se puede decir «Según el Ministerio de Educación de la Ciudad», sin enlace.
6. No inventar funciones, precios, testimonios, cantidad de usuarios ni resultados. Se dice «gratis», nunca «gratis para siempre».
7. Sin política partidaria, sin ataques a gremios, autoridades, familias o alumnos. En salarios y paritarias: sólo hechos oficiales.
8. Nada de fotos de personas de archivo, ni alumnos reales. Las pantallas usan datos inventados.
`reglas.mjs` controla parte de esto y el publicador saltea lo que no cumple. No aflojar el filtro para que pase una pieza: corregir la pieza.

## Qué hace LUX Docentes de verdad (no prometer otra cosa)
- **Pasar lista** desde el celular: presente, ausente, tarde o justificado; porcentajes y alumnos en riesgo; planilla en PDF o Excel.
- **Notas**: evaluaciones, promedios, boletines, planillas, cierre. Exporta a Excel.
- **Asistente IA**: se le pide con palabras propias; arma planificaciones, secuencias, evaluaciones (tema A y B), rúbricas, informes, presentaciones en PowerPoint, crucigramas, sopas de letras, ejercicios con respuestas, diplomas, placas; arma grupos y muestra cómo viene el curso. El docente siempre revisa antes de entregar. Los nombres de los alumnos cargados se reemplazan por códigos antes de salir a la IA.
- **Informes**: a partir de los datos cargados, para uno o todo el curso; también copia el modelo Word de la escuela.
- **Horario, agenda y recordatorios. Libro de temas. Mis licencias** (registro personal). **Mis documentos.**
- **Calculadora salarial** (CABA: estimación). **Normativa y enlaces** oficiales reunidos.
- **Comunidad**: muro, grupos y chat entre colegas.
No decir qué empresa o modelo de IA hay detrás.

## Cómo se arma una pieza
`contenido/ID.json` (ID = número siguiente + tema; ejemplos completos: `08-puntaje`, `09-fechas-2027`, `10-pasar-lista`):
- `cat`: info, consejo, lux o comunidad. Si es info: `fuentes` (direcciones oficiales leídas) y `verificado` (fecha).
- `tema`: azul, verde, violeta, rojo o papel. Alternar.
- `placas` (1080x1350): t = portada, lista, fechas, dato, compara, texto, cierre. `historia` (1080x1920): una placa.
- `texto`: descripción de Instagram, con una pregunta o invitación y www.luxdocentes.com de forma natural. Hasta 8 etiquetas.
- `video.escenas`: gancho, texto, dato, lista, fechas, chat, pantalla, cierre; `voz` es lo que se dice, `sub` lo que se lee si difiere (números). `texto_tiktok` corto.
- Escena `pantalla`: `pantalla` = archivo de `estudio/pantallas/` sin .jpg, `foco` [x%, y%], `zoom`, `toque`: 1 marca el toque.

```
node docentes/estudio/placas.mjs docentes/contenido/ID.json        # placas; después MIRARLAS
node docentes/estudio/video.mjs docentes/contenido/ID.json hoja    # hoja de cuadros sin voz; MIRARLA
python3 docentes/estudio/voz.py docentes/contenido/ID.json         # voz y tiempos (Qwen3-TTS, Apache 2.0)
node docentes/estudio/video.mjs docentes/contenido/ID.json         # video final
node docentes/agregar.mjs ID --fecha AAAA-MM-DD --vence AAAA-MM-DD [--reel]
node docentes/reglas.mjs                                           # tiene que decir «Todo en regla»
```
En Linux hace falta: ffmpeg, fonts-noto-color-emoji, Chrome (o `npx playwright install chromium`).

## Estilo
Hablar como un colega: voseo, frases cortas, cero tono institucional. Gancho en los primeros 2 segundos. Videos de 20 a 45 s, texto grande, ritmo. Variar gancho, estructura, colores y formato: no repetir dos días seguidos el mismo tipo. Las siglas y números se escriben en `voz` como se dicen. Se puede hacer un video a medida con otro HTML si queda mejor, pero siempre legible, con subtítulos y el cierre con la web.
Mezcla semanal orientativa: 4 de información, 2 de herramientas de LUX, 1 de humor o pregunta.

## Colas y salida
`cola.json` (Instagram, 18:10 de Argentina, una publicación y su historia) y `tiktok.json` (TikTok, 19:15, llega como borrador al dueño). Primero sale lo que tiene `fecha` de hoy o anterior; después lo permanente. Lo vencido no sale. `publicados.txt` es el registro: no editarlo. `estadisticas.json`: números de Instagram.

## Qué funciona
(Se completa con los números.)

## Temas ya usados / por hacer
Usados: puntaje 2027, fechas 2027, pasar lista.
Por investigar y comprobar: feriados nacionales 2027; inscripción anual ordinaria (abril) paso a paso; qué cambia en licencias 2027; concursos en años pares e impares; ascenso: ahora hay que anotarse; 90 % de asistencia y concepto; traslados y permutas con 2 años; actos públicos en línea: cómo participar; toma de posesión de febrero por nivel; jornadas y EMI 2027; reconsideración de puntaje: plazos; salario: sólo con acta oficial.
