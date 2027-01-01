// LUX DOCENTES · Publica en Instagram @lux.docentes lo que está en docentes/cola.json (una publicación y su historia por día).
// Usa DOCENTES_IG_TOKEN y, si no está, IG_TOKEN (el mismo permiso de LUX). Busca la cuenta por NOMBRE: si no la encuentra, no publica nada en ningún lado.
import fs from "node:fs";
import { execSync } from "node:child_process";
import { turno } from "./reglas.mjs";
const E = process.env, CUENTA = "lux.docentes", REG = "docentes/publicados.txt";
const TK = (E.DOCENTES_IG_TOKEN || E.IG_TOKEN || "").trim(), prueba = E.MODO !== "publicar";
const fin = (m) => { console.log("::error::" + m); process.exit(1); };
if (!TK) fin("Falta la clave");
const IG = TK.startsWith("IG"), G = (IG ? "https://graph.instagram.com" : "https://graph.facebook.com") + "/v21.0/";
const get = async (p, q = {}) => (await fetch(G + p + "?" + new URLSearchParams({ ...q, access_token: TK }))).json();
const post = async (p, b) => (await fetch(G + p, { method: "POST", body: new URLSearchParams({ ...b, access_token: TK }) })).json();
const err = (r) => (r.error?.message || JSON.stringify(r)).slice(0, 200);
let id = null;
if (IG) { const r = await get("me", { fields: "user_id,username" }); if (r.username === CUENTA) id = r.user_id; else if (r.error) fin(err(r)); }
else {
  const r = await get("me/accounts", { fields: "access_token,instagram_business_account{id,username}", limit: "100" });
  // La clave puede ser de la página (no vence) o de la persona (60 días).
  const yo = r.data ? null : await get("me", { fields: "instagram_business_account{id,username}" });
  if (yo?.error) console.log("Permiso: " + err(yo));
  const pag = r.data || (yo?.instagram_business_account ? [yo] : []);
  const l = pag.map((p) => p.instagram_business_account).filter(Boolean);
  console.log("Cuentas de Instagram que alcanza el permiso: " + (l.map((x) => "@" + x.username).join(", ") || "ninguna por página"));
  id = l.find((x) => x.username === CUENTA)?.id;
  const vence = async (t) => { const d = (await get("debug_token", { input_token: t })).data || {}; const f = (n) => n === 0 ? "no vence" : n ? new Date(n * 1000).toISOString().slice(0, 10) : "?"; return { cero: d.expires_at === 0, txt: `${f(d.expires_at)} (datos: ${f(d.data_access_expires_at)})` }; };
  console.log("Vencimiento de la clave: " + (await vence(TK)).txt);
  // Se guarda la clave de la página, que no vence a los 60 días.
  const pt = r.data?.find((p) => p.instagram_business_account?.username === CUENTA)?.access_token;
  if (pt && E.DOCENTES_IG_TOKEN && E.GH_SECRETS_TOKEN) {
    console.log("::add-mask::" + pt);
    const v = await vence(pt); console.log("Clave de la página: " + v.txt);
    if (v.cero) try { execSync(`gh secret set DOCENTES_IG_TOKEN --repo ${E.GITHUB_REPOSITORY}`, { input: pt, env: { ...E, GH_TOKEN: E.GH_SECRETS_TOKEN.trim() }, stdio: ["pipe", "ignore", "ignore"] }); console.log("✓ Guardada la clave que no vence"); } catch { console.log("::warning::No se pudo guardar la clave de la página"); }
  }
}
if (!id && E.AUTO) { console.log("::warning::Falta conectar @" + CUENTA + ": hoy no se publica."); process.exit(0); }
if (!id) fin("El permiso actual no llega a @" + CUENTA + ". Hay que pasarla a profesional, vincularla a una página de Facebook y dar el permiso.");
console.log("✓ Conectado a @" + CUENTA);
if (prueba && !IG) { const a = await get("app", { fields: "name" }); console.log("App de Meta: " + (a.name || err(a))); }
const hoy = new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 10), reg = fs.existsSync(REG) ? fs.readFileSync(REG, "utf8") : "";
const Q = JSON.parse(fs.readFileSync("docentes/cola.json", "utf8")), n = Math.max(1, Math.min(3, +(E.CANTIDAD || 1)));
if (E.AUTO && reg.includes(hoy + "\tpublicacion\t")) { console.log("Hoy ya se publicó"); process.exit(0); }
const sha = execSync("git rev-parse HEAD").toString().trim(), url = (f) => `https://cdn.jsdelivr.net/gh/${E.GITHUB_REPOSITORY}@${sha}/docentes/${f}`, IMG = (f) => url("img/" + f);
const crear = async (b) => { const c = await post(id + "/media", b); if (!c.id) throw new Error(err(c));
  for (let i = 0; i < (b.video_url ? 120 : 30); i++) { const s = await get(c.id, { fields: "status_code" }); if (s.status_code === "FINISHED") return c.id; if (s.status_code === "ERROR") throw new Error("archivo rechazado"); await new Promise((r) => setTimeout(r, 3000)); } throw new Error("demoró demasiado"); };
