// Repère de série (essai h 22/11 01:22 Bruxelles « Vas-y on peut ! », 8 Reels) : une courte apparition du logo UH
// (le capot s'ouvre) avec le numéro de l'épisode, qui repart vite ; elle revient sur la fin du film.
// h 22/11 12:17 : « un gros titre au-dessus c'est juste horrible ; peut-être une petite apparition avec notre logo qui
// repart vite » → plus de bandeau fixe. Fonction gardée : le spectateur reconnaît une série (même signe, numéro qui
// monte) sans que rien ne couvre le film.
// Recette V2 (h 8/12/2026 23:17, editorial/recette.md « La fin et la série ») : le repère entre à 4,5 s, après la sortie
// du texte du hook, reste 1,6 s, et revient sur les 2 dernières secondes, pendant que la voix annonce la suite. Les
// deux secondes se lisent dans config/publication.json → serie (t, retour_fin_s), seul endroit où elles s'écrivent.
//   node tools/repere_serie.mjs episodes/<id>                 # exports/<id>/*Instagram*.mp4 → même fichier, repère posé
//   node tools/repere_serie.mjs episodes/<id> --video f.mp4 --sortie g.mp4
//   node tools/repere_serie.mjs episodes/<id> --apercu x.png  # planche de l'apparition (6 images), sans réencoder
//   node tools/repere_serie.mjs --essai                       # pose le repère sur un clip uni et mesure où il est
// Réglage dans publication.json de l'épisode → "serie" : { "nom": "WHAT YOUR CAR HIDES", "n": 1, "fin": true,
//   "x": 56, "y": 170, "suite": {"fin": "boucle"} }
//   n = numéro dessiné ; fin = revient sur les dernières secondes (défaut oui) ; x, y = coin haut gauche (px sur
//   1080×1920 ; défaut sous l'en-tête « Reels » d'Instagram) ; "t" = autre seconde d'apparition, à éviter : plus tôt
//   que celle de la config, le repère tombe sur le texte du hook et l'outil sort une ALERTE (code 1) ; suite = la fin
//   du film (objet décrit dans config → serie.suite, vérifié par R22 et R30), lue par le verrou et la mesure, pas
//   dessinée. Le nom n'est pas écrit dans le film (couverture seulement).
// L'export d'origine est gardé à côté (*.sans_repere.mp4) ; relancer l'outil repart de lui (pas de double repère).
// Le repère change le fichier : le poser avant de faire juger le film (l'empreinte du verdict est celle du fichier qui sort).
// Contrôle : regarder l'aperçu ; le logo ne doit cacher ni l'objet ni un texte du film à ce moment-là.
// Logo : marque/uh_2_nuit_orange.svg (dessin maison). Police Inter (SIL OFL 1.1).
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 && i + 1 < args.length ? args[i + 1] : d; };
const ROOT = path.dirname(path.dirname(new URL(import.meta.url).pathname));
const W = 1080, H = 1920, FPS = 30;
const C = { nuit: "#0E1621", orange: "#FF6B1A", creme: "#F4F1EA" };
const CFG = JSON.parse(fs.readFileSync(path.join(ROOT, "config", "publication.json"), "utf8")).serie || {};
if (typeof CFG.t !== "number" || typeof CFG.retour_fin_s !== "number") {
  console.error("config/publication.json → serie.t et serie.retour_fin_s illisibles : c'est là que ces secondes s'écrivent"); process.exit(2);
}
const APP = 1.6, FIN = CFG.retour_fin_s;   // durée de l'apparition ; durée du retour final (reste jusqu'au bout)

