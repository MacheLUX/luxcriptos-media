// Suma una pieza a las colas. node docentes/agregar.mjs ID [--fecha AAAA-MM-DD] [--vence AAAA-MM-DD] [--reel]
// Instagram: sale con placas (si hay ID-1.jpg) o, con --reel, el video. TikTok: si existe video/ID.mp4 y el contenido tiene texto_tiktok.
import fs from "node:fs"; import { fileURLToPath } from "node:url"; import { revisa } from "./reglas.mjs";
const D = fileURLToPath(new URL(".", import.meta.url)), [id, ...a] = process.argv.slice(2), op = (n) => { const i = a.indexOf("--" + n); return i < 0 ? undefined : a[i + 1]; };
const C = JSON.parse(fs.readFileSync(D + "contenido/" + id + ".json", "utf8")), base = { id, ...(op("fecha") && { fecha: op("fecha") }), ...(op("vence") && { vence: op("vence") }) }, hay = (f) => fs.existsSync(D + f);
const pon = (f, q) => { const m = revisa(q); if (m.length) { console.log("✗ " + f + ": " + m.join("; ")); process.exitCode = 1; return; } const Q = JSON.parse(fs.readFileSync(D + f, "utf8")).filter((x) => x.id !== id); Q.push(q); fs.writeFileSync(D + f, JSON.stringify(Q, null, 1) + "\n"); console.log("✓ " + f + " ← " + id); };
const img = (C.placas || []).map((_, i) => `${id}-${i + 1}.jpg`), historia = hay(`img/${id}-h.jpg`) ? { historia: id + "-h.jpg" } : {}, video = id + ".mp4";
if (a.includes("--reel")) pon("cola.json", { ...base, video, ...historia, texto: C.texto }); else if (img.length) pon("cola.json", { ...base, img, ...historia, texto: C.texto });
if (hay("video/" + video) && C.texto_tiktok) pon("tiktok.json", { ...base, video, texto: C.texto_tiktok });
