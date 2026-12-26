// LUX STUDIO · Junta las estadísticas de las 3 redes en estadisticas.json (para el registro y el informe semanal).
//   node studio/estadisticas.mjs [salida.json]
// Usa las mismas claves que publicar.mjs. Si a una red le faltan permisos, lo anota y sigue.
import fs from "node:fs";
import { execSync } from "node:child_process";

const E = process.env;
const out = { generado: new Date().toISOString(), youtube: null, instagram: null, tiktok: null, errores: [] };
const j = async (r) => { const t = await r.text(); try { return JSON.parse(t); } catch { return { raw: t.slice(0, 200) }; } };
const hoy = new Date();
const dia = (d) => new Date(hoy.getTime() - d * 864e5).toISOString().slice(0, 10);

async function youtube() {
  if (!E.YT_REFRESH_TOKEN) return;
  const tk = await j(await fetch("https://oauth2.googleapis.com/token", {
    method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ client_id: E.YT_CLIENT_ID, client_secret: E.YT_CLIENT_SECRET, refresh_token: E.YT_REFRESH_TOKEN, grant_type: "refresh_token" }),
  }));
  if (!tk.access_token) throw new Error("token: " + (tk.error || "?"));
  const H = { Authorization: "Bearer " + tk.access_token };
  const yt = { permisos: tk.scope };
  const ch = await j(await fetch("https://www.googleapis.com/youtube/v3/channels?part=snippet,statistics,contentDetails&mine=true", { headers: H }));
  const c = (ch.items || [])[0];
  if (!c) throw new Error("canal: " + JSON.stringify(ch.error || ch).slice(0, 200));
  yt.canal = { id: c.id, nombre: c.snippet.title, suscriptores: +c.statistics.subscriberCount, vistas: +c.statistics.viewCount, videos: +c.statistics.videoCount };
  const up = c.contentDetails.relatedPlaylists.uploads;
  const pl = await j(await fetch(`https://www.googleapis.com/youtube/v3/playlistItems?part=contentDetails&maxResults=15&playlistId=${up}`, { headers: H }));
  const ids = (pl.items || []).map((i) => i.contentDetails.videoId).join(",");
  if (ids) {
    const vs = await j(await fetch(`https://www.googleapis.com/youtube/v3/videos?part=snippet,statistics,status&id=${ids}`, { headers: H }));
    yt.ultimos = (vs.items || []).filter((v) => v.status.privacyStatus === "public").map((v) => ({
      id: v.id, titulo: v.snippet.title, fecha: v.snippet.publishedAt.slice(0, 10),
      vistas: +(v.statistics.viewCount || 0), likes: +(v.statistics.likeCount || 0), comentarios: +(v.statistics.commentCount || 0),
    }));
  }
  if (/yt-analytics/.test(tk.scope || "")) {
    const q = new URLSearchParams({ ids: "channel==MINE", startDate: dia(28), endDate: dia(1),
      metrics: "views,estimatedMinutesWatched,averageViewPercentage,subscribersGained,subscribersLost,likes,comments,shares" });
    const a = await j(await fetch("https://youtubeanalytics.googleapis.com/v2/reports?" + q, { headers: H }));
    if (a.rows) yt.ultimos28dias = Object.fromEntries(a.columnHeaders.map((h, i) => [h.name, a.rows[0][i]]));
    else out.errores.push("youtube analytics: " + JSON.stringify(a.error || a).slice(0, 200));
    // Retención de cada video (YouTube la entrega con 2 o 3 días de atraso)
    const qv = new URLSearchParams({ ids: "channel==MINE", startDate: dia(28), endDate: dia(0), dimensions: "video", sort: "-views", maxResults: "25",
      metrics: "views,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained" });
    const v = await j(await fetch("https://youtubeanalytics.googleapis.com/v2/reports?" + qv, { headers: H }));
    if (v.rows) yt.porVideo = v.rows.map((r) => Object.fromEntries(v.columnHeaders.map((h, i) => [h.name, r[i]])));
    else out.errores.push("youtube por video: " + JSON.stringify(v.error || v).slice(0, 200));
  }
  out.youtube = yt;
}

// Tiempo de reproducción de cada reel, resumen del perfil y si se pueden leer los comentarios.
async function instagramDetalle(ig) {
  const G = "https://graph.facebook.com/v21.0/", T = "access_token=" + encodeURIComponent(E.IG_TOKEN);
  for (const m of ig.ultimos || []) {
    if (m.tipo !== "REELS") continue;
    const r = await j(await fetch(`${G}${m.id}/insights?metric=ig_reels_avg_watch_time,reach,views,saved,shares&${T}`));
    if (r.data) { m.insights = m.insights || {}; for (const d of r.data) m.insights[d.name] = d.values?.[0]?.value; }
    else m.sinDatos = (r.error?.message || "?").slice(0, 120);
  }
  const con = (ig.ultimos || []).find((m) => m.comentarios > 0);
  if (con) { const c = await j(await fetch(`${G}${con.id}/comments?fields=id&${T}`)); ig.leeComentarios = c.error ? c.error.message.slice(0, 120) : (c.data || []).length; }
  const u = Math.floor(Date.now() / 1000), p = await j(await fetch(`${G}${E.IG_USER_ID}/insights?metric=website_clicks,profile_views,reach,follows_and_unfollows&period=day&metric_type=total_value&since=${u - 28 * 86400}&until=${u}&${T}`));
  ig.perfil28dias = p.data ? Object.fromEntries(p.data.map((d) => [d.name, d.total_value?.value])) : (p.error?.message || "?").slice(0, 120);
}

