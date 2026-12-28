// LUX STUDIO · Arma solo las publicaciones diarias del feed de Binance. NO publica: deja el .txt y el .jpg en binance/AAAA-MM-DD/
// y después studio/binance.mjs (el único que habla con Binance, con su candado) los sube.
//   node studio/binance-auto.mjs serie       Bitcoin y ETH: un día el desafío, dos días después el resultado
//   node studio/binance-auto.mjs tendencia   la moneda que más se mueve hoy, cruzada con los titulares de las noticias
// Reglas: solo hechos calculados con precios públicos. Nada de señales, objetivos de precio ni promesas.
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import { spawn } from "node:child_process";

const MODO = process.argv[2];
if (!["serie", "tendencia"].includes(MODO)) { console.log("Falta el modo: serie o tendencia"); process.exit(1); }
const API = "https://data-api.binance.vision/api/v3/", ESTADO = "binance/estado.json", DIA = 864e5;
const hoy = process.env.FECHA || new Date(Date.now() - 3 * 36e5).toISOString().slice(0, 10);   // fecha argentina
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const leer = async (u) => { const r = await fetch(API + u, { signal: AbortSignal.timeout(20000) }); if (!r.ok) throw new Error("precios: " + r.status); return r.json(); };
const velas = async (s, i, n) => (await leer(`klines?symbol=${s}&interval=${i}&limit=${n}`)).map((k) => ({ t: k[0], h: +k[2], l: +k[3], c: +k[4], fin: k[6] }));
const cerradas = (v) => v.filter((k) => k.fin < Date.now());
const sig = (p, n = 4) => Number(p.toPrecision(n));
const num = (p) => { const [e, d] = (p >= 1000 ? String(Math.round(p)) : p >= 1 ? p.toFixed(2) : p.toFixed(Math.min(10, 3 - Math.floor(Math.log10(p))))).split("."); return e.replace(/\B(?=(\d{3})+(?!\d))/g, ".") + (d ? "," + d : ""); };
const pct = (x) => Math.abs(x).toFixed(1).replace(".", ",") + "%";
const PIE = "\n\nContenido educativo. No es asesoramiento financiero.\n";

// Zona donde el precio ya giró varias veces en los últimos 30 días (velas de 4 horas).
async function nivel(s) {
  const todas = await velas(s, "4h", 181), v = cerradas(todas), p = todas.at(-1).c;   // p = precio de ahora
  const tol = Math.max(0.006, Math.min(0.025, v.slice(-42).reduce((a, k) => a + (k.h - k.l) / k.c, 0) / 42 * 0.6)), W = 4;
  const lado = (r) => {
    const x = (k) => (r ? k.h : k.l), piv = [];
    for (let i = W; i < v.length - W; i++) { const z = v.slice(i - W, i + W + 1).map(x); if (x(v[i]) === (r ? Math.max(...z) : Math.min(...z)) && !(piv.length && i - piv.at(-1).i < 6)) piv.push({ i, p: x(v[i]) }); }
    return piv.map((a) => {
      let g = piv.filter((b) => Math.abs(b.p / a.p - 1) <= tol / 2);
      // Zona vigente: solo cuentan los toques posteriores a la última vela que cerró del otro lado.
      for (let j = 0; j < 5 && g.length; j++) { const t = r ? Math.max(...g.map((b) => b.p)) : Math.min(...g.map((b) => b.p)), roto = v.findLastIndex((k) => (r ? k.c > t : k.c < t)), q = g.filter((b) => b.i > roto); if (q.length === g.length) break; g = q; }
      if (!g.length) return { dist: 9 };
      const x2 = g.map((b) => b.p); return { r, min: Math.min(...x2), max: Math.max(...x2), n: g.length }; }).filter((z) => z.dist !== 9)
      .map((z) => ({ ...z, dist: r ? z.min / p - 1 : 1 - z.max / p })).filter((z) => z.dist > 0.001 && z.dist < 0.07);
  };
  const todos = [...lado(true), ...lado(false)], fuertes = todos.filter((z) => z.n >= 2);
  const z = (fuertes.length ? fuertes : todos).sort((a, b) => a.dist - 0.006 * a.n - (b.dist - 0.006 * b.n))[0];
  if (!z) return null;
  return { r: z.r, n: z.n, min: z.min, max: z.max, nivel: sig(z.r ? z.max : z.min), precio: p };
}
const dondeEsta = (z) => {
  const d = Math.abs(z.nivel / z.precio - 1) * 100;
  return `Está a ${pct(d)} de ${num(z.nivel)}, ${z.n > 1 ? `una zona donde ${z.r ? "frenó" : "rebotó"} ${z.n} veces en el último mes` : `un ${z.r ? "techo" : "piso"} del último mes`}.`;
};

