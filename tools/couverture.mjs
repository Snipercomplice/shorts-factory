// Couverture (miniature) d'un Reel, dessinée en Canvas sur une image du film lui-même.
//   node tools/couverture.mjs episodes/<id>                       # → episodes/<id>/images/couverture.jpg
//   node tools/couverture.mjs episodes/<id> --video film.mp4      # film source (défaut : exports/<id>/*Instagram*.mp4)
//   node tools/couverture.mjs episodes/<id> --sortie x.jpg
//   node tools/couverture.mjs --grille sortie.jpg img1.jpg img2.jpg ...   # grille de profil simulée (3 colonnes, 3:4)
//
// Fonction (h 19/11, « oui » à la miniature) : sur la grille du profil, faire comprendre l'OBJET et l'ENJEU d'un coup
// d'œil, comme une couverture @voiture.expliquee (question en capitales, mot clé en encadré orange, objet dessous).
// L'image vient du film (rien de promis que le film ne montre). Le texte s'écrit en fonctions pour CE Reel : la
// question que le spectateur se pose devant l'objet, pas une formule.
//
// Réglages dans publication.json → "couverture" :
//   { "t": 6.0,                          // seconde du film prise comme fond (objet en gros plan, enjeu visible)
//     "lignes": ["SCISSORS", "*FOR A SEATBELT?*"],   // 1 à 3 lignes ; *…* = mot clé encadré orange (un seul)
//     "zoom": 1.0, "cx": 0.5, "cy": 0.55 }           // facultatif : recadrage du fond (centre en fraction de l'image)
//
// Série (h 22/11, recette V2 du 8/12/2026) : si publication.json a un bloc "serie" {nom, n}, « NOM  #n » remplace le
// nom du compte en bas, sur un bandeau sombre, à la plus grande taille qui tient sur une ligne (84 px au plus).
// Avant la V2 il était écrit en 46 px, soit 17 px sur une case de grille de téléphone (390 px pour trois cases).
//   node tools/couverture.mjs --essai        # couverture sur un clip de synthèse, nom trop long, grille : 0 = attendu
//
// Contrôles (ALERTE = corriger avant de montrer à h) :
//   - tout le texte dans la zone 3:4 que la grille montre (y 240-1680 sur 1920), titre au-dessus du bandeau de série ;
//   - corps du titre ≥ 96 px (≈ 9 pt sur une case de grille de 130 pt) : sinon texte trop long, le raccourcir ;
//   - nom de série ≥ 60 px (22 px sur une case de 390 px de large) : sinon nom trop long pour une ligne ;
//   - au plus 3 lignes, un seul mot clé encadré.
// Ces seuils mesurent une taille, pas une lecture : la preuve que le nom se lit est la grille simulée (--grille),
// lue par quelqu'un qui n'a pas fait la couverture.
// Publication : instagram_publish.py envoie l'image en cover_url (même tunnel que la vidéo) ; facebook_publish.py
// la pose comme vignette préférée du Reel. Sans couverture.jpg, rien ne change (Instagram prend la 1re image).
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");   // playwright global du cloud (NODE_PATH)
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 && i + 1 < args.length ? args[i + 1] : d; };
const ROOT = path.dirname(path.dirname(new URL(import.meta.url).pathname));
const W = 1080, H = 1920, ZONE = [240, 1680];   // grille du profil : recadrage 3:4 centré
const C = { nuit: "#0E1621", orange: "#FF6B1A", creme: "#F4F1EA" };
const SERIE_MIN = 60;   // px sur 1080 : corps du nom de série sous lequel l'outil alerte

async function navigateur() {
  return chromium.launch({ args: ["--no-sandbox", "--disable-dev-shm-usage"] });
}

