// Moteur commun : construit les plans d'un épisode à partir de window.EPISODE (écrit par build.mjs),
// enregistre la timeline HyperFrames. Les éléments visuels sont dans elements/*.js et s'enregistrent
// dans HF.el. Toutes les heures reçues ici sont déjà absolues (en secondes) : build.mjs a résolu
// les renvois aux mots de la voix.
window.HF = window.HF || { el: {} };

HF.W = 1080;
HF.H = 1920;

HF.clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
HF.h = (tag, attrs = {}, parent = null) => {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === "style") Object.assign(e.style, v);
    else if (k === "text") e.textContent = v;
    else if (k === "html") e.innerHTML = v;
    else e.setAttribute(k, v);
  }
  if (parent) parent.appendChild(e);
  return e;
};
HF.svg = (tag, attrs = {}, parent = null) => {
  const e = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
  if (parent) parent.appendChild(e);
  return e;
};
// halo lumineux en filtre SVG (équivalent de « filter: drop-shadow(0 0 <px> <couleur>) ») : un drop-shadow CSS
// fait passer HyperFrames de la capture rapide drawElement à la capture d'écran, plus lente (log du Mac, 28/10).
// Renvoie la valeur à mettre dans l'attribut filter d'un élément de ce svg.
let glowN = 0;
HF.glow = (svg, px, color, opacity = 1) => {
  const id = `hf-glow-${++glowN}`;
  const f = HF.svg("filter", { id, filterUnits: "userSpaceOnUse", x: -3000, y: -3000, width: 7000, height: 7000 }, svg);
  HF.svg("feGaussianBlur", { in: "SourceAlpha", stdDeviation: px / 2, result: "b" }, f);
  HF.svg("feFlood", { "flood-color": color, "flood-opacity": opacity }, f);
  HF.svg("feComposite", { in2: "b", operator: "in", result: "g" }, f);
  const m = HF.svg("feMerge", {}, f);
  HF.svg("feMergeNode", { in: "g" }, m);
  HF.svg("feMergeNode", { in: "SourceGraphic" }, m);
  return `url(#${id})`;
};
// couleur : nom du thème (« cyan ») ou valeur directe (« #ff0000 »)
HF.col = (c, fallback = "white") => HF.theme[c] || c || HF.theme[fallback];
// « **mot** » → mot en couleur d'accent
HF.marked = (s, accent) => s.replace(/\*\*(.+?)\*\*/g, `<b style="color:${accent};font-weight:900">$1</b>`);
// nombre selon la langue de l'épisode : 6,0 ; 54 545 en français, 6.0 ; 54,545 en anglais
HF.num = (v, decimals = 0) => {
  const en = HF.ep && HF.ep.lang === "en";
  const s = v.toFixed(decimals).split(".");
  s[0] = s[0].replace(/\B(?=(\d{3})+(?!\d))/g, en ? "," : " ");
  return s.join(en ? "." : ",");
};
// petit générateur pseudo-aléatoire à graine, pour que chaque rendu soit identique
HF.rng = (seed) => () => ((seed = (seed * 16807) % 2147483647) / 2147483647);

// tâches lancées à chaque image : f(t) — décor vivant, compteurs, sous-titres
HF.ticks = [];
HF.onTick = (f) => HF.ticks.push(f);

HF.boot = () => {
  const E = window.EPISODE;
  HF.theme = E.theme;
  HF.ep = E;
  if (E.format === "16x9") { HF.W = 1920; HF.H = 1080; }   // vidéo longue (chaîne FR) : canevas paysage
  const root = document.getElementById("root");
  root.setAttribute("data-duration", E.total);
  root.style.background = E.theme.bg;
  document.body.style.background = E.theme.bg;

  const animators = [];
  // 0. fond 3D commun à tout l'épisode (hologramme) : sous les plans, qui deviennent transparents
  if (E.background) {
    const kind = HF.el[E.background.type];
    if (!kind) throw new Error(`fond inconnu : ${E.background.type}`);
    const layer = HF.h("div", { id: "background", class: "layer clip", "data-start": 0, "data-duration": E.total, "data-track-index": 0 }, root);
    animators.push(kind.mount(layer, E.background, { background: true }));
  }
  // 1. plans : une <section class="scene"> par plan, avec ses éléments
  E.shots.forEach((shot, i) => {
    const sec = HF.h("section", { id: `shot-${i}`, class: "scene clip", "data-start": 0, "data-duration": E.total, "data-track-index": i }, root);
    if (i > 0) sec.style.opacity = 0;
    if (!E.background) {
      sec.style.backgroundColor = E.theme.bg;
      HF.h("div", { class: "glowbg", style: { background: `radial-gradient(ellipse 70% 45% at 50% 52%, ${E.theme.bg2} 0%, ${E.theme.bg} 100%)` } }, sec);
    }
    for (const el of shot.elements) {
      const kind = HF.el[el.type];
      if (!kind) throw new Error(`élément inconnu : ${el.type} (plan ${shot.id})`);
      const ctx = { shot, index: i, start: shot.start, end: shot.end };
      animators.push(kind.mount(sec, el, ctx));
    }
  });

  // 2. calques communs, au-dessus des plans (ni capturés ni déformés par les transitions)
  const n = E.shots.length;
  for (const g of E.overlays || ["grid", "dust", "captions", "vignette", "grain"]) {
    const kind = HF.el[g];
    const layer = HF.h("div", { id: `layer-${g}`, class: "layer clip", "data-start": 0, "data-duration": E.total, "data-track-index": n + 1 + animators.length }, root);
    animators.push(kind.mount(layer, E[g] || {}, { overlay: true }));
  }

  // 3. timeline : HyperShader gère la visibilité des plans et les transitions
  const transitions = E.shots.slice(1).map((s) => {
    const t = s.transition || {};
    const d = t.duration ?? 0.35;
    const tr = { time: Math.max(0, s.start - d / 2), duration: d };
    if (t.shader) tr.shader = t.shader;
    if (t.ease) tr.ease = t.ease;
    return tr;
  });
  const tl = HyperShader.init({
    bgColor: E.theme.bg,
    accentColor: E.theme.yellow,
    scenes: E.shots.map((_, i) => `shot-${i}`),
    transitions,
    compositionId: "main",
  });
  for (const a of animators) if (a) a(tl);
  tl.to({}, { duration: E.total, ease: "none", onUpdate() { const t = tl.time(); for (const f of HF.ticks) f(t); } }, 0);

  return tl;
};
