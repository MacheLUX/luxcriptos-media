// Arma lo que falte de docentes/contenido/*.json: placas, voz, video, y lo suma a las colas. Lo corre GitHub al recibir contenido nuevo.
// En el .json: «sale» (fecha desde la que puede salir), «vence», «reel»: true si en Instagram va el video en vez de las placas.
// Para rehacer una pieza que todavía no salió: subir el .json corregido (se rehace si cambió).
import fs from "node:fs"; import { spawnSync } from "node:child_process"; import { fileURLToPath } from "node:url"; import { createHash } from "node:crypto";
const D = fileURLToPath(new URL(".", import.meta.url)), MARCA = D + "armado.json", M = fs.existsSync(MARCA) ? JSON.parse(fs.readFileSync(MARCA, "utf8")) : {}, reg = fs.existsSync(D + "publicados.txt") ? fs.readFileSync(D + "publicados.txt", "utf8") : "";
const corre = (c, ...a) => { console.log("$", c, ...a.map((x) => x.replace(D, ""))); const r = spawnSync(c, a, { encoding: "utf8", maxBuffer: 1e8 }); process.stdout.write((r.stdout || "") + (r.stderr || "").slice(-3000)); return r; };
let mal = 0;
for (const f of fs.readdirSync(D + "contenido").filter((x) => x.endsWith(".json")).sort()) {
  const p = D + "contenido/" + f, txt = fs.readFileSync(p, "utf8"), h = createHash("sha256").update(txt.replace(/\r/g, "")).digest("hex").slice(0, 12); let C; try { C = JSON.parse(txt); } catch (e) { console.log("::error::" + f + " no es un JSON válido: " + e.message); mal = 1; continue; }
  if (M[C.id] === h || reg.includes("\tpublicacion\t" + C.id + "\t") && (!C.video || reg.includes("\ttiktok\t" + C.id + "\t"))) continue;
  console.log("::group::" + C.id); let ok = f === C.id + ".json"; if (!ok) console.log("::error::El nombre del archivo tiene que ser igual al id");
  if (ok && (C.placas || C.historia)) ok = corre("node", D + "estudio/placas.mjs", p).status === 0;
  if (ok && C.video && !process.env.SIN_VIDEO) { const v = corre("python3", D + "estudio/voz.py", p); ok = v.status === 0 && !v.stdout.includes("✗"); if (ok) { corre("node", D + "estudio/video.mjs", p, "hoja"); const r = corre("node", D + "estudio/video.mjs", p); ok = r.status === 0; if (ok) { fs.mkdirSync(D + "revisar", { recursive: true }); const k = D + "estudio/tmp/" + C.id; spawnSync("ffmpeg", ["-v", "error", "-y", "-i", D + "video/" + C.id + ".mp4", "-vf", "fps=1/2,scale=270:-1,tile=8x3", "-frames:v", "1", "-update", "1", D + "revisar/" + C.id + ".jpg"]); fs.copyFileSync(k + "/t.json", D + "revisar/" + C.id + ".tiempos.json"); } } }
  if (ok) { const a = [D + "agregar.mjs", C.id]; if (C.sale) a.push("--fecha", C.sale); if (C.vence) a.push("--vence", C.vence); if (C.reel) a.push("--reel"); ok = corre("node", ...a).status === 0; }
  if (ok) M[C.id] = h; else { mal = 1; console.log("::error::No quedó en la cola: " + C.id); } console.log("::endgroup::"); fs.writeFileSync(MARCA, JSON.stringify(M, null, 1) + "\n");
}
if (corre("node", D + "reglas.mjs").status) mal = 1; process.exit(mal);
