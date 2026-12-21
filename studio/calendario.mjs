// LUX STUDIO · Calendario de videos (uno por día).
// Arma studio/guiones/AAAA-MM-DD.json a partir de la lista de abajo.
//   node studio/calendario.mjs 2026-12-22      (fecha del primer video)
//
// REGLAS DE CONTENIDO (TikTok / Instagram / YouTube):
//   - Educativo. NUNCA ganancias, resultados, capturas de saldo, "hacete rico", promesas.
//   - NUNCA "comprá" / "vendé" / señales. Siempre "practicá en el simulador".
//   - Siempre el aviso: contenido educativo, no es asesoramiento financiero.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const DIR = path.join(path.dirname(fileURLToPath(import.meta.url)), "guiones");
const T30 = "Trading en 30 segundos";
const TAGS = ["trading", "aprendetrading", "analisistecnico", "educacionfinanciera", "traderprincipiante", "criptomonedas"];
const FIN = { title: "Seguí la serie<br>*Trading en 30 segundos*", sub: "Practicá gratis en luxcriptos.com" };

// Escenas: [texto, acción opcional]. La acción mueve el gráfico (activo / temporalidad) para que el video tenga vida.
function v(slug, serie, symbol, tf, hook, caps, caption, tags, end) {
  return {
    slug, serie, symbol, tf,
    scenes: [
      { dur: 3.4, hook },
      ...caps.map(([cap, act], i) => ({ dur: cap.length > 70 ? 5.0 : 4.4, ...(i === 0 ? { hook: "" } : {}), ...(act ? { do: act } : {}), cap })),
      { dur: 3.8, end: end || FIN },
    ],
    post: { caption, hashtags: [...new Set([...(tags || []), ...TAGS])].slice(0, 10) },
  };
}

