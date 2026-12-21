// LUX STUDIO · Publica el video del día con las APIs oficiales.
//   node studio/publicar.mjs videos/AAAA-MM-DD/<id>.mp4
// Usa el .txt de al lado como texto. Anota cada publicación en publicados.txt.
//
// Claves (GitHub → Settings → Secrets and variables → Actions). Si falta alguna, esa red se saltea:
//   YouTube:   YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN
//   Instagram: IG_USER_ID, IG_TOKEN   (cuenta profesional conectada a una página de Facebook)
// El repo es PÚBLICO: las claves van SOLO en Secrets, nunca en archivos.
import fs from "node:fs";
import path from "node:path";
import { execSync } from "node:child_process";

const mp4 = process.argv[2];
if (!mp4 || !fs.existsSync(mp4)) { console.log("No está el video:", mp4); process.exit(1); }
const txt = fs.readFileSync(mp4.replace(/\.mp4$/, ".txt"), "utf8").trim();
const fecha = path.basename(path.dirname(mp4));
const titulo0 = txt.split("\n")[0].replace(/[#]/g, "").trim();
const E = process.env;
const log = [];
const anotar = (red, tipo, id) => log.push([fecha, red, tipo, titulo0.slice(0, 80), mp4, id].join("\t"));

async function youtube() {
  if (!E.YT_CLIENT_ID || !E.YT_CLIENT_SECRET || !E.YT_REFRESH_TOKEN) { console.log("· YouTube: sin claves, se saltea"); return; }
  const tk = await (await fetch("https://oauth2.googleapis.com/token", {
    method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ client_id: E.YT_CLIENT_ID, client_secret: E.YT_CLIENT_SECRET, refresh_token: E.YT_REFRESH_TOKEN, grant_type: "refresh_token" }),
  })).json();
  if (!tk.access_token) throw new Error("YouTube token: " + JSON.stringify(tk).slice(0, 200));
  const title = (titulo0.length > 90 ? titulo0.slice(0, 87) + "…" : titulo0) + " #Shorts";
  const meta = {
    snippet: { title, description: txt, categoryId: "27", defaultLanguage: "es", tags: (txt.match(/#\w+/g) || []).map((h) => h.slice(1)).slice(0, 12) },
    status: { privacyStatus: "public", selfDeclaredMadeForKids: false },
  };
  const bytes = fs.readFileSync(mp4);
  const ini = await fetch("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status", {
    method: "POST",
    headers: { Authorization: "Bearer " + tk.access_token, "Content-Type": "application/json; charset=UTF-8", "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": String(bytes.length) },
    body: JSON.stringify(meta),
  });
  const loc = ini.headers.get("location");
  if (!loc) throw new Error("YouTube inicio: " + ini.status + " " + (await ini.text()).slice(0, 300));
  const up = await fetch(loc, { method: "PUT", headers: { "Content-Type": "video/mp4" }, body: bytes });
  const out = await up.json();
  if (!out.id) throw new Error("YouTube subida: " + JSON.stringify(out).slice(0, 300));
  console.log("✓ YouTube Short:", "https://youtube.com/shorts/" + out.id);
  anotar("youtube", "short", out.id);
}

async function instagram() {
  if (!E.IG_USER_ID || !E.IG_TOKEN) { console.log("· Instagram: sin claves, se saltea"); return; }
  // Instagram baja el video de una URL pública: el repo es público y jsDelivr lo sirve como video/mp4.
  const sha = execSync("git rev-parse HEAD").toString().trim();
  const repo = E.GITHUB_REPOSITORY || "MacheLUX/luxcriptos-media";
  const url = `https://cdn.jsdelivr.net/gh/${repo}@${sha}/${mp4.replace(/\\/g, "/")}`;
  // Token de "Instagram con inicio de sesión de Instagram" (empieza con IG) → graph.instagram.com; si no, Facebook.
  const G = (E.IG_TOKEN.startsWith("IG") ? "https://graph.instagram.com" : "https://graph.facebook.com") + "/v21.0/";
  const c = await (await fetch(G + E.IG_USER_ID + "/media", {
    method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ media_type: "REELS", video_url: url, caption: txt, share_to_feed: "true", access_token: E.IG_TOKEN }),
  })).json();
  if (!c.id) throw new Error("Instagram contenedor: " + JSON.stringify(c).slice(0, 300));
  for (let i = 0; i < 40; i++) {   // hasta ~6 minutos procesando
    await new Promise((r) => setTimeout(r, 9000));
    const s = await (await fetch(`${G}${c.id}?fields=status_code,status&access_token=${encodeURIComponent(E.IG_TOKEN)}`)).json();
    if (s.status_code === "FINISHED") break;
    if (s.status_code === "ERROR") throw new Error("Instagram procesando: " + JSON.stringify(s).slice(0, 300));
  }
  const p = await (await fetch(G + E.IG_USER_ID + "/media_publish", {
    method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ creation_id: c.id, access_token: E.IG_TOKEN }),
  })).json();
  if (!p.id) throw new Error("Instagram publicar: " + JSON.stringify(p).slice(0, 300));
  console.log("✓ Instagram Reel:", p.id);
  anotar("instagram", "reel", p.id);
}

let fallos = 0;
for (const [nombre, fn] of [["YouTube", youtube], ["Instagram", instagram]]) {
  try { await fn(); } catch (e) { fallos++; console.log("✗ " + nombre + ":", e.message); anotar(nombre.toLowerCase(), "error", "fallo"); }
}
// TikTok: hasta que aprueben la app, se sube a mano (el video y el texto quedan en esta carpeta).
anotar("tiktok", "video", "manual (cuenta @lux.criptos)");
fs.appendFileSync("publicados.txt", log.join("\n") + "\n");
process.exit(fallos ? 2 : 0);
