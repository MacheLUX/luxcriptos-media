// LUX STUDIO · vigilante. Revisa que el video del día haya salido en todas las redes y que nada esté por vencer.
// Uso: node studio/vigilante.mjs [AAAA-MM-DD]  → escribe vigilante.json con { fecha, mp4, faltan[], problemas[] }
// No publica nada: el workflow decide qué reintentar según "faltan". No imprime claves (el repo es PÚBLICO).
import fs from "node:fs";

const E = process.env;
const fecha = process.argv[2] || new Intl.DateTimeFormat("en-CA", { timeZone: "America/New_York" }).format(new Date(Date.now() - 6 * 36e5));   // si GitHub lo corre pasada la medianoche, revisa el día que terminó
const log = fs.existsSync("publicados.txt") ? fs.readFileSync("publicados.txt", "utf8").split(/\r?\n/) : [];
const hoy = log.map((l) => l.split("\t")).filter((c) => c[0] === fecha && (c[4] || "").includes(`videos/${fecha}/`));
const ok = (red, tipo) => hoy.some((c) => c[1] === red && (!tipo || c[2] === tipo) && !/error/.test(c[2]));

const dir = `videos/${fecha}`;
const mp4 = fs.existsSync(dir) ? (fs.readdirSync(dir).find((f) => f.endsWith(".mp4")) || "") : "";
const hayGuion = fs.existsSync(`studio/guiones/${fecha}.json`);
const faltan = [], problemas = [];

if (!mp4) {
  if (hayGuion) problemas.push(`El video de hoy (${fecha}) no se grabó. Lo relanzo automáticamente.`);
  else problemas.push(`No hay guion para hoy (${fecha}), así que hoy no salió video.`);
} else {
  if (!ok("youtube", "short")) faltan.push("youtube");
  if (!ok("instagram", "reel")) faltan.push("instagram");
  if (!ok("tiktok")) faltan.push("tiktok");
  if (ok("instagram", "reel") && !ok("instagram", "historia")) problemas.push("La historia de Instagram de hoy falló (el reel sí salió).");
}

if (mp4 && !ok("binance") && hoy.some((c) => c[1] === "binance")) problemas.push("El video de hoy falló en Binance Feed. Se vuelve a intentar solo después de esta revisión.");

// Guiones para los próximos 7 días.
const sinGuion = [];
for (let i = 1; i <= 7; i++) {
  const d = new Date(fecha + "T12:00:00Z"); d.setUTCDate(d.getUTCDate() + i);
  const f = d.toISOString().slice(0, 10);
  if (!fs.existsSync(`studio/guiones/${f}.json`)) sinGuion.push(f);
}
if (sinGuion.length) problemas.push(`Faltan guiones para: ${sinGuion.join(", ")}.`);

// Autorizaciones (sin efectos: YouTube se prueba pidiendo un acceso; Instagram, leyendo la cuenta).
try {
  if (E.YT_REFRESH_TOKEN) {
    const r = await (await fetch("https://oauth2.googleapis.com/token", {
      method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: new URLSearchParams({ client_id: E.YT_CLIENT_ID, client_secret: E.YT_CLIENT_SECRET, refresh_token: E.YT_REFRESH_TOKEN, grant_type: "refresh_token" }),
    })).json();
    if (!r.access_token) problemas.push(`La autorización de YouTube no funciona (${r.error || "sin acceso"}): hay que reconectar YouTube.`);
  } else problemas.push("Falta la autorización de YouTube en Secrets.");
} catch { problemas.push("No pude comprobar YouTube (error de red)."); }
try {
  if (E.IG_TOKEN && E.IG_USER_ID) {
    const G = E.IG_TOKEN.startsWith("IG") ? "https://graph.instagram.com" : "https://graph.facebook.com";
    const r = await (await fetch(`${G}/v21.0/${E.IG_USER_ID}?fields=id&access_token=${encodeURIComponent(E.IG_TOKEN)}`)).json();
    if (!r.id) problemas.push(`La autorización de Instagram no funciona (código ${(r.error && r.error.code) || "?"}): hay que reconectar Instagram.`);
  } else problemas.push("Falta la autorización de Instagram en Secrets.");
} catch { problemas.push("No pude comprobar Instagram (error de red)."); }
if (!E.TT_REFRESH_TOKEN) problemas.push("Falta la autorización de TikTok en Secrets.");

// Vencimientos con fecha fija.
const dias = (f) => Math.round((Date.parse(f) - Date.parse(fecha)) / 864e5);
const dGh = dias("2027-12-22");
if (dGh <= 21) problemas.push(`El permiso de GitHub (GH_SECRETS_TOKEN) vence el 22/12/2027 (${dGh} días): hay que renovarlo.`);

const out = { fecha, mp4: mp4 ? `${dir}/${mp4}` : "", hayGuion, faltan, problemas };
fs.writeFileSync("vigilante.json", JSON.stringify(out, null, 2));
console.log(JSON.stringify(out, null, 2));
