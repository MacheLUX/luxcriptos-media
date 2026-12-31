// Prueba el permiso de Instagram @luxcriptos sin publicar y, si se puede, guarda en IG_TOKEN la clave de la página (no vence a los 60 días).
import { execSync } from "node:child_process";
const E = process.env, CUENTA = "luxcriptos", G = "https://graph.facebook.com/v21.0/", TK = (E.IG_TOKEN || "").trim();
const fin = (m) => { console.log("::error::" + m); process.exit(1); };
if (!TK) fin("Falta IG_TOKEN");
const get = async (p, q, t = TK) => (await fetch(G + p + "?" + new URLSearchParams({ ...q, access_token: t }))).json();
const err = (r) => (r.error?.message || JSON.stringify(r)).slice(0, 200);
const prueba = async (t) => { // arma un contenedor de imagen y no lo publica
  const u = await get(E.IG_USER_ID, { fields: "username" }, t); if (u.username !== CUENTA) return "cuenta: " + (u.username || err(u));
  const c = await (await fetch(G + E.IG_USER_ID + "/media", { method: "POST", body: new URLSearchParams({ image_url: E.IMAGEN, caption: "prueba", access_token: t }) })).json();
  return c.id ? "" : "publicar: " + err(c); };
const p1 = await prueba(TK); if (p1) fin("Instagram @" + CUENTA + " no anda → " + p1);
console.log("✓ @" + CUENTA + " conectado y aceptando publicaciones (no se publicó nada)");
const vence = async (t) => { const d = (await get("debug_token", { input_token: t })).data || {}; return d.expires_at === 0 ? "no vence" : d.expires_at ? new Date(d.expires_at * 1000).toISOString().slice(0, 16) : "?"; };
console.log("Vencimiento de la clave actual: " + await vence(TK));
const r = await get("me/accounts", { fields: "access_token,instagram_business_account{username}", limit: "100" });
const pt = r.data?.find((p) => p.instagram_business_account?.username === CUENTA)?.access_token;
if (!pt) { console.log("La clave ya es de la página, no hay nada para cambiar"); process.exit(0); }
console.log("::add-mask::" + pt);
const v = await vence(pt); console.log("Clave de la página: " + v);
if (v !== "no vence") { console.log("::warning::La clave de la página también vence: falta ampliar el token"); process.exit(0); }
const p2 = await prueba(pt); if (p2) fin("La clave de la página no sirve, queda la anterior → " + p2);
if (!E.GH_SECRETS_TOKEN) fin("Falta GH_SECRETS_TOKEN para guardarla");
execSync(`gh secret set IG_TOKEN --repo ${E.GITHUB_REPOSITORY}`, { input: pt, env: { ...E, GH_TOKEN: E.GH_SECRETS_TOKEN.trim() }, stdio: ["pipe", "ignore", "ignore"] });
console.log("✓ Guardada la clave que no vence");
