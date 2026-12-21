// LUX STUDIO · fábrica de videos verticales (Reels / TikTok / Shorts) a partir de la plataforma real.
//
// Uso:   node tools/lux_studio/studio.mjs <guion.json> [carpeta_salida]
// Sale:  <salida>/<id>.mp4  (1080x1920)  +  <salida>/<id>.txt (texto de la publicación + hashtags)
//
// Cómo funciona: abre luxcriptos.com/probar en un Chrome invisible con tamaño de celular, sigue el
// guion (cambia temporalidad, abre el simulador, etc.), le pone encima textos grandes y la marca LUX,
// graba la pantalla cuadro por cuadro y arma el MP4 con ffmpeg. No usa la base de datos: es la demo pública.
//
// Variables opcionales:  CHROME=ruta/al/chrome   FFMPEG=ruta/al/ffmpeg   LUX_URL=https://...
// Reglas de contenido (TikTok/Instagram): educativo. NUNCA ganancias, promesas ni "comprá/vendé".
import { spawn, spawnSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const [guionPath, outArg] = process.argv.slice(2);
if (!guionPath) { console.log("uso: node studio.mjs <guion.json> [salida]"); process.exit(1); }
const G = JSON.parse(fs.readFileSync(guionPath, "utf8"));
const OUT = path.resolve(outArg || path.join(path.dirname(guionPath), "..", "salida"));
fs.mkdirSync(OUT, { recursive: true });
// Con LUX_STUDIO_TOKEN graba el Trading REAL (sesión de grabación de 1 h, solo lectura); sin él, la demo /probar.
const BASE = (process.env.LUX_BASE || "https://www.luxcriptos.com").replace(/\/$/, "");
const TOKEN = process.env.LUX_STUDIO_TOKEN || "";
const URL = process.env.LUX_URL || (TOKEN ? BASE + "/trading" : BASE + "/probar");
const CHROME = process.env.CHROME || (process.platform === "win32"
  ? "C:/Program Files/Google/Chrome/Application/chrome.exe"
  : (["google-chrome", "google-chrome-stable", "chromium-browser", "chromium"].find((b) => spawnSync("which", [b]).status === 0) || "google-chrome"));
const FFMPEG = process.env.FFMPEG || "ffmpeg";

// 360x640 CSS a 3x = 1080x1920 (9:16)
const VW = 360, VH = 640, DPR = 3;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const port = 9400 + Math.floor(Math.random() * 400);
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "luxstudio-"));
const framesDir = path.join(tmp, "frames");
fs.mkdirSync(framesDir);

const chrome = spawn(CHROME, [
  "--headless=new", `--remote-debugging-port=${port}`, `--user-data-dir=${path.join(tmp, "prof")}`,
  "--no-first-run", "--hide-scrollbars", "--mute-audio", "--no-sandbox", "--disable-dev-shm-usage", "about:blank",
], { stdio: "ignore" });

let ws, id = 0; const pend = new Map(); const listeners = [];
function send(method, params = {}) {
  return new Promise((res, rej) => { const i = ++id; pend.set(i, { res, rej }); ws.send(JSON.stringify({ id: i, method, params })); });
}
async function ev(expr) {
  const r = await send("Runtime.evaluate", { expression: expr, returnByValue: true, awaitPromise: true });
  if (r.exceptionDetails) console.log("  ! error en paso:", (r.exceptionDetails.exception && r.exceptionDetails.exception.description || "").split("\n")[0]);
  return r.result && r.result.value;
}
async function connect() {
  for (let i = 0; i < 60; i++) {
    try { const t = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); const p = t.find((x) => x.type === "page"); if (p) return p.webSocketDebuggerUrl; } catch (_) {}
    await sleep(250);
  }
  throw new Error("No arrancó Chrome (" + CHROME + ")");
}

