// Arma TIKTOK.md: el texto para copiar de cada borrador de TikTok (TikTok no deja que el borrador llegue con descripción).
import fs from "node:fs";
const lee = (f) => (fs.existsSync(f) ? fs.readFileSync(f, "utf8") : ""), bloque = (t) => "```text\n" + t.trim() + "\n```";
const dia = (d) => (/^\d{4}-/.test(d) ? d.split("-").reverse().slice(0, 2).join("/") : d);
const lux = lee("publicados.txt").split("\n").map((l) => l.split("\t")).filter((c) => c[1] === "tiktok" && c[2] === "borrador").slice(-3).reverse()
  .map((c) => ({ d: dia(c[0]), t: c[3], v: c[4], txt: lee(c[4].replace(/\.mp4$/, ".txt")).split("\n").filter((l) => !/luxcriptos\.com/i.test(l)).join("\n").replace(/\n{3,}/g, "\n\n") }))  // en TikTok van sin la web, como el video.filter((x) => x.txt);
const Q = JSON.parse(lee("docentes/tiktok.json") || "[]");
const doc = lee("docentes/publicados.txt").split("\n").map((l) => l.split("\t")).filter((c) => c[1] === "tiktok").slice(-3).reverse()
  .map((c) => ({ d: dia(c[0]), q: Q.find((q) => q.id === c[2]) })).filter((x) => x.q);
const s = ["# Textos para TikTok", "Tocá el botón de copiar de cada cuadro y pegalo en la descripción del borrador. Arriba está siempre el más nuevo.", "",
  "## LUX Criptos · @lux.criptos", ...(lux.length ? lux.flatMap((x) => [`**${x.d} · ${x.t}**`, "", bloque(x.txt), ""]) : ["Todavía no hay borradores.", ""]),
  "## LUX Docentes", ...(doc.length ? doc.flatMap((x) => [`**${x.d} · ${x.q.id.replace(/^(tt-)?\d+-/, "").replace(/-/g, " ")}**`, "", bloque(x.q.texto), ""]) : ["Todavía no hay borradores.", ""])];
fs.writeFileSync("TIKTOK.md", s.join("\n"));
