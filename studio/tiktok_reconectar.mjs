// LUX STUDIO · Cambia el código que devuelve TikTok al autorizar por la clave nueva y la guarda en Secrets.
// Lo usa el workflow "Reconectar TikTok". Nunca imprime el código ni las claves (el repo es PÚBLICO).
import fs from "node:fs";
import { execSync } from "node:child_process";
const E = process.env;
const REDIRECT = "https://www.luxcriptos.com/tiktok/callback";
let c = String(JSON.parse(fs.readFileSync(E.GITHUB_EVENT_PATH, "utf8")).inputs?.codigo || "").trim();
if (c) console.log("::add-mask::" + c);
const m = c.match(/[?&]code=([^&\s]+)/);   // también sirve pegar el link completo
if (m) c = m[1];
try { c = decodeURIComponent(c); } catch { /* ya venía decodificado */ }
if (!c) { console.log("::error::Falta el código de TikTok"); process.exit(1); }
console.log("::add-mask::" + c);
if (!E.GH_SECRETS_TOKEN) { console.log("::error::Falta GH_SECRETS_TOKEN para guardar la clave"); process.exit(1); }
const r = await (await fetch("https://open.tiktokapis.com/v2/oauth/token/", {
  method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" },
  body: new URLSearchParams({ client_key: E.TT_CLIENT_KEY, client_secret: E.TT_CLIENT_SECRET, code: c, grant_type: "authorization_code", redirect_uri: REDIRECT }),
})).json();
if (!r.refresh_token) { console.log("::error::TikTok no aceptó el código: " + (r.error_description || r.error || "sin detalle") + ". Autorizá de nuevo y pegá el código enseguida."); process.exit(1); }
for (const k of [r.access_token, r.refresh_token]) if (k) console.log("::add-mask::" + k);
if (!/video\.upload/.test(r.scope || "")) { console.log("::error::Falta el permiso para subir videos. Autorizá de nuevo dejando todo activado."); process.exit(1); }
execSync(`gh secret set TT_REFRESH_TOKEN --repo ${E.GITHUB_REPOSITORY}`, { input: r.refresh_token, env: { ...E, GH_TOKEN: E.GH_SECRETS_TOKEN.trim() }, stdio: ["pipe", "ignore", "inherit"] });
console.log("✓ TikTok reconectado y clave guardada");
