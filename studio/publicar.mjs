// LUX STUDIO · Publica el video del día con las APIs oficiales.
//   node studio/publicar.mjs videos/AAAA-MM-DD/<id>.mp4
// Usa el .txt de al lado como texto. Anota cada publicación en publicados.txt.
//
// Claves (GitHub → Settings → Secrets and variables → Actions). Si falta alguna, esa red se saltea:
//   YouTube:   YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN
//   Instagram: IG_USER_ID, IG_TOKEN   (cuenta profesional conectada a una página de Facebook)
//   TikTok:    TT_CLIENT_KEY, TT_CLIENT_SECRET, TT_REFRESH_TOKEN (+ GH_SECRETS_TOKEN opcional para renovarlo)
// SOLO=tiktok (o youtube,instagram) publica solo en esas redes (para pruebas).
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
const portada = mp4.replace(/\.mp4$/, ".jpg");   // la hace studio/velas/render.py; si no está, se publica sin portada
const hayPortada = fs.existsSync(portada);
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
  if (hayPortada) try {   // si YouTube no la acepta, el video ya quedó publicado igual
    const m = await fetch(`https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId=${out.id}&uploadType=media`, {
      method: "POST", headers: { Authorization: "Bearer " + tk.access_token, "Content-Type": "image/jpeg" }, body: fs.readFileSync(portada) });
    console.log(m.ok ? "✓ YouTube: portada cargada" : "⚠ YouTube no aceptó la portada: " + m.status);
  } catch (e) { console.log("⚠ YouTube portada:", e.message); }
}

async function instagram() {
  if (!E.IG_USER_ID || !E.IG_TOKEN) { console.log("· Instagram: sin claves, se saltea"); return; }
  // Instagram baja el video de una URL pública: el repo es público y jsDelivr lo sirve como video/mp4.
  const sha = execSync("git rev-parse HEAD").toString().trim();
  const repo = E.GITHUB_REPOSITORY || "MacheLUX/luxcriptos-media";
  const url = `https://cdn.jsdelivr.net/gh/${repo}@${sha}/${mp4.replace(/\\/g, "/")}`;
  // Token de "Instagram con inicio de sesión de Instagram" (empieza con IG) → graph.instagram.com; si no, Facebook.
  const G = (E.IG_TOKEN.startsWith("IG") ? "https://graph.instagram.com" : "https://graph.facebook.com") + "/v21.0/";
  const crear = async (extra) => (await fetch(G + E.IG_USER_ID + "/media", {
    method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ media_type: "REELS", video_url: url, caption: txt, share_to_feed: "true", ...extra, access_token: E.IG_TOKEN }),
  })).json();
  let c = await crear(hayPortada ? { cover_url: url.replace(/\.mp4$/, ".jpg") } : {});
  if (!c.id && hayPortada) { console.log("⚠ Instagram no aceptó la portada, va sin ella"); c = await crear({}); }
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

  if (E.SIN_HISTORIA) return;
  // Historia del día con el mismo video (la API no permite encuestas ni stickers: esas se hacen a mano).
  try {
    const h = await (await fetch(G + E.IG_USER_ID + "/media", {
      method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: new URLSearchParams({ media_type: "STORIES", video_url: url, access_token: E.IG_TOKEN }),
    })).json();
    if (!h.id) throw new Error(JSON.stringify(h.error || h).slice(0, 200));
    for (let i = 0; i < 40; i++) {
      await new Promise((r) => setTimeout(r, 9000));
      const s = await (await fetch(`${G}${h.id}?fields=status_code&access_token=${encodeURIComponent(E.IG_TOKEN)}`)).json();
      if (s.status_code === "FINISHED") break;
      if (s.status_code === "ERROR") throw new Error("procesando");
    }
    const hp = await (await fetch(G + E.IG_USER_ID + "/media_publish", {
      method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: new URLSearchParams({ creation_id: h.id, access_token: E.IG_TOKEN }),
    })).json();
    if (!hp.id) throw new Error(JSON.stringify(hp.error || hp).slice(0, 200));
    console.log("✓ Instagram Historia:", hp.id);
    anotar("instagram", "historia", hp.id);
  } catch (e) { console.log("✗ Instagram Historia:", e.message); anotar("instagram", "historia-error", "fallo"); }
}

