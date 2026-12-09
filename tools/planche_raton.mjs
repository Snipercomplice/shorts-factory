// Planche et essai des trois moments du raton de la recette V2 (R10) : regard vers le spectateur, erreur, geste
// pendant la pause de prédiction. Les poses sont dans tools/univers_canvas.js (ratonRegard, ratonErreur, ratonPause,
// ratonMoment, ratonEvenements) ; cet outil les dessine pour qu'un fil séparé les juge, et vérifie ce qui se mesure.
//   node tools/planche_raton.mjs planche.jpg                 # 3 rangées × 4 instants, tête seule, secondes écrites
//   node tools/planche_raton.mjs planche.jpg --images DOSSIER  # + regard.png, erreur.png, pause.png (1080×1920, raton
//                                                            # en buste, sans texte) pour tools/lisibilite_aveugle.py
//   node tools/planche_raton.mjs --essai                     # 0 = tout rend comme attendu
// L'essai mesure : le regard finit pupilles au centre après un clignement ; l'erreur passe par un sursaut puis tient
// une grimace, sans bouche « grit » ni yeux fermés ; pendant la pause, deux images de suite ne sont jamais identiques
// (pixels comparés à 30 i/s) ; hors de tout moment la pose du plan revient ; les événements rendus sont ceux que lit
// le verrou (raton_regard, pause_prediction).
// Ce que l'essai ne dit pas : si l'expression se comprend. C'est le rôle de la planche, jugée par un fil séparé ou
// par tools/lisibilite_aveugle.py (R24, R25), jamais par le fil qui a dessiné.
// Juge à l'aveugle du 9/12/2026 (gemini-3-flash-preview, une image seule par moment, un passage) : regard compris
// (« looking forward », personnage de face), erreur comprise (« sad or worried… anxious or regretful »), geste de la
// pause non compris (« looking forward », la question ne se lit pas sans la voix ; voir ratonPause).
import { createRequire } from "node:module";
const { chromium } = createRequire(import.meta.url)("playwright");
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 && i + 1 < args.length ? args[i + 1] : d; };
const ICI = path.dirname(new URL(import.meta.url).pathname);
const PAUSE = 0.7;   // durée de la pause dessinée (la recette admet 0,5 à 1 s)