// Capa de video: marca, gancho, subtítulos, resaltado y cierre. Vive dentro de la página grabada.
const OVERLAY = String.raw`(function(){
  if (window.S) return;
  var css = document.createElement('style');
  css.textContent = [
    '#lux-demo-banner,.lux-demo-banner,#lux-demo-stats-panel,#lux-demo-trading-locked,#lux-install-app,.lux-install-trigger,[class*="toast"],#lux-theme-toggle{display:none!important}',
    /* Trading real: sin botones flotantes ni herramientas de admin en el video */
    '#lux-bot-mt5-status,#lux-fab,#lux-ia-btn,#chat-widget-container,#chat-toggle-btn,.lux-chat-fab,#lux-enable-notifications,.lux-enable-notifications,.lux-help-button,.lux-admin-access,[data-admin-only],.lux-admin-only{display:none!important}',
    /* Regla de contenido: en los videos no se muestran ganancias (ni hipotéticas) ni resultados. */
    '.simv2-sum .win,[data-sim-total],[data-sim-open]{display:none!important}',
    '#st-layer{position:fixed;inset:0;z-index:2147483600;pointer-events:none;font-family:Inter,"Segoe UI",Roboto,Arial,sans-serif}',
    '#st-brand{position:absolute;top:14px;left:12px;display:flex;align-items:center;gap:7px;padding:5px 11px 5px 5px;border-radius:999px;background:rgba(8,10,14,.78);border:1px solid rgba(242,201,76,.55);color:#f5d77a;font-weight:900;font-size:11px;letter-spacing:.16em;box-shadow:0 0 18px rgba(242,201,76,.25)}',
    '#st-brand img{width:22px;height:22px;border-radius:50%;object-fit:cover}',
    '#st-layer *{box-sizing:border-box;font-family:Inter,"Segoe UI",Roboto,Arial,sans-serif!important}',
    '#st-hook{position:absolute;left:14px;right:14px;top:16%;text-align:center;color:#fff;font-weight:900!important;font-size:30px!important;line-height:1.18!important;letter-spacing:-.01em;text-shadow:0 3px 18px rgba(0,0,0,.85),0 0 2px #000;opacity:0;transform:translateY(14px) scale(.96);transition:opacity .35s,transform .35s}',
    '#st-hook.on{opacity:1;transform:none}#st-hook em{font-style:normal;color:#ffd84a;font-size:inherit!important}',
    '#st-hook span.bg{display:inline;font-size:30px!important;font-weight:900!important;line-height:1.35!important;background:rgba(0,0,0,.62);box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:3px 12px;border-radius:12px}',
    '#st-cap{position:absolute;left:14px;right:56px;top:58%;padding:12px 14px;border-radius:16px;background:rgba(8,10,14,.9);border:1px solid rgba(242,201,76,.5);color:#fff;font-weight:800!important;font-size:19px!important;line-height:1.3!important;box-shadow:0 10px 30px rgba(0,0,0,.55);opacity:0;transform:translateY(10px);transition:opacity .3s,transform .3s,top .3s}',
    '#st-cap.on{opacity:1;transform:none}#st-cap em{font-style:normal;color:#ffd84a;font-size:inherit!important}',
    '#st-tick{position:absolute;right:0;bottom:0;width:2px;height:2px;opacity:.02;background:#fff;animation:stTick .5s linear infinite}@keyframes stTick{50%{transform:translateX(-1px)}}',
    '#st-hl{position:absolute;border:3px solid #ffd84a;border-radius:12px;box-shadow:0 0 0 4000px rgba(0,0,0,.28),0 0 22px rgba(255,216,74,.9);opacity:0;transition:all .35s}',
    '#st-hl.on{opacity:1}',
    '#st-end{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;padding:30px;text-align:center;color:#fff;background:radial-gradient(120% 70% at 50% 30%,rgba(242,201,76,.22),transparent 60%),linear-gradient(180deg,#0c0f15,#050608);opacity:0;transition:opacity .45s}',
    '#st-end.on{opacity:1}#st-end img{width:96px;height:96px;border-radius:24px;border:2px solid rgba(242,201,76,.7);box-shadow:0 0 40px rgba(242,201,76,.45)}',
    '#st-end b{font-size:26px;font-weight:900;line-height:1.15}#st-end b em{font-style:normal;color:#ffd84a}',
    '#st-end p{margin:0;font-size:15px;font-weight:700;color:#cfd6e0}#st-end small{position:absolute;bottom:26px;left:20px;right:20px;font-size:10.5px;color:#8b94a3;font-weight:600}'
  ].join('');
  document.head.appendChild(css);
  var L = document.createElement('div'); L.id = 'st-layer';
  L.innerHTML = '<div id="st-tick"></div><div id="st-brand"><img src="/static/assets/images/lux-256.jpg" alt="">LUX CRIPTOS</div><div id="st-hl"></div><div id="st-hook"></div><div id="st-cap"></div><div id="st-end"></div>';
  document.body.appendChild(L);
  var $ = function(id){ return document.getElementById(id); };
  var fmt = function(t){ return String(t||'').replace(/\*(.+?)\*/g,'<em>$1</em>'); };
  window.S = {
    hook: function(t){ var h=$('st-hook'); if(!t){h.classList.remove('on');return;} h.innerHTML='<span class="bg">'+fmt(t)+'</span>'; h.classList.remove('on'); void h.offsetWidth; h.classList.add('on'); },
    // El subtítulo se acomoda solo para NO tapar lo resaltado (arriba o abajo de eso).
    place: function(){ var c=$('st-cap'), b=$('st-hl'); var H=window.innerHeight; var top=0.58*H;
      if(b.classList.contains('on')){ var r=b.getBoundingClientRect(); var ch=c.offsetHeight||90;
        if(r.top > ch + 70) top = Math.max(60, r.top - ch - 14); else top = Math.min(H - ch - 20, r.bottom + 14); }
      c.style.top = Math.round(top)+'px'; },
    cap: function(t){ var c=$('st-cap'); if(!t){c.classList.remove('on');return;} c.classList.remove('on'); setTimeout(function(){ c.innerHTML=fmt(t); S.place(); c.classList.add('on'); }, 120); },
    hl: function(sel){ var b=$('st-hl'); if(!sel){b.classList.remove('on');S.place();return;} var e=document.querySelector(sel); if(!e){b.classList.remove('on');return;} try{e.scrollIntoView({block:'center'});}catch(_){} setTimeout(function(){ var r=e.getBoundingClientRect(); b.style.left=(r.left-5)+'px'; b.style.top=(r.top-5)+'px'; b.style.width=(r.width+10)+'px'; b.style.height=(r.height+10)+'px'; b.classList.add('on'); setTimeout(S.place, 60); }, 250); },
    end: function(o){ o=o||{}; S.hook(''); S.cap(''); S.hl(''); var e=$('st-end'); e.innerHTML='<img src="/static/assets/images/lux-256.jpg" alt=""><b>'+fmt(o.title||'Seguí a *LUX CRIPTOS*<br>para aprender más')+'</b><p>'+fmt(o.sub||'Practicá gratis en luxcriptos.com')+'</p><small>Contenido educativo. No es asesoramiento financiero. Operar conlleva riesgo.</small>'; e.classList.add('on'); },
    sym: function(s){ try{ chartStore.setSymbol(s); }catch(_){} },
    tf: function(t){ try{ chartStore.setTimeframe(t); }catch(_){} },
    click: function(sel){ var e=document.querySelector(sel); if(e){ e.click(); return true; } return false; },
    // Cuenta de práctica chica en el video (por defecto 5K): montos chicos en pantalla. Solo en esta grabación,
    // no se guarda (la sesión es de solo lectura).
    cuenta: function(v){ try{ var t=chartStore.state.trading; (t.positions||[]).length=0; (t.pendingOrders||[]).length=0; (t.history||[]).length=0; t.initialBalance=v; t.balance=v; chartStore.notify({trading:t}); }catch(_){} }
  };
})()`;

