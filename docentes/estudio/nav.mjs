// Chrome sin ventana, en Windows o Linux. abrir(archivo,ancho,alto,n) → {ev, foto, cerrar}
import { spawn, execSync } from "node:child_process"; import fs from "node:fs"; import os from "node:os"; import path from "node:path"; import { pathToFileURL } from "node:url";
const busca = () => { if (process.env.CHROME) return process.env.CHROME;
  for (const p of ["C:/Program Files/Google/Chrome/Application/chrome.exe", "/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"]) if (fs.existsSync(p)) return p;
  try { const r = execSync("find / -type f \\( -name chrome -o -name headless_shell -o -name chrome-headless-shell \\) -perm -u+x 2>/dev/null | head -1", { shell: "/bin/bash" }).toString().trim(); if (r) return r; } catch { /* sigue */ }
  throw new Error("No encuentro Chrome: instalalo (npx playwright install chromium) o indicá CHROME=ruta"); };
export async function abrir(html, w, h, n = 0) {
  const port = 9400 + (process.pid % 400) + n * 401, prof = fs.mkdtempSync(path.join(os.tmpdir(), "lux"));
  const c = spawn(busca(), ["--headless=new", "--no-sandbox", "--disable-gpu", "--remote-debugging-port=" + port, "--user-data-dir=" + prof, "--hide-scrollbars", "--allow-file-access-from-files", `--window-size=${w},${h}`, "about:blank"], { stdio: "ignore" });
  let u; for (let i = 0; i < 80 && !u; i++) { await new Promise((r) => setTimeout(r, 250)); try { u = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find((x) => x.type === "page").webSocketDebuggerUrl; } catch { /* espera */ } }
  if (!u) { c.kill(); throw new Error("Chrome no arrancó"); }
  const s = new WebSocket(u); await new Promise((r) => (s.onopen = r)); let id = 0; const P = {}; s.onmessage = (m) => { const d = JSON.parse(m.data); P[d.id]?.(d); };
  const cmd = (method, params = {}) => new Promise((r, x) => { P[++id] = (d) => d.error ? x(new Error(d.error.message)) : r(d.result); s.send(JSON.stringify({ id, method, params })); });
  await cmd("Emulation.setDeviceMetricsOverride", { width: w, height: h, deviceScaleFactor: 1, mobile: false });
  await cmd("Page.navigate", { url: pathToFileURL(path.resolve(html)).href }); await new Promise((r) => setTimeout(r, 900));
  return { ev: async (e) => { const r = await cmd("Runtime.evaluate", { expression: e, awaitPromise: true, returnByValue: true }); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text); return r.result.value; },
    foto: async (f, q = 92) => fs.writeFileSync(f, Buffer.from((await cmd("Page.captureScreenshot", { format: "jpeg", quality: q })).data, "base64")),
    cerrar: async () => { try { await cmd("Browser.close"); } catch { /* ya cerró */ } await new Promise((r) => setTimeout(r, 400)); try { fs.rmSync(prof, { recursive: true, force: true }); } catch { /* temporal */ } } };
}