const sale = async (c) => { const p = await post(id + "/media_publish", { creation_id: c }); if (!p.id) throw new Error(err(p)); return p.id; };
const anota = (t, q, x) => { fs.appendFileSync(REG, [hoy, t, q, x].join("\t") + "\n"); console.log("✓ " + t + " " + q); };
const historia = (q) => /\.mp4$/.test(q.historia) ? { media_type: "STORIES", video_url: url("video/" + q.historia) } : { media_type: "STORIES", image_url: IMG(q.historia) }; // con .mp4 sale con música
const falta = turno(Q, reg, "publicacion");
const pieza = (q) => q.video ? { media_type: "REELS", video_url: url("video/" + q.video), caption: q.texto, share_to_feed: "true", ...(q.tapa ? { thumb_offset: String(q.tapa) } : {}) } : { image_url: IMG(q.img[0]), caption: q.texto };
if (falta.length < 3) console.log("::warning::Quedan " + falta.length + " publicaciones preparadas");
if (prueba) { // carga una imagen de cada tipo y NO la publica (Instagram la descarta sola)
  const q = falta[0] || Q[0];
  try { await crear(pieza(q)); console.log("✓ Publicación aceptada (sin publicar): " + q.id); if (q.historia) await crear(historia(q)); console.log("✓ Historia aceptada (sin publicar)"); process.exit(0); }
  catch (e) { fin("Prueba: " + e.message); }
}
let mal = 0;
for (const q of falta.slice(0, n)) {
  try {
    let c;
    if (!q.video && q.img.length > 1) { const h = []; for (const f of q.img) h.push(await crear({ image_url: IMG(f), is_carousel_item: "true" })); c = await crear({ media_type: "CAROUSEL", children: h.join(","), caption: q.texto }); }
    else c = await crear(pieza(q));
    anota("publicacion", q.id, await sale(c));
    if (q.historia) anota("historia", q.id, await sale(await crear(historia(q))));
  } catch (e) { mal = 1; console.log("::error::" + q.id + ": " + e.message); }
}
try { // números de la cuenta (sin comentarios ni nombres de nadie), para saber qué funciona
  const y = await get(id, { fields: "followers_count,media_count" }), m = await get(id + "/media", { fields: "id,media_type,timestamp,like_count,comments_count,caption", limit: "40" });
  if (m.data) fs.writeFileSync("docentes/estadisticas.json", JSON.stringify({ dia: hoy, seguidores: y.followers_count, publicaciones: m.data.map((x) => ({ dia: x.timestamp.slice(0, 10), tipo: x.media_type, me_gusta: x.like_count, comentarios: x.comments_count, texto: (x.caption || "").slice(0, 60) })) }, null, 1) + "\n"), console.log("✓ Números guardados · seguidores: " + y.followers_count);
} catch (e) { console.log("::warning::Sin números hoy: " + e.message); }
process.exit(mal);