function page(s) {
  return `<!doctype html><meta charset="utf-8"><body style="margin:0;background:transparent">
<canvas id="c" width="${W}" height="${H}"></canvas><script>
const s = ${JSON.stringify(s)}, C = ${JSON.stringify(C)};
const x = document.getElementById("c").getContext("2d");
const ease = (u) => 1 - Math.pow(1 - Math.min(Math.max(u, 0), 1), 3);
const back = (u) => { u = Math.min(Math.max(u, 0), 1); const k = 1.9; return 1 + (k + 1) * Math.pow(u - 1, 3) + k * Math.pow(u - 1, 2); };
// tau : secondes depuis le début de l'apparition ; sortie : true = repart à ${APP} s, false = reste (retour final)
window.dessine = (tau, sortie) => {
  x.clearRect(0, 0, ${W}, ${H});
  const X = s.x ?? 56, Y = s.y ?? 170, T = 132;               // badge carré de 132 px
  const pop = back(tau / 0.22), ouv = back((tau - 0.18) / 0.32);
  const part = sortie ? ease((tau - (${APP} - 0.28)) / 0.28) : 0;
  const a = Math.min(tau / 0.12, 1) * (1 - part);
  if (a <= 0) return;
  x.save(); x.globalAlpha = a;
  x.translate(X - part * 220 + T / 2, Y + T / 2); x.scale(0.55 + 0.45 * pop, 0.55 + 0.45 * pop); x.translate(-T / 2, -T / 2);
  x.shadowColor = "rgba(0,0,0,0.45)"; x.shadowBlur = 18;
  x.fillStyle = C.nuit; x.beginPath(); x.roundRect(0, 0, T, T, 30); x.fill(); x.shadowBlur = 0;
  x.save(); x.scale(T / 1024, T / 1024); x.translate(0, 30);
  x.fillStyle = C.orange;
  x.fill(new Path2D("M227,400 V605 A135,135 0 0 0 497,605 V400 H392 V605 A30,30 0 0 1 332,605 V400 Z"));
  x.fill(new Path2D("M527,400 H632 V522 H692 V400 H797 V740 H692 V612 H632 V740 H527 Z"));
  // capot : fermé (posé à plat sur les lettres) puis ouvert à l'angle du logo, autour de sa charnière (236, 398)
  const fermé = 12.2 * Math.PI / 180;
  x.translate(236, 398); x.rotate(fermé * (1 - ouv)); x.translate(-236, -398);
  x.fillStyle = C.creme;
  x.fill(new Path2D("M219,368 L792,246 Q806,243 809,257 L816,290 Q819,304 805,307 L232,429 Q218,432 215,418 L212,395 Q210,370 219,368 Z"));
  x.fillStyle = C.nuit; x.beginPath(); x.arc(236, 398, 20, 0, 7); x.fill();
  x.restore();
  // numéro, collé au badge, arrive juste après le capot
  const nu = ease((tau - 0.3) / 0.25);
  if (nu > 0) {
    x.globalAlpha = a * nu;
    x.font = "900 54px Inter, 'Arial Black', Arial, sans-serif"; x.textBaseline = "middle";
    const txt = "#" + s.n, w = x.measureText(txt).width + 36;
    x.fillStyle = C.orange; x.beginPath(); x.roundRect(T + 12 - (1 - nu) * 30, T / 2 - 34, w, 68, 34); x.fill();
    x.fillStyle = C.nuit; x.fillText(txt, T + 30 - (1 - nu) * 30, T / 2 + 3);
  }
  x.restore();
};
window.PRET = true;
</script>`;
}

