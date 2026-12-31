// node docentes/estudio/placas.mjs contenido/ID.json  → docentes/img/ID-1.jpg … e ID-h.jpg (historia)
import fs from "node:fs"; import path from "node:path"; import { abrir } from "./nav.mjs";
const aca = import.meta.dirname, img = path.join(aca, "../img"), mal = [];
for (const f of process.argv.slice(2)) {
  const C = JSON.parse(fs.readFileSync(f, "utf8")), pl = C.placas || [];
  for (const [hist, L] of [[0, pl], [1, C.historia ? [C.historia] : []]]) { if (!L.length) continue;
    const b = await abrir(path.join(aca, "placa.html"), 1080, hist ? 1920 : 1350);
    for (let i = 0; i < L.length; i++) { const n = `${C.id}-${hist ? "h" : i + 1}.jpg`, k = await b.ev(`pinta(${JSON.stringify({ tema: C.tema, ...L[i] })},${hist},${i + 1},${L.length})`);
      await new Promise((r) => setTimeout(r, 120)); await b.foto(path.join(img, n)); console.log(n, "tamaño de letra", k); if (k < 0.72) mal.push(n); }
    await b.cerrar(); }
}
if (mal.length) { console.log("✗ Demasiado texto, acortalo: " + mal.join(", ")); process.exit(1); }
process.exit(0);
