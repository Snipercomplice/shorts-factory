// Construit le projet HyperFrames d'un épisode, sans rien modifier dans studio/.
//   node studio/build.mjs episodes/fr_ep03_vitesse [build/fr_ep03_vitesse]
// Lit episode.json, words.json et timeline.json dans le dossier de l'épisode, résout les heures
// (renvois aux mots de la voix) et écrit index.html, episode.js, le moteur, GSAP et les polices.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const STUDIO = path.dirname(fileURLToPath(import.meta.url));
const epDir = path.resolve(process.argv[2] || ".");
const read = (f) => JSON.parse(fs.readFileSync(path.join(epDir, f), "utf8"));
const ep = read("episode.json");
const words = read("words.json");
const timeline = read("timeline.json");
const out = path.resolve(process.argv[3] || path.join(STUDIO, "..", "build", ep.id));

// ---- heures
// Une heure s'écrit :
//   2.5                                  → 2,5 s après le début du plan
//   { "line": "carre" }                  → début de la phrase « carre » (« end »: true pour sa fin)
//   { "word": "quarante", "line": "carre", "nth": 0, "end": false, "offset": -0.1 }
//                                        → début du 1er mot de cette phrase qui commence par « quarante »
const norm = (x) => x.toLowerCase().replace(/[^a-zàâäéèêëîïôöùûüç0-9]/g, "");
const lines = Object.fromEntries(timeline.lines.map((l) => [l.key, l]));
function absolute(ref, where) {
  let t;
  if (ref.word != null) {
    const pre = norm(ref.word);
    const c = words.filter((w) => (ref.line == null || w.key === ref.line) && norm(w.w).startsWith(pre));
    const w = c.at(ref.nth ?? 0);
    if (!w) throw new Error(`${where} : mot introuvable « ${ref.word} »${ref.line ? ` dans « ${ref.line} »` : ""}`);
    t = ref.end ? w.end : w.start;
  } else if (ref.line != null) {
    const l = lines[ref.line];
    if (!l) throw new Error(`${where} : phrase introuvable « ${ref.line} »`);
    t = ref.end ? l.end : l.start;
  } else throw new Error(`${where} : heure illisible ${JSON.stringify(ref)}`);
  return +(t + (ref.offset ?? 0)).toFixed(3);
}
const TIME_KEYS = /^(at|out|.*_at)$/;
function resolve(v, base, where, key = "") {
  if (Array.isArray(v)) return v.map((x, i) => resolve(x, base, `${where}[${i}]`, key));
  if (v && typeof v === "object") {
    if (TIME_KEYS.test(key)) return absolute(v, where);
    return Object.fromEntries(Object.entries(v).map(([k, x]) => [k, resolve(x, base, `${where}.${k}`, k)]));
  }
  if (typeof v === "number" && TIME_KEYS.test(key)) return +(base + v).toFixed(3);
  return v;
}

const total = ep.total ?? timeline.total;
const starts = ep.shots.map((s, i) => (i === 0 ? 0 : s.from != null ? (typeof s.from === "number" ? s.from : absolute(s.from, `plan ${s.id}`)) : null));
const shots = ep.shots.map((s, i) => {
  const start = starts[i], end = i + 1 < starts.length ? starts[i + 1] : total;
  if (start == null) throw new Error(`plan ${s.id} : « from » manquant`);
  if (end <= start) throw new Error(`plan ${s.id} : il finit avant de commencer (${start} → ${end})`);
  const elements = (s.elements || []).map((e, k) => ({ at: 0, ...resolve(e, start, `plan ${s.id}, élément ${k} (${e.type})`) }));
  for (const e of elements) if (typeof e.at !== "number") e.at = resolve({ at: e.at }, start, s.id).at;
  return { id: s.id, start, end, transition: s.transition || null, elements };
});

const THEME = { bg: "#07090f", bg2: "#1a2440", cyan: "#38d6ff", blue: "#2f7bff", hot: "#ff4a2a", fire: "#ff8a1f",
  yellow: "#ffd23f", red: "#ff3b3b", white: "#f7f7fc", text2: "#b3bdcc", smoke: "#8b93a3" };
// langue : séparateurs des nombres (« 3,3 » en français, « 3.3 » en anglais)
const lang = ep.lang || (fs.existsSync(path.join(epDir, "script.json")) && read("script.json").lang) || "fr";
// fond 3D (hologramme) : ses plans ont leurs propres heures (« at », « *_at »), résolues depuis 0
const background = ep.background ? resolve(ep.background, 0, "background") : null;
// format 16:9 (chaîne FR, vidéos longues, 1/11) : "format": "16x9" dans episode.json ; sans lui, rien ne change (Shorts 9:16)
const wide = ep.format === "16x9";
const data = { id: ep.id, lang, ...(wide ? { format: "16x9" } : {}), total, fps: ep.fps ?? 60, theme: { ...THEME, ...(ep.theme || {}) }, words, shots,
  captions: ep.captions || {}, overlays: ep.overlays, background, steps: ep.steps ? resolve(ep.steps, 0, "steps") : undefined,
  gauge: ep.gauge ? resolve(ep.gauge, 0, "gauge") : undefined, meter: ep.meter ? resolve(ep.meter, 0, "meter") : undefined,
  duo: ep.duo ? resolve(ep.duo, 0, "duo") : undefined };
