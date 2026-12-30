// ALTO LÍO · Sube a YouTube desde altolio/cola/ y lo anota en altolio/publicados.txt.
// Cada corrida: un corto (NNN-*.mp4) y, si hay uno listo, un capítulo largo (LNN-*.mp4). Máximo uno de cada tipo por día.
// Cada video lleva al lado un .json: { titulo, descripcion, tags, ninos } y, si se quiere, un .jpg de miniatura (largos).
//   "idiomas": { en: { title, description }, pt: {...} }  título y descripción que ve cada país en su idioma.
//   "desde": "AAAA-MM-DD"  no sale antes de ese día.   "con": "L02-x.mp4"  corto de adelanto: sale el mismo día que ese largo.
// Las claves van SOLO en Secrets.
import fs from "node:fs";
const E = process.env, D = "altolio/cola", REG = "altolio/publicados.txt";
const hoy = new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 10);
const reg = fs.existsSync(REG) ? fs.readFileSync(REG, "utf8") : "";
if (!E.YT_REFRESH_TOKEN_ALTOLIO) { console.log("::notice::Falta autorizar el canal: no se publica."); process.exit(0); }
const pedido = (E.VIDEO || "").trim(); // subida puntual pedida por el dueño: no cuenta el límite diario
const largo = (f) => f.startsWith("L"), datos = (f) => JSON.parse(fs.readFileSync(`${D}/${f.replace(/\.mp4$/, ".json")}`, "utf8"));
const deHoy = reg.split("\n").filter((l) => l.startsWith(hoy + "\t")).map((l) => l.split("\t")[1]);
const faltan = fs.readdirSync(D).filter((f) => f.endsWith(".mp4") && !reg.includes("\t" + f + "\t")).sort();
let subir = [];
if (pedido) subir = faltan.filter((f) => f === pedido);
else {
  const listo = (f) => !(datos(f).desde > hoy);
  const L = deHoy.some(largo) ? null : faltan.filter(largo).find(listo);
  if (L) subir.push(L);
  if (!deHoy.some((f) => !largo(f))) {
    const cortos = faltan.filter((f) => !largo(f) && listo(f)), con = (f) => datos(f).con;
    const c = cortos.find((f) => L && con(f) === L) || cortos.find((f) => !con(f) || !faltan.includes(con(f)));
    if (c) subir.push(c);
  }
}
if (!subir.length) { console.log("Nada para publicar ahora (pendientes: " + faltan.length + ")."); process.exit(0); }
const tk = await (await fetch("https://oauth2.googleapis.com/token", { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" },
  body: new URLSearchParams({ client_id: E.YT_CLIENT_ID, client_secret: E.YT_CLIENT_SECRET, refresh_token: E.YT_REFRESH_TOKEN_ALTOLIO, grant_type: "refresh_token" }) })).json();
if (!tk.access_token) throw new Error("YouTube token: " + (tk.error_description || tk.error));
const ids = {};
for (const v of subir) {
  const j = datos(v);
  if (typeof j.ninos !== "boolean") throw new Error("Falta indicar si es contenido para niños (ninos: true/false)");
  const ya = reg.split("\n").map((l) => l.split("\t")).find((l) => l[1] === j.con); // el largo pudo salir antes
  const idL = ids[j.con] || (ya && ya[2]), link = (x) => x.replaceAll("{LARGO}", idL ? "https://youtu.be/" + idL : "https://www.youtube.com/@AltoLioOk/videos"), desc = link(j.descripcion);
  for (const k in j.idiomas || {}) j.idiomas[k].description = link(j.idiomas[k].description);
  const b = fs.readFileSync(`${D}/${v}`);
  const i = await fetch("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status,localizations", { method: "POST",
    headers: { Authorization: "Bearer " + tk.access_token, "Content-Type": "application/json; charset=UTF-8", "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": String(b.length) },
    body: JSON.stringify({ snippet: { title: j.titulo, description: desc, categoryId: j.categoria || "1", defaultLanguage: "es", defaultAudioLanguage: "es", tags: j.tags || [] }, ...(j.idiomas ? { localizations: j.idiomas } : {}), status: { privacyStatus: "public", selfDeclaredMadeForKids: j.ninos } }) });
  const loc = i.headers.get("location"); if (!loc) throw new Error("YouTube inicio: " + i.status + " " + (await i.text()).slice(0, 300));
  const o = await (await fetch(loc, { method: "PUT", headers: { "Content-Type": "video/mp4" }, body: b })).json();
  if (!o.id) throw new Error("YouTube subida: " + JSON.stringify(o).slice(0, 300));
  ids[v] = o.id;
  fs.appendFileSync(REG, [hoy, v, o.id, j.titulo].join("\t") + "\n");
  console.log("✓ https://youtu.be/" + o.id);
  const mini = `${D}/${v.replace(/\.mp4$/, ".jpg")}`;
  if (fs.existsSync(mini)) {
    const r = await fetch("https://www.googleapis.com/upload/youtube/v3/thumbnails/set?uploadType=media&videoId=" + o.id, { method: "POST", headers: { Authorization: "Bearer " + tk.access_token, "Content-Type": "image/jpeg" }, body: fs.readFileSync(mini) });
    console.log(r.ok ? "✓ miniatura" : "::warning::Miniatura: " + r.status + " " + (await r.text()).slice(0, 200));
  }
}