(async () => {
  ws = new WebSocket(await connect());
  await new Promise((r) => (ws.onopen = r));
  ws.onmessage = (m) => {
    const d = JSON.parse(m.data);
    if (d.id && pend.has(d.id)) { const p = pend.get(d.id); pend.delete(d.id); d.error ? p.rej(new Error(JSON.stringify(d.error))) : p.res(d.result); return; }
    if (d.method) listeners.forEach((fn) => fn(d));
  };
  await send("Page.enable"); await send("Runtime.enable");
  // Tema oscuro y simulador visible (la demo pública lo oculta).
  await send("Page.addScriptToEvaluateOnNewDocument", { source:
    "try{localStorage.setItem('lux-theme','" + (G.theme || "dark") + "')}catch(_){};" +
    "Object.defineProperty(window,'LUX_DEMO_MODE',{get:function(){return false},set:function(){},configurable:false});" +
    // En la cuenta real no se muestra nada de admin (ejemplos del bot, VIP 2 manual, etc.)
    "Object.defineProperty(window,'LUX_IS_ADMIN',{get:function(){return false},set:function(){},configurable:false});" +
    // GitHub graba desde EE.UU. y Binance bloquea a EE.UU.: se usan sus espejos oficiales de datos públicos.
    "(function(){var R=function(u){return typeof u==='string'?u.replace('https://api.binance.com','https://data-api.binance.vision').replace(/wss:\\/\\/stream\\.binance\\.com(:9443)?/,'wss://data-stream.binance.vision'):u};" +
    "var F=window.fetch;window.fetch=function(i,o){if(typeof i==='string')i=R(i);else if(i&&i.url&&/binance\\.com/.test(i.url))i=new Request(R(i.url),i);return F.call(this,i,o)};" +
    "var X=XMLHttpRequest.prototype.open;XMLHttpRequest.prototype.open=function(m,u){arguments[1]=R(String(u));return X.apply(this,arguments)};" +
    "var W=window.WebSocket;var N=function(u,p){return p===undefined?new W(R(String(u))):new W(R(String(u)),p)};N.prototype=W.prototype;['CONNECTING','OPEN','CLOSING','CLOSED'].forEach(function(k){N[k]=W[k]});window.WebSocket=N;})();" });
  if (TOKEN) {
    const r = await fetch(BASE + "/api/studio/sesion", { method: "POST", headers: { "X-Studio-Token": TOKEN } });
    const ck = (r.headers.getSetCookie ? r.headers.getSetCookie() : [r.headers.get("set-cookie") || ""]).find((c) => /=/.test(c));
    if (!r.ok || !ck) throw new Error("No se pudo abrir la sesión de grabación (" + r.status + ")");
    const [nv] = ck.split(";"), i = nv.indexOf("=");
    await send("Network.enable");
    await send("Network.setCookie", { name: nv.slice(0, i).trim(), value: nv.slice(i + 1).trim(), url: BASE + "/", secure: BASE.startsWith("https"), httpOnly: true });
    console.log("· sesión de grabación abierta (solo lectura, 1 h)");
  }
  await send("Emulation.setDeviceMetricsOverride", { width: VW, height: VH, deviceScaleFactor: DPR, mobile: true, screenOrientation: { type: "portraitPrimary", angle: 0 } });
  await send("Emulation.setTouchEmulationEnabled", { enabled: true, maxTouchPoints: 5 });
  await send("Emulation.setUserAgentOverride", { userAgent: "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1" });
  console.log("· abriendo", URL);
  await send("Page.navigate", { url: URL });
  await sleep(9000);
  await ev(OVERLAY);
  if (G.symbol) await ev(`S.sym(${JSON.stringify(G.symbol)})`);
  if (G.tf) await ev(`S.tf(${JSON.stringify(G.tf)})`);
  await ev(`S.cuenta(${Number(G.cuenta) || 5000})`);
  if (G.setup) await ev(G.setup);
  await sleep(3500);

  // Grabación: cada cuadro con su hora; ffmpeg respeta los tiempos reales.
  const frames = [];
  listeners.push((d) => {
    if (d.method !== "Page.screencastFrame") return;
    const n = frames.length;
    const f = path.join(framesDir, `f${String(n).padStart(6, "0")}.jpg`);
    fs.writeFileSync(f, Buffer.from(d.params.data, "base64"));
    frames.push({ f, t: d.params.metadata.timestamp });
    send("Page.screencastFrameAck", { sessionId: d.params.sessionId }).catch(() => {});
  });
  await send("Page.startScreencast", { format: "jpeg", quality: 88, maxWidth: VW * DPR, maxHeight: VH * DPR, everyNthFrame: 1 });

  for (const [i, sc] of (G.scenes || []).entries()) {
    console.log(`· escena ${i + 1}/${G.scenes.length}${sc.cap ? ": " + sc.cap.replace(/\*/g, "") : sc.hook ? ": " + sc.hook.replace(/\*/g, "") : sc.end ? ": cierre" : ""}`);
    if (sc.do) await ev(sc.do);
    if (sc.hook !== undefined) await ev(`S.hook(${JSON.stringify(sc.hook)})`);
    if (sc.cap !== undefined) await ev(`S.cap(${JSON.stringify(sc.cap)})`);
    if (sc.hl !== undefined) await ev(`S.hl(${JSON.stringify(sc.hl)})`);
    if (sc.end) await ev(`S.end(${JSON.stringify(sc.end === true ? {} : sc.end)})`);
    if (sc.after) { await sleep(Math.round((sc.afterDelay || 0.8) * 1000)); await ev(sc.after); }
    await sleep(Math.round((sc.dur || 3) * 1000) - (sc.after ? Math.round((sc.afterDelay || 0.8) * 1000) : 0));
  }
  await send("Page.stopScreencast");
  await sleep(400);
  ws.close(); chrome.kill();

  if (frames.length < 5) throw new Error("No se grabaron cuadros");
  // Lista para ffmpeg con la duración real de cada cuadro.
  const list = [];
  for (let i = 0; i < frames.length; i++) {
    const dur = i < frames.length - 1 ? Math.max(0.001, frames[i + 1].t - frames[i].t) : 0.6;
    list.push(`file '${frames[i].f.replace(/\\/g, "/")}'`, `duration ${dur.toFixed(4)}`);
  }
  list.push(`file '${frames[frames.length - 1].f.replace(/\\/g, "/")}'`);
  const listFile = path.join(tmp, "list.txt");
  fs.writeFileSync(listFile, list.join("\n"));
  const total = frames[frames.length - 1].t - frames[0].t + 0.6;
  const mp4 = path.join(OUT, `${G.id}.mp4`);

  const args = ["-y", "-f", "concat", "-safe", "0", "-i", listFile];
  const music = G.music && fs.existsSync(path.resolve(path.dirname(guionPath), G.music)) ? path.resolve(path.dirname(guionPath), G.music) : null;
  if (music) args.push("-stream_loop", "-1", "-i", music);
  args.push("-vf", `scale=${VW * DPR}:${VH * DPR}:flags=lanczos,format=yuv420p`, "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-profile:v", "high", "-movflags", "+faststart");
  if (music) args.push("-af", `volume=0.55,afade=t=in:d=0.6,afade=t=out:st=${Math.max(0, total - 1.5).toFixed(2)}:d=1.5`, "-c:a", "aac", "-b:a", "160k", "-shortest");
  args.push("-t", total.toFixed(2), mp4);
  const r = spawnSync(FFMPEG, args, { stdio: ["ignore", "ignore", "pipe"] });
  if (r.error || r.status !== 0) {
    const keep = path.join(OUT, `${G.id}_cuadros`);
    fs.cpSync(framesDir, keep, { recursive: true });
    fs.copyFileSync(listFile, path.join(keep, "list.txt"));
    console.log(`! No se pudo armar el MP4 (${r.error ? "ffmpeg no está instalado" : "ffmpeg falló"}). Cuadros guardados en ${keep}`);
    if (r.stderr) console.log(String(r.stderr).split("\n").slice(-6).join("\n"));
  } else {
    console.log(`✓ Video: ${mp4}  (${total.toFixed(1)} s, ${frames.length} cuadros)`);
  }

  // Texto de la publicación
  const post = G.post || {};
  const txt = [post.caption || "", "", (post.hashtags || []).map((h) => "#" + h.replace(/^#/, "")).join(" "), "",
    "Contenido educativo. No es asesoramiento financiero."].join("\n").trim() + "\n";
  fs.writeFileSync(path.join(OUT, `${G.id}.txt`), txt);
  console.log(`✓ Texto: ${path.join(OUT, G.id + ".txt")}`);
  fs.rmSync(tmp, { recursive: true, force: true });
  process.exit(0);
})().catch((e) => { console.log("ERROR:", e.message); try { chrome.kill(); } catch (_) {} process.exit(1); });