async function instagram() {
  if (!E.IG_TOKEN) return;
  const G = "https://graph.facebook.com/v21.0/";
  const T = "access_token=" + encodeURIComponent(E.IG_TOKEN);
  const p = await j(await fetch(`${G}${E.IG_USER_ID}?fields=username,followers_count,follows_count,media_count&${T}`));
  if (!p.username) throw new Error(JSON.stringify(p.error || p).slice(0, 200));
  const ig = { perfil: p };
  const m = await j(await fetch(`${G}${E.IG_USER_ID}/media?fields=id,caption,media_product_type,timestamp,like_count,comments_count,permalink&limit=12&${T}`));
  ig.ultimos = (m.data || []).map((x) => ({ id: x.id, tipo: x.media_product_type, fecha: x.timestamp.slice(0, 10),
    texto: (x.caption || "").split("\n")[0].slice(0, 70), likes: x.like_count, comentarios: x.comments_count, link: x.permalink }));
  // Insights (requiere instagram_manage_insights): alcance y vistas de cada reel
  for (const x of ig.ultimos.filter((v) => v.tipo === "REELS").slice(0, 8)) {
    const r = await j(await fetch(`${G}${x.id}/insights?metric=reach,views,saved,shares,total_interactions&${T}`));
    if (r.data) x.insights = Object.fromEntries(r.data.map((d) => [d.name, d.values?.[0]?.value]));
    else { out.errores.push("instagram insights: " + (r.error?.message || "?").slice(0, 150)); break; }
  }
  await instagramDetalle(ig).catch((e) => out.errores.push("instagram detalle: " + e.message));
  out.instagram = ig;
}

async function tiktok() {
  if (!E.TT_REFRESH_TOKEN) return;
  const tk = await j(await fetch("https://open.tiktokapis.com/v2/oauth/token/", {
    method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ client_key: E.TT_CLIENT_KEY, client_secret: E.TT_CLIENT_SECRET, grant_type: "refresh_token", refresh_token: E.TT_REFRESH_TOKEN }),
  }));
  if (!tk.access_token) throw new Error("token: " + (tk.error || "?"));
  // TikTok rota la autorización cada vez que se usa: hay que guardar la nueva o la próxima vez falla
  if (tk.refresh_token && tk.refresh_token !== E.TT_REFRESH_TOKEN) {
    if (E.GH_SECRETS_TOKEN) {
      execSync(`gh secret set TT_REFRESH_TOKEN --repo ${E.GITHUB_REPOSITORY || "MacheLUX/luxcriptos-media"}`,
        { input: tk.refresh_token, env: { ...process.env, GH_TOKEN: E.GH_SECRETS_TOKEN.trim() }, stdio: ["pipe", "ignore", "inherit"] });
      E.TT_REFRESH_TOKEN = tk.refresh_token;
    } else out.errores.push("tiktok: la autorización cambió y no hay GH_SECRETS_TOKEN para guardarla");
  }
  const H = { Authorization: "Bearer " + tk.access_token, "Content-Type": "application/json" };
  const tt = { permisos: tk.scope };
  const u = await j(await fetch("https://open.tiktokapis.com/v2/user/info/?fields=display_name,follower_count,following_count,likes_count,video_count", { headers: H }));
  tt.perfil = u.data?.user || null;
  if (/video\.list/.test(tk.scope || "")) {
    const v = await j(await fetch("https://open.tiktokapis.com/v2/video/list/?fields=id,title,create_time,view_count,like_count,comment_count,share_count",
      { method: "POST", headers: H, body: JSON.stringify({ max_count: 12 }) }));
    tt.ultimos = (v.data?.videos || []).map((x) => ({ ...x, fecha: new Date(x.create_time * 1000).toISOString().slice(0, 10) }));
  }
  out.tiktok = tt;
}

for (const [n, f] of [["youtube", youtube], ["instagram", instagram], ["tiktok", tiktok]]) {
  try { await f(); } catch (e) { out.errores.push(n + ": " + e.message); }
}
const dest = process.argv[2] || "estadisticas.json";
fs.writeFileSync(dest, JSON.stringify(out, null, 2));
const r = [];
if (out.youtube?.canal) r.push(`YouTube ${out.youtube.canal.nombre}: ${out.youtube.canal.suscriptores} subs · ${out.youtube.canal.vistas} vistas · permisos: ${out.youtube.permisos}`);
if (out.instagram?.perfil) r.push(`Instagram @${out.instagram.perfil.username}: ${out.instagram.perfil.followers_count} seguidores · ${out.instagram.perfil.media_count} posts`);
if (out.tiktok) r.push(`TikTok: ${out.tiktok.perfil ? out.tiktok.perfil.follower_count + " seguidores" : "sin datos de perfil"} · permisos: ${out.tiktok.permisos}`);
console.log(r.join("\n") + (out.errores.length ? "\nAvisos:\n- " + out.errores.join("\n- ") : ""));