// SAFE_ZONE=1 : ajoute le calque de contrôle de la zone sûre (rendu brouillon seulement)
if (process.env.SAFE_ZONE) data.overlays = [...(ep.overlays || ["grid", "dust", "captions", "vignette", "grain"]), "safezone"];

// ---- fichiers
fs.rmSync(out, { recursive: true, force: true });
fs.mkdirSync(path.join(out, "runtime", "elements"), { recursive: true });
fs.mkdirSync(path.join(out, "vendor"), { recursive: true });
fs.mkdirSync(path.join(out, "assets", "fonts"), { recursive: true });
const nm = path.join(STUDIO, "node_modules");
fs.copyFileSync(path.join(nm, "gsap/dist/gsap.min.js"), path.join(out, "vendor/gsap.min.js"));
fs.copyFileSync(path.join(nm, "@hyperframes/shader-transitions/dist/index.global.js"), path.join(out, "vendor/index.global.js"));
const FONTS = process.env.INTER_DIR || "/usr/share/fonts/opentype/inter";
for (const f of ["InterDisplay-Bold.otf", "InterDisplay-ExtraBold.otf", "InterDisplay-Black.otf"])
  fs.copyFileSync(path.join(FONTS, f), path.join(out, "assets/fonts", f));
for (const f of wide ? ["core.js", "base.css", "base16x9.css"] : ["core.js", "base.css"]) fs.copyFileSync(path.join(STUDIO, "runtime", f), path.join(out, "runtime", f));
const elements = fs.readdirSync(path.join(STUDIO, "runtime", "elements")).filter((f) => f.endsWith(".js")).sort();
for (const f of elements) fs.copyFileSync(path.join(STUDIO, "runtime", "elements", f), path.join(out, "runtime", "elements", f));
// scène hologramme : three.js regroupé par esbuild + modèle 3D (téléchargé par studio/holo3d/get_models.sh)
if (background && background.type === "holo3d") {
  const { execFileSync } = await import("node:child_process");
  execFileSync(process.execPath, [path.join(STUDIO, "holo3d", "bundle.mjs"), path.join(out, "runtime", "elements", "zz_holo3d.js")], { stdio: "inherit" });
  elements.push("zz_holo3d.js");
  const mdl = path.join(STUDIO, "holo3d", "models");
  if (!fs.existsSync(path.join(mdl, background.model || "CarConcept.glb"))) throw new Error("modèle 3D absent : lancer bash studio/holo3d/get_models.sh");
  fs.mkdirSync(path.join(out, "assets", "models"), { recursive: true });
  fs.copyFileSync(path.join(mdl, background.model || "CarConcept.glb"), path.join(out, "assets", "models", background.model || "CarConcept.glb"));
  if (background.backdrop) {   // décor HDRI (Poly Haven, CC0), téléchargé par get_models.sh
    if (!fs.existsSync(path.join(mdl, background.backdrop))) throw new Error(`décor ${background.backdrop} absent : lancer bash studio/holo3d/get_models.sh`);
    fs.copyFileSync(path.join(mdl, background.backdrop), path.join(out, "assets", "models", background.backdrop));
  }
}
let html = fs.readFileSync(path.join(STUDIO, "runtime", "index.html"), "utf8");
if (wide) html = html.replace('data-resolution="portrait"', 'data-resolution="landscape"').replace("width=1080, height=1920", "width=1920, height=1080")
  .replace('data-width="1080" data-height="1920"', 'data-width="1920" data-height="1080"')
  .replace('<link rel="stylesheet" href="runtime/base.css" />', '<link rel="stylesheet" href="runtime/base.css" />\n    <link rel="stylesheet" href="runtime/base16x9.css" />');
// 1440p natif (chaîne FR, 4/11) : page 2560 × 1440, la scène 1920 × 1080 agrandie par `zoom` CSS (vectoriel, net) ;
// garde la capture rapide de HyperFrames (--resolution force la capture lente en 4K, ≈ 2 images/s)
if (wide && process.env.RESOLUTION === "1440p") html = html.replace("width=1920, height=1080", "width=2560, height=1440")
  .replace('data-width="1920" data-height="1080"', 'data-width="2560" data-height="1440"')
  .replace("</head>", '  <style>html, body { width: 2560px !important; height: 1440px !important; overflow: hidden; } #root { zoom: 1.3333333; width: 1920px !important; height: 1080px !important; }</style>\n  </head>');
html = html.replace("{{TOTAL}}", total).replace("{{FPS}}", data.fps)
  .replace("<!--ELEMENTS-->", elements.map((f) => `<script src="runtime/elements/${f}"></script>`).join("\n    "));
