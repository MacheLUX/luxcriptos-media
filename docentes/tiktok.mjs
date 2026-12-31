// LUX DOCENTES · Manda a TikTok el próximo video de docentes/tiktok.json (uno por día) como BORRADOR.
// Usa DOCENTES_TT_REFRESH_TOKEN, distinta de la de LUX Criptos: nunca toca la otra cuenta.
// MODO: conectar (cambia el código por la clave), probar (sólo mira la conexión) o publicar.
import fs from "node:fs";
import { execSync } from "node:child_process";
import { turno } from "./reglas.mjs";
const E = process.env, REG = "docentes/publicados.txt", API = "https://open.tiktokapis.com/v2/";
const fin = (m) => { console.log("::error::" + m); process.exit(1); };
const tapar = (...k) => k.forEach((x) => x && console.log("::add-mask::" + x));
const guardar = (v) => execSync(`gh secret set DOCENTES_TT_REFRESH_TOKEN --repo ${E.GITHUB_REPOSITORY}`, { input: v, env: { ...E, GH_TOKEN: (E.GH_SECRETS_TOKEN || "").trim() }, stdio: ["pipe", "ignore", "ignore"] });
const clave = async (b) => { const r = await (await fetch(API + "oauth/token/", { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" }, body: new URLSearchParams({ client_key: E.TT_CLIENT_KEY, client_secret: E.TT_CLIENT_SECRET, ...b }) })).json(); tapar(r.access_token, r.refresh_token); return r; };
let tk;
if (E.MODO === "conectar") {
  let c = String(JSON.parse(fs.readFileSync(E.GITHUB_EVENT_PATH, "utf8")).inputs?.codigo || "").trim(); tapar(c);
  c = c.match(/[?&]code=([^&\s]+)/)?.[1] || c; try { c = decodeURIComponent(c); } catch { /* ya decodificado */ } tapar(c);
  if (!c) fin("Falta el código de TikTok");
  tk = await clave({ code: c, grant_type: "authorization_code", redirect_uri: "https://www.luxcriptos.com/tiktok/callback" });
  if (!tk.refresh_token) fin("TikTok no aceptó el código: " + (tk.error_description || tk.error));
  if (!/video\.upload/.test(tk.scope || "")) fin("Falta el permiso para subir videos");
} else {
  if (!E.DOCENTES_TT_REFRESH_TOKEN) { console.log("::warning::Falta conectar el TikTok de LUX Docentes: no se manda nada."); process.exit(0); }
  tk = await clave({ refresh_token: E.DOCENTES_TT_REFRESH_TOKEN, grant_type: "refresh_token" });
  if (!tk.access_token) fin("TikTok: " + (tk.error_description || tk.error));
}
const H = { Authorization: "Bearer " + tk.access_token, "Content-Type": "application/json; charset=UTF-8" };
const u = (await (await fetch(API + "user/info/?fields=open_id,display_name", { headers: H })).json()).data?.user;
console.log("Cuenta: " + (u?.display_name || "sin nombre"));
// Candado: si autorizó por error otra cuenta (LUX Criptos), no guarda ni manda nada.
if (!/docente/i.test(u?.display_name || "")) fin("La cuenta autorizada no parece LUX DOCENTES: no se guarda ni se manda nada.");
if (tk.refresh_token && tk.refresh_token !== E.DOCENTES_TT_REFRESH_TOKEN) { guardar(tk.refresh_token); console.log("✓ Clave guardada"); }
if (E.MODO !== "publicar") process.exit(0);
const hoy = new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 10), reg = fs.existsSync(REG) ? fs.readFileSync(REG, "utf8") : "";
if (reg.includes(hoy + "\ttiktok\t")) { console.log("Hoy ya se mandó"); process.exit(0); }
const falta = turno(JSON.parse(fs.readFileSync("docentes/tiktok.json", "utf8")), reg, "tiktok"), q = falta[0];
if (falta.length < 3) console.log("::warning::Quedan " + falta.length + " videos preparados");
if (!q) process.exit(0);
const b = fs.readFileSync("docentes/video/" + q.video);
const ini = await (await fetch(API + "post/publish/inbox/video/init/", { method: "POST", headers: H, body: JSON.stringify({ source_info: { source: "FILE_UPLOAD", video_size: b.length, chunk_size: b.length, total_chunk_count: 1 } }) })).json();
if (!ini.data?.upload_url) fin("Inicio: " + (ini.error?.message || ini.error?.code));
const up = await fetch(ini.data.upload_url, { method: "PUT", headers: { "Content-Type": "video/mp4", "Content-Range": `bytes 0-${b.length - 1}/${b.length}` }, body: b });
if (!up.ok) fin("Subida: " + up.status);
let e = "";
for (let i = 0; i < 30 && !/INBOX|COMPLETE/.test(e); i++) {
  await new Promise((r) => setTimeout(r, 5000));
  const s = await (await fetch(API + "post/publish/status/fetch/", { method: "POST", headers: H, body: JSON.stringify({ publish_id: ini.data.publish_id }) })).json();
  e = s.data?.status || ""; if (e === "FAILED") fin("TikTok: " + s.data.fail_reason);
}
fs.appendFileSync(REG, [hoy, "tiktok", q.id, ini.data.publish_id].join("\t") + "\n");
console.log("✓ Borrador enviado: " + q.id + " (" + (e || "procesando") + ")\nTexto: " + q.texto);