const PAGE = `<!doctype html><meta charset="utf-8"><body style="margin:0;background:#000">
<canvas id="c" width="1080" height="1920"></canvas>
<script>const cv = document.getElementById('c'); let g = cv.getContext('2d', { willReadFrequently: true }); const TAU = Math.PI * 2;</script>
<script src="file://${ICI}/univers_canvas.js"></script>
<script>
const BASE = { lookX: 5, lookY: 3, mouth: 'smile' };   // pose du plan : le raton regarde l'objet, en bas à droite
const PAUSE = ${PAUSE};
const pose = (type, u) => type === 'regard' ? ratonRegard(u, BASE) : type === 'erreur' ? ratonErreur(u, BASE) : ratonPause(u, PAUSE, BASE);
const fond = () => { g.fillStyle = lin(0, 0, 0, 1920, [[0, '#2B3A4B'], [1, '#1B2633']]); g.fillRect(0, 0, 1080, 1920); };
const tete = (p, x, y, s) => { g.save(); g.translate(x, y + 175 * s); g.scale(s, s); raccoon(0, { ...p, baseX: 0 }); g.restore(); };
window.planche = () => {
  fond();
  const rangs = [['REGARD VERS LE SPECTATEUR', 'regard', [-0.1, 0.08, 0.2, 0.6]], ['ERREUR', 'erreur', [-0.1, 0.08, 0.3, 0.8]],
                 ['GESTE PENDANT LA PAUSE (' + String(PAUSE).replace('.', ',') + ' s)', 'pause', [0, 0.25, 0.45, PAUSE]]];
  rangs.forEach(([titre, type, us], r) => {
    const y0 = 90 + r * 600;
    txt(titre, 540, y0, 44, ORANGE, 1, 900);
    us.forEach((u, i) => {
      const x = 135 + i * 270;
      tete(pose(type, u), x, y0 + 250, 1.15);
      txt((u < 0 ? 'avant' : '+' + u.toFixed(2).replace('.', ',') + ' s'), x, y0 + 470, 34, CREAM, 0.9, 700);
    });
  });
};
// plan en buste : standing() est proportionné pour s = 1,5 (au-delà le col monte sur la bouche), le plan se grossit donc par la caméra
window.plan = (type, u) => { fond(); g.save(); g.translate(540, 640); g.scale(1.7, 1.7); standing(0, 0, pose(type, u)); g.restore(); };
// écart moyen entre deux images de suite du plan en buste, pendant tout le moment, à 30 i/s
window.mouvement = (type, dur) => {
  const out = []; let avant = null;
  for (let i = 0; i <= Math.round(dur * 30); i++) {
    window.plan(type, i / 30);
    const d = g.getImageData(240, 340, 600, 620).data;
    if (avant) { let s = 0; for (let k = 0; k < d.length; k += 4) s += Math.abs(d[k] - avant[k]); out.push(s / (d.length / 4)); }
    avant = d;
  }
  return out;
};
window.mesures = () => ({
  base: BASE, avant: ratonRegard(-0.1, BASE), cligne: ratonRegard(0.08, BASE), regard: ratonRegard(0.6, BASE),
  sursaut: ratonErreur(0.08, BASE), grimace: ratonErreur(0.8, BASE), erreurs: Array.from({ length: 31 }, (_, i) => ratonErreur(i / 20, BASE)),
  pause: Array.from({ length: Math.round(PAUSE * 30) + 1 }, (_, i) => ratonPause(i / 30, PAUSE, BASE)),
  hors: ratonMoment(5, BASE, [{ type: 'regard', t: 1, fin: 2 }]), dedans: ratonMoment(1.6, BASE, [{ type: 'regard', t: 1, fin: 2 }]),
  retour: ratonMoment(2.1, BASE, [{ type: 'regard', t: 1, fin: 2 }]),
  evenements: ratonEvenements([{ type: 'erreur', t: 9.4, fin: 11 }, { type: 'pause', t: 20.6, fin: 21.3 }, { type: 'regard', t: 22.4, fin: 24.6 }]),
});
window.PRET = true;
</script>`;