async function serie(est) {
  const abierto = Object.entries(est.serie).filter(([, d]) => d && (Date.parse(hoy) - Date.parse(d.fecha)) / DIA >= 2).sort((a, b) => a[1].fecha.localeCompare(b[1].fecha))[0];
  if (abierto) {
    const [m, d] = abierto, v = (await velas(m + "USDT", "1d", 15)).filter((k) => k.t >= Date.parse(d.fecha)), c = cerradas(v);
    if (!c.length) throw new Error("todavía no hay cierres para el resultado");
    const pasa = (x) => (d.r ? x > d.nivel : x < d.nivel), punta = d.r ? Math.max(...v.map((k) => k.h)) : Math.min(...v.map((k) => k.l));
    const alla = d.r ? "arriba" : "abajo", aca = d.r ? "abajo" : "arriba", n = num(d.nivel);
    let t, tit;
    if (pasa(c.at(-1).c)) { tit = ["AL FINAL", "ROMPIÓ"]; t = `Rompió: el último cierre del día quedó en ${num(c.at(-1).c)}, ${alla} de ${n}.\n\nLo que confirma no es tocar el nivel, es cerrar del otro lado. Y aun así puede volver: por eso siempre se define antes cuánto se arriesga.`; }
    else if (c.some((k) => pasa(k.c))) { tit = ["ROMPIÓ…", "Y VOLVIÓ"]; t = `Cerró ${alla} de ${n}, pero no se sostuvo: el último cierre quedó en ${num(c.at(-1).c)}.\n\nPasa seguido. Un cierre ayuda, pero nunca es garantía.`; }
    else if (pasa(punta)) { tit = ["AL FINAL", "FUE TRAMPA"]; t = `Trampa: llegó hasta ${num(punta)}, pero ningún día cerró ${alla} de ${n}.\n\nLa mecha pasó, el cierre no. Esa es la diferencia que hay que mirar.`; }
    else { tit = ["NI ROMPIÓ", "NI TRAMPA"]; t = `Ni una ni la otra: no llegó a ${n}. Lo más cerca que estuvo fue ${num(punta)}, y sigue ${aca}.\n\nA veces la mejor lectura es esperar.`; }
    est.serie[m] = null; est.ultimo = m;
    return { m, z: d, tit, txt: `$${m}: así terminó el desafío del ${d.fecha.slice(8)}/${d.fecha.slice(5, 7)} 👀\n${t}\n\n¿Habías acertado? 👇\n\n#${m} #AnalisisTecnico #Trading${PIE}` };
  }
  const m = ["BTC", "ETH"].filter((x) => !est.serie[x]).sort((a) => (a === est.ultimo ? 1 : -1))[0];
  if (!m) return null;
  const z = await nivel(m + "USDT"); if (!z) throw new Error("sin una zona clara para " + m);
  est.serie[m] = { fecha: hoy, r: z.r, nivel: z.nivel, min: z.min, max: z.max }; est.vuelta = (est.vuelta || 0) + 1;
  const clave = [`La clave: no mires hasta dónde llega la mecha, mirá dónde cierra la vela.`, `Antes de decidir, esperá el cierre. Tocar el nivel no es romperlo.`, `Ojo con apurarse: una mecha del otro lado no alcanza, hace falta el cierre.`][est.vuelta % 3];
  return { m, z, tit: z.r ? ["¿ROMPE O", "ES TRAMPA?"] : ["¿REBOTA O", "SE CAE?"], txt: `$${m} otra vez cerca de una zona importante 👀\n${dondeEsta(z)}\n\n${clave}\n\n¿Vos qué decís: ${z.r ? "ROMPE o TRAMPA" : "REBOTA o SE CAE"}? 👇\nEn dos días vemos cómo terminó.\n\n#${m} #AnalisisTecnico #Trading${PIE}` };
}