function dessin(fondUrl, cfg) {
  // Page autonome : un canvas, le fond (image du film), un dégradé sombre en haut qui cache les sous-titres incrustés,
  // le titre ajusté à la plus grande taille qui tient, le mot clé encadré orange.
  return `<!doctype html><meta charset="utf-8"><body style="margin:0;background:${C.nuit}">
<canvas id="c" width="${W}" height="${H}"></canvas><script>
const cfg = ${JSON.stringify(cfg)}, C = ${JSON.stringify(C)}, W = ${W}, H = ${H}, ZONE = ${JSON.stringify(ZONE)};
const img = new Image();
img.onload = async () => {
  await document.fonts.load("900 120px Inter");
  const x = document.getElementById("c").getContext("2d");
  const z = cfg.zoom || 1, cx = cfg.cx ?? 0.5, cy = cfg.cy ?? 0.5;
  const sw = img.width / z, sh = img.height / z;
  const sx = Math.min(Math.max(cx * img.width - sw / 2, 0), img.width - sw);
  const sy = Math.min(Math.max(cy * img.height - sh / 2, 0), img.height - sh);
  x.drawImage(img, sx, sy, sw, sh, 0, 0, W, H);
  // Haut assombri : le titre se lit sur n'importe quel décor, les sous-titres du film disparaissent.
  // Le bandeau s'arrête 40 px sous le titre et s'efface sur 260 px (calculé après la mise en page, voir plus bas).
  const lignes = cfg.lignes.map((l) => ({ mot: /^\\*.*\\*$/.test(l.trim()), t: l.trim().replace(/^\\*|\\*$/g, "") }));
  const marge = 70, padX = 34, larg = W - 2 * marge;
  let px = 150;
  const fonte = (p) => "900 " + p + "px Inter, 'Arial Black', Arial, sans-serif";
  const largeur = (l, p) => { x.font = fonte(p); return x.measureText(l.t).width + (l.mot ? 2 * padX : 0); };
  while (px > 60 && lignes.some((l) => largeur(l, px) > larg)) px -= 2;
  const pas = px * 1.16, hMot = px * 1.28;
  let y = ZONE[0] + 50;
  { let yb = y; for (const l of lignes) yb += (l.mot ? hMot + 10 : pas);
    const fin = yb + 40, g = x.createLinearGradient(0, fin, 0, fin + 260);
    x.fillStyle = C.nuit; x.fillRect(0, 0, W, fin);
    g.addColorStop(0, "rgba(14,22,33,1)"); g.addColorStop(1, "rgba(14,22,33,0)");
    x.fillStyle = g; x.fillRect(0, fin, W, 260); }
  x.textAlign = "center"; x.textBaseline = "middle";
  const boites = [];
  for (const l of lignes) {
    x.font = fonte(px);
    const h = l.mot ? hMot : pas, yc = y + h / 2;
    if (l.mot) {
      const w = x.measureText(l.t).width + 2 * padX;
      x.fillStyle = C.orange; x.beginPath(); x.roundRect(W / 2 - w / 2, yc - hMot / 2 + 4, w, hMot - 8, 18); x.fill();
      x.fillStyle = C.nuit;
    } else {
      x.fillStyle = C.creme; x.shadowColor = "rgba(0,0,0,0.55)"; x.shadowBlur = 18;
    }
    x.fillText(l.t, W / 2, yc + px * 0.04);
    x.shadowBlur = 0;
    boites.push([y, y + h]);
    y += h + (l.mot ? 10 : 0);
  }
  x.font = "700 34px Inter, Arial, sans-serif"; x.fillStyle = "rgba(244,241,234,0.85)";
  x.shadowColor = "rgba(0,0,0,0.7)"; x.shadowBlur = 10;
  let seriePx = null, serieHaut = ZONE[1] - 120;
  if (cfg.serie && cfg.serie.nom) {   // série (h 22/11, recette V2) : la grille du profil montre une série numérotée
    // « NOM  #n » sur une ligne, à la plus grande taille qui tient dans la largeur (84 px au plus), sur un bandeau
    // sombre : le nom doit se lire sur une case de la grille, quel que soit le décor du film derrière.
    const nom = String(cfg.serie.nom).toUpperCase() + "  ", num = "#" + cfg.serie.n;
    const lw = (p) => { x.font = fonte(p); return [x.measureText(nom).width, x.measureText(num).width]; };
    seriePx = 84;
    while (seriePx > 30 && lw(seriePx)[0] + lw(seriePx)[1] > larg) seriePx -= 2;
    const [wn, wm] = lw(seriePx), wt = wn + wm, yc = ZONE[1] - 30 - seriePx * 0.6;
    serieHaut = yc - seriePx * 1.7;
    const g = x.createLinearGradient(0, serieHaut, 0, yc - seriePx * 0.7);
    g.addColorStop(0, "rgba(14,22,33,0)"); g.addColorStop(1, "rgba(14,22,33,0.94)");
    x.shadowBlur = 0; x.fillStyle = g; x.fillRect(0, serieHaut, W, seriePx);
    x.fillStyle = "rgba(14,22,33,0.94)"; x.fillRect(0, yc - seriePx * 0.7, W, H - (yc - seriePx * 0.7));
    x.font = fonte(seriePx); x.fillStyle = C.creme; x.textAlign = "left"; x.fillText(nom, W / 2 - wt / 2, yc);
    x.fillStyle = C.orange; x.fillText(num, W / 2 - wt / 2 + wn, yc); x.textAlign = "center";
  } else x.fillText("@underthehood1.cars", W / 2, ZONE[1] - 60);
  window.MESURE = { px, haut: boites[0][0], bas: boites[boites.length - 1][1], mots: lignes.filter((l) => l.mot).length, n: lignes.length, seriePx, serieHaut };
};
img.src = ${JSON.stringify(fondUrl)};
</script>`;
}