const VIDEOS = [
  // 1-3: los tres primeros (ya revisados)
  { file: "001-stop-loss" }, { file: "002-temporalidades" }, { file: "003-modo-foco" },

  v("velas", T30, "BTCUSDT", "1h", "¿Qué te dice *una sola vela*? 🕯️", [
    ["El *cuerpo* es la distancia entre la apertura y el cierre."],
    ["Las *mechas* muestran hasta dónde llegó el precio… y volvió.", "S.tf('4h')"],
    ["Mecha larga = el mercado *rechazó* ese precio."],
    ["Una vela sola no alcanza: mirá *el contexto* de las anteriores.", "S.tf('1h')"],
  ], "Cada vela cuenta una pelea entre compradores y vendedores. 🕯️\nCuerpo = apertura → cierre. Mechas = hasta dónde llegó el precio y fue rechazado.\n\nSerie «Trading en 30 segundos».", ["velasjaponesas"]),

  v("tendencia", T30, "ETHUSDT", "4h", "¿Cómo saber si hay *tendencia*? 📈", [
    ["Tendencia alcista: *máximos y mínimos cada vez más altos.*"],
    ["Bajista: *máximos y mínimos cada vez más bajos.*", "S.tf('1d')"],
    ["Si no hay ni una ni otra, el mercado está *lateral.*"],
    ["Tip: operar *a favor* de la tendencia suele ser más simple que contra ella.", "S.tf('4h')"],
  ], "Tendencia en 30 segundos 📈\nAlcista: máximos y mínimos más altos. Bajista: más bajos. Si no, lateral.\n\nSerie «Trading en 30 segundos».", ["tendencia"]),

  v("soportes", T30, "BTCUSDT", "4h", "Soporte y resistencia<br>*explicado fácil* 🧱", [
    ["*Soporte:* zona donde el precio frenó la caída varias veces."],
    ["*Resistencia:* zona donde frenó la subida.", "S.tf('1d')"],
    ["Son *zonas*, no líneas exactas. Dales un margen."],
    ["Cuantas más veces se respetó, *más importante* es la zona.", "S.tf('4h')"],
  ], "Soportes y resistencias sin vueltas 🧱\nSon zonas donde el precio reaccionó antes. Pensalas como zonas, no como líneas exactas.\n\nSerie «Trading en 30 segundos».", ["soportesyresistencias"]),

  v("regla-1", T30, "BTCUSDT", "15m", "La regla que usan<br>*los que duran* en trading 🛡️", [
    ["Arriesgar solo un *porcentaje chico* de tu cuenta por operación."],
    ["Muchos usan *1%*: con 1.000 USD, el riesgo máximo es 10 USD.", "S.cap('');S.click('#sim-trading-btn')"],
    ["El tamaño de la posición sale de *la distancia al stop loss.*"],
    ["Así una mala racha *no te saca del juego.*"],
  ], "La regla del 1% 🛡️\nDefinís cuánto arriesgás por operación y el tamaño sale de la distancia al stop loss. Una mala racha no te saca del juego.\n\nPracticalo gratis en el simulador de luxcriptos.com", ["gestionderiesgo"]),

  v("riesgo-beneficio", T30, "ETHUSDT", "1h", "¿Qué es el *riesgo/beneficio*? ⚖️", [
    ["Compara *cuánto arriesgás* con la distancia a tu objetivo."],
    ["1:2 = el objetivo está al *doble de distancia* que el stop.", "S.tf('15m')"],
    ["No asegura nada: es una forma de *ordenar* tus decisiones."],
    ["Definilo *antes* de entrar, nunca en el medio.", "S.tf('1h')"],
  ], "Riesgo / beneficio en 30 segundos ⚖️\nEs la relación entre la distancia al stop y la distancia al objetivo. Se define antes de entrar.\n\nSerie «Trading en 30 segundos».", ["gestionderiesgo"]),

  v("volumen", T30, "BTCUSDT", "1h", "El dato que muchos<br>*ignoran:* el volumen 📊", [
    ["El volumen muestra *cuánto se operó* en cada vela."],
    ["Un movimiento con *volumen alto* tiene más participación.", "S.tf('4h')"],
    ["Una ruptura con *volumen bajo* merece más dudas."],
    ["Usalo para *confirmar*, no como señal sola.", "S.tf('1h')"],
  ], "Volumen 📊\nTe dice cuánta gente participó en un movimiento. Sirve para confirmar, no como señal sola.\n\nSerie «Trading en 30 segundos».", ["volumen"]),

  v("sesiones", T30, "BTCUSDT", "15m", "El mercado tiene<br>*horarios* ⏰", [
    ["*Asia:* suele ser la sesión más tranquila."],
    ["*Londres* abre 3:00 NY (5:00 ARG): entra más volumen.", "S.tf('5m')"],
    ["*Nueva York* abre 9:30 NY (11:30 ARG) en acciones: mucho movimiento.", "S.tf('15m')"],
    ["Conocer el horario te ayuda a entender *por qué* se mueve."],
  ], "Sesiones del mercado ⏰\nAsia, Londres (3:00 NY / 5:00 ARG) y Nueva York (9:30 NY / 11:30 ARG). Cada una tiene su ritmo.\n\nSerie «Trading en 30 segundos».", ["forex", "nuevayork"]),

  v("fomo", T30, "SOLUSDT", "15m", "*FOMO:* el enemigo<br>silencioso 😰", [
    ["Ver una vela enorme y entrar *por miedo a quedarte afuera.*"],
    ["Casi siempre es entrar *tarde* y sin plan.", "S.tf('5m')"],
    ["Si no estaba en tu plan, *dejala pasar.*"],
    ["El mercado abre *todos los días.* Va a haber otra.", "S.tf('15m')"],
  ], "FOMO 😰\nEntrar por miedo a quedarte afuera suele ser entrar tarde y sin plan. Si no estaba en tu plan, dejala pasar.\n\nSerie «Trading en 30 segundos».", ["psicologiadeltrading"]),

  v("plan", T30, "BTCUSDT", "4h", "3 preguntas antes de<br>*cada operación* ✅", [
    ["1. ¿*Dónde* me equivoco? (stop loss)"],
    ["2. ¿*Cuánto* arriesgo si pasa?", "S.tf('1h')"],
    ["3. ¿*Por qué* entro? Si no lo podés explicar, no entres."],
    ["Escribilo *antes.* Después no vale.", "S.tf('4h')"],
  ], "Checklist antes de entrar ✅\n1) ¿Dónde me equivoco? 2) ¿Cuánto arriesgo? 3) ¿Por qué entro?\n\nSerie «Trading en 30 segundos».", ["plandetrading"]),

  v("diario", T30, "ETHUSDT", "1d", "El hábito que más<br>*te enseña* 📓", [
    ["Un *diario de trading:* anotar cada operación."],
    ["Por qué entraste, dónde estaba el stop y *qué sentiste.*", "S.tf('4h')"],
    ["En un mes vas a ver *tus errores repetidos.*"],
    ["No se mejora lo que *no se mide.*", "S.tf('1d')"],
  ], "Diario de trading 📓\nAnotá por qué entraste, dónde estaba el stop y qué sentiste. En un mes vas a ver tus patrones.\n\nSerie «Trading en 30 segundos».", ["plandetrading"]),

  v("apalancamiento", T30, "BTCUSDT", "15m", "Apalancamiento:<br>*arma de doble filo* ⚠️", [
    ["Te deja abrir una posición *más grande* que tu saldo."],
    ["Pero las pérdidas *también se agrandan.*", "S.tf('5m')"],
    ["Más apalancamiento = el precio necesita moverse *menos* para liquidarte."],
    ["Si empezás, *practicá primero* en un simulador.", "S.tf('15m')"],
  ], "Apalancamiento ⚠️\nAgranda la posición… y también las pérdidas. Si estás empezando, practicá primero en un simulador.\n\nSerie «Trading en 30 segundos».", ["apalancamiento", "gestionderiesgo"]),

  v("liquidacion", T30, "ETHUSDT", "15m", "¿Qué es que te<br>*liquiden*? 💥", [
    ["Con apalancamiento, el broker *cierra tu posición* si el margen no alcanza."],
    ["Pasa cuando el precio va en contra *más de lo que aguanta* tu margen.", "S.tf('5m')"],
    ["Un *stop loss* bien puesto te saca antes, con una pérdida que ya conocías."],
    ["Regla: que el stop esté *siempre antes* que la liquidación.", "S.tf('15m')"],
  ], "Liquidación 💥\nEs el cierre forzado cuando el margen no alcanza. El stop loss tiene que estar siempre antes.\n\nSerie «Trading en 30 segundos».", ["apalancamiento", "gestionderiesgo"]),

  v("comisiones", T30, "BTCUSDT", "5m", "El costo que *no ves*<br>al operar 💸", [
    ["Cada operación paga *comisión* (y a veces spread)."],
    ["En temporalidades chicas, ese costo *pesa mucho más.*", "S.tf('1m')"],
    ["Operar mucho no es operar mejor: *los costos suman.*"],
    ["Revisalos *antes* de elegir tu estilo.", "S.tf('15m')"],
  ], "Comisiones y spread 💸\nEn temporalidades chicas pesan mucho más. Operar más no es operar mejor.\n\nSerie «Trading en 30 segundos».", ["trading"]),

  v("medias", T30, "BTCUSDT", "4h", "Medias móviles<br>*en 30 segundos* 〰️", [
    ["Una media móvil es el *precio promedio* de las últimas velas."],
    ["Sirve para ver la *dirección* del mercado de un vistazo.", "S.tf('1d')"],
    ["Va *atrasada:* reacciona después que el precio."],
    ["Es una ayuda para leer el gráfico, *no una señal mágica.*", "S.tf('4h')"],
  ], "Medias móviles 〰️\nPromedian el precio y muestran la dirección. Van atrasadas: son ayuda, no señal mágica.\n\nSerie «Trading en 30 segundos».", ["mediasmoviles", "indicadores"]),

  v("rsi", T30, "ETHUSDT", "1h", "¿Qué mide el *RSI*? 🌡️", [
    ["Mide la *fuerza* de los últimos movimientos, de 0 a 100."],
    ["Arriba de 70 se dice *sobrecompra*; abajo de 30, *sobreventa.*", "S.tf('4h')"],
    ["Ojo: en tendencia fuerte puede quedarse ahí *mucho tiempo.*"],
    ["Combinalo con *soportes, resistencias y tendencia.*", "S.tf('1h')"],
  ], "RSI 🌡️\nMide la fuerza del movimiento de 0 a 100. En tendencias fuertes puede quedarse en extremos mucho tiempo.\n\nSerie «Trading en 30 segundos».", ["rsi", "indicadores"]),

  v("ruptura-falsa", T30, "BTCUSDT", "15m", "La trampa de la<br>*ruptura falsa* 🪤", [
    ["El precio pasa una zona… y *vuelve a entrar* enseguida."],
    ["Muchos entran en la vela de la ruptura y *quedan atrapados.*", "S.tf('5m')"],
    ["Esperar el *cierre de la vela* filtra varias falsas."],
    ["Y el *stop loss* te cuida cuando igual sale mal.", "S.tf('15m')"],
  ], "Ruptura falsa 🪤\nEl precio rompe una zona y vuelve a entrar. Esperar el cierre de la vela filtra varias.\n\nSerie «Trading en 30 segundos».", ["breakout"]),

  v("pullback", T30, "SOLUSDT", "1h", "¿Qué es un *pullback*? ↩️", [
    ["Un *retroceso* dentro de una tendencia."],
    ["El precio *descansa* antes de seguir… o no.", "S.tf('4h')"],
    ["Muchos traders esperan el pullback en vez de *perseguir* el precio."],
    ["Si rompe la estructura, ya *no es pullback.*", "S.tf('1h')"],
  ], "Pullback ↩️\nUn retroceso dentro de una tendencia. Si rompe la estructura, ya no es pullback.\n\nSerie «Trading en 30 segundos».", ["tendencia"]),

  v("pausa", T30, "BTCUSDT", "1h", "Después de una pérdida,<br>*hacé esto* 🧘", [
    ["*Pausa.* No abras otra para \"recuperar\"."],
    ["La operación de venganza es la que *más duele.*", "S.tf('15m')"],
    ["Revisá: ¿seguiste tu plan? Si sí, *era parte del juego.*"],
    ["Volvé cuando estés *tranquilo,* no antes.", "S.tf('1h')"],
  ], "Después de una pérdida 🧘\nPausa. Nada de operar para recuperar. Revisá si seguiste el plan y volvé tranquilo.\n\nSerie «Trading en 30 segundos».", ["psicologiadeltrading"]),

  v("simulador", "Herramientas LUX #2", "BTCUSDT", "15m", "Practicá trading<br>*sin arriesgar plata* 🎮", [
    ["El *simulador de LUX* usa precios reales."],
    ["Elegís una cuenta de práctica de *5K a 100K.*", "S.cap('');S.click('#sim-trading-btn')"],
    ["Ponés stop loss y ves *cuánto arriesgás* antes de entrar."],
    ["Ideal para *probar tu plan* antes de usar dinero real."],
  ], "Simulador de trading 🎮\nPrecios reales, cuentas de práctica de 5K a 100K y riesgo calculado antes de entrar.\n\nHerramientas LUX #2 · Gratis en luxcriptos.com", ["simulador", "herramientasdetrading"],
    { title: "Probalo gratis en<br>*luxcriptos.com*", sub: "Seguinos para más herramientas" }),

  v("lateral", T30, "ETHUSDT", "1h", "Mercado *lateral:*<br>qué tener en cuenta ↔️", [
    ["El precio rebota entre *un techo y un piso.*"],
    ["Las estrategias de tendencia suelen *sufrir* acá.", "S.tf('15m')"],
    ["Marcá el rango y fijate *de qué lado sale.*"],
    ["A veces, *no operar* también es una decisión.", "S.tf('1h')"],
  ], "Mercado lateral ↔️\nRebota entre techo y piso. Marcá el rango y mirá de qué lado sale. No operar también es decisión.\n\nSerie «Trading en 30 segundos».", ["rango"]),

  v("top-down", T30, "BTCUSDT", "1d", "Analizá *de arriba<br>hacia abajo* 🔭", [
    ["Empezá por el *diario:* ¿hacia dónde va?"],
    ["Bajá a *4 horas:* ¿dónde están las zonas clave?", "S.tf('4h')"],
    ["Terminá en *15 minutos* para ver el detalle.", "S.tf('15m')"],
    ["Así no te perdés en el *ruido* de los gráficos chicos.", "S.tf('1d')"],
  ], "Análisis top-down 🔭\nDiario para la dirección, 4H para las zonas, 15M para el detalle.\n\nSerie «Trading en 30 segundos».", ["temporalidades"]),

  v("ordenes", T30, "BTCUSDT", "15m", "Orden *a mercado* vs<br>orden *limit* 🧾", [
    ["*A mercado:* entrás ya, al precio que haya."],
    ["*Limit:* elegís el precio y esperás que llegue.", "S.cap('');S.click('#sim-trading-btn')"],
    ["La limit puede *no ejecutarse* si el precio no llega."],
    ["Probá las dos en el *simulador* para entenderlas."],
  ], "Tipos de orden 🧾\nA mercado: entrás ya. Limit: elegís el precio y esperás. Probalas en el simulador.\n\nSerie «Trading en 30 segundos».", ["trading"]),

  v("parciales", T30, "ETHUSDT", "4h", "¿Qué es *tomar parciales*? ✂️", [
    ["Cerrar *una parte* de la posición antes del objetivo final."],
    ["Muchos después mueven el *stop a la entrada.*", "S.tf('1h')"],
    ["Reduce el riesgo de lo que *queda abierto.*"],
    ["Como todo: definilo *en tu plan,* antes de entrar.", "S.tf('4h')"],
  ], "Parciales ✂️\nCerrar una parte antes del objetivo y, muchas veces, mover el stop a la entrada. Siempre definido en el plan.\n\nSerie «Trading en 30 segundos».", ["gestionderiesgo"]),

  v("noticias", T30, "BTCUSDT", "5m", "Ojo con las<br>*noticias económicas* 📰", [
    ["Datos como el *empleo de EE.UU.* o las *tasas* mueven todo."],
    ["En esos minutos el precio puede *saltar* sin aviso.", "S.tf('1m')"],
    ["Mirá el *calendario económico* antes de operar."],
    ["Si no sabés qué sale hoy, *averigualo primero.*", "S.tf('15m')"],
  ], "Noticias económicas 📰\nEmpleo, inflación, tasas: pueden mover el precio de golpe. Revisá el calendario antes de operar.\n\nSerie «Trading en 30 segundos».", ["noticias", "macroeconomia"]),

  v("paciencia", T30, "BTCUSDT", "1d", "No tenés que operar<br>*todos los días* ⏳", [
    ["A veces el mercado *no muestra nada claro.*"],
    ["Forzar operaciones suele traer *errores.*", "S.tf('4h')"],
    ["Esperar tu configuración *también es trabajo.*"],
    ["La paciencia es una *habilidad:* se entrena.", "S.tf('1d')"],
  ], "Paciencia ⏳\nNo hace falta operar todos los días. Esperar tu configuración también es trabajo.\n\nSerie «Trading en 30 segundos».", ["psicologiadeltrading"]),

  v("repaso", T30, "BTCUSDT", "4h", "5 reglas para<br>*empezar bien* 🧭", [
    ["1. Stop loss *siempre*, antes de entrar."],
    ["2. Arriesgá un *% chico* por operación.", "S.tf('1d')"],
    ["3. Mirá la *temporalidad mayor* primero."],
    ["4. Llevá un *diario.* 5. Practicá en *simulador.*", "S.tf('4h')"],
  ], "5 reglas para empezar 🧭\nStop loss siempre · % chico por operación · temporalidad mayor primero · diario · simulador.\n\nSerie «Trading en 30 segundos» · repaso.", ["gestionderiesgo"]),

  v("cripto-247", T30, "ETHUSDT", "1h", "Cripto *no duerme* 🌙", [
    ["Las criptomonedas operan *24/7*, fines de semana incluidos."],
    ["El fin de semana suele haber *menos volumen.*", "S.tf('4h')"],
    ["Con menos volumen, los movimientos pueden ser *más bruscos.*"],
    ["Que esté abierto *no significa* que tengas que operar.", "S.tf('1h')"],
  ], "Cripto 24/7 🌙\nOpera todos los días, pero el fin de semana suele tener menos volumen. Que esté abierto no obliga a operar.\n\nSerie «Trading en 30 segundos».", ["bitcoin", "ethereum"]),

  v("objetivos", T30, "BTCUSDT", "15m", "¿Dónde poner<br>*el objetivo*? 🎯", [
    ["Una opción: en la *próxima zona* importante."],
    ["Si el objetivo está más cerca que el stop, *revisá el plan.*", "S.tf('1h')"],
    ["El objetivo se define *antes* de entrar, igual que el stop."],
    ["Practicalo dibujando la posición en *el gráfico de LUX.*", "S.tf('15m')"],
  ], "Objetivo (take profit) 🎯\nUsá la próxima zona importante y definilo antes de entrar, igual que el stop.\n\nSerie «Trading en 30 segundos».", ["takeprofit"]),
];

export function generar(desde) {
  fs.mkdirSync(DIR, { recursive: true });
  const d0 = new Date(desde + "T12:00:00Z");
  VIDEOS.forEach((g, i) => {
    const d = new Date(d0.getTime() + i * 86400000).toISOString().slice(0, 10);
    const file = path.join(DIR, d + ".json");
    let G;
    if (g.file) { G = JSON.parse(fs.readFileSync(path.join(DIR, "base", g.file + ".json"), "utf8")); }
    else { G = { ...g }; delete G.slug; }
    G.id = d + "-" + (g.file ? g.file.replace(/^\d+-/, "") : g.slug);
    fs.writeFileSync(file, JSON.stringify(G, null, 2) + "\n");
  });
  console.log(`✓ ${VIDEOS.length} guiones desde ${desde}`);
}
if (process.argv[2]) generar(process.argv[2]);