const NOMBRES = { SOL: "Solana", XRP: "XRP|Ripple", DOGE: "Dogecoin", ADA: "Cardano", BNB: "BNB", TRX: "Tron", LINK: "Chainlink", AVAX: "Avalanche", SUI: "Sui", LTC: "Litecoin", ZEC: "Zcash", PEPE: "Pepe", SHIB: "Shiba", HYPE: "Hyperliquid", UNI: "Uniswap", AAVE: "Aave", XMR: "Monero", DOT: "Polkadot", TON: "Toncoin", NEAR: "NEAR Protocol", BCH: "Bitcoin Cash", TAO: "Bittensor", TRUMP: "TRUMP coin|memecoin TRUMP", ENA: "Ethena", ONDO: "Ondo", WLD: "Worldcoin", ARB: "Arbitrum", OP: "Optimism", ICP: "Internet Computer", XLM: "Stellar", HBAR: "Hedera", FIL: "Filecoin" };
const MEDIOS = ["https://es.cointelegraph.com/rss", "https://www.criptonoticias.com/feed/", "https://www.coindesk.com/arc/outboundfeeds/rss/", "https://cointelegraph.com/rss", "https://decrypt.co/feed"];
async function titulares() {
  const r = await Promise.allSettled(MEDIOS.map(async (u) => {
    const x = await (await fetch(u, { headers: { "User-Agent": "Mozilla/5.0" }, signal: AbortSignal.timeout(15000) })).text();
    return [...x.matchAll(/<item[\s>][\s\S]*?<\/item>/g)].map(([i]) => ({ t: (i.match(/<title>([\s\S]*?)<\/title>/) || [])[1] || "", f: Date.parse((i.match(/<pubDate>([\s\S]*?)<\/pubDate>/) || [])[1] || "") })).filter((i) => Date.now() - i.f < DIA * 1.5).map((i) => i.t);
  }));
  return r.map((x) => (x.status === "fulfilled" ? x.value : [])).filter((x) => x.length);
}
async function tendencia(est) {
  const NO = /^(BTC|ETH|USDC|FDUSD|TUSD|USDP|DAI|EUR|EURI|AEUR|USD1|USDE|XUSD|BFUSD|RLUSD|USDS|U|WBTC|WBETH|BNSOL|PAXG|XAUT|TRY|BRL|ARS|GBP|SPY\w*|QQQ\w*|NVDA\w*|TSLA\w*|AAPL\w*|\w+(UP|DOWN|BULL|BEAR))$/;
  const notas = await titulares();
  console.log("· medios leídos:", notas.length, "· titulares:", notas.flat().length);
  const prensa = (m) => { const re = new RegExp(`(^|[^\\p{L}\\p{N}])(${NOMBRES[m] || "\\$" + m})(?![\\p{L}\\p{N}])`, "iu"); const c = notas.map((n) => n.filter((t) => re.test(t)).length); return { n: c.reduce((a, b) => a + b, 0), medios: c.filter(Boolean).length }; };
  const recientes = (est.tendencia || []).filter((x) => (Date.parse(hoy) - Date.parse(x.fecha)) / DIA < 5).map((x) => x.m);
  const lista = (await leer("ticker/24hr")).filter((t) => /USDT$/.test(t.symbol) && +t.quoteVolume > 1.5e7).map((t) => ({ m: t.symbol.slice(0, -4), chg: +t.priceChangePercent, vol: +t.quoteVolume }))
    .filter((t) => /^[A-Z0-9]+$/.test(t.m) && !NO.test(t.m) && !recientes.includes(t.m)).map((t) => ({ ...t, ...prensa(t.m) }))
    .map((t) => ({ ...t, pts: Math.min(Math.abs(t.chg), 30) + 4 * t.medios + 3 * Math.log10(t.vol / 1.5e7) })).sort((a, b) => b.pts - a.pts);
  console.log(lista.slice(0, 6).map((t) => `  ${t.m} ${t.chg}% vol ${(t.vol / 1e6).toFixed(0)}M titulares ${t.n}/${t.medios} = ${t.pts.toFixed(1)}`).join("\n"));
  for (const t of lista.slice(0, 8)) {
    const dias = await velas(t.m + "USDT", "1d", 200), sem = dias.slice(-8);
    if (Math.max(...sem.map((k) => k.h)) / Math.min(...sem.map((k) => k.l)) > 2) { console.log("·", t.m, "se duplicó o se partió en una semana, se saltea"); continue; }
    if (dias.length < 180) { console.log("·", t.m, "es muy nueva, se saltea"); continue; }   // sin monedas recién salidas: son las más manipulables
    const z = await nivel(t.m + "USDT"); if (!z) { console.log("·", t.m, "sin zona clara"); continue; }
    est.tendencia = [...(est.tendencia || []), { m: t.m, fecha: hoy }].slice(-15);
    const mueve = Math.abs(t.chg) >= 3 ? `$${t.m} ${t.chg > 0 ? "sube" : "cae"} ${pct(t.chg)} en 24 horas 👀` : t.medios >= 2 ? `$${t.m} está en las noticias de hoy 👀` : `$${t.m} movió ${Math.round(t.vol / 1e6)} millones de dólares en Binance en 24 horas 👀`;
    const nota = t.medios >= 2 ? `\nHoy aparece en ${t.n} titulares de ${t.medios} medios cripto.` : "";
    const consejo = t.chg >= 3 ? "Antes de entrar por miedo a quedarte afuera, mirá si la vela cierra y si hay volumen." : t.chg <= -3 ? "Que haya caído no quiere decir que esté barata. Primero hay que ver si frena de verdad." : "Mucho movimiento no dice para dónde va. El gráfico y el riesgo van primero.";
    const calma = Math.abs(t.chg) < 3, op = calma ? (z.r ? ["ROMPE O", "ES TRAMPA"] : ["REBOTA O", "SE CAE"]) : t.chg > 0 ? ["SIGUE O", "SE DA VUELTA"] : ["REBOTA O", "SIGUE CAYENDO"];
    return { m: t.m, z, tit: ["¿" + op[0], op[1] + "?"], txt: `${mueve}${nota}\n${dondeEsta(z)}\n\n${consejo}\n\n¿Vos qué decís: ${op[0].replace(/ O$/, " o")} ${op[1].replace(/^ES /, "")}? 👇\n\n#${t.m} #Criptomonedas #AnalisisTecnico${PIE}` };
  }
  return null;
}