// ---- essai : le repère est posé pour de bon sur un clip uni, puis on mesure où l'image a changé
async function essai() {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "serie-essai-"));
  const moi = new URL(import.meta.url).pathname, D = 12, FOND = [0x20, 0x28, 0x30];
  const src = path.join(tmp, "src.mp4"), out = path.join(tmp, "out.mp4");
  execFileSync("ffmpeg", ["-v", "error", "-y", "-f", "lavfi", "-i", `color=c=0x202830:s=${W}x${H}:r=${FPS}:d=${D}`, "-pix_fmt", "yuv420p", src]);
  const episode = (nom, serie) => { const d = path.join(tmp, nom); fs.mkdirSync(d); fs.writeFileSync(path.join(d, "publication.json"), JSON.stringify(serie ? { serie } : {})); return d; };
  const lancer = (...a) => { try { return { code: 0, txt: execFileSync(process.execPath, [moi, ...a], { stdio: ["ignore", "pipe", "pipe"] }).toString() }; }
    catch (e) { return { code: e.status, txt: String(e.stdout || "") + String(e.stderr || "") }; } };
  // écart moyen au fond, dans le coin du repère (x 40-400, y 150-320), à la seconde t du film rendu
  const ecart = (f, t) => {
    const px = execFileSync("ffmpeg", ["-v", "error", "-ss", String(t), "-i", f, "-frames:v", "1", "-vf", "crop=360:170:40:150", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], { maxBuffer: 1 << 26 });
    let s = 0; for (let i = 0; i < px.length; i++) s += Math.abs(px[i] - FOND[i % 3]); return s / px.length;
  };
  let rate = 0, total = 0;
  const dire = (ok, nom, detail) => { total++; if (!ok) rate++; console.log(`  ${ok ? "ok " : "RATÉ"} ${nom}${ok ? "" : "\n       " + detail}`); };
  const r = lancer(episode("en_ep900_essai", { nom: CFG.nom, n: 7, suite: { fin: "boucle" } }), "--video", src, "--sortie", out);
  dire(r.code === 0 && fs.existsSync(out), "épisode sans « t » : repère posé, code 0", `code ${r.code} : ${r.txt.slice(-300)}`);
  if (fs.existsSync(out)) {
    const m = (t) => ecart(out, t), SEUIL = 4, dit = (t) => `écart ${m(t).toFixed(1)} à ${t} s`;
    dire(m(CFG.t - 0.5) < SEUIL, `rien dans le coin à ${CFG.t - 0.5} s (avant l'entrée, le texte du hook est seul)`, dit(CFG.t - 0.5));
    dire(m(CFG.t + 0.7) > SEUIL, `logo et numéro présents à ${CFG.t + 0.7} s (entrée à ${CFG.t} s, lue dans la config)`, dit(CFG.t + 0.7));
    dire(m(CFG.t + APP + 0.5) < SEUIL, `reparti à ${CFG.t + APP + 0.5} s (apparition de ${APP} s)`, dit(CFG.t + APP + 0.5));
    dire(m(D - FIN - 0.5) < SEUIL, `rien à ${D - FIN - 0.5} s (avant le retour final)`, dit(D - FIN - 0.5));
    dire(m(D - FIN + 0.8) > SEUIL && m(D - 0.2) > SEUIL, `retour sur les ${FIN} dernières secondes, tenu jusqu'au bout`, `${dit(D - FIN + 0.8)}, ${dit(D - 0.2)}`);
  }
  const tot = lancer(episode("en_ep901_tot", { nom: CFG.nom, n: 8, t: 2.2, suite: { fin: "boucle" } }), "--video", src, "--apercu", path.join(tmp, "a.png"));
  dire(tot.code === 1 && /ALERTE apparition/.test(tot.txt), `« t » plus tôt que la config (2,2 s) : ALERTE et code 1`, `code ${tot.code} : ${tot.txt.slice(-300)}`);
  const sans = lancer(episode("en_ep902_sans", null), "--video", src, "--sortie", path.join(tmp, "x.mp4"));
  dire(sans.code === 2 && !fs.existsSync(path.join(tmp, "x.mp4")), "épisode sans bloc « serie » : refusé, rien n'est écrit", `code ${sans.code} : ${sans.txt.slice(-300)}`);
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log(`== essai du repère de série : ${rate ? "RATÉ, " + rate + " cas sur " + total : total + " sur " + total + " comme attendu"}`);
  return rate ? 1 : 0;
}
if (args[0] === "--essai") process.exit(await essai());