async function ouvrir() {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "raton-"));
  fs.writeFileSync(path.join(tmp, "p.html"), PAGE);
  const b = await chromium.launch({ args: ["--no-sandbox", "--disable-dev-shm-usage", "--allow-file-access-from-files"] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const erreurs = [];
  p.on("pageerror", (e) => erreurs.push(e.message));
  await p.goto("file://" + path.join(tmp, "p.html"));
  await p.waitForFunction(() => window.PRET, null, { timeout: 15000 });
  await p.evaluate(() => document.fonts.load("900 44px Inter"));
  return { b, p, tmp, erreurs };
}

async function essai() {
  const { b, p, tmp, erreurs } = await ouvrir();
  const m = await p.evaluate(() => window.mesures());
  const mvt = await p.evaluate((d) => window.mouvement("pause", d), PAUSE);
  const mvtRegard = await p.evaluate(() => window.mouvement("regard", 0.3));
  await b.close(); fs.rmSync(tmp, { recursive: true, force: true });
  let rate = 0, total = 0;
  const dire = (ok, nom, detail) => { total++; if (!ok) rate++; console.log(`  ${ok ? "ok " : "RATÉ"} ${nom}${ok ? "" : "\n       " + detail}`); };
  const J = (x) => JSON.stringify(x);
  dire(erreurs.length === 0, "tools/univers_canvas.js se charge et dessine sans erreur", erreurs.join(" ; "));
  dire(J(m.avant) === J(m.base), "avant le moment (u < 0), la pose du plan est rendue telle quelle", J(m.avant));
  dire(m.cligne.eyes === "closed", "regard : un clignement à 0,08 s", J(m.cligne));
  dire(m.regard.eyes === "open" && m.regard.lookX === 0 && m.regard.lookY === 0 && m.regard.eyeO > 1, "regard : à 0,6 s les pupilles sont au centre, yeux ouverts, un peu plus grands", J(m.regard));
  dire(mvtRegard.some((x) => x > 0.05), "regard : l'image change pendant le passage (pixels comparés)", J(mvtRegard.map((x) => +x.toFixed(3))));
  dire(m.sursaut.eyeO > 1.15 && m.sursaut.pupil < 0.9 && m.sursaut.ears > 0.2, "erreur : sursaut à 0,08 s (yeux plus ouverts, pupilles serrées, oreilles couchées)", J(m.sursaut));
  dire(m.grimace.worry === 1 && m.grimace.mouth === "flat" && m.grimace.ears > 0.2 && m.grimace.tilt > 0.05, "erreur : grimace tenue à 0,8 s (sourcils inquiets, bouche droite, tête penchée)", J(m.grimace));
  dire(m.erreurs.every((e) => e.eyes === "open" && ["smile", "flat", "o"].includes(e.mouth) && e.eyeO < 1.35), "erreur : jamais d'yeux fermés, de dents serrées ni d'yeux exorbités (ton adulte)", "");
  const pas = m.pause.slice(1).map((q, i) => Math.abs(q.headS - m.pause[i].headS) + Math.abs(q.tilt - m.pause[i].tilt) + Math.abs(q.headDy - m.pause[i].headDy));
  dire(pas.every((x) => x > 1e-4), `pause de ${PAUSE} s : la pose change à chacune des ${pas.length} images`, J(pas.map((x) => +x.toFixed(4))));
  dire(mvt.length === Math.round(PAUSE * 30) && mvt.every((x) => x > 0.01), `pause : aucune image identique à la précédente (écart moyen de ${Math.min(...mvt).toFixed(2)} à ${Math.max(...mvt).toFixed(2)} sur 255)`, J(mvt.map((x) => +x.toFixed(3))));
  const fin = m.pause[m.pause.length - 1];
  dire(fin.lookX === 0 && fin.lookY === 0 && fin.headS > 1.05 && fin.tilt > 0.15 && fin.browUp === 1, "pause : à la fin le raton regarde le spectateur, avancé, tête penchée de plus de 8°, un sourcil levé", J(fin));
  dire(J(m.hors) === J(m.base) && m.dedans.lookX === 0 && m.retour.lookX > 0 && m.retour.lookX < m.base.lookX, "ratonMoment : pose du plan hors du moment, regard pendant, retour progressif après", J([m.hors, m.dedans, m.retour]));
  const noms = m.evenements.map((e) => e.name).sort().join(",");
  const pp = m.evenements.find((e) => e.name === "pause_prediction");
  dire(noms === "pause_prediction,raton_regard,raton_regard" && pp.t === 20.6 && pp.fin === 21.3, "ratonEvenements : un raton_regard par regard et par pause, la pause avec sa fin ; rien pour l'erreur", J(m.evenements));
  console.log(`== essai du raton : ${rate ? "RATÉ, " + rate + " cas sur " + total : total + " sur " + total + " comme attendu"}`);
  return rate ? 1 : 0;
}

if (args[0] === "--essai") process.exit(await essai());
if (!args[0]) { console.error("usage : node tools/planche_raton.mjs planche.jpg [--images DOSSIER]   |   --essai"); process.exit(2); }
const { b, p, tmp, erreurs } = await ouvrir();
await p.evaluate(() => window.planche());
await p.locator("#c").screenshot({ path: args[0], type: "jpeg", quality: 90 });
console.log(`planche : ${args[0]}`);
const dossier = opt("--images", null);
if (dossier) {
  fs.mkdirSync(dossier, { recursive: true });
  for (const [type, u] of [["regard", 0.6], ["erreur", 0.8], ["pause", 0.45]]) {
    await p.evaluate(([ty, uu]) => window.plan(ty, uu), [type, u]);
    await p.locator("#c").screenshot({ path: path.join(dossier, type + ".png") });
  }
  console.log(`images : ${dossier}/regard.png, erreur.png, pause.png`);
}
await b.close(); fs.rmSync(tmp, { recursive: true, force: true });
if (erreurs.length) { console.error("page : " + erreurs.join(" ; ")); process.exit(1); }
