// Conectar YouTube UNA vez (en tu PC):
//   node studio/youtube_token.mjs <CLIENT_ID> <CLIENT_SECRET>
// Abre la pantalla oficial de Google para que autorices el canal y te muestra el REFRESH TOKEN.
// Ese valor lo pegás vos en GitHub → Settings → Secrets → Actions como YT_REFRESH_TOKEN. No se guarda en ningún archivo.
import http from "node:http";
import { exec } from "node:child_process";

const [id, secret] = process.argv.slice(2);
if (!id || !secret) { console.log("uso: node studio/youtube_token.mjs <CLIENT_ID> <CLIENT_SECRET>"); process.exit(1); }
const PORT = 53682, redirect = `http://127.0.0.1:${PORT}/`;
const auth = "https://accounts.google.com/o/oauth2/v2/auth?" + new URLSearchParams({
  client_id: id, redirect_uri: redirect, response_type: "code", access_type: "offline", prompt: "consent",
  scope: "https://www.googleapis.com/auth/youtube.upload",
});
http.createServer(async (req, res) => {
  const code = new URL(req.url, redirect).searchParams.get("code");
  if (!code) { res.end("Falta el código"); return; }
  const tk = await (await fetch("https://oauth2.googleapis.com/token", {
    method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ code, client_id: id, client_secret: secret, redirect_uri: redirect, grant_type: "authorization_code" }),
  })).json();
  res.writeHead(200, { "Content-Type": "text/html; charset=utf-8" });
  res.end("<h2>Listo. Volvé a la terminal.</h2>");
  console.log(tk.refresh_token ? "\nYT_REFRESH_TOKEN =\n" + tk.refresh_token + "\n\nPegalo en GitHub Secrets y cerrá esta ventana." : "Error: " + JSON.stringify(tk));
  process.exit(0);
}).listen(PORT, "127.0.0.1", () => {
  console.log("Abriendo Google para autorizar el canal…\nSi no se abre, copiá esto en el navegador:\n" + auth);
  exec((process.platform === "win32" ? 'start "" "' : process.platform === "darwin" ? 'open "' : 'xdg-open "') + auth + '"');
});
