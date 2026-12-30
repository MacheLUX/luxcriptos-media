// ALTO LÍO · Cambia el código de Google por la clave del canal y la guarda en Secrets (YT_REFRESH_TOKEN_ALTOLIO).
// Verifica que se haya elegido el canal correcto. Nunca imprime el código ni las claves (el repo es PÚBLICO).
import fs from "node:fs";
import { execSync } from "node:child_process";
const E = process.env, CANAL = "UCjqQ7poQXeGYHnxGiI_yI6A", REDIRECT = "http://127.0.0.1:53682/";
const fin = (m) => { console.log("::error::" + m); process.exit(1); };
let c = String(JSON.parse(fs.readFileSync(E.GITHUB_EVENT_PATH, "utf8")).inputs?.codigo || "").trim();
if (c) console.log("::add-mask::" + c);
const m = c.match(/[?&]code=([^&\s]+)/); if (m) c = m[1];
try { c = decodeURIComponent(c); } catch { /* ya venía decodificado */ }
if (!c) fin("Falta el código");
console.log("::add-mask::" + c);
if (!E.GH_SECRETS_TOKEN) fin("Falta GH_SECRETS_TOKEN para guardar la clave");
const r = await (await fetch("https://oauth2.googleapis.com/token", { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" },
  body: new URLSearchParams({ code: c, client_id: E.YT_CLIENT_ID, client_secret: E.YT_CLIENT_SECRET, redirect_uri: REDIRECT, grant_type: "authorization_code" }) })).json();
for (const k of [r.access_token, r.refresh_token]) if (k) console.log("::add-mask::" + k);
if (!r.refresh_token) fin("Google no aceptó el código: " + (r.error_description || r.error || "sin detalle") + ". Autorizá de nuevo y pegalo enseguida.");
if (!/youtube\.upload/.test(r.scope || "")) fin("Falta el permiso para subir videos. Autorizá de nuevo dejando todo tildado.");
const y = await (await fetch("https://www.googleapis.com/youtube/v3/channels?part=id&mine=true", { headers: { Authorization: "Bearer " + r.access_token } })).json();
if (y.items?.[0]?.id !== CANAL) fin("Se eligió otro canal (o no se pudo comprobar). No se guardó nada: autorizá de nuevo y elegí el canal que era Infinito Oculto.");
execSync(`gh secret set YT_REFRESH_TOKEN_ALTOLIO --repo ${E.GITHUB_REPOSITORY}`, { input: r.refresh_token, env: { ...E, GH_TOKEN: E.GH_SECRETS_TOKEN.trim() }, stdio: ["pipe", "ignore", "inherit"] });
console.log("✓ Canal autorizado y clave guardada");