fs.writeFileSync(path.join(out, "index.html"), html);
fs.writeFileSync(path.join(out, "episode.js"), "window.EPISODE = " + JSON.stringify(data) + ";\n");
// images de l'épisode (storyboard FLUX) : episodes/<id>/images/ → assets/images/
const imgDir = path.join(epDir, "images");
if (fs.existsSync(imgDir)) {
  fs.mkdirSync(path.join(out, "assets", "images"), { recursive: true });
  for (const f of fs.readdirSync(imgDir)) fs.copyFileSync(path.join(imgDir, f), path.join(out, "assets", "images", f));
}
fs.writeFileSync(path.join(out, "hyperframes.json"), JSON.stringify({ paths: { assets: "assets" } }, null, 2));
// ---- bruitages : repères automatiques (transitions, chapitres, mots qui surgissent) + ceux de l'épisode
const snd = ep.sound || {};
const cues = [];
// "auto": "sobre" suit les leçons de Melvynx/video-agent-skills : pas de son sur chaque entrée,
// pas de montée avant un moment fort ; seulement l'impact des mots qui surgissent et le souffle
// des transitions par shader (2 à 4 sons par short).
if (snd.auto === "sobre") {
  shots.forEach((s, i) => {
    if (i > 0 && s.transition && s.transition.shader) cues.push({ sfx: "whoosh", at: s.start - 0.35, gain: 0.5, dur: 0.7 });
    for (const e of s.elements) if (e.type === "pop") cues.push({ sfx: "impact", at: e.at, gain: 0.45, dur: 1.0 });
  });
} else if (snd.auto !== false) {
  shots.forEach((s, i) => {
    if (i > 0) cues.push(s.transition && s.transition.shader
      ? { sfx: "whoosh", at: s.start - 0.35, gain: 0.6, dur: 0.7 }
      : { sfx: "whoosh", at: s.start - 0.25, gain: 0.3, dur: 0.5 });
    for (const e of s.elements) {
      if (e.type === "chapter") cues.push({ sfx: "tick", at: e.at, gain: 0.5 });
      if (e.type === "pop") cues.push({ sfx: "impact", at: e.at, gain: 0.45, dur: 1.0 });
      if (e.type === "endcard") cues.push({ sfx: "riser", at: e.at - 0.8, gain: 0.25, dur: 0.8 });
    }
  });
}
for (const [k, c] of (snd.cues || []).entries()) cues.push(resolve(c, 0, `bruitage ${k}`));
// fond 3D : un souffle sur chaque coupe de caméra (charte son), sauf si l'épisode en met déjà un à cet instant
if (["holo3d", "flat2d"].includes(background?.type) && snd.auto !== false) {
  for (const sh of background.shots.slice(1)) {
    if (!cues.some((c) => c.sfx === "whoosh" && Math.abs(c.at - sh.at) < 0.4)) cues.push({ sfx: "whoosh", at: sh.at - 0.12, gain: 0.35, dur: 0.6 });
  }
}
// sons de montage (h, 29/10 : « transitions, énumérations… satisfaisant ») : "ui": true dans sound.
// pop à chaque ligne de texte qui surgit et à chaque étiquette, tic à chaque étape franchie, cliquetis qui accélère
// pendant qu'un compteur défile, carillon quand l'indicateur change. Fichiers : banque pop / click / chime (pack_v2).
if (snd.ui) {
  const num = (v) => (typeof v === "number" ? v : resolve({ at: v }, 0, "ui").at);
  for (const s of shots) for (const e of s.elements) {
    if (e.type === "text") for (const l of e.lines || []) { const a = num(l.at ?? 0); if (a > s.start + 0.05) cues.push({ sfx: "pop", at: a, gain: 0.35 }); }
    if (e.type === "callout") cues.push({ sfx: "pop", at: num(e.at), gain: 0.35 });
    if (e.type === "hud") {
      const a = num(e.at), h = num(e.hit_at ?? a + 2), n = 9;
      for (let k = 0; k < n; k++) cues.push({ sfx: "click", at: a + (h - a) * Math.sqrt(k / n), gain: 0.28 });
    }
  }
  for (const it of (ep.steps?.items || []).slice(1)) cues.push({ sfx: "tick", at: num(it.at), gain: 0.4 });
  for (const k of ep.duo?.keys || []) cues.push({ sfx: "chime", at: num(k.at), gain: 0.3 });
}
const pulseFrom = snd.pulse_from != null ? resolve({ at: snd.pulse_from }, 0, "pulse_from").at : (shots[1]?.start ?? 0);
const music = resolve(snd.music || {}, 0, "music");   // peak_at peut être un mot
fs.writeFileSync(path.join(out, "sound.json"), JSON.stringify({ total, pulse_from: pulseFrom, music, bank: snd.bank, cues: cues.sort((a, b) => a.at - b.at) }, null, 1));

console.log(`${ep.id} : ${shots.length} plans, ${total} s, ${cues.length} bruitages → ${out}`);
for (const s of shots) console.log(`  ${s.start.toFixed(2).padStart(6)}  ${s.id}  (${s.elements.map((e) => e.type).join(", ")})`);
if (timeline.estimated) console.log("  minutage ESTIMÉ (pas encore de voix) : relancer après align_voice.py");
