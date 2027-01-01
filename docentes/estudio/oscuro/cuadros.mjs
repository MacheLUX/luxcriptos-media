import fs from "node:fs"; import path from "node:path"; import { abrir } from "../nav.mjs";
const C = JSON.parse(fs.readFileSync(process.argv[2], "utf8")), out = process.argv[3], hoja = process.argv[4];
const hacer = async (e, k) => { const b = await abrir(path.join(import.meta.dirname, "escenas.html"), 1080, 1920, k + 1), y = await b.ev(`escena(${JSON.stringify(e)})`); if (y > 1480) console.log("✗ escena", k + 1, "se pasa de largo:", y);
  const n = Math.round((e.s || 3) * 30); for (let i = hoja ? n - 10 : 0; i < n; i += hoja ? n : 1) { await b.ev(`ir(${i / 30})`); await b.foto(path.join(out, `${String(k).padStart(2, "0")}-${String(i).padStart(4, "0")}.jpg`)); } await b.cerrar(); };
await Promise.all(C.escenas.map(hacer)); process.exit(0);