// Captura de LUX Criptos con la zona marcada. Solo lectura: no guarda ni opera nada.
async function captura({ m, z, tit }, salida) {
  const exe = [process.env.CHROME, "/usr/bin/google-chrome", "/usr/bin/chromium", "C:/Program Files/Google/Chrome/Application/chrome.exe"].find((f) => f && fs.existsSync(f));
  const perfil = fs.mkdtempSync(path.join(os.tmpdir(), "lux-")), puerto = 9400 + Math.floor(Math.random() * 400);
  const p = spawn(exe, [`--remote-debugging-port=${puerto}`, `--user-data-dir=${perfil}`, "--headless=new", "--no-sandbox", "--no-first-run", "--mute-audio", "about:blank"], { stdio: "ignore" });
  const limite = setTimeout(() => { console.log("✗ La captura tardó demasiado"); p.kill(); process.exit(1); }, 150000);
  try {
    let t; for (let i = 0; i < 80 && !t; i++) { try { t = (await (await fetch(`http://127.0.0.1:${puerto}/json`)).json()).find((x) => x.type === "page"); } catch {} await sleep(250); }
    const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise((r) => (ws.onopen = r));
    let n = 0; const espera = {}; ws.onmessage = (e) => { const d = JSON.parse(e.data), w = espera[d.id]; if (w) { delete espera[d.id]; d.error ? w[1](new Error(d.error.message)) : w[0](d.result); } };
    const send = (method, params = {}) => new Promise((a, b) => { espera[++n] = [a, b]; ws.send(JSON.stringify({ id: n, method, params })); });
    const ev = async (x) => { const r = await send("Runtime.evaluate", { expression: x, awaitPromise: true, returnByValue: true }); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text); return r.result.value; };
    const hasta = async (x, ms = 45000) => { const t0 = Date.now(); while (Date.now() - t0 < ms) { try { if (await ev(x)) return; } catch {} await sleep(300); } throw new Error("LUX no cargó: " + x.slice(0, 60)); };
    await send("Page.enable"); await send("Emulation.setDeviceMetricsOverride", { width: 1100, height: 930, deviceScaleFactor: 1.5, mobile: false });
    await send("Page.addScriptToEvaluateOnNewDocument", { source: `try{localStorage.setItem('luxTheme','dark');localStorage.setItem('lux-theme','dark')}catch(e){};
(function(){var R=function(u){return typeof u==='string'?u.replace('https://api.binance.com','https://data-api.binance.vision').replace(/wss:\\/\\/stream\\.binance\\.com(:9443)?/,'wss://data-stream.binance.vision'):u};
var F=window.fetch;window.fetch=function(i,o){if(typeof i==='string')i=R(i);else if(i&&i.url&&/binance\\.com/.test(i.url))i=new Request(R(i.url),i);return F.call(this,i,o)};
var X=XMLHttpRequest.prototype.open;XMLHttpRequest.prototype.open=function(m,u){arguments[1]=R(String(u));return X.apply(this,arguments)};
var W=window.WebSocket;var N=function(u,p){return p===undefined?new W(R(String(u))):new W(R(String(u)),p)};N.prototype=W.prototype;['CONNECTING','OPEN','CLOSING','CLOSED'].forEach(function(k){N[k]=W[k]});window.WebSocket=N;})();` });
    await send("Page.navigate", { url: "https://www.luxcriptos.com/probar" });
    await hasta("window.LuxChart&&LuxChart.getCandles&&LuxChart.getCandles().length>100"); await sleep(1500);
    if (await ev("document.documentElement.dataset.theme!=='dark'")) await ev("document.getElementById('lux-theme-toggle')?.click()");
    await ev(`chartStore.setSymbol(${JSON.stringify(m + "USDT")});chartStore.setTimeframe('4h');1`);
    const real = (await velas(m + "USDT", "4h", 1))[0].c;
    await sleep(3000); await hasta(`(()=>{const c=LuxChart.getCandles(),u=c.at(-1),a=c.at(-2);return c.length>100&&Math.abs(u.close/${real}-1)<.02&&[14400,14400000].includes(u.time-a.time)})()`);
    await ev(`(()=>{const s=document.createElement('style');s.textContent='#right-sidebar,#lux-stats-panel,#lux-demo-stats-panel,#lux-demo-banner,.lux-demo-banner,#lux-demo-trading-locked,#lux-theme-toggle,#lux-return-overlay,#lux-install-app,.lux-install-trigger,[class*="toast"]{display:none!important}';document.head.appendChild(s);
      const tapa=(t,ok)=>{let e=[...document.querySelectorAll('body *')].filter(n=>!/SCRIPT|STYLE/.test(n.tagName)&&n.textContent.includes(t)).pop();while(e&&e.parentElement&&!ok(e))e=e.parentElement;if(e&&e!==document.body&&e!==document.documentElement&&!e.querySelector('canvas'))e.style.setProperty('display','none','important')};
      tapa('Operaciones generadas',e=>/RESULTADOS/i.test(e.textContent)&&e.getBoundingClientRect().height>300);tapa('Analizá sin registrarte',e=>e.getBoundingClientRect().width>900);tapa('Operaciones demo',e=>e.getBoundingClientRect().height>45);
      const o=chartStore.state.indicators;Object.keys(o).filter(k=>o[k]&&k!=='volume').forEach(k=>chartStore.removeIndicator(k));window.dispatchEvent(new Event('resize'))})()`);
    await sleep(2500);
    await ev(`(()=>{const n=LuxChart.getCandles().length;LuxChart.getChartApi().timeScale().setVisibleLogicalRange({from:n-150,to:n+9})})()`); await sleep(1500);
    const fuente = (f) => fs.readFileSync(`studio/velas/fuentes/${f}.ttf`).toString("base64");
    const pos = await ev(`(async()=>{const f=new FontFace('Lx','url(data:font/ttf;base64,${fuente("LuxBlack")})');await f.load();document.fonts.add(f);
      const ser=LuxChart.getMainSeries(),a=ser.priceToCoordinate(${z.max}),b=ser.priceToCoordinate(${z.min});if(a==null||b==null)return null;
      const cv=[...document.querySelectorAll('canvas')].map(c=>c.getBoundingClientRect()).filter(r=>r.width>500&&r.height>300).sort((x,y)=>y.width*y.height-x.width*x.height)[0];
      if(!cv)return {error:[...document.querySelectorAll('canvas')].map(c=>{const r=c.getBoundingClientRect();return [r.left,r.top,r.width,r.height].map(Math.round)+''})};
      const top=cv.top+a-3,alto=Math.max(8,b-a+6),L=document.createElement('div');L.style.cssText='position:fixed;inset:0;z-index:2147483600;pointer-events:none;font-family:Lx';
      const arriba=top>cv.top+cv.height*.42,ty=arriba?cv.top+22:cv.top+cv.height*.56,som='paint-order:stroke;-webkit-text-stroke:10px #0a0e18;';
      const T=(t,x,y,s,c,al)=>'<div style="position:absolute;left:'+x+'px;top:'+y+'px;'+(al||'')+'font:'+s+'px/1.1 Lx;color:'+c+';'+som+'white-space:nowrap">'+t+'</div>';
      L.innerHTML='<div style="position:absolute;left:'+cv.left+'px;width:'+cv.width+'px;top:'+top+'px;height:'+alto+'px;background:rgba(246,200,68,.2);border-top:2px solid #f6c844;border-bottom:2px solid #f6c844;box-sizing:border-box"></div>'
       +T(${JSON.stringify(num(z.nivel))},cv.left+14,top-30,22,'#f6c844')
       +T(${JSON.stringify(tit[0])},cv.left+cv.width/2+40,ty,58,'#fff','transform:translateX(-50%);')+T(${JSON.stringify(tit[1])},cv.left+cv.width/2+40,ty+64,58,'#f6c844','transform:translateX(-50%);')
       +T('LUX CRIPTOS',cv.left+cv.width-190,cv.top+cv.height-92,24,'#f6c844');
      document.body.appendChild(L);return {top:Math.round(top),alto:Math.round(alto),cv:[cv.left,cv.top,cv.width,cv.height].map(Math.round)}})()`);
    if (!pos || pos.error || pos.top < pos.cv[1] - 5 || pos.top > pos.cv[1] + pos.cv[3]) throw new Error("la zona quedó fuera del gráfico " + JSON.stringify(pos));
    console.log("· zona dibujada:", JSON.stringify(pos)); await sleep(500);
    fs.writeFileSync(salida, Buffer.from((await send("Page.captureScreenshot", { format: "jpeg", quality: 93 })).data, "base64"));
    if (fs.statSync(salida).size < 60000) throw new Error("la imagen salió vacía");
    try { await send("Browser.close"); } catch {}
  } finally { clearTimeout(limite); setTimeout(() => { try { p.kill(); } catch {} }, 500).unref?.(); }
}

