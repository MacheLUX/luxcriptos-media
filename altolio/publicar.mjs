// ALTO LÍO · Sube a YouTube el próximo video de altolio/cola/ (uno por día) y lo anota en altolio/publicados.txt.
// Cada video lleva al lado un .json: { titulo, descripcion, tags, ninos }. Las claves van SOLO en Secrets.
import fs from "node:fs";
const E = process.env, D = "altolio/cola", REG = "altolio/publicados.txt";
const hoy = new Date(Date.now() - 3 * 3600e3).toISOString().slice(0, 10);
const reg = fs.existsSync(REG) ? fs.readFileSync(REG, "utf8") : "";
if (!E.YT_REFRESH_TOKEN_ALTOLIO) { console.log("::notice::Falta autorizar el canal: no se publica."); process.exit(0); }
const pedido = (E.VIDEO || "").trim(); // subida puntual pedida por el dueño: no cuenta el límite diario
if (!pedido && reg.split("\n").some((l) => l.startsWith(hoy + "\t"))) { console.log("Hoy ya se publicó."); process.exit(0); }
const v = fs.readdirSync(D).filter((f) => f.endsWith(".mp4") && (pedido ? f === pedido : !f.startsWith("L"))).sort().find((f) => !reg.includes("\t" + f + "\t"));
if (!v) { console.log("::warning::No quedan videos en la cola de Alto Lío."); process.exit(0); }
const j = JSON.parse(fs.readFileSync(`${D}/${v.replace(/\.mp4$/, ".json")}`, "utf8"));
if (typeof j.ninos !== "boolean") throw new Error("Falta indicar si es contenido para niños (ninos: true/false)");
const tk = await (await fetch("https://oauth2.googleapis.com/token", { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" },
  body: new URLSearchParams({ client_id: E.YT_CLIENT_ID, client_secret: E.YT_CLIENT_SECRET, refresh_token: E.YT_REFRESH_TOKEN_ALTOLIO, grant_type: "refresh_token" }) })).json();
if (!tk.access_token) throw new Error("YouTube token: " + (tk.error_description || tk.error));
const b = fs.readFileSync(`${D}/${v}`);
const i = await fetch("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status", { method: "POST",
  headers: { Authorization: "Bearer " + tk.access_token, "Content-Type": "application/json; charset=UTF-8", "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": String(b.length) },
  body: JSON.stringify({ snippet: { title: j.titulo, description: j.descripcion, categoryId: j.categoria || "1", defaultLanguage: "es", tags: j.tags || [] }, status: { privacyStatus: "public", selfDeclaredMadeForKids: j.ninos } }) });
const loc = i.headers.get("location"); if (!loc) throw new Error("YouTube inicio: " + i.status + " " + (await i.text()).slice(0, 300));
const o = await (await fetch(loc, { method: "PUT", headers: { "Content-Type": "video/mp4" }, body: b })).json();
if (!o.id) throw new Error("YouTube subida: " + JSON.stringify(o).slice(0, 300));
const mini = `${D}/${v.replace(/\.mp4$/, ".jpg")}`; // miniatura opcional (capítulos largos)
if (fs.existsSync(mini)) {
  const r = await fetch("https://www.googleapis.com/upload/youtube/v3/thumbnails/set?uploadType=media&videoId=" + o.id, { method: "POST", headers: { Authorization: "Bearer " + tk.access_token, "Content-Type": "image/jpeg" }, body: fs.readFileSync(mini) });
  console.log(r.ok ? "✓ miniatura" : "::warning::Miniatura: " + r.status + " " + (await r.text()).slice(0, 200));
}
fs.appendFileSync(REG, [hoy, v, o.id, j.titulo].join("\t") + "\n");
console.log("✓ https://youtube.com/shorts/" + o.id);