async function couverture(ep) {
  const eid = path.basename(path.resolve(ep));
  const pub = JSON.parse(fs.readFileSync(path.join(ep, "publication.json"), "utf8"));
  const cfg = pub.couverture ? { ...pub.couverture, serie: pub.serie } : null;
  if (!cfg || !cfg.lignes) { console.error(`${eid} : pas de bloc "couverture" dans publication.json`); process.exit(2); }
  let video = opt("--video", null);
  if (!video) {
    const d = path.join(ROOT, "exports", eid);
    const f = fs.existsSync(d) ? fs.readdirSync(d).find((n) => /Instagram.*\.mp4$/.test(n)) : null;
    if (!f) { console.error(`${eid} : pas de film (exports/${eid}/*Instagram*.mp4) ; donner --video`); process.exit(2); }
    video = path.join(d, f);
  }
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "couv-"));
  const fond = path.join(tmp, "fond.png");
  execFileSync("ffmpeg", ["-v", "error", "-y", "-ss", String(cfg.t ?? 1), "-i", video, "-frames:v", "1", fond]);
  const sortie = opt("--sortie", path.join(ep, "images", "couverture.jpg"));
  fs.mkdirSync(path.dirname(sortie), { recursive: true });
  const html = path.join(tmp, "c.html");
  fs.writeFileSync(html, dessin("fond.png", cfg));
  const b = await navigateur();
  const page = await b.newPage({ viewport: { width: W, height: H } });
  page.on("pageerror", (e) => console.error("page :", e.message));
  await page.goto("file://" + html);
  await page.waitForFunction(() => window.MESURE, null, { timeout: 15000 });
  const m = await page.evaluate(() => window.MESURE);
  await page.locator("#c").screenshot({ path: sortie, type: "jpeg", quality: 90 });
  await b.close();
  fs.rmSync(tmp, { recursive: true, force: true });
  const alertes = [];
  if (m.px < 96) alertes.push(`titre à ${m.px} px (< 96) : texte trop long pour la grille, le raccourcir`);
  if (m.haut < ZONE[0] || m.bas > m.serieHaut) alertes.push("texte hors de la zone 3:4 de la grille, ou sur le bandeau du bas");
  if (m.seriePx !== null && m.seriePx < SERIE_MIN) alertes.push(`nom de série à ${m.seriePx} px (< ${SERIE_MIN}) : trop long pour se lire sur une case de la grille`);
  if (m.n > 3) alertes.push(`${m.n} lignes (3 au plus)`);
  if (m.mots > 1) alertes.push(`${m.mots} mots clés encadrés (1 au plus)`);
  console.log(`${eid} : ${sortie} (titre ${m.px} px${m.seriePx !== null ? `, série ${m.seriePx} px` : ""}, image ${cfg.t} s)`);
  for (const a of alertes) console.log("ALERTE " + a);
  process.exitCode = alertes.length ? 1 : 0;
}

async function grille(sortie, images) {
  // Profil simulé à la taille d'un téléphone (390 pt de large, rendu ×3) : cases 3:4, 2 px de joint.
  const L = 1170, gap = 6, w = (L - 2 * gap) / 3, h = w * 4 / 3, rangs = Math.ceil(images.length / 3);
  const cases = images.map((f, i) => `<div style="position:absolute;left:${(i % 3) * (w + gap)}px;top:${Math.floor(i / 3) * (h + gap)}px;
    width:${w}px;height:${h}px;background:url('file://${path.resolve(f)}') center/cover"></div>`).join("");
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "grille-"));
  const html = path.join(tmp, "g.html");
  fs.writeFileSync(html, `<!doctype html><body style="margin:0;background:#000"><div style="position:relative;width:${L}px;height:${rangs * (h + gap)}px">${cases}</div>`);
  const b = await navigateur();
  const page = await b.newPage({ viewport: { width: L, height: Math.ceil(rangs * (h + gap)) } });
  await page.goto("file://" + html);
  await page.screenshot({ path: sortie, type: "jpeg", quality: 88 });
  await b.close();
  console.log(`grille : ${sortie} (${images.length} cases)`);
}