const base = `binance/${hoy}/${MODO}`;
const sacar = (x) => { if (process.env.GITHUB_OUTPUT) fs.appendFileSync(process.env.GITHUB_OUTPUT, `archivo=${x}\n`); };
if (fs.existsSync("publicados.txt") && fs.readFileSync("publicados.txt", "utf8").split("\n").some((l) => { const c = l.split("\t"); return c[1] === "binance" && c[2] !== "error" && c[4] === base + ".txt"; })) { console.log("· Ya salió hoy:", base); sacar(""); process.exit(0); }
const est = JSON.parse(fs.readFileSync(ESTADO, "utf8"));
if (process.env.NIVELES) { for (const m of process.env.NIVELES.split(",")) { const z = await nivel(m + "USDT"); console.log(m, z && { ...z, frase: dondeEsta(z) }); } process.exit(0); }
const pub = await (MODO === "serie" ? serie(est) : tendencia(est));
if (!pub) { console.log("· Hoy no hay nada para publicar en", MODO); sacar(""); process.exit(0); }
fs.mkdirSync(path.dirname(base), { recursive: true });
if (!process.env.SIN_FOTO) await captura(pub, base + ".jpg");
fs.writeFileSync(base + ".txt", pub.txt);
fs.writeFileSync("binance/estado.nuevo.json", JSON.stringify(est, null, 1) + "\n");   // pasa a estado.json recién cuando Binance confirma
sacar(base + ".txt"); console.log("✓ Listo:", base + ".txt\n" + pub.txt); process.exit(0);
