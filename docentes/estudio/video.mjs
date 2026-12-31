// node docentes/estudio/video.mjs contenido/ID.json [hoja]  → arma docentes/video/ID.mp4 (o, con «hoja», sólo una hoja de cuadros para revisar).
// Antes: python3 docentes/estudio/voz.py contenido/ID.json (deja la voz y los tiempos en docentes/estudio/tmp/ID/). Sin voz usa tiempos estimados, para mirar el diseño.
import fs from "node:fs"; import path from "node:path"; import os from "node:os"; import { execFileSync } from "node:child_process"; import { abrir } from "./nav.mjs";
const aca = import.meta.dirname, C = JSON.parse(fs.readFileSync(process.argv[2], "utf8")), V = { tema: C.tema, ...C.video }, hoja = process.argv[3] === "hoja", FPS = 30;
const tmp = path.join(aca, "tmp", C.id), fr = path.join(tmp, "fr"); fs.rmSync(fr, { recursive: true, force: true }); fs.mkdirSync(fr, { recursive: true });
let T; const ft = path.join(tmp, "t.json");
if (fs.existsSync(ft)) T = JSON.parse(fs.readFileSync(ft, "utf8")); else { console.log("(sin voz: tiempos estimados)"); let a = 0; T = V.escenas.map((s) => { const w = (s.voz || "").split(/\s+/).filter(Boolean); let t = a + .1; const W = w.map((x) => { const d = .13 + x.length * .045, r = [x, t, t + d]; t += d + (/[.,!?:]$/.test(x) ? .18 : .02); return r; }); const b = Math.max(t + .25, a + 1.4); const o = { a, b, w: W }; a = b; return o; }); }
const fin = T.at(-1).b, total = Math.ceil(fin * FPS); if (T.length !== V.escenas.length) throw new Error("La voz no coincide con las escenas: volvé a grabar");
if (fin < 15 || fin > 50) console.log("⚠ Dura " + fin.toFixed(1) + " s: lo ideal es 20 a 45");
const F = hoja ? V.escenas.flatMap((_, i) => [.35, .9].map((k) => Math.floor((T[i].a + (T[i].b - T[i].a) * k) * FPS))) : [...Array(total).keys()], n = hoja ? 1 : Math.max(2, Math.min(4, os.cpus().length - 1));
await Promise.all([...Array(n).keys()].map(async (k) => { const b = await abrir(path.join(aca, "video.html"), 1080, 1920, k), g = await b.ev(`arma(${JSON.stringify(V)},${JSON.stringify(T)})`);
  if (!k) { console.log("Tamaño de letra por escena", g.join(" ")); if (g.some((x) => x < .6)) { await b.cerrar(); throw new Error("Hay una escena con demasiado texto (número más bajo): acortala"); } }
  for (let j = k; j < F.length; j += n) { await b.ev(`render(${F[j] / FPS})`); await b.foto(path.join(fr, String(j).padStart(5, "0") + ".jpg"), hoja ? 80 : 92); } await b.cerrar(); }));
const ff = (...a) => execFileSync("ffmpeg", ["-v", "error", "-y", ...a], { stdio: "inherit" });
if (hoja) { ff("-i", path.join(fr, "%05d.jpg"), "-vf", `scale=360:-1,tile=${Math.min(6, F.length)}x${Math.ceil(F.length / 6)}`, "-frames:v", "1", "-update", "1", path.join(tmp, "hoja.jpg")); console.log("Mirá " + path.join(tmp, "hoja.jpg")); process.exit(0); }
const wav = path.join(tmp, "a.wav"); if (!fs.existsSync(wav)) throw new Error("Falta el sonido: python3 docentes/estudio/voz.py o musica.py");
const sal = path.join(aca, "../video", C.id + ".mp4");
ff("-framerate", String(FPS), "-i", path.join(fr, "%05d.jpg"), "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "5M", "-bufsize", "10M", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "aac", "-b:a", "160k", "-t", String(fin), "-movflags", "+faststart", sal);
console.log("✓ " + sal, (fs.statSync(sal).size / 1e6).toFixed(1) + " MB", fin.toFixed(1) + " s"); fs.rmSync(fr, { recursive: true, force: true }); process.exit(0);
