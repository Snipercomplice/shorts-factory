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
// contrôle : aucun élément ne doit passer sous le pied de page (bas de page − 100 px) ni sortir à droite
const deb = await page.evaluate(() => [...document.querySelectorAll("section.page")].map((sec, i) => {
  const r0 = sec.getBoundingClientRect(); let bas = 0, droite = 0;
  sec.querySelectorAll("*").forEach(el => { if (el.closest(".ftr") || el.tagName === "CANVAS" && el.style.position === "absolute") return;
    const r = el.getBoundingClientRect(); if (r.height && r.width) { bas = Math.max(bas, r.bottom - r0.top); droite = Math.max(droite, r.right - r0.left); } });
  return { page: i + 1, bas: Math.round(bas), droite: Math.round(droite), haut: Math.round(r0.height) };
}));
for (const d of deb) if (d.bas > d.haut - 100 || d.droite > 1080) console.log(`DÉBORDEMENT page ${d.page} : bas ${d.bas}/${d.haut - 100}, droite ${d.droite}/1080`);
console.log("remplissage (bas du contenu, px) : " + deb.map(d => `${d.page}:${d.bas}`).join(" "));
await page.pdf({ path: out, width: "1080px", height: "1920px", printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
if (pngDir) {
  fs.mkdirSync(pngDir, { recursive: true });
  const n = await page.locator("section.page").count();
  for (let i = 0; i < n; i++) await page.locator("section.page").nth(i).screenshot({ path: path.join(pngDir, `page_${String(i + 1).padStart(2, "0")}.png`) });
  console.log(`${n} pages PNG → ${pngDir}`);
}
await browser.close();
console.log(`PDF → ${out} (${(fs.statSync(out).size / 1024).toFixed(0)} Ko)`);
