// LUX STUDIO · Publica un video en Binance Square (el feed) y NADA MÁS.
//   node studio/binance.mjs videos/.../<id>.mp4       video con su .txt al lado
//   node studio/binance.mjs binance/<id>.txt          texto; si al lado hay <id>.jpg/.png (y <id>-2, -3, -4) van como imágenes
//   Si la primera línea del .txt empieza con "# ", sale como artículo con ese título y la primera imagen de portada.
//   PRUEBA=1 muestra lo que se publicaría, sin mandar nada a Binance.
// Orden del dueño: en Binance solo se publica en el feed. Está prohibido tocar cuenta, saldos, trading o retiros.
// Por eso: usa solo la clave de publicación de Square (BINANCE_SQUARE_OPENAPI_KEY, en Secrets) y PERMITIDAS es la
// lista cerrada de funciones que se pueden llamar. No agregar otras ni usar claves de la API de trading.
import fs from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";

const BASE = "https://www.binance.com/bapi/composite/";
const PERMITIDAS = {
  video: "v2/public/pgc/openApi/video/preSign",
  imagen: "v2/public/pgc/openApi/image/presignedUrl",
  estado: "v2/public/pgc/openApi/image/imageStatus",
  publicar: "v1/public/pgc/openApi/content/add",
};
const K = (process.env.BINANCE_SQUARE_OPENAPI_KEY || "").trim();
const base = process.argv[2];
if (!base || !fs.existsSync(base)) { console.log("No está el archivo:", base); process.exit(1); }
const REG = "publicados.txt";
if (fs.readFileSync(REG, "utf8").split("\n").some((l) => { const c = l.split("\t"); return c[1] === "binance" && c[2] !== "error" && c[4] === base; })) {
  console.log("· Binance: ya estaba publicado"); process.exit(0);
}

// Square no permite promocionar otras plataformas ni datos de contacto: va la versión sin web.
const alt = (f) => { const t = path.join(path.dirname(f), "tiktok", path.basename(f)); return fs.existsSync(t) ? t : f; };
const esTexto = /\.txt$/.test(base);
const mp4 = alt(base);
const jpg = base.replace(/\.mp4$/, ".jpg");
let nh = 0;   // Binance rechaza demasiados hashtags (error 220094): van los primeros 5
let texto = fs.readFileSync(alt(base.replace(/\.mp4$/, ".txt")), "utf8")
  .split("\n").filter((l) => !/👉|https?:|www\.|luxcriptos\.com|@\w/i.test(l)).join("\n").replace(/ ?#[\p{L}\p{N}_]+/gu, (h) => (++nh > 5 ? "" : h)).replace(/\n{3,}/g, "\n\n").trim();
let titulo = "", fotos = [];
if (esTexto) {
  const m = texto.match(/^# +(.+)\n*/); if (m) { titulo = m[1].trim(); texto = texto.slice(m[0].length).trim(); }
  const raiz = base.replace(/\.txt$/, "");
  fotos = ["", "-2", "-3", "-4"].map((n) => [".jpg", ".png"].map((e) => raiz + n + e).find((f) => fs.existsSync(f))).filter(Boolean);
  if (titulo) fotos = fotos.slice(0, 1);
  if (!texto) { console.log("El texto está vacío"); process.exit(1); }
}
const seg = esTexto ? 0 : Number(execFileSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4]).toString());
console.log((esTexto ? (titulo ? "Artículo: " + titulo : "Texto") + " · imágenes: " + (fotos.join(", ") || "ninguna") : "Video: " + mp4 + " " + seg.toFixed(1) + " s") + "\n---\n" + texto + "\n---");
if (process.env.PRUEBA === "1") { console.log("· Prueba: no se publicó nada"); process.exit(0); }
if (!K) { console.log("::warning::Binance Square: falta la clave BINANCE_SQUARE_OPENAPI_KEY, no se publica"); process.exit(0); }

async function llamar(cual, body) {
  if (!Object.hasOwn(PERMITIDAS, cual)) throw new Error("función no permitida");
  const r = await fetch(BASE + PERMITIDAS[cual], {
    method: "POST", redirect: "error",
    headers: { "X-Square-OpenAPI-Key": K, "Content-Type": "application/json", clienttype: "binanceSkill" },
    body: JSON.stringify(body),
  });
  if (cual === "publicar" && r.status === 504) return { id: "sin-id" };   // Binance lo recibió pero no devolvió el número
  const t = await r.text(); let j;
  try { j = JSON.parse(t); } catch { throw new Error(`${cual}: respuesta ${r.status} que no es de la API`); }
  if (j.code !== "000000") throw new Error(`${cual}: [${j.code}] ${j.message}`);
  return j.data;
}
async function subir(d, f, tipo) {
  const r = await fetch(d.presignedUrl, { method: "PUT", headers: { "Content-Type": tipo }, body: fs.readFileSync(f) });
  if (!r.ok) throw new Error("subida: " + r.status);
  for (let i = 0; i < 60; i++) {
    const s = await llamar("estado", { fileTicket: d.fileTicket });
    if (s.status === 1) return s;
    if (s.status === 2) throw new Error("procesando: " + s.failedReason);
    await new Promise((r) => setTimeout(r, 5000));
  }
  throw new Error("procesando: tardó demasiado");
}
const anotar = (tipo, id) => fs.appendFileSync(REG, [path.basename(path.dirname(base)), "binance", tipo, texto.split("\n")[0].slice(0, 80), base, id].join("\t") + "\n");
const tipoDe = (f) => (/\.png$/.test(f) ? "image/png" : "image/jpeg");
const subirFoto = async (f) => (await subir(await llamar("imagen", { imageName: path.basename(f) }), f, tipoDe(f))).imageUrl;
if (esTexto) {
  try {
    const cuerpo = { contentType: titulo ? 2 : 1, bodyTextOnly: texto }, urls = [];
    for (const f of fotos) urls.push(await subirFoto(f));
    if (titulo) { cuerpo.title = titulo; if (urls[0]) cuerpo.cover = urls[0]; } else if (urls.length) cuerpo.imageList = urls;
    const p = await llamar("publicar", cuerpo);
    console.log("✓ Binance Square:", p.shareLink || p.id);
    anotar(titulo ? "articulo" : "texto", p.id || "sin-id");
    process.exit(0);
  } catch (e) { console.log("✗ Binance Square:", e.message); anotar("error", "fallo"); process.exit(2); }
}
try {
  let tapa = jpg;
  if (!fs.existsSync(tapa)) { tapa = "/tmp/tapa.jpg"; execFileSync("ffmpeg", ["-v", "error", "-y", "-ss", "1", "-i", mp4, "-frames:v", "1", tapa]); }
  const v = await llamar("video", { fileName: path.basename(mp4), size: fs.statSync(mp4).size });
  await subir(v, mp4, "video/mp4");
  const c = await subir(await llamar("imagen", { imageName: path.basename(tapa) }), tapa, "image/jpeg");
  const p = await llamar("publicar", { contentType: 3, fileTicket: v.fileTicket, cover: c.imageUrl, videoTimeSeconds: seg, isPublish: true, bodyTextOnly: texto });
  console.log("✓ Binance Square:", p.shareLink || p.id);
  anotar("video", p.id || "sin-id");
} catch (e) { console.log("✗ Binance Square:", e.message); anotar("error", "fallo"); process.exit(2); }
