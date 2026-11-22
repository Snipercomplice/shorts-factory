// Repère de série (essai h 22/11 01:22 Bruxelles « Vas-y on peut ! », 8 Reels) : une courte apparition du logo UH
// (le capot s'ouvre) avec le numéro de l'épisode, qui repart vite ; elle revient sur la fin du film.
// h 22/11 12:17 : « un gros titre au-dessus c'est juste horrible ; peut-être une petite apparition avec notre logo qui
// repart vite » → plus de bandeau fixe. Fonction gardée : le spectateur reconnaît une série (même signe, numéro qui
// monte) sans que rien ne couvre le film. Placée APRÈS les 2 premières secondes (objet + problème + enjeu, h 18/11) :
// le logo ne doit pas concurrencer l'accroche.
//   node tools/repere_serie.mjs episodes/<id>                 # exports/<id>/*Instagram*.mp4 → même fichier, repère posé
//   node tools/repere_serie.mjs episodes/<id> --video f.mp4 --sortie g.mp4
//   node tools/repere_serie.mjs episodes/<id> --apercu x.png  # planche de l'apparition (6 images), sans réencoder
// Réglage dans publication.json → "serie" : { "nom": "WHAT YOUR CAR HIDES", "n": 1, "t": 2.2, "fin": true,
//   "x": 56, "y": 170, "suite": "en_ep96_x" }
//   follow = false enlève le bouton « Follow » animé du retour final (présent par défaut, h 22/11 19:11) ;
//   t = seconde d'apparition (défaut 2,2) ; fin = revient sur les 2 dernières secondes ; x, y = coin haut gauche (px
//   sur 1080×1920 ; défaut sous l'en-tête « Reels » d'Instagram) ; suite = épisode annoncé par la dernière phrase
//   (sujet déjà accepté par h), lu par la mesure, pas dessiné. Le nom n'est pas écrit dans le film (couverture seulement).
// L'export d'origine est gardé à côté (*.sans_repere.mp4) ; relancer l'outil repart de lui (pas de double repère).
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
const APP = 1.6, FIN = 2.0;   // durée de l'apparition ; durée du retour final (reste jusqu'au bout)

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
    // bouton « Follow » (h 22/11 19:11, « un petit bouton follow comme ceux de YouTube, mais pour Insta ») : seulement
    // au retour final, bleu Instagram pour être reconnu d'un coup d'œil ; une pression simulée le fait passer à
    // « Following » (comme les boutons « S'abonner » animés de YouTube). Dessin seulement : il n'est pas cliquable,
    // le vrai bouton reste celui d'Instagram à côté du nom du compte.
    const fo = sortie || s.follow === false ? 0 : ease((tau - 0.55) / 0.25);
    if (fo > 0) {
      const xf = T + 12 + w + 14, appui = tau > 1.05 && tau < 1.2 ? 0.92 : 1, fait = tau >= 1.12;
      x.globalAlpha = a * fo;
      x.save(); x.translate(xf + 105, T / 2); x.scale(appui * (0.8 + 0.2 * fo), appui * (0.8 + 0.2 * fo)); x.translate(-(xf + 105), -T / 2);
      x.fillStyle = fait ? "rgba(14,22,33,0.85)" : "#0095F6";
      x.beginPath(); x.roundRect(xf, T / 2 - 34, 210, 68, 16); x.fill();
      if (fait) { x.strokeStyle = C.creme; x.lineWidth = 3; x.stroke(); }
      x.font = "700 40px Inter, Arial, sans-serif"; x.fillStyle = "#FFFFFF"; x.textAlign = "center";
      x.fillText(fait ? "Following" : "Follow", xf + 105, T / 2 + 2); x.textAlign = "left";
      x.restore();
      if (tau > 0.95 && tau < 1.45) {   // cercle de la pression
        const r = (tau - 0.95) / 0.5;
        x.globalAlpha = a * (1 - r) * 0.8; x.strokeStyle = C.creme; x.lineWidth = 5;
        x.beginPath(); x.arc(xf + 150, T / 2 + 10, 18 + 40 * r, 0, 7); x.stroke();
      }
    }
  }
  x.restore();
};
window.PRET = true;
</script>`;
}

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
const t0 = s.t ?? 2.2;
const alertes = [];
if (t0 < 2) alertes.push(`apparition à ${t0} s : avant 2 s elle concurrence l'accroche`);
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
