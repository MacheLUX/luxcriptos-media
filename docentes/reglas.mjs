// Filtro obligatorio: los publicadores saltean lo que no cumple. revisa(q) → lista de problemas (vacía = puede salir).
import fs from "node:fs"; import { createHash } from "node:crypto"; import { fileURLToPath } from "node:url";
const D = fileURLToPath(new URL(".", import.meta.url)), OFICIAL = /^https:\/\/([\w-]+\.)*(buenosaires\.gob\.ar|bue\.edu\.ar|argentina\.gob\.ar|boletinoficial\.gob\.ar|infoleg\.gob\.ar)(\/|$)/i;
const RESERVADO = new Set();
// Huellas de nombres que nunca se escriben en ningún lado.
for (const h of JSON.parse(fs.readFileSync(D + "reservado.json", "utf8"))) RESERVADO.add(h);
export const huella = (s) => createHash("sha256").update("lux:" + s).digest("hex").slice(0, 16);
const limpio = (s) => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
export const hoyAR = () => new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 10);
export function revisa(q) {
  const p = [], c = D + "contenido/" + q.id + ".json", C = fs.existsSync(c) ? JSON.parse(fs.readFileSync(c, "utf8")) : null;
  const { fuentes, ...resto } = C || {}, t = q.texto + "\n" + JSON.stringify(resto).replace(/\\n/g, "\n"), l = limpio(t);
  if (/https?:\/\//i.test(t)) p.push("tiene un enlace");
  for (const m of l.matchAll(/\b((?:[a-z0-9-]+\.)+(?:com|ar|org|net|gob|gov|edu|ly|me|app|io|tv|info|link|bio|site))\b/g)) if (!/^(www\.)?luxdocentes\.com$/.test(m[1])) p.push("nombra otra web: " + m[1]);
  for (const m of l.matchAll(/@([a-z0-9._]+)/g)) if (m[1].replace(/\.$/, "") !== "lux.docentes") p.push("nombra otra cuenta: @" + m[1]);
  if (/link en (la )?(bio|historia|perfil)|enlace en (la )?bio|whatsapp al|inscribite (al|a este) (curso|taller|postitulo)|curso (gratuito|gratis|pago) de|cupos limitados/.test(l)) p.push("parece publicidad de un curso o un enlace");
  const w = l.replace(/[^a-z0-9]+/g, " ").trim().split(" "); for (let i = 0; i < w.length; i++) if (RESERVADO.has(huella(w[i])) || RESERVADO.has(huella(w[i] + (w[i + 1] || "")))) p.push("nombra algo reservado");
  if (/^\d{4}-\d\d-\d\d$/.test(q.id) || !q.texto) p.push("falta el texto");
  if (C) { if (!["info", "consejo", "lux", "comunidad"].includes(C.cat)) p.push("falta cat (info, consejo, lux o comunidad)");
    if (C.cat === "info" && !(fuentes || []).some((f) => OFICIAL.test(f.url || f))) p.push("información sin fuente oficial en «fuentes»");
    if (C.cat === "info" && !/^\d{4}-\d\d-\d\d$/.test(C.verificado || "")) p.push("falta «verificado» con la fecha en que se comprobó");
    if (C.cat === "info" && !q.vence) p.push("la información necesita «vence»"); }
  if (/\.mp4$/.test(q.historia || "") && !fs.existsSync(D + "video/" + q.historia)) p.push("falta la historia " + q.historia);
  for (const f of [...(q.img || []), /\.mp4$/.test(q.historia || "") ? null : q.historia].filter(Boolean)) if (!fs.existsSync(D + "img/" + f)) p.push("falta la imagen " + f);
  if (q.video) { if (!fs.existsSync(D + "video/" + q.video)) p.push("falta el video " + q.video); else if (fs.statSync(D + "video/" + q.video).size > 19e6) p.push("el video pesa más de 19 MB"); }
  if (!q.video && !q.img?.length) p.push("no tiene imagen ni video"); if ((q.img || []).length > 10) p.push("más de 10 placas"); if (q.texto.length > 2200) p.push("texto muy largo"); if ((q.texto.match(/#/g) || []).length > 12) p.push("demasiadas etiquetas");
  return [...new Set(p)];
}
// Lo que puede salir hoy: primero lo que tiene fecha (lo más nuevo), después lo permanente en orden. Lo vencido no sale nunca.
export function turno(cola, reg, tipo) {
  const h = hoyAR(), ok = cola.filter((q) => !reg.includes("\t" + tipo + "\t" + q.id + "\t") && !(q.vence && q.vence < h) && !(q.fecha && q.fecha > h)).filter((q) => { const m = revisa(q); if (m.length) console.log("::warning::No sale " + q.id + ": " + m.join("; ")); return !m.length; });
  return [...ok.filter((q) => q.fecha).sort((a, b) => b.fecha.localeCompare(a.fecha)), ...ok.filter((q) => !q.fecha)];
}
if (process.argv[1] && fileURLToPath(import.meta.url) === fs.realpathSync(process.argv[1])) {
  let mal = 0; for (const f of ["cola.json", "tiktok.json"]) { const Q = JSON.parse(fs.readFileSync(D + f, "utf8")), v = new Set(); for (const q of Q) { const m = revisa(q); if (v.has(q.id)) m.push("id repetido"); v.add(q.id); if (m.length) { mal = 1; console.log("✗", f, q.id, m.join("; ")); } } console.log(f, Q.length, "piezas"); }
  const reg = fs.existsSync(D + "publicados.txt") ? fs.readFileSync(D + "publicados.txt", "utf8") : ""; for (const [f, t] of [["cola.json", "publicacion"], ["tiktok.json", "tiktok"]]) console.log("Próximo", t + ":", turno(JSON.parse(fs.readFileSync(D + f, "utf8")), reg, t).map((q) => q.id).slice(0, 4).join(" → ") || "NADA");
  console.log(mal ? "✗ Hay problemas" : "✓ Todo en regla"); process.exit(mal);
}