// ---- essai : l'outil est lancé pour de bon sur un clip de synthèse, puis on lit ce qu'il dit et ce qu'il écrit
async function essai() {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "couv-essai-")), moi = new URL(import.meta.url).pathname;
  const src = path.join(tmp, "src.mp4");
  execFileSync("ffmpeg", ["-v", "error", "-y", "-f", "lavfi", "-i", `testsrc2=size=${W}x${H}:rate=30:duration=2`, "-pix_fmt", "yuv420p", src]);
  const serie = JSON.parse(fs.readFileSync(path.join(ROOT, "config", "publication.json"), "utf8")).serie || {};
  const episode = (nom, pub) => { const d = path.join(tmp, nom); fs.mkdirSync(d); fs.writeFileSync(path.join(d, "publication.json"), JSON.stringify(pub)); return d; };
  const lancer = (...a) => { try { return { code: 0, txt: execFileSync(process.execPath, [moi, ...a], { stdio: ["ignore", "pipe", "pipe"] }).toString() }; }
    catch (e) { return { code: e.status, txt: String(e.stdout || "") + String(e.stderr || "") }; } };
  const taille = (f) => execFileSync("ffprobe", ["-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", f]).toString().trim();
  let rate = 0, total = 0;
  const dire = (ok, nom, detail) => { total++; if (!ok) rate++; console.log(`  ${ok ? "ok " : "RATÉ"} ${nom}${ok ? "" : "\n       " + detail}`); };
  const couv = { t: 1.0, lignes: ["WHY DOES", "MY DOOR", "*BITE?*"] }, a = path.join(tmp, "a.jpg");
  let r = lancer(episode("en_ep900_essai", { couverture: couv, serie: { nom: serie.nom, n: 12 } }), "--video", src, "--sortie", a);
  const px = Number((r.txt.match(/série (\d+) px/) || [])[1]);
  dire(r.code === 0 && fs.existsSync(a) && taille(a) === `${W},${H}`, `couverture avec le nom de série de la config (« ${serie.nom} #12 ») : écrite, 0 ALERTE`, `code ${r.code} : ${r.txt.slice(-300)}`);
  dire(px >= SERIE_MIN, `nom de série à ${px} px, au moins ${SERIE_MIN} (46 px avant la V2)`, r.txt.slice(-300));
  r = lancer(episode("en_ep901_long", { couverture: couv, serie: { nom: serie.nom + " FROM YOU EVERY DAY", n: 12 } }), "--video", src, "--sortie", path.join(tmp, "b.jpg"));
  dire(r.code === 1 && /ALERTE nom de série/.test(r.txt), "nom de série trop long pour une ligne : ALERTE et code 1", `code ${r.code} : ${r.txt.slice(-300)}`);
  r = lancer(episode("en_ep902_sans", { couverture: couv }), "--video", src, "--sortie", path.join(tmp, "c.jpg"));
  dire(r.code === 0 && !/série/.test(r.txt), "épisode sans bloc « serie » : nom du compte, pas d'alerte de série", `code ${r.code} : ${r.txt.slice(-300)}`);
  const g = path.join(tmp, "g.jpg");
  r = lancer("--grille", g, a, a, a, a, a, a);
  dire(r.code === 0 && fs.existsSync(g) && taille(g).startsWith("1170,"), "grille de profil simulée : six cases, 1170 px de large (téléphone de 390 pt, rendu ×3)", `code ${r.code} : ${r.txt.slice(-300)}`);
  const garde = opt("--garder", null);
  if (garde && fs.existsSync(g)) { fs.copyFileSync(g, garde); console.log(`  grille gardée : ${garde}`); }
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log(`== essai de la couverture : ${rate ? "RATÉ, " + rate + " cas sur " + total : total + " sur " + total + " comme attendu"}`);
  return rate ? 1 : 0;
}

if (args[0] === "--essai") process.exit(await essai());
else if (args[0] === "--grille") await grille(args[1], args.slice(2));
else if (args[0]) await couverture(args[0]);
else { console.error("usage : node tools/couverture.mjs episodes/<id> [--video film.mp4] [--sortie x.jpg]"); process.exit(2); }
