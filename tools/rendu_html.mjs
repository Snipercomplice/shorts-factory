// Rend une scène HTML autonome (window.draw(t) + window.DUR) en vidéo muette, sans HyperFrames ni moteur flat2d.
//   node tools/rendu_html.mjs scene.html sortie.mp4 [--fps 30] [--from 0] [--to DUR] [--crf 16]
//                             [--timeline timeline.json]   # écrit window.timeline() (événements sonores, trajectoires)
//                             [--frames t1,t2,...  --out dossier]   # images clés PNG au lieu d'une vidéo
//                             [--set NOM=valeur]…  # pose window.NOM avant le chargement (variante d'une scène, ex. PREPROD=1) ; répétable
//                             [--gl]   # scène WebGL (three.js) : rendu logiciel SwiftShader dans le cloud (lent, ~2-4 s/image), Metal sur Mac
// Chromium = celui de Playwright (préinstallé dans le cloud). Taille lue sur le <canvas> (1080×1920 par défaut).
// Sert aux essais hors moteur (épreuve muette, comédie sans voix) : essais/moustique/scene.html.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");   // playwright global du cloud (NODE_PATH), hors package.json
import { spawn } from "node:child_process";
import fs from "node:fs";
import path from "node:path";

const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i > 0 && i + 1 < args.length ? args[i + 1] : d; };
const [scene, out] = args;
if (!scene || !out) { console.error("usage : node tools/rendu_html.mjs scene.html sortie.mp4 [--fps 30] [--from 0] [--to DUR]"); process.exit(2); }
const fps = +opt("--fps", 30), crf = opt("--crf", "16");
const html = fs.readFileSync(scene, "utf8");
const dims = html.match(/<canvas[^>]*width="(\d+)"[^>]*height="(\d+)"/) || html.match(/<svg[^>]*width="(\d+)"[^>]*height="(\d+)"/);
const W = dims ? +dims[1] : 1080, H = dims ? +dims[2] : 1920;

const gl = args.includes("--gl") ? (process.platform === "darwin" ? ["--use-angle=metal"] : ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]) : [];
const browser = await chromium.launch({ args: ["--no-sandbox", "--disable-dev-shm-usage", "--hide-scrollbars", ...gl] });
const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
page.on("pageerror", (e) => console.error("page :", e.message));
for (let i = 0; i < args.length - 1; i++) if (args[i] === "--set") {   // --set répétable (plusieurs variables)
  const set = args[i + 1], j = set.indexOf("="), k = set.slice(0, j), v = set.slice(j + 1);
  await page.addInitScript(([k, v]) => { window[k] = v !== "" && !isNaN(+v) ? +v : v; }, [k, v]); }
await page.goto("file://" + path.resolve(scene));
const DUR = await page.evaluate(() => window.DUR);
const from = +opt("--from", 0), to = +opt("--to", DUR);

const tl = opt("--timeline", null);
if (tl) { const data = await page.evaluate(() => window.timeline ? window.timeline() : null); fs.writeFileSync(tl, JSON.stringify(data)); console.log("timeline →", tl); }

const frames = opt("--frames", null);
if (frames) {
  const dir = opt("--out", path.dirname(out)); fs.mkdirSync(dir, { recursive: true });
  for (const t of frames.split(",").map(Number)) { await page.evaluate((t) => window.draw(t), t); await page.screenshot({ path: path.join(dir, `t${t.toFixed(2).replace(".", "_")}.png`) }); }
  await browser.close(); process.exit(0);
}

const n = Math.round((to - from) * fps);
const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-vcodec", "png", "-r", String(fps), "-i", "-",
  "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", crf, "-preset", "fast", "-movflags", "+faststart", out], { stdio: ["pipe", "inherit", "inherit"] });
const t0 = Date.now();
for (let i = 0; i < n; i++) {
  const t = from + i / fps;
  await page.evaluate((t) => window.draw(t), t);
  const buf = await page.screenshot({ type: "png" });
  if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once("drain", r));
  if (i % (fps * 2) === 0) process.stderr.write(`\r${i}/${n} images (${((Date.now() - t0) / 1000).toFixed(0)} s)`);
}
ff.stdin.end();
await new Promise((r) => ff.on("close", r));
await browser.close();
console.log(`\n${out} : ${n} images à ${fps} i/s, ${((Date.now() - t0) / 1000).toFixed(0)} s`);
