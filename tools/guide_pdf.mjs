// Rend une page HTML de guide (pages .page de 1080×1920, canvas compris) en PDF format téléphone, et en PNG pour contrôle.
//   node tools/guide_pdf.mjs guides/winter_cheat_sheet/guide.html sortie.pdf [--png dossier]
// Chromium = celui de Playwright (préinstallé dans le cloud). Attend window.PRET (dessins Canvas finis) avant d'imprimer.
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import fs from "node:fs";
import path from "node:path";
const args = process.argv.slice(2);
const [src, out] = args;
const pi = args.indexOf("--png"), pngDir = pi > 0 ? args[pi + 1] : null;
if (!src || !out) { console.error("usage : node tools/guide_pdf.mjs guide.html sortie.pdf [--png dossier]"); process.exit(2); }
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
await page.goto("file://" + path.resolve(src));
await page.waitForFunction(() => window.PRET === true, null, { timeout: 20000 });
await page.evaluate(() => document.fonts.ready);
await page.pdf({ path: out, width: "1080px", height: "1920px", printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
if (pngDir) {
  fs.mkdirSync(pngDir, { recursive: true });
  const n = await page.locator("section.page").count();
  for (let i = 0; i < n; i++) await page.locator("section.page").nth(i).screenshot({ path: path.join(pngDir, `page_${String(i + 1).padStart(2, "0")}.png`) });
  console.log(`${n} pages PNG → ${pngDir}`);
}
await browser.close();
console.log(`PDF → ${out} (${(fs.statSync(out).size / 1024).toFixed(0)} Ko)`);
