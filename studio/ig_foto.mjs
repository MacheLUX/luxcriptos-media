// LUX STUDIO · Publica en Instagram @luxcriptos una imagen (con su .txt al lado) y, si está, su historia (<nombre>-historia.jpg).
//   FOTO=posts/2026-12-31/feliz-2027.jpg node studio/ig_foto.mjs     Nunca repite: mira y anota en publicados.txt.
import fs from "node:fs"; import path from "node:path";
const E = process.env, F = E.FOTO || "", REG = "publicados.txt", G = "https://graph.facebook.com/v21.0/";
const fin = (m) => { console.log("::error::" + m); process.exit(1); };
if (!/^posts\/[\w./-]+\.jpg$/.test(F) || F.includes("..") || !fs.existsSync(F)) fin("Tiene que ser un .jpg de la carpeta posts/");
const url = (f) => `https://cdn.jsdelivr.net/gh/${E.GITHUB_REPOSITORY}@${E.GITHUB_SHA}/${f}`, texto = fs.readFileSync(F.replace(/\.jpg$/, ".txt"), "utf8").trim();
const post = async (p, b) => (await fetch(G + p, { method: "POST", body: new URLSearchParams({ ...b, access_token: E.IG_TOKEN }) })).json();
const err = (r) => (r.error?.message || JSON.stringify(r)).slice(0, 200);
const ya = (f) => fs.readFileSync(REG, "utf8").split("\n").some((l) => { const c = l.split("\t"); return c[1] === "instagram" && c[4] === f; });
async function sale(tipo, f, b) {
  if (ya(f)) return console.log("· " + tipo + ": ya estaba publicada");
  const c = await post(E.IG_USER_ID + "/media", { ...b, image_url: url(f) }); if (!c.id) fin(tipo + ": " + err(c));
  for (let i = 0; i < 30; i++) { const s = await (await fetch(`${G}${c.id}?fields=status_code&access_token=${encodeURIComponent(E.IG_TOKEN)}`)).json(); if (s.status_code === "FINISHED") break; if (s.status_code === "ERROR") fin(tipo + ": imagen rechazada"); await new Promise((r) => setTimeout(r, 3000)); }
  const p = await post(E.IG_USER_ID + "/media_publish", { creation_id: c.id }); if (!p.id) fin(tipo + ": " + err(p));
  fs.appendFileSync(REG, [path.basename(path.dirname(F)), "instagram", tipo, texto.split("\n")[0].slice(0, 80), f, p.id].join("\t") + "\n");
  const l = await (await fetch(`${G}${p.id}?fields=permalink&access_token=${encodeURIComponent(E.IG_TOKEN)}`)).json(); console.log("✓ " + tipo, l.permalink || p.id);
}
await sale("foto", F, { caption: texto });
const h = F.replace(/\.jpg$/, "-historia.jpg"); if (fs.existsSync(h)) await sale("historia", h, { media_type: "STORIES" });
