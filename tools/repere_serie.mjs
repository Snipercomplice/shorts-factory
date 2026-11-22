// Repère de série (essai h 22/11 01:22 Bruxelles « Vas-y on peut ! », 8 Reels) : pose le nom de la série et son numéro
// sur le film, au même endroit de 0 s à la fin. Fonction : donner une raison visible de revenir et de s'abonner
// (recherche/reel_DfgEoDshRhQ/analyse.md, editorial/recette.md § Essai en cours : la série).
//   node tools/repere_serie.mjs episodes/<id>                 # exports/<id>/*Instagram*.mp4 → même fichier, repère posé
//   node tools/repere_serie.mjs episodes/<id> --video f.mp4 --sortie g.mp4
//   node tools/repere_serie.mjs episodes/<id> --apercu x.png  # une image du film à 1 s avec le repère, sans réencoder
// Réglage dans publication.json → "serie" : { "nom": "WHAT YOUR CAR HIDES", "n": 1, "y": 190, "suite": "en_ep96_x" }
//   suite = épisode annoncé par la dernière phrase (sujet déjà accepté par h) ; lu par la mesure, pas dessiné.
//   y = haut du repère en px sur 1920 (défaut 190 : sous l'en-tête « Reels » d'Instagram, loin du cinquième bas).
// Le même bloc fait écrire « NOM #n » sur la couverture (tools/couverture.mjs) à la place du nom du compte.
// L'export d'origine est gardé à côté (*.sans_repere.mp4) ; relancer l'outil repart de lui (pas de double repère).
// Contrôle : regarder l'aperçu et la première image ; le repère ne doit cacher ni l'objet ni un texte du film.
// Police : Inter (système) ou Anton (studio/fonts/anton, licence OFL, usage commercial permis).
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 && i + 1 < args.length ? args[i + 1] : d; };
const ROOT = path.dirname(path.dirname(new URL(import.meta.url).pathname));
const W = 1080, H = 1920;
const C = { nuit: "#0E1621", orange: "#FF6B1A", creme: "#F4F1EA" };

function page(s) {
  return `<!doctype html><meta charset="utf-8"><body style="margin:0;background:transparent">
<canvas id="c" width="${W}" height="${H}"></canvas><script>
const s = ${JSON.stringify(s)}, C = ${JSON.stringify(C)}, W = ${W};
(async () => {
  await document.fonts.load("800 44px Inter");
  const x = document.getElementById("c").getContext("2d");
  const nom = String(s.nom).toUpperCase(), num = "#" + s.n, y = s.y ?? 190, h = 72, pad = 26, gap = 14;
  x.font = "800 40px Inter, 'Arial Black', Arial, sans-serif";
  const wn = x.measureText(nom).width;
  x.font = "900 44px Inter, 'Arial Black', Arial, sans-serif";
  const wh = x.measureText(num).width + 2 * 18;
  const w = pad + wn + gap + wh + 10, x0 = (W - w) / 2;
  x.fillStyle = "rgba(14,22,33,0.82)"; x.beginPath(); x.roundRect(x0, y, w, h, 36); x.fill();
  x.textBaseline = "middle";
  x.font = "800 40px Inter, 'Arial Black', Arial, sans-serif"; x.fillStyle = C.creme;
  x.fillText(nom, x0 + pad, y + h / 2 + 2);
  const xh = x0 + pad + wn + gap;
  x.fillStyle = C.orange; x.beginPath(); x.roundRect(xh, y + 9, wh, h - 18, 27); x.fill();
  x.font = "900 44px Inter, 'Arial Black', Arial, sans-serif"; x.fillStyle = C.nuit;
  x.fillText(num, xh + 18, y + h / 2 + 2);
  window.FAIT = { w, y, h };
})();
</script>`;
}

const ep = args[0];
if (!ep) { console.error("usage : node tools/repere_serie.mjs episodes/<id> [--video f.mp4] [--sortie g.mp4] [--apercu x.png]"); process.exit(2); }
const eid = path.basename(path.resolve(ep));
const s = JSON.parse(fs.readFileSync(path.join(ep, "publication.json"), "utf8")).serie;
if (!s || !s.nom || !s.n) { console.error(`${eid} : pas de bloc "serie" {nom, n} dans publication.json`); process.exit(2); }
let video = opt("--video", null);
if (!video) {
  const d = path.join(ROOT, "exports", eid);
  const f = fs.existsSync(d) ? fs.readdirSync(d).find((n) => /Instagram.*\.mp4$/.test(n) && !/sans_repere/.test(n)) : null;
  if (!f) { console.error(`${eid} : pas de film (exports/${eid}/*Instagram*.mp4) ; donner --video`); process.exit(2); }
  video = path.join(d, f);
}
const brut = video.replace(/\.mp4$/, ".sans_repere.mp4");
const source = fs.existsSync(brut) ? brut : video;
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "serie-"));
const png = path.join(tmp, "repere.png"), html = path.join(tmp, "r.html");
fs.writeFileSync(html, page(s));
const b = await chromium.launch({ args: ["--no-sandbox", "--disable-dev-shm-usage"] });
const p = await b.newPage({ viewport: { width: W, height: H } });
await p.goto("file://" + html);
await p.waitForFunction(() => window.FAIT, null, { timeout: 15000 });
const m = await p.evaluate(() => window.FAIT);
await p.locator("#c").screenshot({ path: png, omitBackground: true });
await b.close();
const alertes = [];
if (m.w > W - 120) alertes.push(`repère trop large (${Math.round(m.w)} px) : raccourcir le nom`);
if (m.y < 150 || m.y + m.h > H * 0.8) alertes.push("repère hors zone (sous l'en-tête Instagram, au-dessus du cinquième bas)");
const filtre = "[0:v][1:v]overlay=0:0:format=auto";
const apercu = opt("--apercu", null);
if (apercu) {
  execFileSync("ffmpeg", ["-v", "error", "-y", "-ss", "1", "-i", source, "-i", png, "-filter_complex", filtre, "-frames:v", "1", apercu]);
  console.log(`${eid} : aperçu ${apercu}`);
} else {
  const sortie = opt("--sortie", video);
  if (sortie === video && source === video) fs.copyFileSync(video, brut);
  const t = path.join(tmp, "out.mp4");
  execFileSync("ffmpeg", ["-v", "error", "-y", "-i", fs.existsSync(brut) ? brut : video, "-i", png, "-filter_complex", filtre,
    "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", t]);
  fs.copyFileSync(t, sortie);
  console.log(`${eid} : ${sortie} (repère « ${s.nom} #${s.n} », y ${m.y}, largeur ${Math.round(m.w)} px ; original ${brut})`);
}
fs.rmSync(tmp, { recursive: true, force: true });
for (const a of alertes) console.log("ALERTE " + a);
process.exitCode = alertes.length ? 1 : 0;