const ep = args[0];
if (!ep) { console.error("usage : node tools/repere_serie.mjs episodes/<id> [--video f.mp4] [--sortie g.mp4] [--apercu x.png]"); process.exit(2); }
const eid = path.basename(path.resolve(ep));
const s = JSON.parse(fs.readFileSync(path.join(ep, "publication.json"), "utf8")).serie;
if (!s || !s.n) { console.error(`${eid} : pas de bloc "serie" {nom, n} dans publication.json`); process.exit(2); }
let video = opt("--video", null);
if (!video) {
  const d = path.join(ROOT, "exports", eid);
  const f = fs.existsSync(d) ? fs.readdirSync(d).find((n) => /Instagram.*\.mp4$/.test(n) && !/sans_repere/.test(n)) : null;
  if (!f) { console.error(`${eid} : pas de film (exports/${eid}/*Instagram*.mp4) ; donner --video`); process.exit(2); }
  video = path.join(d, f);
}
const brut = video.replace(/\.mp4$/, ".sans_repere.mp4");
const source = fs.existsSync(brut) ? brut : video;
const duree = parseFloat(execFileSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", source]).toString());
const t0 = s.t ?? CFG.t;
const alertes = [];
if (t0 < CFG.t) alertes.push(`apparition à ${t0} s : avant ${CFG.t} s (config/publication.json → serie.t) elle tombe sur le texte du hook`);
if ((s.y ?? 170) < 150) alertes.push("logo sous l'en-tête Instagram (y < 150)");

const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "serie-"));
const html = path.join(tmp, "r.html");
fs.writeFileSync(html, page(s));
const b = await chromium.launch({ args: ["--no-sandbox", "--disable-dev-shm-usage"] });
const p = await b.newPage({ viewport: { width: W, height: H } });
await p.goto("file://" + html);
await p.waitForFunction(() => window.PRET);
await p.evaluate(() => document.fonts.load("900 54px Inter"));
async function sequence(dir, n, sortie) {
  fs.mkdirSync(dir);
  for (let i = 0; i < n; i++) {
    await p.evaluate(([t, so]) => window.dessine(t, so), [i / FPS, sortie]);
    await p.locator("#c").screenshot({ path: path.join(dir, `f${String(i).padStart(3, "0")}.png`), omitBackground: true });
  }
}
const apercu = opt("--apercu", null);
if (apercu) {
  const fond = path.join(tmp, "fond.png");
  const imgs = [];
  for (const [k, tau] of [0.06, 0.2, 0.4, 0.8, 1.45, 1.6].entries()) {
    await p.evaluate(([t]) => window.dessine(t, true), [tau]);
    const calque = path.join(tmp, `a${k}.png`), out = path.join(tmp, `o${k}.png`);
    await p.locator("#c").screenshot({ path: calque, omitBackground: true });
    execFileSync("ffmpeg", ["-v", "error", "-y", "-ss", String(t0 + tau), "-i", source, "-frames:v", "1", fond]);
    execFileSync("ffmpeg", ["-v", "error", "-y", "-i", fond, "-i", calque, "-filter_complex",
      `[0:v][1:v]overlay=0:0,scale=360:-1,drawtext=text='+${tau.toFixed(2)} s':x=10:y=10:fontsize=24:fontcolor=yellow:box=1:boxcolor=black`, out]);
    imgs.push(out);
  }
  await b.close();
  execFileSync("ffmpeg", ["-v", "error", "-y", ...imgs.flatMap((f) => ["-i", f]), "-filter_complex",
    imgs.map((_, i) => `[${i}:v]`).join("") + `hstack=inputs=${imgs.length}`, apercu]);
  console.log(`${eid} : aperçu ${apercu} (apparition à ${t0} s)`);
} else {
  await sequence(path.join(tmp, "app"), Math.round(APP * FPS), true);
  const fin = s.fin !== false && duree > t0 + APP + FIN + 1;
  if (fin) await sequence(path.join(tmp, "fin"), Math.round(FIN * FPS), false);
  await b.close();
  const sortie = opt("--sortie", video);
  if (sortie === video && source === video) fs.copyFileSync(video, brut);
  const entree = fs.existsSync(brut) ? brut : video;
  const t = path.join(tmp, "out.mp4");
  const ins = ["-i", entree, "-itsoffset", String(t0), "-framerate", String(FPS), "-i", path.join(tmp, "app", "f%03d.png")];
  let filtre = "[0:v][1:v]overlay=0:0:eof_action=pass[v1]";
  if (fin) {
    ins.push("-itsoffset", String(duree - FIN), "-framerate", String(FPS), "-i", path.join(tmp, "fin", "f%03d.png"));
    filtre += ";[v1][2:v]overlay=0:0:eof_action=repeat[v]";
  } else filtre = filtre.replace("[v1]", "[v]");
  execFileSync("ffmpeg", ["-v", "error", "-y", ...ins, "-filter_complex", filtre, "-map", "[v]", "-map", "0:a?",
    "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart",
    "-t", String(duree), t]);
  fs.copyFileSync(t, sortie);
  console.log(`${eid} : ${sortie} (logo + #${s.n} à ${t0} s pendant ${APP} s${fin ? `, retour sur les ${FIN} dernières s` : ""} ; original ${brut})`);
}
fs.rmSync(tmp, { recursive: true, force: true });
for (const a of alertes) console.log("ALERTE " + a);
process.exitCode = alertes.length ? 1 : 0;
