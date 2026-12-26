# LUX STUDIO: un video por día, automático

Todos los días a las **11:00 NY (13:00 ARG)** GitHub hace esto sin que tu PC esté prendida:

1. Abre `luxcriptos.com/probar` con tamaño de celular y sigue el guion del día (`studio/guiones/AAAA-MM-DD.json`).
2. Graba un video vertical 1080x1920 con textos grandes, marca LUX y aviso legal.
3. Lo guarda en `videos/AAAA-MM-DD/`, con el `.txt` del texto para publicar.
4. Lo publica en **YouTube Shorts** e **Instagram Reels** si están las claves, y lo anota en `publicados.txt`.
5. **TikTok:** lo subís a mano desde la carpeta del día hasta que TikTok apruebe la app.

## Formato de los videos: velas simuladas
`studio/generar.sh` hace el video con `studio/velas/render.py`: velas inventadas que se mueven tick a tick, títulos grandes, música y efectos propios, y una **portada** (`<id>.jpg`) que se carga en Instagram y YouTube. En TikTok la portada se elige a mano al publicar el borrador.

El guion es el de siempre (`scenes` con `hook`, `cap` y `end`) más un bloque opcional `velas`:

- `patron`: vela, tendencia, rango, lateral, posicion, volumen, sesiones, fomo, caida, medias, rsi, trampa, pullback, noticias, lista, zoom, ordenes u objetivos.
- `titulos`: dos líneas por escena (primero el gancho y después uno por cada `cap`). Lo que va entre `*asteriscos*` se pinta.
- `portada` (dos líneas), `gancho` (la pastilla de la portada), `final` (la pregunta del cierre) y `cta`.
- `datos`: opciones del patrón (por ejemplo `items` en `lista`).

- `lux`: gancho a la plataforma, **obligatorio en todos los videos**. `reto` son dos líneas cortas que invitan a hacer en LUX lo que se acaba de explicar (ej. `["MARCÁ VOS", "*LA ZONA*"]`). El cierre muestra el reto, el botón y `luxcriptos.com/probar`; la pregunta para comentar queda abajo, más chica. El texto del posteo repite la invitación con 👉. Prometer solo funciones que existan y no decir que la cuenta demo funciona sin registrarse.

**TikTok** usa otra versión, en `videos/AAAA-MM-DD/tiktok/` (video y texto): sin web ni invitación a registrarse, y cierra con la pregunta. Sus normas no permiten llevar gente afuera hacia servicios financieros de alto riesgo.

Si falta `velas`, se arma solo con los textos del guion. Para usar la grabación vieja de la plataforma: `"formato": "plataforma"`.
Para ver una hoja de control sin hacer el video: `python3 studio/velas/render.py <guion> <carpeta> --hoja`.

## Qué estilo funciona (dato del dueño y de las estadísticas, 24/12/2026)
"LUX la trampa" (videos/extras) rindió mucho mejor que los videos diarios anteriores. Es el estilo a seguir en los videos generados:
desafío con pregunta en el primer título (si lleva `?` aparece solo una cuenta regresiva), velas en movimiento, un giro, la explicación y una pregunta final para comentar.
Los videos que filma el dueño van aparte: no se reemplazan ni se cuentan en esta comparación.

## Reglas de contenido
Todo es educativo. No se muestran ganancias ni resultados, no hay promesas ni "comprá/vendé". El simulador oculta lo que "ganarías".

## Guiones
- Los 30 días están en `studio/calendario.mjs`. Para cargar más: agregá videos a la lista y corré `node studio/calendario.mjs <primer-fecha>`.
- Para sacar un día, borrá su `.json` y ese día no se publica nada.
- Para probar sin publicar: Actions → *LUX video diario* → *Run workflow*, con la fecha y "publicar" sin tildar.

## Conectar las cuentas (una sola vez)
**LUX (Trading real en vez de /probar)**
Cargá la misma clave en dos lugares: en Render como variable de entorno `LUX_STUDIO_TOKEN` y en GitHub Secrets como `LUX_STUDIO_TOKEN`.
Con esa clave, el grabador abre una sesión de **1 hora y solo lectura** en la cuenta de `LUX_STUDIO_EMAIL` (por defecto la del dueño). No puede operar, retirar, entrar a Admin ni enviar nada. Para cortarla, borrá la variable en Render.

El repo es **público**: las claves van solo en **Settings → Secrets and variables → Actions**, nunca en un archivo.

**YouTube**
1. En console.cloud.google.com, creá un proyecto y activá **YouTube Data API v3**.
2. Configurá la pantalla de consentimiento (Externo) y agregá tu mail como usuario de prueba. Después creá una credencial **ID de cliente OAuth** de tipo *App de escritorio*.
3. En tu PC, corré `node studio/youtube_token.mjs <CLIENT_ID> <CLIENT_SECRET>` y autorizá el canal de LUX.
4. Cargá estos Secrets: `YT_CLIENT_ID`, `YT_CLIENT_SECRET` y `YT_REFRESH_TOKEN`.

**Instagram** (cuenta profesional vinculada a una página de Facebook)
1. En developers.facebook.com, en una app con *Instagram Graph API*, generá un token de larga duración con los permisos `instagram_content_publish`, `instagram_basic` y `pages_show_list`.
2. Cargá estos Secrets: `IG_USER_ID` (el id de la cuenta de Instagram) e `IG_TOKEN`.

**Regla del dueño (26/12/2026):** cuando el video habla de algo que LUX tiene (bot, gráficos, indicadores), se lo nombra siempre como propio, en la voz, los carteles y el texto: «el bot de LUX Criptos», nunca «un bot». En TikTok y Binance también va el nombre, pero sin web. Solo quedan afuera los videos puramente educativos sobre algo que no tiene que ver con LUX.

**LUX es el protagonista (26/12/2026):** el objetivo de cada video es que pregunten «¿qué plataforma es esa?». El gráfico se muestra como LUX ANALYST, LUX IA responde en pantalla y al final aparece la plataforma real. Los desafíos se hacen con `studio/real/desafio.py` y un guion de `studio/real/guiones/`.
**Videos ya terminados:** se dejan en `videos/listos/AAAA-MM-DD/` (mp4, jpg, txt y la carpeta `tiktok/`) y ese día sale ese en lugar del automático. Los videos que graba el dueño van por acá.

## Reglas vigentes (26/12/2026, reemplazan a las anteriores)
- Del 27/12 al 2/1: sin publicidad directa de LUX (ni web, ni invitación, ni pantalla final de marca). Solo la marca chica arriba.
- Series: LUX CHALLENGE (desafíos), SIN FILTRO. TRADING (dueño a cámara), DENTRO DE LUX (grabaciones reales de la plataforma).
- No repetir formato dos días seguidos. No inventar experiencias del dueño. Preferir precios reales; si son simulados, decirlo.
- Revisar cada video terminado antes de dejarlo en `videos/listos/`.
- Los videos de la semana 1 se hacen con `studio/real/semana1/` (kit.py tiene las herramientas).
