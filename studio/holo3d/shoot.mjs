// Images clés d'un projet HyperFrames construit (build/<id>) : charge la page, se place à chaque instant,
// attend le rendu 3D et enregistre un PNG. Sert à valider la planche AVANT tout rendu complet.
//   node studio/holo3d/shoot.mjs build/<id> out_dir 0,2.9,6.4,10.6 [--scale 0.5]
// Chromium : celui de HyperFrames (~/.cache/puppeteer) ou CHROME=/chemin (Mac : /Applications/Google Chrome.app/...)
import puppeteer from "puppeteer-core";
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import http from "node:http";

const [build, outDir, timesArg] = process.argv.slice(2);
if (!build || !outDir || !timesArg) { console.error("usage : node shoot.mjs build/<id> out_dir t1,t2,..."); process.exit(2); }
const times = timesArg.split(",").map(Number);
const scaleIdx = process.argv.indexOf("--scale"), scale = scaleIdx > 0 ? +process.argv[scaleIdx + 1] : 1;
fs.mkdirSync(outDir, { recursive: true });

function findChrome() {
  if (process.env.CHROME) return process.env.CHROME;
  const cands = ["/opt/pw-browsers/chromium", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/usr/bin/chromium", "/usr/bin/google-chrome"];
  const pp = path.join(os.homedir(), ".cache", "puppeteer", "chrome");
  if (fs.existsSync(pp)) for (const v of fs.readdirSync(pp)) for (const sub of ["chrome-linux64/chrome", "chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing", "chrome-mac-x64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing"]) cands.unshift(path.join(pp, v, sub));
  for (const c of cands) if (fs.existsSync(c)) return c;
  throw new Error("Chrome introuvable : CHROME=/chemin/vers/chrome");
}
// petit serveur de fichiers (file:// bloque fetch du modèle)
const root = path.resolve(build);
const types = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".glb": "model/gltf-binary", ".otf": "font/otf", ".png": "image/png", ".jpg": "image/jpeg", ".json": "application/json" };
const srv = http.createServer((req, res) => {
  const f = path.join(root, decodeURIComponent(req.url.split("?")[0]).replace(/^\/+/, "") || "index.html");
  if (!f.startsWith(root) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { "content-type": types[path.extname(f)] || "application/octet-stream" }); fs.createReadStream(f).pipe(res);
});
await new Promise((r) => srv.listen(0, "127.0.0.1", r));
const port = srv.address().port;
const gpu = process.platform === "darwin" ? ["--use-angle=metal"] : ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"];
const browser = await puppeteer.launch({ executablePath: findChrome(), headless: true, args: ["--no-sandbox", "--ignore-gpu-blocklist", "--disable-dev-shm-usage", "--hide-scrollbars", ...gpu] });
const page = await browser.newPage();
// taille du canevas lue dans index.html (1080×1920 pour les Shorts, 1920×1080 pour le format 16:9 des vidéos longues)
const dims = fs.readFileSync(path.join(root, "index.html"), "utf8").match(/data-width="(\d+)" data-height="(\d+)"/);
await page.setViewport({ width: dims ? +dims[1] : 1080, height: dims ? +dims[2] : 1920, deviceScaleFactor: scale });
page.on("console", (m) => { if (m.type() === "error" || m.type() === "warning" || m.text().startsWith("[holo3d]")) console.log("[page]", m.text().slice(0, 400)); });
page.on("pageerror", (e) => console.log("[pageerror]", e.message));
const t0 = Date.now();
await page.goto(`http://127.0.0.1:${port}/index.html`, { waitUntil: "load" });
await page.evaluate(() => document.fonts.ready);
await page.evaluate(() => HF.holo3d ? HF.holo3d.ready : null);
console.log(`page + modèle prêts en ${((Date.now() - t0) / 1000).toFixed(1)} s`);
for (const t of times) {
  const t1 = Date.now();
  await page.evaluate(async (t) => { window.__timelines.main.pause(); window.__timelines.main.seek(t, false); if (HF.holo3d) await HF.holo3d.draw(t); }, t);
  if (process.argv.includes("--anchors")) console.log(JSON.stringify(await page.evaluate(() => Object.fromEntries(Object.entries(HF.holo3d.anchors).map(([k, a]) => [k, [Math.round(a.x), Math.round(a.y)]])))));
  const f = path.join(outDir, `t${t.toFixed(2).replace(".", "_")}.png`);
  await page.screenshot({ path: f, type: "png" });
  console.log(`${f}  (${((Date.now() - t1) / 1000).toFixed(1)} s)`);
}
await browser.close(); srv.close();