// TikTok (Content Posting API): mientras la app no esté auditada, el video llega como BORRADOR a la bandeja
// de @lux.criptos y se publica desde el celular con un toque (el texto está en el .txt / publicados.txt).
async function tiktok() {
  if (!E.TT_CLIENT_KEY || !E.TT_CLIENT_SECRET || !E.TT_REFRESH_TOKEN) { console.log("· TikTok: sin claves, se saltea"); return; }
  const tk = await (await fetch("https://open.tiktokapis.com/v2/oauth/token/", {
    method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ client_key: E.TT_CLIENT_KEY, client_secret: E.TT_CLIENT_SECRET, grant_type: "refresh_token", refresh_token: E.TT_REFRESH_TOKEN }),
  })).json();
  if (!tk.access_token) throw new Error("TikTok token: " + (tk.error_description || tk.error || "sin token"));
  if (tk.refresh_token && tk.refresh_token !== E.TT_REFRESH_TOKEN) {
    // TikTok rotó la autorización: se guarda la nueva si el workflow tiene permiso para tocar secrets.
    if (E.GH_SECRETS_TOKEN) {
      execSync(`gh secret set TT_REFRESH_TOKEN --repo ${E.GITHUB_REPOSITORY || "MacheLUX/luxcriptos-media"}`,
        { input: tk.refresh_token, env: { ...process.env, GH_TOKEN: E.GH_SECRETS_TOKEN.trim() }, stdio: ["pipe", "ignore", "inherit"] });
      console.log("· TikTok: autorización renovada y guardada");
    } else console.log("⚠ TikTok cambió la autorización (refresh token) y no hay GH_SECRETS_TOKEN para guardarla");
  }
  // Versión para TikTok (sin web ni invitación a registrarse); si no existe, se usa la común.
  const paraTikTok = path.join(path.dirname(mp4), "tiktok", path.basename(mp4));
  const bytes = fs.readFileSync(fs.existsSync(paraTikTok) ? paraTikTok : mp4);
  const ini = await (await fetch("https://open.tiktokapis.com/v2/post/publish/inbox/video/init/", {
    method: "POST", headers: { Authorization: "Bearer " + tk.access_token, "Content-Type": "application/json; charset=UTF-8" },
    body: JSON.stringify({ source_info: { source: "FILE_UPLOAD", video_size: bytes.length, chunk_size: bytes.length, total_chunk_count: 1 } }),
  })).json();
  const d = ini.data || {};
  if (!d.upload_url) throw new Error("TikTok inicio: " + JSON.stringify(ini.error || ini).slice(0, 300));
  const up = await fetch(d.upload_url, {
    method: "PUT",
    headers: { "Content-Type": "video/mp4", "Content-Length": String(bytes.length), "Content-Range": `bytes 0-${bytes.length - 1}/${bytes.length}` },
    body: bytes,
  });
  if (!up.ok) throw new Error("TikTok subida: " + up.status + " " + (await up.text()).slice(0, 200));
  let estado = "";
  for (let i = 0; i < 30; i++) {
    await new Promise((r) => setTimeout(r, 6000));
    const s = await (await fetch("https://open.tiktokapis.com/v2/post/publish/status/fetch/", {
      method: "POST", headers: { Authorization: "Bearer " + tk.access_token, "Content-Type": "application/json; charset=UTF-8" },
      body: JSON.stringify({ publish_id: d.publish_id }),
    })).json();
    estado = (s.data && s.data.status) || "";
    if (estado === "SEND_TO_USER_INBOX" || estado === "PUBLISH_COMPLETE") break;
    if (estado === "FAILED") throw new Error("TikTok procesando: " + (s.data.fail_reason || "falló"));
  }
  console.log("✓ TikTok: borrador enviado a la bandeja de @lux.criptos (" + (estado || "procesando") + ")");
  anotar("tiktok", "borrador", d.publish_id);
}

let fallos = 0;
for (const [nombre, fn] of [["YouTube", youtube], ["Instagram", instagram], ["TikTok", tiktok]]) {
  if (E.SOLO && !E.SOLO.split(",").includes(nombre.toLowerCase())) continue;
  try { await fn(); } catch (e) { fallos++; console.log("✗ " + nombre + ":", e.message); anotar(nombre.toLowerCase(), "error", "fallo"); }
}
fs.appendFileSync("publicados.txt", log.join("\n") + "\n");
process.exit(fallos ? 2 : 0);
