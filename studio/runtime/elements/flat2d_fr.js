// Scènes de la chaîne FR (vidéo longue 16:9, 4/11/2026) : style « papier découpé » (choix de direction B, 4/11),
// dessinées en coordonnées natives 1920 × 1080 et appelées par flat2d.js (HF.flat2dKinds). Même contrat que les
// scènes des Shorts : f(g, sh) dessine une fois, renvoie draw(t) qui recalcule tout depuis t (heures absolues).
// Charte : studio/flat2d/CHARTE_FR.md. Catalogue et paramètres : studio/flat2d/SCENES.md §FR, schema.json.
(() => {
  const S = (tag, attrs, parent) => HF.svg(tag, attrs, parent);
  const clamp = HF.clamp, lerp = (a, b, u) => a + (b - a) * u;
  const ease = { out: (u) => 1 - (1 - u) ** 3, io: (u) => (u < 0.5 ? 4 * u ** 3 : 1 - (-2 * u + 2) ** 3 / 2),
    back: (u) => 1 + 2.70158 * (u - 1) ** 3 + 1.70158 * (u - 1) ** 2, in: (u) => u ** 3 };
  const prog = (t, at, dur = 0.45, f = ease.out) => (at == null ? 1 : f(clamp((t - at) / dur)));
  const pop = (t, at, dur = 0.5) => (at == null ? 1 : ease.back(clamp((t - at) / dur)));
  const hash = (n) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
  // valeur par paliers temporels [{at, v}] : transition douce de `dur` vers chaque palier
  const kv = (keys, t, def = 0) => {
    if (keys == null) return def;
    if (typeof keys === "number") return keys;
    let v = keys.length ? keys[0].v ?? def : def;
    for (const k of keys) { if (t < k.at) break; v = lerp(v, k.v, ease.io(clamp((t - k.at) / (k.dur ?? 0.8)))); }
    return v;
  };
  const mix = (a, b, u) => {
    const p = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
    const A = p(a), B = p(b);
    return "#" + A.map((x, i) => Math.round(lerp(x, B[i], clamp(u))).toString(16).padStart(2, "0")).join("");
  };

  // ---- palette « papier découpé » ; `HF.ep.theme.fr_palette` = "nuit" ou "plan" pour les directions A et C (essai)
  const PALS = {
    papier: { bg: "#E9DFCC", bg2: "#DED1B9", grain: "#8A7350", ink: "#2B3A4A", ink2: "#5E6E7E", mist: "#A9B3BC",
      paper: "#F3EADB", paper2: "#EADFCB", wall: "#C9B79A", wall2: "#B8A486", wood: "#7A5A44", wood2: "#A88F6E",
      sofa: "#8A6B5A", sofa2: "#9C7C68", warm: "#F6C46A", danger: "#D2452B", danger2: "#A8321D", cold: "#4F8FB0",
      cold2: "#2F6E91", ok: "#4E8F5A", snow: "#FFFFFF", night: "#2B3A4A", night2: "#3B4D60", skin: "#E7C3A0",
      gas: "#D2452B", o2: "#4F8FB0", co: "#6E6A66", c: "#2B3A4A", shadow: "#5A4632",
      skin2: "#D9A982", hair: "#4A3426", pull: "#F6C46A", pull2: "#E0AF55" },
  };
  PALS.nuit = { ...PALS.papier, bg: "#0E1621", bg2: "#16223A", paper: "#2E3E58", paper2: "#34465F", wall: "#24324A",
    wall2: "#1B2638", ink: "#F4F1EA", ink2: "#B9C2D0", danger: "#FF6B1A", cold: "#6FD3F7", shadow: "#05080D", grain: "#000000" };
  PALS.plan = { ...PALS.nuit, bg: "#0F2A4A", bg2: "#123258", paper: "#123258", danger: "#FFD23F" };
  const P = () => PALS[(HF.ep && HF.ep.theme && HF.ep.theme.fr_palette) || "papier"] || PALS.papier;
  const font = (size, weight = 800) => ({ "font-family": "Inter Display", "font-weight": weight, "font-size": size });
  const text = (parent, x, y, s, size, fill, o = {}) => {
    const e = S("text", { x, y, fill, "text-anchor": o.anchor || "middle", "letter-spacing": o.ls ?? 0, ...font(size, o.w ?? 800), ...(o.attrs || {}) }, parent);
    e.textContent = s;
    return e;
  };

  // ---- papier : fond, grain fixe (pas de bruit animé : il ruinerait le débit de YouTube), ombre portée en aplat
  let gid = 0;
  function paper(g, o = {}) {
    const p = P();
    S("rect", { x: -1200, y: -900, width: 4320, height: 2880, fill: o.fill || p.bg }, g);
    const r = HF.rng(o.seed || 7), gr = S("g", { opacity: 0.55 }, g);
    for (let i = 0; i < 520; i++) S("circle", { cx: -200 + r() * 2320, cy: -150 + r() * 1380, r: 0.8 + r() * 1.8, fill: p.grain, opacity: 0.05 + r() * 0.09 }, gr);
    for (let i = 0; i < 26; i++) { const y = -100 + r() * 1300; S("path", { d: `M-200 ${y} q 600 ${-8 + r() * 16} 1160 0 t 1160 0`, stroke: p.grain, "stroke-width": 1, fill: "none", opacity: 0.05 }, gr); }
  }
  // forme découpée : ombre décalée (aplat sombre translucide) puis la forme ; renvoie la forme
  function cut(parent, tag, attrs, o = {}) {
    const p = P(), d = o.d ?? 7;
    if (d) S(tag, { ...attrs, fill: p.shadow, opacity: o.so ?? 0.22, transform: `translate(${d * 0.6} ${d})${attrs.transform ? " " + attrs.transform : ""}`, stroke: "none" }, parent);
    return S(tag, attrs, parent);
  }
  const grp = (parent, attrs = {}) => S("g", attrs, parent);
  const place = (e, x, y, s = 1, r = 0) => e.setAttribute("transform", `translate(${x} ${y}) rotate(${r}) scale(${s})`);

  // =====================================================================================================
  // Pictogrammes : ICON[nom](g) dessine dans une boîte 200 × 200 centrée sur (0, 0)
  // =====================================================================================================
  const ICON = {};
  const ic = (name, f) => { ICON[name] = f; };
  ic("thermometre", (g, p) => { cut(g, "rect", { x: -22, y: -90, width: 44, height: 140, rx: 22, fill: p.paper }); S("circle", { cx: 0, cy: 62, r: 36, fill: p.cold }, g); S("rect", { x: -9, y: -10, width: 18, height: 70, rx: 9, fill: p.cold }, g); for (let i = 0; i < 4; i++) S("rect", { x: 26, y: -70 + i * 22, width: 22, height: 6, rx: 3, fill: p.ink2 }, g); });
  ic("horloge", (g, p) => { cut(g, "circle", { r: 88, fill: p.paper }); S("circle", { r: 88, fill: "none", stroke: p.ink, "stroke-width": 10 }, g); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; S("circle", { cx: 70 * Math.sin(a), cy: -70 * Math.cos(a), r: 5, fill: p.ink2 }, g); } S("path", { d: "M0 0 V-58", stroke: p.ink, "stroke-width": 10, "stroke-linecap": "round", "data-hand": "m" }, g); S("path", { d: "M0 0 H40", stroke: p.ink, "stroke-width": 12, "stroke-linecap": "round", "data-hand": "h" }, g); S("circle", { r: 9, fill: p.danger }, g); });
  ic("calendrier", (g, p) => { cut(g, "rect", { x: -85, y: -75, width: 170, height: 160, rx: 14, fill: p.paper }); S("rect", { x: -85, y: -75, width: 170, height: 44, rx: 14, fill: p.danger }, g); S("rect", { x: -85, y: -45, width: 170, height: 14, fill: p.danger }, g); for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) S("rect", { x: -64 + c * 34, y: -14 + r * 30, width: 22, height: 18, rx: 4, fill: p.ink2, opacity: 0.55 }, g); for (const x of [-45, 45]) S("rect", { x: x - 7, y: -92, width: 14, height: 34, rx: 7, fill: p.ink }, g); });
  ic("chaudiere", (g, p) => { cut(g, "rect", { x: -62, y: -90, width: 124, height: 170, rx: 14, fill: p.ink }); S("circle", { cx: 0, cy: 30, r: 26, fill: p.night2 }, g); S("path", { d: "M0 48 q-16 -14 0 -40 q16 26 0 40z", fill: p.cold, "data-flame": 1 }, g); S("rect", { x: -40, y: -70, width: 80, height: 20, rx: 5, fill: p.night2 }, g); for (const x of [-30, 30]) S("rect", { x: x - 5, y: 80, width: 10, height: 30, fill: p.ink2 }, g); });
  ic("poele", (g, p) => { S("rect", { x: -10, y: -100, width: 20, height: 60, fill: p.ink2 }, g); cut(g, "rect", { x: -60, y: -45, width: 120, height: 120, rx: 16, fill: p.ink }); S("rect", { x: -38, y: -20, width: 76, height: 56, rx: 8, fill: p.danger, opacity: 0.85 }, g); S("path", { d: "M-20 36 q8 -40 20 -26 q12 -24 20 26z", fill: p.warm }, g); for (const x of [-46, 46]) S("rect", { x: x - 6, y: 75, width: 12, height: 22, fill: p.ink }, g); });
  ic("chauffe_eau", (g, p) => { cut(g, "rect", { x: -50, y: -95, width: 100, height: 175, rx: 40, fill: p.paper }); S("rect", { x: -50, y: -95, width: 100, height: 175, rx: 40, fill: "none", stroke: p.ink, "stroke-width": 8 }, g); S("circle", { cx: 0, cy: 30, r: 16, fill: p.cold }, g); S("rect", { x: -26, y: 80, width: 12, height: 22, fill: p.ink2 }, g); S("rect", { x: 14, y: 80, width: 12, height: 22, fill: p.danger }, g); });
  ic("cheminee", (g, p) => { cut(g, "path", { d: "M-95 90 V-10 H-75 V-70 H75 V-10 H95 V90 H60 V20 H-60 V90Z", fill: p.wall2 }); S("rect", { x: -60, y: 20, width: 120, height: 70, fill: p.night }, g); S("path", { d: "M-30 90 q10 -60 30 -40 q14 -36 30 40z", fill: p.danger }, g); S("path", { d: "M-14 90 q8 -30 14 -20 q8 -16 14 20z", fill: p.warm }, g); });
  ic("groupe", (g, p) => { cut(g, "rect", { x: -90, y: -50, width: 180, height: 110, rx: 12, fill: p.danger }); S("rect", { x: -70, y: -30, width: 80, height: 60, rx: 8, fill: p.ink }, g); S("circle", { cx: 50, cy: 0, r: 22, fill: p.ink2 }, g); S("rect", { x: -100, y: -70, width: 200, height: 14, rx: 7, fill: p.ink }, g); for (const x of [-60, 60]) S("circle", { cx: x, cy: 72, r: 16, fill: p.ink }, g); S("path", { d: "M90 -20 h30", stroke: p.ink2, "stroke-width": 12 }, g); });
  ic("voiture", (g, p) => { cut(g, "path", { d: "M-100 30 V0 q10 -20 40 -24 l30 -40 h70 l40 40 q30 4 30 24 V30Z", fill: p.paper2 }); S("path", { d: "M-55 -26 l24 -32 h44 v32z M23 -26 v-32 h20 l30 32z", fill: p.cold, opacity: 0.6 }, g); for (const x of [-55, 60]) { S("circle", { cx: x, cy: 34, r: 26, fill: p.ink }, g); S("circle", { cx: x, cy: 34, r: 10, fill: p.mist }, g); } });
  ic("barbecue", (g, p) => { cut(g, "path", { d: "M-80 -20 h160 q0 70 -80 70 q-80 0 -80 -70z", fill: p.ink }); S("rect", { x: -90, y: -30, width: 180, height: 10, rx: 5, fill: p.ink2 }, g); S("path", { d: "M-50 50 l-30 50 M50 50 l30 50 M0 50 v50", stroke: p.ink, "stroke-width": 9 }, g); for (let i = 0; i < 3; i++) S("path", { d: `M${-30 + i * 30} -40 q-12 -20 0 -40 q12 -20 0 -40`, stroke: p.mist, "stroke-width": 7, fill: "none", "stroke-linecap": "round" }, g); });
  ic("radiateur", (g, p) => { cut(g, "rect", { x: -95, y: -60, width: 190, height: 120, rx: 12, fill: p.paper }); for (let i = 0; i < 6; i++) S("rect", { x: -82 + i * 29, y: -48, width: 20, height: 96, rx: 10, fill: p.mist }, g); S("path", { d: "M70 70 q10 30 40 30", stroke: p.ink, "stroke-width": 6, fill: "none" }, g); S("path", { d: "M100 92 l16 -6 v16z", fill: p.warm }, g); });
  ic("telephone", (g, p) => { cut(g, "rect", { x: -55, y: -95, width: 110, height: 190, rx: 18, fill: p.ink }); S("rect", { x: -45, y: -78, width: 90, height: 150, rx: 8, fill: p.paper }, g); S("circle", { cx: 0, cy: 82, r: 7, fill: p.mist }, g); });
  ic("ambulance", (g, p) => { cut(g, "path", { d: "M-110 40 V-40 h120 v20 h40 l40 30 V40z", fill: p.snow }); S("path", { d: "M-70 -20 h20 v-20 h20 v20 h20 v20 h-20 v20 h-20 v-20 h-20z", fill: p.danger, transform: "translate(10 10) scale(0.8)" }, g); S("rect", { x: -110, y: 8, width: 200, height: 10, fill: p.danger }, g); for (const x of [-70, 60]) S("circle", { cx: x, cy: 44, r: 20, fill: p.ink }, g); S("rect", { x: -20, y: -56, width: 26, height: 16, rx: 4, fill: p.cold }, g); });
  ic("poumons", (g, p) => { S("path", { d: "M0 -90 V-20 M0 -20 q-20 10 -30 20 M0 -20 q20 10 30 20", stroke: p.ink2, "stroke-width": 12, fill: "none", "stroke-linecap": "round" }, g); for (const s of [-1, 1]) cut(g, "path", { d: `M${s * 18} -30 q${s * 70} -30 ${s * 78} 50 q${s * 4} 60 ${s * -30} 66 q${s * -40} 4 ${s * -48} -30z`, fill: p.danger }); });
  ic("coeur", (g, p) => { cut(g, "path", { d: "M0 80 C-110 10 -90 -80 -30 -80 C-8 -80 0 -60 0 -50 C0 -60 8 -80 30 -80 C90 -80 110 10 0 80Z", fill: p.danger }); S("path", { d: "M-40 -40 q-20 10 -20 34", stroke: p.snow, "stroke-width": 9, fill: "none", opacity: 0.6, "stroke-linecap": "round" }, g); });
  ic("cerveau", (g, p) => { cut(g, "path", { d: "M-85 10 q-10 -60 40 -80 q20 -30 60 -10 q50 -10 60 40 q30 30 0 70 q-20 40 -70 30 q-30 20 -60 0 q-40 0 -30 -50z", fill: "#E5A3A0" }); S("path", { d: "M-40 -40 q20 20 0 40 q-20 20 10 40 M20 -50 q-14 30 10 40 q30 10 10 50", stroke: "#B76E6B", "stroke-width": 8, fill: "none", "stroke-linecap": "round" }, g); });
  ic("tete", (g, p) => { cut(g, "circle", { cx: 0, cy: -10, r: 70, fill: p.ink }); S("path", { d: "M-60 90 q60 -50 120 0", fill: p.ink }, g); });
  ic("nez", (g, p) => { cut(g, "path", { d: "M-30 -90 q10 60 40 100 q20 26 -6 40 q-22 10 -40 -6 q-20 6 -30 -10", fill: p.skin, stroke: p.ink, "stroke-width": 6, "stroke-linejoin": "round" }); S("ellipse", { cx: -14, cy: 38, rx: 10, ry: 6, fill: p.ink, opacity: 0.7 }, g); });
  ic("oeuf", (g, p) => { cut(g, "path", { d: "M0 -85 C55 -85 75 20 60 50 C45 85 -45 85 -60 50 C-75 20 -55 -85 0 -85Z", fill: p.snow }); S("path", { d: "M-40 -20 l20 14 l20 -20 l20 18 l20 -14", stroke: p.ink2, "stroke-width": 6, fill: "none" }, g); for (let i = 0; i < 3; i++) S("path", { d: `M${-30 + i * 30} -100 q-10 -14 0 -28`, stroke: "#8DA05A", "stroke-width": 7, fill: "none", "stroke-linecap": "round" }, g); });
  ic("flacon", (g, p) => { cut(g, "path", { d: "M-20 -90 h40 v30 q40 20 40 60 v80 h-120 v-80 q0 -40 40 -60z", fill: p.paper2 }); S("rect", { x: -60, y: 10, width: 120, height: 60, fill: "#8DA05A" }, g); S("rect", { x: -24, y: -104, width: 48, height: 20, rx: 6, fill: p.ink }, g); });
  ic("drapeau_be", (g, p) => { cut(g, "rect", { x: -90, y: -60, width: 180, height: 120, fill: "#000" }); S("rect", { x: -90, y: -60, width: 60, height: 120, fill: "#1D1D1B" }, g); S("rect", { x: -30, y: -60, width: 60, height: 120, fill: "#F9D616" }, g); S("rect", { x: 30, y: -60, width: 60, height: 120, fill: "#E2363E" }, g); });
  ic("drapeau_fr", (g, p) => { cut(g, "rect", { x: -90, y: -60, width: 180, height: 120, fill: "#fff" }); S("rect", { x: -90, y: -60, width: 60, height: 120, fill: "#2B4C9B" }, g); S("rect", { x: 30, y: -60, width: 60, height: 120, fill: "#E2363E" }, g); });
  ic("document", (g, p) => { cut(g, "path", { d: "M-65 -90 h95 l35 35 v145 h-130z", fill: p.snow }); S("path", { d: "M30 -90 v35 h35", fill: p.mist }, g); for (let i = 0; i < 6; i++) S("rect", { x: -48, y: -50 + i * 22, width: i === 5 ? 60 : 96, height: 9, rx: 4, fill: p.ink2, opacity: 0.6 }, g); });
  ic("loupe", (g, p) => { S("path", { d: "M40 40 l50 50", stroke: p.ink, "stroke-width": 24, "stroke-linecap": "round" }, g); cut(g, "circle", { cx: 0, cy: 0, r: 60, fill: p.cold, opacity: 0.35 }); S("circle", { r: 60, fill: "none", stroke: p.ink, "stroke-width": 14 }, g); });
  ic("grille", (g, p) => { cut(g, "rect", { x: -90, y: -60, width: 180, height: 120, rx: 10, fill: p.paper2 }); for (let i = 0; i < 6; i++) S("rect", { x: -70 + i * 25, y: -42, width: 14, height: 84, rx: 6, fill: p.ink2 }, g); });
  ic("grille_bouchee", (g, p) => { ICON.grille(g, p); S("rect", { x: -100, y: -24, width: 200, height: 48, fill: "#D9C27A", transform: "rotate(-8)", opacity: 0.95 }, g); S("rect", { x: -100, y: -24, width: 200, height: 48, fill: "#D9C27A", transform: "rotate(10)", opacity: 0.9 }, g); });
  ic("detecteur", (g, p) => { cut(g, "circle", { r: 80, fill: p.snow }); S("circle", { r: 60, fill: "none", stroke: p.mist, "stroke-width": 6 }, g); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; S("circle", { cx: 34 * Math.cos(a), cy: 34 * Math.sin(a), r: 6, fill: p.ink2 }, g); } S("circle", { cx: 0, cy: -60, r: 9, fill: p.ok, "data-led": 1 }, g); text(g, 0, 10, "CO", 30, p.ink, { w: 900 }); });
  ic("technicien", (g, p) => { cut(g, "circle", { cx: 0, cy: -55, r: 32, fill: p.ink }); S("path", { d: "M-32 -70 q32 -40 64 0z", fill: p.danger }, g); cut(g, "path", { d: "M-55 90 V10 q0 -30 55 -30 q55 0 55 30 V90z", fill: p.cold2 }); S("rect", { x: 30, y: 10, width: 46, height: 30, rx: 6, fill: p.warm }, g); });
  ic("fenetre", (g, p) => { cut(g, "rect", { x: -80, y: -90, width: 160, height: 180, rx: 6, fill: p.cold, opacity: 0.55 }); S("rect", { x: -80, y: -90, width: 160, height: 180, rx: 6, fill: "none", stroke: p.wood, "stroke-width": 12 }, g); S("path", { d: "M0 -90 V90 M-80 0 H80", stroke: p.wood, "stroke-width": 10 }, g); });
  ic("fenetre_ouverte", (g, p) => { S("rect", { x: -80, y: -90, width: 160, height: 180, fill: p.night, opacity: 0.6 }, g); cut(g, "path", { d: "M-80 -90 L-130 -70 V110 L-80 90Z", fill: p.cold, opacity: 0.7 }); cut(g, "path", { d: "M80 -90 L130 -70 V110 L80 90Z", fill: p.cold, opacity: 0.7 }); S("rect", { x: -80, y: -90, width: 160, height: 180, fill: "none", stroke: p.wood, "stroke-width": 12 }, g); for (let i = 0; i < 3; i++) S("path", { d: `M-60 ${-40 + i * 40} q60 -20 120 0`, stroke: p.snow, "stroke-width": 8, fill: "none", "stroke-linecap": "round", opacity: 0.9 }, g); });
  ic("porte", (g, p) => { cut(g, "rect", { x: -60, y: -100, width: 120, height: 200, rx: 6, fill: p.wood }); S("circle", { cx: 38, cy: 6, r: 8, fill: p.warm }, g); S("rect", { x: -40, y: -80, width: 80, height: 60, rx: 4, fill: p.wood2 }, g); });
  ic("virus", (g, p) => { for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5; S("path", { d: `M${60 * Math.cos(a)} ${60 * Math.sin(a)} L${86 * Math.cos(a)} ${86 * Math.sin(a)}`, stroke: "#8DA05A", "stroke-width": 10, "stroke-linecap": "round" }, g); S("circle", { cx: 90 * Math.cos(a), cy: 90 * Math.sin(a), r: 10, fill: "#8DA05A" }, g); } cut(g, "circle", { r: 60, fill: "#A9BF6E" }); });
  ic("bassine", (g, p) => { cut(g, "path", { d: "M-95 -20 h190 l-24 80 h-142z", fill: p.cold }); S("rect", { x: -100, y: -30, width: 200, height: 16, rx: 8, fill: p.cold2 }, g); });
  ic("assiette", (g, p) => { cut(g, "ellipse", { rx: 95, ry: 40, fill: p.snow }); S("ellipse", { rx: 60, ry: 22, fill: p.paper2 }, g); S("path", { d: "M-20 -6 q20 -20 40 0", stroke: "#8DA05A", "stroke-width": 8, fill: "none" }, g); for (let i = 0; i < 3; i++) S("path", { d: `M${-20 + i * 20} -40 q-8 -12 0 -24`, stroke: "#8DA05A", "stroke-width": 5, fill: "none" }, g); });
  ic("bougie", (g, p) => { cut(g, "rect", { x: -26, y: -40, width: 52, height: 120, rx: 8, fill: p.snow }); S("path", { d: "M0 -44 v-10", stroke: p.ink, "stroke-width": 5 }, g); S("path", { d: "M0 -54 q-18 -24 0 -56 q18 32 0 56z", fill: p.warm }, g); });
  ic("buche", (g, p) => { cut(g, "rect", { x: -90, y: -26, width: 180, height: 52, rx: 26, fill: p.wood }); S("ellipse", { cx: 90, cy: 0, rx: 20, ry: 26, fill: p.wood2 }, g); S("ellipse", { cx: 90, cy: 0, rx: 9, ry: 12, fill: p.wood }, g); });
  ic("bidon", (g, p) => { cut(g, "path", { d: "M-60 -70 h80 l40 30 v110 h-120z", fill: p.danger }); S("rect", { x: -40, y: -90, width: 30, height: 22, rx: 4, fill: p.ink }, g); S("path", { d: "M-40 -30 l60 70 M20 -30 l-60 70", stroke: p.danger2, "stroke-width": 8 }, g); });
  ic("bouteille_gaz", (g, p) => { cut(g, "rect", { x: -55, y: -60, width: 110, height: 150, rx: 40, fill: p.cold }); S("rect", { x: -22, y: -92, width: 44, height: 36, rx: 6, fill: p.ink }, g); S("rect", { x: -55, y: 10, width: 110, height: 16, fill: p.cold2 }, g); });
  ic("charbon", (g, p) => { for (let i = 0; i < 5; i++) cut(g, "path", { d: `M${-70 + i * 32} ${30 - (i % 2) * 30} l26 -20 l26 10 l-6 30 l-30 8z`, fill: p.ink }); });
  ic("tuyau_gaz", (g, p) => { cut(g, "rect", { x: -100, y: -18, width: 200, height: 36, rx: 6, fill: "#E3B23C" }); S("rect", { x: -20, y: -26, width: 40, height: 52, rx: 6, fill: "#C8962A" }, g); });
  ic("famille", (g, p) => { for (const [x, s] of [[-60, 1], [10, 0.95], [70, 0.7]]) { cut(g, "circle", { cx: x, cy: -40 * s - 20, r: 26 * s, fill: p.ink }); cut(g, "path", { d: `M${x - 30 * s} 80 Q${x - 34 * s} ${-10 * s} ${x} ${-14 * s} Q${x + 34 * s} ${-10 * s} ${x + 30 * s} 80Z`, fill: p.ink }); } });
  ic("personne", (g, p) => { cut(g, "circle", { cx: 0, cy: -50, r: 32, fill: p.ink }); cut(g, "path", { d: "M-44 90 Q-50 -10 0 -12 Q50 -10 44 90Z", fill: p.ink }); });
  ic("enfant", (g, p) => { cut(g, "circle", { cx: 0, cy: -20, r: 26, fill: p.ink }); cut(g, "path", { d: "M-32 90 Q-36 14 0 12 Q36 14 32 90Z", fill: p.ink }); });
  ic("chien", (g, p) => { cut(g, "path", { d: "M-80 40 q10 -50 70 -46 q50 0 66 30 q24 -2 28 16 q-6 14 -28 8 l-136 0z", fill: p.ink2 }); S("path", { d: "M50 4 q10 -20 20 -6", fill: p.ink2 }, g); });
  ic("cellule", (g, p) => { cut(g, "ellipse", { rx: 95, ry: 70, fill: "#E8B3A6" }); S("ellipse", { cx: -20, cy: -6, rx: 30, ry: 24, fill: "#B76E6B" }, g); for (let i = 0; i < 3; i++) S("ellipse", { cx: 30 + i * 12, cy: 26 - i * 16, rx: 20, ry: 9, fill: p.danger, opacity: 0.8, transform: `rotate(${-20 + i * 15} ${30 + i * 12} ${26 - i * 16})`, "data-mito": i }, g); });
  ic("eclair", (g, p) => { cut(g, "path", { d: "M20 -95 L-50 15 h40 L-25 95 L55 -20 h-42z", fill: p.warm }); });
  ic("tempete", (g, p) => { cut(g, "path", { d: "M-80 10 q-30 0 -30 -30 q0 -30 34 -30 q10 -40 60 -36 q40 4 46 40 q40 0 40 30 q0 26 -34 26z", fill: p.mist }); S("path", { d: "M-40 30 l-14 40 M0 30 l-14 40 M40 30 l-14 40", stroke: p.cold, "stroke-width": 9, "stroke-linecap": "round" }, g); });
  ic("lune", (g, p) => { S("circle", { r: 70, fill: p.warm }, g); S("circle", { cx: 30, cy: -20, r: 64, fill: "currentColor", "data-bgcut": 1 }, g); });
  ic("neige", (g, p) => { for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3; S("path", { d: `M0 0 L${80 * Math.cos(a)} ${80 * Math.sin(a)}`, stroke: p.cold, "stroke-width": 12, "stroke-linecap": "round" }, g); } });
  ic("maison", (g, p) => { cut(g, "path", { d: "M-90 90 V-10 L0 -90 L90 -10 V90z", fill: p.wall }); S("path", { d: "M-105 0 L0 -100 L105 0", stroke: p.wood, "stroke-width": 18, fill: "none", "stroke-linecap": "round" }, g); S("rect", { x: -24, y: 30, width: 48, height: 60, fill: p.wood }, g); S("rect", { x: 34, y: -6, width: 34, height: 30, fill: p.warm }, g); });
  ic("immeuble", (g, p) => { cut(g, "rect", { x: -70, y: -100, width: 140, height: 200, fill: p.wall2 }); for (let r = 0; r < 5; r++) for (let c = 0; c < 3; c++) S("rect", { x: -52 + c * 38, y: -84 + r * 36, width: 24, height: 22, fill: (r + c) % 3 ? p.warm : p.ink2, opacity: 0.85 }, g); });
  ic("boudin", (g, p) => { ICON.porte(g, p); cut(g, "rect", { x: -70, y: 88, width: 140, height: 26, rx: 13, fill: p.danger }); });
  ic("ruban", (g, p) => { cut(g, "circle", { r: 70, fill: "#D9C27A" }); S("circle", { r: 32, fill: p.bg }, g); S("path", { d: "M60 30 l80 30 v30 l-90 -40z", fill: "#D9C27A" }, g); });
  ic("check", (g, p) => { cut(g, "circle", { r: 70, fill: p.ok }); S("path", { d: "M-32 0 l22 24 l44 -48", stroke: p.snow, "stroke-width": 18, fill: "none", "stroke-linecap": "round", "stroke-linejoin": "round" }, g); });
  ic("croix", (g, p) => { cut(g, "circle", { r: 70, fill: p.danger }); S("path", { d: "M-28 -28 l56 56 M28 -28 l-56 56", stroke: p.snow, "stroke-width": 18, "stroke-linecap": "round" }, g); });
  ic("question", (g, p) => { cut(g, "circle", { r: 75, fill: p.ink }); text(g, 0, 36, "?", 110, p.snow, { w: 900 }); });
  ic("exclamation", (g, p) => { cut(g, "circle", { r: 75, fill: p.danger }); text(g, 0, 38, "!", 110, p.snow, { w: 900 }); });
  ic("masque", (g, p) => { cut(g, "path", { d: "M-60 -20 q60 -50 120 0 q10 60 -60 80 q-70 -20 -60 -80z", fill: p.cold }); S("path", { d: "M-60 -20 q-40 0 -50 30 M60 -20 q40 0 50 30", stroke: p.ink2, "stroke-width": 6, fill: "none" }, g); S("path", { d: "M0 60 q0 40 30 50", stroke: p.mist, "stroke-width": 14, fill: "none" }, g); });
  ic("hopital", (g, p) => { cut(g, "rect", { x: -95, y: -70, width: 190, height: 160, fill: p.snow }); S("path", { d: "M-16 -50 h32 v30 h30 v32 h-30 v30 h-32 v-30 h-30 v-32 h30z", fill: p.danger }, g); for (let i = 0; i < 4; i++) S("rect", { x: -80 + i * 44, y: 50, width: 26, height: 26, fill: p.cold, opacity: 0.6 }, g); });
  ic("garage", (g, p) => { cut(g, "path", { d: "M-100 90 V-20 L0 -80 L100 -20 V90z", fill: p.wall2 }); S("rect", { x: -70, y: 0, width: 140, height: 90, fill: p.ink2 }, g); for (let i = 0; i < 4; i++) S("rect", { x: -70, y: 10 + i * 22, width: 140, height: 4, fill: p.ink, opacity: 0.4 }, g); });
  ic("plaque", (g, p) => { cut(g, "rect", { x: -100, y: -30, width: 200, height: 60, rx: 10, fill: p.ink }); for (const x of [-50, 50]) { S("circle", { cx: x, cy: 0, r: 22, fill: p.night2 }, g); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; S("path", { d: `M${x + 14 * Math.cos(a)} ${14 * Math.sin(a)} q${4 * Math.cos(a + 1)} -10 ${8 * Math.cos(a)} -16`, stroke: p.cold, "stroke-width": 5, fill: "none" }, g); } } });
  ic("silhouettes", (g, p) => { for (let i = 0; i < 5; i++) { const x = -88 + i * 44; S("circle", { cx: x, cy: -20, r: 16, fill: p.ink }, g); S("path", { d: `M${x - 20} 60 Q${x - 22} 2 ${x} 0 Q${x + 22} 2 ${x + 20} 60Z`, fill: p.ink }, g); } });

  // ---- un pictogramme posé, avec entrée, barre, coche, étiquette, et petite vie (flottement)
  function picto(parent, it, i) {
    const p = P();
    const outer = grp(parent), inner = grp(outer);
    (ICON[it.icon] || ICON.question)(inner, p);
    const bar = it.bar_at != null ? S("path", { d: "M-100 -100 L100 100", stroke: p.danger, "stroke-width": 22, "stroke-linecap": "round", opacity: 0 }, outer) : null;
    const chk = it.check_at != null ? grp(outer) : null;
    if (chk) { S("circle", { cx: 80, cy: -80, r: 38, fill: p.ok }, chk); S("path", { d: "M62 -80 l12 13 l24 -26", stroke: p.snow, "stroke-width": 10, fill: "none", "stroke-linecap": "round", "stroke-linejoin": "round" }, chk); }
    // étiquette : coupée en deux lignes au-delà de 12 caractères (les pictos voisins ne se chevauchent pas)
    let lab = null;
    if (it.label) {
      lab = grp(outer);
      const words = it.label.split(" "), l1 = [], l2 = [];
      for (const w of words) ((l1.join(" ").length + w.length < 13 && !l2.length) ? l1 : l2).push(w);
      const col = it.label_color ? (p[it.label_color] || it.label_color) : p.ink;
      text(lab, 0, 150, l1.join(" "), it.label_size || 40, col, { w: 800 });
      if (l2.length) text(lab, 0, 150 + (it.label_size || 40) * 1.1, l2.join(" "), it.label_size || 40, col, { w: 800 });
    }
    const hands = [...inner.querySelectorAll("[data-hand]")];
    return (t, x, y, s) => {
      const a = pop(t, it.at, 0.55), out = it.out != null ? 1 - prog(t, it.out, 0.35) : 1;
      const vis = clamp(prog(t, it.at, 0.25)) * out;
      const bob = Math.sin((t + i * 0.7) * 1.6) * 4;
      outer.setAttribute("opacity", vis);
      place(outer, x, y + bob + (1 - clamp(a)) * 30, s * Math.max(0.01, a) * (it.pulse_at != null && t > it.pulse_at ? 1 + 0.06 * Math.sin((t - it.pulse_at) * 9) : 1), it.r || 0);
      if (bar) { const u = prog(t, it.bar_at, 0.3); bar.setAttribute("opacity", u > 0 ? 1 : 0); bar.setAttribute("stroke-dasharray", `${283 * u} 400`); }
      if (chk) { const u = pop(t, it.check_at, 0.4); chk.setAttribute("opacity", t >= it.check_at ? 1 : 0); chk.setAttribute("transform", `translate(80 -80) scale(${Math.max(0.01, u)}) translate(-80 80)`); }
      if (lab) { lab.setAttribute("opacity", prog(t, (it.at ?? 0) + 0.2, 0.3)); const k = Math.min(1, 1.15 / Math.max(0.01, s)); lab.setAttribute("transform", `translate(0 ${110 * (1 - k)}) scale(${k})`); }
      if (hands.length) { const sp = it.spin ? (t - (it.at ?? 0)) * it.spin : 0; hands.forEach((h) => h.setAttribute("transform", `rotate(${h.dataset.hand === "m" ? sp * 360 : sp * 30})`)); }
    };
  }

  // =====================================================================================================
  // pictos : 1 à 6 pictogrammes qui entrent au fil des segments de la voix ; titre facultatif ; fond papier
  //   items: [{icon, at, label, bar_at, check_at, out, x, y, s}] ; title, title_at ; layout "row" (défaut) ou "free"
  // =====================================================================================================
  function pictos(g, sh) {
    const p = P();
    paper(g, { seed: 11, fill: sh.bg ? p[sh.bg] || sh.bg : null });
    const items = sh.items || [], n = items.length;
    const title = sh.title ? text(g, 960, 190, sh.title, sh.title_size || 68, p.ink, { w: 900, ls: -1 }) : null;
    const draws = items.map((it, i) => picto(g, it, i));
    const pos = items.map((it, i) => {
      if (it.x != null) return [it.x, it.y ?? 560, it.s ?? 1.3];
      const s = it.s ?? (n <= 2 ? 1.8 : n <= 3 ? 1.55 : n <= 4 ? 1.3 : 1.05);
      const span = Math.min(1500, 380 * n), x = 960 - span / 2 + span * (i + 0.5) / n;
      return [x, title ? 530 : 500, s];
    });
    // la rangée reste centrée sur les pictos déjà entrés : chaque entrée écarte les autres en douceur (0,6 s)
    const step = n ? Math.min(1500, 380 * n) / n : 0;
    return (t) => {
      if (title) { const u = prog(t, sh.title_at ?? sh.at, 0.5); title.setAttribute("opacity", u); title.setAttribute("transform", `translate(0 ${(1 - u) * 20})`); }
      const w = items.map((it) => (it.x != null ? 0 : it.at == null ? 1 : prog(t, it.at - 0.15, 0.6)));
      const k = w.reduce((a, b) => a + b, 0);
      let cum = 0;
      draws.forEach((d, i) => {
        if (items[i].x != null) return d(t, ...pos[i]);
        const x = 960 + step * (cum + 0.5 - k / 2);
        cum += w[i];
        d(t, x, pos[i][1], pos[i][2]);
      });
    };
  }

  // =====================================================================================================
  // citation : carte de papier avec la source (autorité) et un court extrait ; l'image d'une phrase « Selon X, … »
  //   source, quote (≤ 90 car.), sub (date, page), icon (facultatif), at
  // =====================================================================================================
  function citation(g, sh) {
    const p = P();
    paper(g, { seed: 5 });
    const card = grp(g);
    cut(card, "rect", { x: -620, y: -230, width: 1240, height: 460, rx: 18, fill: p.snow }, { d: 14 });
    S("rect", { x: -620, y: -230, width: 18, height: 460, rx: 9, fill: p.danger }, card);
    text(card, -560, -150, "« ", 120, p.danger, { anchor: "start", w: 900 });
    const words = (sh.quote || "").split(" "), lines = [];
    let cur = "";
    for (const w of words) { if ((cur + " " + w).trim().length > 34) { lines.push(cur.trim()); cur = w; } else cur += " " + w; }
    if (cur.trim()) lines.push(cur.trim());
    const tl = lines.map((l, i) => text(card, -470, -120 + i * 78, l + (i === lines.length - 1 ? " »" : ""), 60, p.ink, { anchor: "start", w: 700 }));
    const src = text(card, -470, 170, (sh.source || "").toUpperCase(), 34, p.danger, { anchor: "start", w: 900, ls: 3 });
    const sub = sh.sub ? text(card, -470, 210, sh.sub, 26, p.ink2, { anchor: "start", w: 600 }) : null;
    const ico = sh.icon ? grp(g) : null;
    if (ico) ICON[sh.icon](ico, p);
    return (t) => {
      const u = pop(t, sh.at, 0.6);
      place(card, 900, 560 + (1 - clamp(u)) * 60, 0.92 + 0.08 * clamp(u), -1.2 + Math.sin(t * 0.5) * 0.4);
      card.setAttribute("opacity", prog(t, sh.at, 0.3));
      tl.forEach((e, i) => e.setAttribute("opacity", prog(t, sh.at + 0.25 + i * 0.18, 0.35)));
      src.setAttribute("opacity", prog(t, sh.at + 0.5, 0.4));
      if (sub) sub.setAttribute("opacity", prog(t, sh.at + 0.6, 0.4) * 0.9);
      if (ico) { const v = pop(t, sh.at + 0.4, 0.5); place(ico, 1560, 260 + Math.sin(t * 1.4) * 6, 1.1 * Math.max(0.01, v), 8); }
    };
  }

  // =====================================================================================================
  // chiffre : grand nombre posé (« 3/4 », « ×200 », « 100 », « 25 % »), avec visuel : disque rempli (pie),
  //   rangée de personnes dont k s'allument (people: [k, n]), jauge (bar: fraction), étiquette sous le chiffre
  // =====================================================================================================
  function chiffre(g, sh) {
    const p = P();
    paper(g, { seed: 13 });
    const side = sh.pie != null || sh.people, len = (sh.value || "").length;
    const big = text(g, side ? 560 : 960, 600, sh.value || "", sh.size || Math.min(260, Math.round((side ? 1500 : 2600) / Math.max(3, len))), p[sh.color || "danger"] || p.danger, { w: 900, ls: -6 });
    // étiquette longue à côté d'un disque : taille réduite pour rester dans la zone sûre (largeur ≤ 880 px)
    const lab = sh.label ? text(g, side ? 560 : 960, 720, sh.label, side ? Math.min(52, Math.round(1500 / Math.max(1, sh.label.length))) : 52, p.ink, { w: 800 }) : null;
    let pie = null, ppl = [], bar = null;
    if (sh.pie != null) {
      pie = grp(g, { transform: "translate(1340 520)" });
      cut(pie, "circle", { r: 230, fill: p.paper }, { d: 12 });
      pie.arc = S("path", { fill: p.danger }, pie);
      S("circle", { r: 230, fill: "none", stroke: p.ink, "stroke-width": 8 }, pie);
    }
    if (sh.people) {
      const [k, n] = sh.people, gp = grp(g);
      for (let i = 0; i < n; i++) {
        const x = 1180 + (i % 5) * 120 - (n < 5 ? (5 - n) * 60 : 0) + (n < 5 ? 60 : 0), y = 420 + Math.floor(i / 5) * 230;
        const e = grp(gp); ICON.personne(e, p); place(e, x, y, 0.9);
        ppl.push({ e, on: i < k, x, y });
      }
    }
    if (sh.bar != null) {
      bar = grp(g, { transform: "translate(460 820)" });
      cut(bar, "rect", { x: 0, y: 0, width: 1000, height: 60, rx: 30, fill: p.paper2 });
      bar.fill = S("rect", { x: 0, y: 0, width: 0, height: 60, rx: 30, fill: p.danger }, bar);
    }
    const a0 = sh.at;
    return (t) => {
      const u = pop(t, a0, 0.6);
      big.setAttribute("opacity", prog(t, a0, 0.25));
      big.setAttribute("transform", `translate(${big.getAttribute("x")} 600) scale(${Math.max(0.01, u)}) translate(${-big.getAttribute("x")} -600)`);
      if (lab) lab.setAttribute("opacity", prog(t, a0 + 0.4, 0.4));
      if (pie) {
        const f = clamp(sh.pie) * prog(t, sh.fill_at ?? a0 + 0.3, 1.2, ease.io), ang = f * Math.PI * 2 - 1e-4;
        const x = 230 * Math.sin(ang), y = -230 * Math.cos(ang);
        pie.arc.setAttribute("d", f <= 0 ? "" : `M0 0 L0 -230 A230 230 0 ${ang > Math.PI ? 1 : 0} 1 ${x} ${y}Z`);
        pie.setAttribute("opacity", prog(t, a0, 0.3));
      }
      ppl.forEach((q, i) => {
        const v = prog(t, a0 + 0.1 * i, 0.3);
        q.e.setAttribute("opacity", v * (q.on && t > (sh.light_at ?? a0 + 0.8) ? 1 : 0.28));
        if (q.on) q.e.querySelectorAll("circle,path").forEach((x) => { if (x.getAttribute("opacity") !== "0.22") x.setAttribute("fill", t > (sh.light_at ?? a0 + 0.8) ? p.danger : p.ink); });
      });
      if (bar) { bar.fill.setAttribute("width", 1000 * clamp(sh.bar) * prog(t, sh.fill_at ?? a0 + 0.3, 1.2, ease.io)); bar.setAttribute("opacity", prog(t, a0, 0.3)); }
    };
  }

  // =====================================================================================================
  // maison : LA maison du fil rouge, en coupe (salon + cuisine), nuit d'hiver ou jour
  //   night (true), tape_at (heure où le ruban bouche la grille ; avant : grille ouverte), untape_at, gas [{at, v}]
  //   (nappe de monoxyde révélée, 0-1), sick_at (têtes qui tombent), lights_off_at, window_open_at, out_at (famille
  //   dehors dans la neige), boiler [{at, v}] (0 = flamme bleue vive, 1 = flamme jaune basse), refoule_at (fumées qui
  //   redescendent par le conduit), storm_at (vent, neige penchée), power_cut_at (noir), label {text, at, x, y}
  // =====================================================================================================
  function maison(g, sh) {
    const p = P(), night = sh.night !== false;
    const sky = night ? "#2B3A4A" : "#9CC3D9";
    S("rect", { x: -1200, y: -900, width: 4320, height: 2880, fill: sky }, g);
    paper(grp(g, { opacity: 0.35 }), { seed: 3, fill: "none" });
    const r = HF.rng(21);
    const moon = night ? grp(g) : null;
    if (moon) { S("circle", { cx: 1660, cy: 170, r: 62, fill: "#F3EADB" }, moon); S("circle", { cx: 1690, cy: 150, r: 58, fill: sky }, moon); }
    const stars = [];
    if (night) for (let i = 0; i < 40; i++) stars.push(S("circle", { cx: r() * 1920, cy: r() * 300, r: 1.5 + r() * 2, fill: "#F3EADB", opacity: 0.5 }, g));
    // sol de neige
    cut(g, "path", { d: "M-600 880 Q480 850 960 872 T2520 860 V1600 H-600Z", fill: p.snow }, { d: 0 });
    // maison
    const H = grp(g);
    cut(H, "rect", { x: 400, y: 300, width: 1100, height: 580, fill: p.wall }, { d: 14 });
    cut(H, "path", { d: "M360 310 L950 60 L1540 310 Z", fill: p.wood }, { d: 10 });
    S("path", { d: "M372 300 L950 56 L1528 300 L1500 296 L950 86 L400 296Z", fill: p.snow }, H);
    cut(H, "rect", { x: 1210, y: 120, width: 70, height: 150, fill: p.wall2 });
    const salon = S("rect", { x: 430, y: 340, width: 640, height: 510, fill: p.paper }, H);
    const cuisine = S("rect", { x: 1090, y: 340, width: 380, height: 510, fill: p.paper2 }, H);
    S("rect", { x: 430, y: 850, width: 1040, height: 30, fill: p.wood2 }, H);
    // lueurs (télé froide, lampe chaude)
    const defs = S("defs", {}, g);
    const rad = (c, o) => { const id = `frg${++gid}`, rg = S("radialGradient", { id }, defs); S("stop", { offset: 0, "stop-color": c, "stop-opacity": o }, rg); S("stop", { offset: 1, "stop-color": c, "stop-opacity": 0 }, rg); return `url(#${id})`; };
    const tvGlow = S("ellipse", { cx: 560, cy: 640, rx: 260, ry: 220, fill: rad(p.cold, 0.35) }, H);
    const lampGlow = S("ellipse", { cx: 1030, cy: 560, rx: 210, ry: 210, fill: rad(p.warm, 0.5) }, H);
    // fenêtre du salon (buée) et fenêtre de la cuisine
    const winL = grp(H); cut(winL, "rect", { x: 760, y: 420, width: 190, height: 170, rx: 6, fill: sky }); S("path", { d: "M855 420 V590 M760 505 H950", stroke: p.wood, "stroke-width": 8 }, winL);
    const winOpen = grp(H, { opacity: 0 }); S("path", { d: "M760 420 L700 440 V610 L760 590Z M950 420 L1010 440 V610 L950 590Z", fill: p.cold, opacity: 0.55 }, winOpen);
    const winK = grp(H); cut(winK, "rect", { x: 1120, y: 470, width: 130, height: 120, rx: 4, fill: sky }); S("path", { d: "M1185 470 V590", stroke: p.wood, "stroke-width": 7 }, winK);
    // grille d'aération au-dessus de la fenêtre de la cuisine
    const grille = grp(H);
    cut(grille, "rect", { x: 1145, y: 400, width: 80, height: 40, rx: 4, fill: p.paper }); for (let i = 0; i < 5; i++) S("rect", { x: 1152 + i * 14, y: 406, width: 8, height: 28, rx: 3, fill: p.ink2 }, grille);
    const tape = grp(H); S("rect", { x: 1132, y: 396, width: 106, height: 22, fill: "#D9C27A", transform: "rotate(-6 1185 407)" }, tape); S("rect", { x: 1132, y: 418, width: 106, height: 22, fill: "#D9C27A", transform: "rotate(5 1185 429)" }, tape);
    // air froid qui entre par la grille (quand elle est ouverte)
    const airIn = [...Array(3)].map((_, i) => S("path", { d: "", stroke: p.cold, "stroke-width": 7, fill: "none", "stroke-linecap": "round", opacity: 0 }, H));
    // lampe, télé, canapé
    S("path", { d: "M1040 760 V600", stroke: p.ink2, "stroke-width": 7 }, H); const shade = S("path", { d: "M1005 600 H1075 L1060 560 H1020Z", fill: p.warm }, H);
    cut(H, "rect", { x: 470, y: 600, width: 170, height: 110, rx: 8, fill: p.ink }); const screen = S("rect", { x: 482, y: 612, width: 146, height: 86, rx: 4, fill: p.cold, opacity: 0.6 }, H); S("rect", { x: 530, y: 710, width: 50, height: 50, fill: p.wall2 }, H);
    cut(H, "path", { d: "M690 720 h300 a20 20 0 0 1 20 20 v90 h-340 v-90 a20 20 0 0 1 20 -20z", fill: p.sofa });
    S("rect", { x: 670, y: 780, width: 360, height: 60, rx: 14, fill: p.sofa2 }, H);
    // famille : 3 personnes (tête + corps) qui peuvent s'affaisser ; puis dehors
    const fam = [[760, 790, 1.0], [860, 792, 0.95], [950, 800, 0.72]].map(([x, y, s], i) => {
      const e = grp(H), head = grp(e);
      cut(e, "path", { d: `M-34 0 Q-38 -95 0 -105 Q38 -95 34 0Z`, fill: p.ink });
      cut(head, "circle", { cx: 0, cy: -135, r: 30, fill: p.ink });
      e.appendChild(head);
      return { e, head, x, y, s, i };
    });
    const hand = S("path", { d: "M730 712 q-10 -40 14 -66", stroke: p.ink, "stroke-width": 14, "stroke-linecap": "round", fill: "none", opacity: 0 }, H);
    const dog = grp(H); ICON.chien(dog, p); place(dog, 575, 820, 0.75);
    // chaudière + conduit
    S("path", { d: "M1360 430 V360 H1245 V140", stroke: p.ink2, "stroke-width": 14, fill: "none", "stroke-linejoin": "round" }, H);
    cut(H, "rect", { x: 1300, y: 430, width: 120, height: 180, rx: 10, fill: p.ink });
    S("circle", { cx: 1360, cy: 560, r: 24, fill: p.night2 }, H);
    const flame = S("path", { d: "", fill: p.cold }, H);
    S("path", { d: "M1335 610 v40 M1385 610 v40", stroke: p.ink2, "stroke-width": 7 }, H);
    // fumées : sortent du toit (normal) ou redescendent par le conduit (refoulement)
    const smoke = [...Array(6)].map(() => S("circle", { r: 0, fill: p.mist, opacity: 0 }, g));
    // nappe de monoxyde : particules rouges qui emplissent la maison
    const rr = HF.rng(9), gas = [...Array(90)].map(() => ({ e: S("circle", { r: 2 + rr() * 5, fill: p.gas, opacity: 0 }, H), x: 450 + rr() * 1000, y: 360 + rr() * 470, ph: rr() * 6, k: rr() }));
    // nuit noire (coupure de courant) : voile sur les pièces
    const dark = S("rect", { x: 430, y: 340, width: 1040, height: 510, fill: "#0E1621", opacity: 0 }, H);
    // famille dehors, dans la neige (out_at)
    const outside = grp(g, { opacity: 0 });
    for (const [x, s] of [[230, 1], [300, 0.95], [362, 0.7]]) { cut(outside, "circle", { cx: x, cy: 760 - 140 * s, r: 30 * s, fill: p.ink }); cut(outside, "path", { d: `M${x - 34 * s} 880 Q${x - 38 * s} ${880 - 95 * s} ${x} ${880 - 105 * s} Q${x + 38 * s} ${880 - 95 * s} ${x + 34 * s} 880Z`, fill: p.ink }); }
    S("path", { d: "M180 700 q120 -40 230 10 l-10 90 q-110 -30 -210 0z", fill: p.danger, opacity: 0.9 }, outside);
    // flocons
    const flakes = [...Array(70)].map((_, i) => ({ e: S("circle", { r: 2 + hash(i) * 3.5, fill: p.snow, opacity: 0.85 }, g), x: hash(i + 1) * 2100 - 90, y0: hash(i + 2) * 1080, v: 30 + hash(i + 3) * 50 }));
    // étiquette lisible au téléphone (≥ 44 px natifs) sur un liseré papier, au-dessus des particules de gaz
    const label = sh.label ? text(g, sh.label.x ?? 1185, sh.label.y ?? 370, sh.label.text, sh.label.size ?? 48, p.danger, { w: 900, ls: 2 }) : null;
    if (label) { label.setAttribute("stroke", p.bg); label.setAttribute("stroke-width", 12); label.setAttribute("paint-order", "stroke"); label.setAttribute("stroke-linejoin", "round"); }
    return (t) => {
      const storm = sh.storm_at != null ? prog(t, sh.storm_at, 1.5) : 0;
      // neige
      flakes.forEach((f, i) => {
        const y = (f.y0 + (t * f.v * (1 + storm * 1.5))) % 1100 - 20, x = f.x + Math.sin(t * 0.8 + i) * 14 - storm * ((t * 220 + i * 37) % 300);
        f.e.setAttribute("cx", x); f.e.setAttribute("cy", y);
      });
      // ruban sur la grille
      const taped = sh.tape_at != null && t >= sh.tape_at && (sh.untape_at == null || t < sh.untape_at);
      const tu = sh.tape_at != null ? (t < sh.tape_at ? 0 : sh.untape_at != null && t >= sh.untape_at ? 1 - prog(t, sh.untape_at, 0.4) : prog(t, sh.tape_at, 0.5)) : (sh.taped ? 1 : 0);
      tape.setAttribute("opacity", tu); tape.setAttribute("transform", `translate(${(1 - tu) * -60} 0)`);
      const airOn = tu < 0.5 && !(sh.taped && sh.tape_at == null);
      airIn.forEach((a, i) => { const ph = (t * 0.7 + i / 3) % 1; a.setAttribute("d", `M${1185 - 10} ${410 + i * 8} q${-40 * ph} ${30 * ph} ${-90 * ph} ${50 * ph}`); a.setAttribute("opacity", airOn ? 0.7 * Math.sin(Math.PI * ph) : 0); });
      // chaudière
      const bad = clamp(kv(sh.boiler, t, sh.taped ? 0.6 : 0));
      const fh = lerp(34, 16, bad) * (1 + 0.12 * Math.sin(t * 13) + 0.06 * Math.sin(t * 29));
      flame.setAttribute("d", `M1360 576 q${-14 + bad * 4} -12 0 ${-fh} q${14 - bad * 4} ${fh - 12} 0 ${fh}z`);
      flame.setAttribute("fill", mix(p.cold, p.warm, bad));
      // fumées : montent du toit ; refoulement : descendent dans la cuisine
      const ref = sh.refoule_at != null ? prog(t, sh.refoule_at, 1.2) : 0;
      smoke.forEach((s, i) => {
        const ph = (t * 0.35 + i / smoke.length) % 1;
        const up = { x: 1245 + Math.sin(ph * 6 + i) * 20 + ph * 60 * (1 - storm) - storm * ph * 160, y: 120 - ph * 220 };
        const dn = { x: 1245 + Math.sin(ph * 5 + i) * 10, y: 140 + ph * 330 };
        s.setAttribute("cx", lerp(up.x, dn.x, ref)); s.setAttribute("cy", lerp(up.y, dn.y, ref));
        s.setAttribute("r", 14 + ph * 26); s.setAttribute("opacity", 0.55 * Math.sin(Math.PI * ph) * (night ? 0.7 : 1));
      });
      // nappe
      const gv = clamp(kv(sh.gas, t, 0));
      gas.forEach((q, i) => {
        q.e.setAttribute("cx", q.x + Math.sin(t * 0.6 + q.ph) * 18); q.e.setAttribute("cy", q.y + Math.cos(t * 0.5 + q.ph) * 12);
        q.e.setAttribute("opacity", q.k < gv ? 0.25 + 0.4 * Math.sin(t + q.ph) ** 2 : 0);
      });
      // famille
      const sick = sh.sick_at != null ? prog(t, sh.sick_at, 1.6, ease.io) : sh.sick ? 1 : 0;
      fam.forEach((f) => {
        const dx = [-14, 12, -8][f.i] * sick, dy = 8 * sick;
        f.head.setAttribute("transform", `translate(${dx} ${dy}) rotate(${[-10, 9, -7][f.i] * sick} 0 -135)`);
        place(f.e, f.x, f.y + 4 * sick + Math.sin(t * 0.9 + f.i) * 1.5, f.s);
      });
      hand.setAttribute("opacity", sick > 0.5 ? 1 : 0);
      const out = sh.out_at != null ? prog(t, sh.out_at, 0.8) : 0;
      fam.forEach((f) => f.e.setAttribute("opacity", 1 - out));
      hand.setAttribute("opacity", sick > 0.5 && out < 0.5 ? 1 : 0);
      outside.setAttribute("opacity", out);
      // lumières, télé, coupure
      const cut_ = sh.power_cut_at != null ? (t >= sh.power_cut_at ? 1 : 0) : 0;
      const off = sh.lights_off_at != null ? prog(t, sh.lights_off_at, 0.6) : 0;
      dark.setAttribute("opacity", Math.max(cut_ * 0.72, off * 0.6));
      screen.setAttribute("opacity", cut_ ? 0.1 : 0.45 + 0.2 * Math.sin(t * 7) * Math.sin(t * 3.1));
      tvGlow.setAttribute("opacity", cut_ ? 0 : 1); lampGlow.setAttribute("opacity", cut_ || off ? 0.1 : 1);
      shade.setAttribute("fill", cut_ ? p.ink2 : p.warm);
      winOpen.setAttribute("opacity", sh.window_open_at != null ? prog(t, sh.window_open_at, 0.5) : 0);
      if (label) label.setAttribute("opacity", prog(t, sh.label.at ?? sh.at, 0.4));
    };
  }

  // =====================================================================================================
  // flamme : bougie sur une table d'atelier ; l'air entre (flèches bleues) ; un verre descend (glass_at) ;
  //   la flamme passe de bleue/haute à jaune/basse ; molécules qui sortent : co2 (C + 2 O) puis co (C + 1 O)
  //   glass_at, out_at (extinction), mode_co_at (les molécules qui sortent deviennent CO), labels
  // =====================================================================================================
  function molecule(parent, kind, p) {
    const e = grp(parent);
    const C = (x) => { cut(e, "circle", { cx: x, cy: 0, r: 30, fill: p.c }, { d: 4 }); text(e, x, 11, "C", 30, p.snow, { w: 900 }); };
    const O = (x) => { cut(e, "circle", { cx: x, cy: 0, r: 24, fill: p.o2 }, { d: 4 }); text(e, x, 9, "O", 24, p.snow, { w: 900 }); };
    if (kind === "co2") { O(-46); C(0); O(46); }
    else if (kind === "co") { C(-18); O(30); }
    else if (kind === "o2") { O(-20); O(20); }
    else C(0);
    return e;
  }
  function flamme(g, sh) {
    const p = P();
    paper(g, { seed: 19 });
    S("rect", { x: -400, y: 820, width: 2720, height: 400, fill: p.wood2 }, g);
    S("rect", { x: -400, y: 820, width: 2720, height: 18, fill: p.wood }, g);
    const lamp = S("ellipse", { cx: 960, cy: 520, rx: 520, ry: 420, fill: p.warm, opacity: 0.18 }, g);
    const candle = grp(g);
    cut(candle, "rect", { x: 900, y: 600, width: 120, height: 230, rx: 14, fill: p.snow }, { d: 10 });
    S("path", { d: "M960 600 v-26", stroke: p.ink, "stroke-width": 8 }, candle);
    const fl = S("path", { d: "", fill: p.cold }, g), fl2 = S("path", { d: "", fill: p.snow, opacity: 0.8 }, g);
    const airs = [...Array(4)].map(() => S("path", { d: "", stroke: p.o2, "stroke-width": 10, fill: "none", "stroke-linecap": "round", "marker-end": "" }, g));
    const glass = grp(g, { opacity: 0 });
    S("path", { d: "M800 260 h320 v560 h-320z", fill: p.cold, opacity: 0.16 }, glass);
    S("path", { d: "M800 260 v560 M1120 260 v560 M800 260 h320", stroke: p.cold2, "stroke-width": 10, fill: "none", opacity: 0.6 }, glass);
    S("path", { d: "M830 300 v460", stroke: p.snow, "stroke-width": 12, opacity: 0.5, "stroke-linecap": "round" }, glass);
    const mols = [...Array(5)].map((_, i) => ({ co2: molecule(g, "co2", p), co: molecule(g, "co", p), i }));
    const o2s = [...Array(4)].map(() => molecule(g, "o2", p));
    const labs = (sh.labels || []).map((l) => ({ ...l, e: text(g, l.x ?? 1500, l.y ?? 300, l.text, l.size ?? 48, p[l.color || "ink"], { w: 900 }) }));
    const smoke = [...Array(5)].map(() => S("circle", { r: 0, fill: p.mist, opacity: 0 }, g));
    return (t) => {
      const gl = sh.glass_at != null ? prog(t, sh.glass_at, 1.4, ease.io) : 0;
      glass.setAttribute("opacity", gl > 0 ? 1 : 0);
      glass.setAttribute("transform", `translate(0 ${(1 - gl) * -700})`);
      const starve = sh.glass_at != null ? clamp((t - sh.glass_at - 1.4) / (sh.starve ?? 4)) : clamp(kv(sh.air, t, 0));
      const dead = sh.out_at != null ? prog(t, sh.out_at, 0.6) : 0;
      const h = lerp(150, 60, starve) * (1 - dead) * (1 + 0.08 * Math.sin(t * 11) + 0.05 * Math.sin(t * 23));
      const w = lerp(34, 46, starve);
      fl.setAttribute("d", h < 2 ? "" : `M960 572 q${-w} -${h * 0.25} 0 -${h} q${w} ${h * 0.75} 0 ${h}z`);
      fl.setAttribute("fill", mix(p.cold, p.warm, starve));
      fl2.setAttribute("d", h < 2 ? "" : `M960 568 q${-w * 0.4} -${h * 0.15} 0 -${h * 0.45} q${w * 0.4} ${h * 0.3} 0 ${h * 0.45}z`);
      lamp.setAttribute("opacity", 0.18 * (1 - dead) * (1 - starve * 0.6));
      // air qui entre
      airs.forEach((a, i) => {
        const s = i < 2 ? -1 : 1, ph = (t * 0.6 + i * 0.37) % 1, k = (1 - gl) * (sh.show_air === false ? 0 : 1);
        const x0 = 960 + s * (420 - ph * 330), y0 = 640 + (i % 2) * 120 - ph * 60;
        a.setAttribute("d", `M${x0} ${y0} l${-s * 60} -14`);
        a.setAttribute("opacity", k * Math.sin(Math.PI * ph));
      });
      o2s.forEach((m, i) => {
        const s = i < 2 ? -1 : 1, ph = (t * 0.45 + i * 0.29) % 1, k = (1 - gl) * (sh.show_o2 ? 1 : 0);
        place(m, 960 + s * (520 - ph * 470), 560 + (i % 2) * 140 - ph * 70, 1);
        m.setAttribute("opacity", k * Math.sin(Math.PI * ph));
      });
      // molécules qui sortent
      const coMode = sh.mode_co_at != null ? t >= sh.mode_co_at : starve > 0.5;
      mols.forEach((m) => {
        const ph = (t * 0.32 + m.i / 5) % 1, x = 960 + Math.sin(ph * 7 + m.i) * 70 + (m.i - 2) * 30 * ph, y = 440 - ph * 380 + (gl > 0.9 ? Math.min(0, -ph * 380 + 200) * -1 * 0 : 0);
        const show = (sh.show_out ?? true) && h > 2 ? Math.sin(Math.PI * ph) : 0;
        place(m.co2, x, y, 0.95); place(m.co, x, y, 0.95, Math.sin(t + m.i) * 10);
        m.co2.setAttribute("opacity", coMode ? 0 : show);
        m.co.setAttribute("opacity", coMode ? show : 0);
      });
      smoke.forEach((s, i) => { const ph = (t * 0.4 + i / 5) % 1; s.setAttribute("cx", 960 + Math.sin(ph * 6 + i) * 30); s.setAttribute("cy", 560 - ph * 300); s.setAttribute("r", 10 + ph * 30); s.setAttribute("opacity", dead > 0.5 ? 0.45 * Math.sin(Math.PI * ph) : starve * 0.25 * Math.sin(Math.PI * ph)); });
      labs.forEach((l) => l.e.setAttribute("opacity", prog(t, l.at, 0.4) * (l.out != null ? 1 - prog(t, l.out, 0.3) : 1)));
    };
  }

  // =====================================================================================================
  // molecules : C + O + O qui s'assemblent (co2) ou C + O (co) ; « mono-oxyde » écrit et découpé ; balance air / CO
  //   mode "co2" | "co" | "nom" | "balance" ; at, split_at
  // =====================================================================================================
  function molecules(g, sh) {
    const p = P();
    paper(g, { seed: 23 });
    const mode = sh.mode || "co2", a0 = sh.at;
    const parts = [];
    let word = null, bal = null;
    if (mode === "co2" || mode === "co") {
      const C = grp(g), O1 = grp(g), O2 = grp(g);
      cut(C, "circle", { r: 110, fill: p.c }, { d: 12 }); text(C, 0, 36, "C", 110, p.snow, { w: 900 });
      for (const O of [O1, O2]) { cut(O, "circle", { r: 90, fill: p.o2 }, { d: 12 }); text(O, 0, 30, "O", 90, p.snow, { w: 900 }); }
      parts.push(C, O1, O2);
      word = text(g, 960, 840, mode === "co2" ? (sh.title || "DIOXYDE DE CARBONE") : (sh.title || "MONOXYDE DE CARBONE"), 64, mode === "co2" ? p.ink : p.danger, { w: 900, ls: 4 });
    }
    if (mode === "nom") {
      word = grp(g);
      const mono = text(word, -40, 0, "MONO", 170, p.danger, { anchor: "end", w: 900, ls: -2 });
      const ox = text(word, -10, 0, "XYDE", 170, p.ink, { anchor: "start", w: 900, ls: -2 });
      const o = text(word, -40, 0, "O", 170, p.o2, { anchor: "start", w: 900 });
      word.parts = [mono, ox, o];
      word.sub1 = text(g, 600, 760, "un seul", 54, p.danger, { w: 800 });
      word.sub2 = text(g, 1300, 760, "oxygène", 54, p.o2, { w: 800 });
    }
    if (mode === "balance") {
      bal = grp(g);
      S("path", { d: "M960 860 L900 940 H1020Z", fill: p.ink }, bal);
      S("rect", { x: 954, y: 420, width: 12, height: 440, fill: p.ink }, bal);
      bal.beam = grp(bal);
      S("rect", { x: 560, y: 410, width: 800, height: 16, rx: 8, fill: p.ink }, bal.beam);
      for (const [x, k, lab] of [[600, "air", "AIR"], [1320, "co", "MONOXYDE"]]) {
        S("path", { d: `M${x} 426 L${x - 90} 600 M${x} 426 L${x + 90} 600`, stroke: p.ink2, "stroke-width": 5 }, bal.beam);
        cut(bal.beam, "path", { d: `M${x - 120} 600 h240 q-20 50 -120 50 q-100 0 -120 -50z`, fill: p.paper2 });
        const m = k === "co" ? molecule(bal.beam, "co", p) : molecule(bal.beam, "o2", p); place(m, x, 560, 1.4);
        text(bal.beam, x, 720, lab, 44, k === "co" ? p.danger : p.o2, { w: 900, ls: 3 });
      }
    }
    return (t) => {
      if (parts.length) {
        const join = prog(t, sh.join_at ?? a0 + 0.6, 0.8, ease.back), co = mode === "co";
        const pos = co ? [[880, 500], [1060, 500], [1500, 300]] : [[960, 500], [790, 500], [1130, 500]];
        const from = [[960, 500], [450, 300], [1470, 700]];
        parts.forEach((e, i) => {
          const [fx, fy] = from[i], [tx, ty] = pos[i];
          const u = i === 0 ? 1 : join;
          place(e, lerp(fx, tx, u), lerp(fy, ty, u) + Math.sin(t * 1.5 + i) * 6, i === 0 ? pop(t, a0, 0.5) : 1);
          e.setAttribute("opacity", i === 2 && co ? (t < (sh.join_at ?? a0 + 0.6) ? 1 : 0.18) : prog(t, a0 + (i ? 0.2 : 0), 0.3));
        });
        word.setAttribute("opacity", prog(t, sh.label_at ?? a0 + 1.2, 0.4));
      }
      if (mode === "nom") {
        const sp = prog(t, sh.split_at ?? a0 + 1, 0.6, ease.back);
        word.setAttribute("transform", `translate(960 ${560 - sp * 40})`);
        word.parts[0].setAttribute("transform", `translate(${-sp * 80} 0)`);
        word.parts[1].setAttribute("transform", `translate(${sp * 80 + 100} 0)`);
        word.parts[2].setAttribute("transform", `translate(${sp * 80} 0)`);
        word.setAttribute("opacity", prog(t, a0, 0.3));
        word.sub1.setAttribute("opacity", prog(t, (sh.split_at ?? a0 + 1) + 0.3, 0.3));
        word.sub2.setAttribute("opacity", prog(t, (sh.split_at ?? a0 + 1) + 0.6, 0.3));
      }
      if (bal) {
        const sw = Math.sin(t * 1.3) * 3 * Math.exp(-(t - a0) * 0.4);
        bal.beam.setAttribute("transform", `rotate(${sw} 960 418)`);
        bal.setAttribute("opacity", prog(t, a0, 0.4));
      }
    };
  }

  // =====================================================================================================
  // sang : vaisseau en coupe, globules rouges en navettes (4 sièges) ; l'oxygène (bleu) monte aux poumons et
  //   descend aux organes ; co_at : des molécules grises s'assoient, ceinture bouclée, l'oxygène reste à quai ;
  //   pale_at : le cerveau (à droite) pâlit ; zoom_cell (cellule et ses usines qui ralentissent) via pictos
  // =====================================================================================================
  function sang(g, sh) {
    const p = P();
    g = grp(g, { transform: "translate(960 540) scale(0.88) translate(-960 -540)" });   // zone sûre 16:9 (qa 5.4, 4/11)
    S("rect", { x: -1200, y: -900, width: 4320, height: 2880, fill: "#E8C9BE" }, g);
    paper(grp(g, { opacity: 0.5 }), { seed: 29, fill: "none" });
    // poumons à gauche, cerveau à droite
    const lung = grp(g); ICON.poumons(lung, p); place(lung, 180, 300, 1.6);
    const brain = grp(g); ICON.cerveau(brain, p); place(brain, 1740, 300, 1.4);
    text(g, 180, 520, "POUMONS", 34, p.ink, { w: 900, ls: 3 }); text(g, 1740, 520, "ORGANES", 34, p.ink, { w: 900, ls: 3 });
    // vaisseau
    cut(g, "path", { d: "M-100 640 H2020 V900 H-100Z", fill: "#B5453C" }, { d: 12 });
    S("path", { d: "M-100 640 H2020", stroke: "#8E2F28", "stroke-width": 16 }, g);
    S("path", { d: "M-100 900 H2020", stroke: "#8E2F28", "stroke-width": 16 }, g);
    S("path", { d: "M180 520 V640 M1740 520 V640", stroke: "#8E2F28", "stroke-width": 26 }, g);
    const N = 6, cells = [...Array(N)].map((_, i) => {
      const e = grp(g);
      cut(e, "ellipse", { rx: 130, ry: 70, fill: p.danger }, { d: 6 });
      S("ellipse", { rx: 80, ry: 36, fill: p.danger2, opacity: 0.6 }, e);
      const seats = [-60, -20, 20, 60].map((x) => { const st = grp(e); S("rect", { x: x - 16, y: -26, width: 32, height: 34, rx: 8, fill: p.danger2 }, st); return { st, x, o2: S("circle", { cx: x, cy: -30, r: 17, fill: p.o2 }, e), co: S("circle", { cx: x, cy: -30, r: 17, fill: p.co }, e), belt: S("path", { d: `M${x - 18} -18 h36`, stroke: p.warm, "stroke-width": 6, opacity: 0 }, e) }; });
      return { e, seats, i };
    });
    const waiting = [...Array(5)].map(() => S("circle", { r: 16, fill: p.o2, opacity: 0 }, g));
    return (t) => {
      const co = sh.co_at != null ? prog(t, sh.co_at, 1.2) : sh.co ? 1 : 0;
      const speed = 160;
      cells.forEach((c) => {
        const L = 2400, x = ((t * speed + c.i * (L / N)) % L) - 240, y = 770 + Math.sin(t * 2 + c.i) * 10;
        place(c.e, x, y, 1, Math.sin(t * 1.3 + c.i) * 4);
        // charge : entre x 100 et 300 on embarque ; entre 1640 et 1840 on dépose
        c.seats.forEach((s, k) => {
          const isCO = co > 0 && hash(c.i * 7 + k) < co * 0.85;
          const loaded = x > 260 && x < 1700;
          s.o2.setAttribute("opacity", !isCO && loaded ? 1 : 0);
          s.co.setAttribute("opacity", isCO ? 1 : 0);
          s.belt.setAttribute("opacity", isCO && co > 0.6 ? 1 : 0);
          s.o2.setAttribute("cy", loaded ? -30 : -30 - clamp((x < 260 ? 260 - x : x - 1700) / 120) * 40);
        });
      });
      waiting.forEach((w, i) => { w.setAttribute("cx", 120 + i * 40); w.setAttribute("cy", 600 - Math.abs(Math.sin(t * 2 + i)) * 12); w.setAttribute("opacity", co > 0.5 ? 1 : 0); });
      const pale = sh.pale_at != null ? prog(t, sh.pale_at, 1.5) : co * 0.7;
      brain.querySelectorAll("path").forEach((e, k) => { if (!k || e.getAttribute("opacity") === "0.22") return; });
      brain.setAttribute("opacity", 1 - pale * 0.55);
      place(brain, 1740, 300, 1.4 * (1 + 0.02 * Math.sin(t * 2)));
      place(lung, 180, 300, 1.6 * (1 + 0.05 * Math.sin(t * 1.7)));
    };
  }

  // =====================================================================================================
  // gaz : la rue en coupe, le tuyau de gaz sous le trottoir ; une goutte d'odorisant tombe (drop_at) ; fuite
  //   (leak_at) : nuage vert-jaune qui monte vers un nez (réaction : grimace) ; burn_at : au bout, la flamme, et
  //   l'odeur s'efface pendant que des molécules grises (CO) sortent sans odeur
  // =====================================================================================================
  function gaz(g, sh) {
    const p = P();
    paper(g, { seed: 31, fill: "#9CC3D9" });
    cut(g, "rect", { x: -400, y: 480, width: 2720, height: 900, fill: "#A88F6E" }, { d: 0 });
    S("rect", { x: -400, y: 460, width: 2720, height: 40, fill: p.ink2 }, g);
    for (const x of [200, 640, 1080, 1520]) { const h = grp(g); ICON.maison(h, p); place(h, x, 360, 1.15); }
    const pipe = grp(g);
    cut(pipe, "rect", { x: -100, y: 700, width: 2120, height: 70, fill: "#E3B23C" });
    S("rect", { x: -100, y: 712, width: 2120, height: 12, fill: "#F2D27C" }, pipe);
    const drop = S("path", { d: "", fill: "#8DA05A" }, g);
    const tank = grp(g); ICON.flacon(tank, p); place(tank, 300, 590, 0.8);
    const odor = [...Array(14)].map(() => S("circle", { r: 9, fill: "#8DA05A", opacity: 0 }, g));
    const cloud = [...Array(10)].map(() => S("circle", { r: 0, fill: "#B7C46A", opacity: 0 }, g));
    const nose = grp(g); ICON.nez(nose, p);
    const react = text(g, 1560, 240, "!", 120, p.danger, { w: 900 });
    const flame = S("path", { d: "", fill: p.cold }, g);
    const cos = [...Array(5)].map(() => molecule(g, "co", p));
    return (t) => {
      const d = sh.drop_at != null ? clamp((t - sh.drop_at) / 1) : 0;
      drop.setAttribute("d", d > 0 && d < 1 ? `M300 ${640 + d * 70} q-12 18 0 26 q12 -8 0 -26z` : "");
      const mixd = sh.drop_at != null ? prog(t, sh.drop_at + 0.9, 1) : 0;
      odor.forEach((o, i) => { const x = ((t * 140 + i * 160) % 2200) - 100; o.setAttribute("cx", x); o.setAttribute("cy", 735 + Math.sin(t * 3 + i) * 12); o.setAttribute("opacity", mixd * (x > 300 ? 0.9 : 0) * (sh.burn_at != null && t > sh.burn_at && x > 1500 ? 0 : 1)); });
      const lk = sh.leak_at != null ? prog(t, sh.leak_at, 1.6) : 0;
      cloud.forEach((c, i) => { const ph = (t * 0.3 + i / 10) % 1; c.setAttribute("cx", 1100 + Math.sin(ph * 5 + i) * 60 + ph * 300); c.setAttribute("cy", 700 - ph * 420); c.setAttribute("r", 20 + ph * 50); c.setAttribute("opacity", lk * 0.5 * Math.sin(Math.PI * ph)); });
      const nr = sh.leak_at != null && t > sh.leak_at + 1.4 ? 1 : 0;
      place(nose, 1560, 380 + Math.sin(t * 1.2) * 6, 1.2, nr ? Math.sin(t * 18) * 4 : 0);
      nose.setAttribute("opacity", sh.leak_at != null || sh.nose ? 1 : 0);
      react.setAttribute("opacity", nr ? pop(t, sh.leak_at + 1.4, 0.4) : 0);
      const b = sh.burn_at != null ? prog(t, sh.burn_at, 0.6) : 0;
      const fh = 90 * b * (1 + 0.1 * Math.sin(t * 13));
      flame.setAttribute("d", b > 0 ? `M1860 690 q-30 -${fh * 0.3} 0 -${fh} q30 ${fh * 0.7} 0 ${fh}z` : "");
      cos.forEach((m, i) => { const ph = (t * 0.35 + i / 5) % 1; place(m, 1860 + Math.sin(ph * 6 + i) * 40, 600 - ph * 420, 0.9); m.setAttribute("opacity", b * Math.sin(Math.PI * ph)); });
    };
  }

  // =====================================================================================================
  // inversion : une ville, des cheminées ; à gauche du cadre une échelle de températures ; normal : l'air
  //   se refroidit en montant, les fumées montent ; lid_at : une couche d'air chaud se pose (couvercle),
  //   les fumées s'aplatissent puis redescendent vers les maisons
  // =====================================================================================================
  function inversion(g, sh) {
    g = grp(g, { transform: "translate(960 540) scale(0.88) translate(-960 -540)" });   // zone sûre 16:9 (qa 5.4, 4/11)
    const p = P();
    paper(g, { seed: 37, fill: "#BCCFDA" });
    const fog = S("rect", { x: -400, y: 500, width: 2720, height: 400, fill: p.snow, opacity: 0 }, g);
    cut(g, "path", { d: "M-400 860 H2320 V1300 H-400Z", fill: p.snow }, { d: 0 });
    const xs = [420, 720, 1020, 1320, 1620];
    xs.forEach((x, i) => { const h = grp(g); ICON.maison(h, p); place(h, x, 760, 1.05 + (i % 2) * 0.12); cut(g, "rect", { x: x + 30, y: 610 - (i % 2) * 14, width: 34, height: 70, fill: p.wall2 }); });
    const lid = grp(g, { opacity: 0 });
    S("rect", { x: -400, y: 210, width: 2720, height: 120, fill: p.warm, opacity: 0.55 }, lid);
    S("path", { d: "M-400 330 H2320", stroke: p.danger, "stroke-width": 8, "stroke-dasharray": "30 20" }, lid);
    text(lid, 1300, 290, "AIR PLUS CHAUD", 46, p.danger2, { w: 900, ls: 4 });
    // thermomètre d'altitude
    const th = grp(g, { transform: "translate(140 60)" });   // dans la zone sûre même caméra serrée
    cut(th, "rect", { x: 80, y: 120, width: 120, height: 720, rx: 20, fill: p.snow });
    const bars = [0, 1, 2, 3, 4].map((k) => S("rect", { x: 100, y: 150 + k * 136, width: 0, height: 60, rx: 10, fill: p.cold }, th));
    text(th, 140, 110, "ALTITUDE", 26, p.ink, { w: 900, ls: 2 });
    const puffs = xs.map((x, i) => [...Array(6)].map(() => S("circle", { r: 0, fill: p.ink2, opacity: 0 }, g)));
    return (t) => {
      const L = sh.lid_at != null ? prog(t, sh.lid_at, 1.6) : 0;
      lid.setAttribute("opacity", L); lid.setAttribute("transform", `translate(0 ${(1 - L) * -200})`);
      fog.setAttribute("opacity", L * 0.35);
      bars.forEach((b, k) => { const cold = k / 4; const v = lerp(1 - cold * 0.0, 0, 0); const warmTop = L * (k < 2 ? 1 : 0); b.setAttribute("width", 80 * (0.3 + 0.7 * (k / 4)) * (1 - L) + 80 * L * (k < 2 ? 1 : 0.4)); b.setAttribute("fill", warmTop ? p.danger : p.cold); });
      puffs.forEach((arr, i) => arr.forEach((c, j) => {
        const ph = (t * 0.3 + j / 6 + i * 0.13) % 1, x0 = xs[i] + 47, y0 = 600 - (i % 2) * 14;
        const upY = y0 - ph * 520, capY = Math.max(upY, 360) + (ph > 0.55 ? (ph - 0.55) * 500 * L : 0);
        const y = lerp(upY, capY, L), x = x0 + ph * 80 + (L ? Math.sin(ph * 4) * 60 * L : 0);
        c.setAttribute("cx", x); c.setAttribute("cy", y); c.setAttribute("r", 12 + ph * 36);
        c.setAttribute("opacity", 0.45 * Math.sin(Math.PI * ph));
      }));
    };
  }

  // =====================================================================================================
  // carte : la France (silhouette stylisée) et des points ; region "paca" allumée ; dots: n (points qui
  //   apparaissent), deaths: n silhouettes ; belgique: true ajoute la Belgique au nord
  // =====================================================================================================
  const FR_PATH = "M840 140 L960 120 L1050 170 L1170 190 L1260 250 L1240 330 L1290 420 L1250 520 L1310 600 L1320 700 L1250 760 L1160 770 L1080 820 L1000 900 L900 880 L780 860 L700 820 L720 740 L700 640 L640 560 L560 520 L470 470 L500 420 L610 400 L700 330 L760 260Z";
  const PACA = "M1160 770 L1250 760 L1320 700 L1310 640 L1250 620 L1160 660 L1100 720Z";
  const BE = "M960 120 L1050 80 L1120 90 L1160 140 L1170 190 L1050 170Z";
  function carte(g, sh) {
    const p = P();
    paper(g, { seed: 41 });
    const map = grp(g);
    cut(map, "path", { d: FR_PATH, fill: p.paper2, stroke: p.ink2, "stroke-width": 4 }, { d: 14 });
    const be = sh.belgique ? cut(map, "path", { d: BE, fill: p.paper2, stroke: p.ink2, "stroke-width": 4 }, { d: 10 }) : null;
    const paca = sh.region ? S("path", { d: PACA, fill: p.danger, opacity: 0 }, map) : null;
    const r = HF.rng(43), dots = [...Array(sh.dots || 0)].map(() => { let x, y; do { x = 600 + r() * 680; y = 180 + r() * 680; } while (!pointIn(x, y)); return S("circle", { cx: x, cy: y, r: 9, fill: p.danger, opacity: 0 }, map); });
    const lab = sh.label ? text(g, sh.label_x ?? 1560, sh.label_y ?? 540, sh.label, sh.label_size ?? 90, p.danger, { w: 900 }) : null;
    const sub = sh.sub ? text(g, sh.label_x ?? 1560, (sh.label_y ?? 540) + 70, sh.sub, 40, p.ink, { w: 800 }) : null;
    function pointIn(x, y) { const pts = FR_PATH.slice(1, -1).split(" L").map((s) => s.split(" ").map(Number)); let c = false; for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) { const [xi, yi] = pts[i], [xj, yj] = pts[j]; if (yi > y !== yj > y && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi) c = !c; } return c; }
    return (t) => {
      const u = prog(t, sh.at, 0.6);
      map.setAttribute("opacity", u); place(map, sh.map_x ?? 0, (1 - u) * 30, 1);
      if (paca) paca.setAttribute("opacity", prog(t, sh.region_at ?? sh.at + 0.6, 0.5) * (0.75 + 0.25 * Math.sin(t * 4)));
      dots.forEach((d, i) => { const a = (sh.dots_at ?? sh.at + 0.5) + (i / dots.length) * (sh.dots_dur ?? 2); d.setAttribute("opacity", t > a ? 0.85 : 0); d.setAttribute("r", 9 * pop(t, a, 0.3)); });
      if (lab) lab.setAttribute("opacity", prog(t, sh.label_at ?? sh.at + 0.8, 0.4));
      if (sub) sub.setAttribute("opacity", prog(t, (sh.label_at ?? sh.at + 0.8) + 0.3, 0.4));
    };
  }

  // =====================================================================================================
  // urgence : téléphone au centre, numéros qui s'allument l'un après l'autre (numbers: [{n, label, at}])
  // =====================================================================================================
  function urgence(g, sh) {
    const p = P();
    paper(g, { seed: 47, fill: sh.night ? "#2B3A4A" : null });
    const ph = grp(g);
    cut(ph, "rect", { x: -170, y: -330, width: 340, height: 660, rx: 46, fill: p.ink }, { d: 14 });
    S("rect", { x: -150, y: -290, width: 300, height: 560, rx: 18, fill: p.paper }, ph);
    const flag = sh.flag ? grp(g) : null;
    if (flag) ICON[sh.flag](flag, p);
    const nums = (sh.numbers || []).map((n, i) => {
      const e = grp(g);
      cut(e, "rect", { x: -190, y: -70, width: 380, height: 140, rx: 70, fill: p.danger }, { d: 8 });
      text(e, 0, 30, n.n, 96, p.snow, { w: 900 });
      const l = n.label ? text(e, 0, 120, n.label, 34, sh.night ? p.snow : p.ink, { w: 800 }) : null;
      return { e, n, i };
    });
    return (t) => {
      place(ph, 360, 540 + Math.sin(t * 1.4) * 6, 1, -4 + Math.sin(t * 0.7) * 1.5);
      if (flag) place(flag, 360, 140, 0.8 * pop(t, sh.flag_at ?? sh.at, 0.4));
      nums.forEach((q) => { const u = pop(t, q.n.at ?? sh.at + q.i * 0.6, 0.5); q.e.setAttribute("opacity", clamp(u)); const cols = Math.min(3, nums.length), x = 900 + (q.i % 2) * 520, y = 300 + Math.floor(q.i / 2) * 290; place(q.e, nums.length <= 2 ? 1150 : x, nums.length <= 2 ? 330 + q.i * 330 : y, Math.max(0.01, u)); });
    };
  }

  // =====================================================================================================
  // Paul, le personnage de la chaîne FR (h, 17/11 : « 2A » sur essais/identite_fr/perso.html) : le voisin de 30 ans qui
  //   fait l'erreur, s'inquiète, découvre. Dessiné dans une boîte centrée sur le cou ; tête r 70, buste jusqu'à y 210.
  //   o = {x, y, s, at, out, flip, expr: [{at, v}] (neutre | surpris | inquiet | content | malin),
  //        pose: [{at, v}] (neutre | montre | tete), bulle: [{at, out, text}], hide: [[at, out]…]}
  //   y par défaut : bas du buste sur le bas du cadre (1086 − 210 × s) ; un buste coupé en l'air = « objet qui flotte ».
  //   Utilisable dans toute scène FR (clé `paul` du plan) ou seul (scène `reaction`).
  // =====================================================================================================
  const EXPRS = ["neutre", "surpris", "inquiet", "content", "malin"], POSES = ["neutre", "montre", "tete"];
  function visage(g, e, p) {
    const eyeY = -6, ex = 24, ink = p.ink;
    const open = grp(g), shut = grp(g, { opacity: 0 });
    for (const s of [-1, 1]) {
      if (e === "content") S("path", { d: `M${s * ex - 8} ${eyeY + 3} q8 -10 16 0`, stroke: ink, "stroke-width": 6, fill: "none", "stroke-linecap": "round" }, open);
      else S("ellipse", { cx: s * ex, cy: eyeY, rx: e === "surpris" ? 7 : 6, ry: e === "surpris" ? 10 : 8, fill: ink }, open);
      S("path", { d: `M${s * ex - 8} ${eyeY} h16`, stroke: ink, "stroke-width": 5, "stroke-linecap": "round" }, shut);
      // sourcils : surpris = hauts ; inquiet = intérieurs relevés ; malin = un seul relevé
      const y0 = eyeY - 26 + (e === "surpris" ? -14 : e === "inquiet" ? -6 : e === "content" ? -4 : e === "malin" && s < 0 ? 2 : e === "malin" ? -2 : 0);
      const tilt = e === "inquiet" ? 16 * -s : e === "malin" ? (s < 0 ? 8 : -10) : 0;
      S("path", { d: `M${s * ex - 13} ${y0 + tilt / 2} L${s * ex + 13} ${y0 - tilt / 2}`, stroke: ink, "stroke-width": 7, "stroke-linecap": "round" }, g);
    }
    if (e === "surpris") S("ellipse", { cx: 0, cy: 34, rx: 9, ry: 12, fill: ink }, g);
    else if (e === "content") { S("path", { d: "M-20 26 q20 26 40 0z", fill: ink }, g); S("path", { d: "M-12 34 q12 8 24 0", stroke: p.danger, "stroke-width": 5, fill: "none" }, g); }
    else S("path", { d: { neutre: "M-12 32 h24", inquiet: "M-16 36 q8 -8 16 0 q8 8 16 0", malin: "M-16 32 q18 10 30 -6" }[e], stroke: ink, "stroke-width": 6, fill: "none", "stroke-linecap": "round", "stroke-linejoin": "round" }, g);
    if (e === "inquiet") S("path", { d: "M58 -40 q10 16 0 22 q-10 -6 0 -22z", fill: p.cold }, g);
    if (e === "content") for (const s of [-1, 1]) S("ellipse", { cx: s * 44, cy: 18, rx: 10, ry: 6, fill: p.danger, opacity: 0.25 }, g);
    return { open, shut };
  }
  function bras(g, pose, p) {
    const c = p.pull, c2 = p.pull2, skin = p.skin;
    if (pose === "montre") { cut(g, "path", { d: "M52 104 q60 -30 96 -86", stroke: c, "stroke-width": 30, fill: "none", "stroke-linecap": "round" }, { d: 0 }); S("circle", { cx: 150, cy: 16, r: 16, fill: skin }, g); }
    else if (pose === "tete") { cut(g, "path", { d: "M52 104 q50 -10 40 -110", stroke: c, "stroke-width": 30, fill: "none", "stroke-linecap": "round" }, { d: 0 }); S("circle", { cx: 90, cy: -10, r: 16, fill: skin }, g); }
    else S("path", { d: "M54 110 q14 50 8 90", stroke: c2, "stroke-width": 28, fill: "none", "stroke-linecap": "round" }, g);
  }
  const palier = (keys, t, def) => { let v = def, at = -1e9; for (const k of keys || []) if (t >= k.at) { v = k.v; at = k.at; } return [v, at]; };
  function paul(parent, o = {}) {
    const p = P(), root = grp(parent), g = grp(root);
    cut(g, "path", { d: "M-62 210 V120 q0 -42 62 -42 q62 0 62 42 V210z", fill: p.pull });
    S("path", { d: "M-20 80 q20 18 40 0", stroke: p.pull2, "stroke-width": 6, fill: "none" }, g);
    S("path", { d: "M-54 110 q-14 50 -8 90", stroke: p.pull2, "stroke-width": 28, fill: "none", "stroke-linecap": "round" }, g);
    const arms = Object.fromEntries(POSES.map((k) => { const a = grp(g, { opacity: 0 }); bras(a, k, p); return [k, a]; }));
    const head = grp(g);
    cut(head, "rect", { x: -14, y: 52, width: 28, height: 30, fill: p.skin2 }, { d: 0 });
    cut(head, "circle", { cx: 0, cy: 0, r: 70, fill: p.skin });
    for (const s of [-1, 1]) S("ellipse", { cx: s * 70, cy: 6, rx: 10, ry: 14, fill: p.skin2 }, head);
    S("path", { d: "M-70 -14 q-4 -64 70 -64 q76 0 70 60 q-10 -22 -30 -34 q-34 12 -92 2 q-10 10 -18 36z", fill: p.hair }, head);
    S("path", { d: "M-6 -70 q30 -30 54 -6 q-26 -10 -40 10z", fill: p.hair }, head);
    S("path", { d: "M-4 8 q-8 14 2 18", stroke: p.skin2, "stroke-width": 5, fill: "none", "stroke-linecap": "round" }, head);
    const faces = Object.fromEntries(EXPRS.map((k) => { const f = grp(head, { opacity: 0, transform: "translate(0 4)" }); return [k, { g: f, ...visage(f, k, p) }]; }));
    // bulle : texte court (≤ 28 car.), au-dessus à droite de la tête, toujours lisible même si `flip`
    const bulles = (o.bulle || []).map((b) => {
      const e = grp(root, { opacity: 0 }), w = Math.max(160, b.text.length * 21 + 60);
      cut(e, "rect", { x: 40, y: -230, width: w, height: 84, rx: 42, fill: p.snow }, { d: 5 });
      S("path", { d: "M70 -150 l-26 40 l58 -40z", fill: p.snow }, e);
      text(e, 40 + w / 2, -175, b.text, 38, p.ink, { w: 800 });
      return { b, e };
    });
    const seed = (o.x || 0) * 0.013;
    return (t) => {
      const vis = (o.at == null ? 1 : prog(t, o.at, 0.35)) * (o.out == null ? 1 : 1 - prog(t, o.out, 0.3))
        * ((o.hide || []).some(([a, b]) => t >= a && t < b) ? 0 : 1);
      root.setAttribute("opacity", vis);
      const enter = o.at == null ? 1 : pop(t, o.at, 0.5);
      const breathe = Math.sin(t * 2.1 + seed) * 3;
      root.setAttribute("transform", `translate(${o.x ?? 960} ${(o.y ?? 640) + (1 - clamp(enter)) * 40}) scale(${(o.s ?? 1) * Math.max(0.01, enter)})`);
      g.setAttribute("transform", o.flip ? "scale(-1 1)" : "");
      head.setAttribute("transform", `translate(0 ${breathe * 0.6}) rotate(${Math.sin(t * 0.9 + seed) * 2.5})`);
      const [ex, exAt] = palier(o.expr, t, "neutre"), [po] = palier(o.pose, t, "neutre");
      const u = prog(t, exAt, 0.15);
      for (const k of EXPRS) faces[k].g.setAttribute("opacity", k === ex ? 1 : 0);
      faces[ex].g.setAttribute("transform", `translate(0 4) scale(${0.85 + 0.15 * u})`);
      // clignement toutes les ~3,7 s (0,12 s), jamais pendant « content » (yeux déjà fermés)
      const blink = ex !== "content" && ((t + seed) % 3.7) < 0.12;
      faces[ex].open.setAttribute("opacity", blink ? 0 : 1); faces[ex].shut.setAttribute("opacity", blink ? 1 : 0);
      for (const k of POSES) arms[k].setAttribute("opacity", k === po ? 1 : 0);
      for (const { b, e } of bulles) {
        const a = pop(t, b.at, 0.4), out = b.out == null ? 1 : 1 - prog(t, b.out, 0.25);
        e.setAttribute("opacity", t >= b.at ? out : 0);
        e.setAttribute("transform", `translate(${o.flip ? -120 : 0} 0) scale(${Math.max(0.01, a)})`);
      }
    };
  }

  // reaction : Paul seul sur fond papier, avec un mot-clé facultatif (≤ 3 mots, rouge) ; l'image d'une réaction
  //   paul {…} (voir ci-dessus, défaut au centre-gauche), mot, mot_at, mot_color (ink | danger)
  function reaction(g, sh) {
    const p = P();
    paper(g, { seed: 23, fill: sh.bg ? p[sh.bg] || sh.bg : null });
    const mot = sh.mot ? text(g, 1240, 860, sh.mot, sh.mot_size || 110, p[sh.mot_color || "danger"] || p.danger, { w: 900, ls: -2 }) : null;
    const ps = (sh.paul && sh.paul.s) || 1.6;
    const d = paul(g, { x: sh.mot ? 640 : 960, y: 1086 - 210 * ps, s: ps, ...(sh.paul || {}) });  // buste posé sur le bas du cadre
    return (t) => {
      d(t);
      if (mot) { const u = pop(t, sh.mot_at ?? sh.at, 0.45); mot.setAttribute("opacity", clamp(u)); mot.setAttribute("transform", `translate(1240 830) scale(${Math.max(0.01, u)}) translate(-1240 -830)`); }
    };
  }
  // clé `paul` sur n'importe quel plan FR : Paul par-dessus la scène (sauf `reaction`, qui le dessine déjà)
  const avecPaul = (f) => (g, sh) => {
    const d = f(g, sh);
    if (!sh.paul || f === reaction) return d;
    const ps = sh.paul.s || 1;
    const dp = paul(g, { y: 1086 - 210 * ps, s: ps, ...sh.paul });  // par défaut le buste touche le bas du cadre (jamais en l'air)
    return (t) => { d(t); dp(t); };
  };

  const FR = { maison, pictos, citation, chiffre, flamme, molecules, sang, gaz, inversion, carte, urgence, reaction };
  HF.flat2dKinds = { ...(HF.flat2dKinds || {}), ...Object.fromEntries(Object.entries(FR).map(([k, f]) => [k, avecPaul(f)])) };
  HF.flat2dFR = { ICON, P, paper, paul };

  // =====================================================================================================
  // rappel « abonne-toi » (h, 2/11 : « chaque 5 min une petite popup en bas ») : pastille en bas à droite,
  //   au-dessus de la bande des sous-titres (bas 15 %, qa 5.4) ; 4 s, toutes les `every` secondes de la VIDÉO ENTIÈRE ; `offset` = début du chapitre dans la vidéo
  // =====================================================================================================
  HF.flat2dAbonne = (svg, o) => {
    const p = P(), g = S("g", {}, svg), W = HF.W, H = HF.H, k = W / 1920;
    const box = S("g", {}, g);
    cut(box, "rect", { x: -300, y: -52, width: 600, height: 104, rx: 52, fill: p.danger }, { d: 6 });
    const bell = S("g", { transform: "translate(-238 0)" }, box);
    S("path", { d: "M-22 14 q0 -40 22 -44 q22 4 22 44 l8 8 h-60z", fill: p.snow }, bell); S("circle", { cx: 0, cy: 28, r: 7, fill: p.snow }, bell);
    text(box, 30, 14, o.text || "Abonne-toi pour la suite", 38, p.snow, { w: 900 });
    const times = [];
    for (let v = o.every || 300; v < (o.video_total || 3600); v += o.every || 300) times.push(v - (o.offset || 0));
    HF.onTick((t) => {
      const a = times.find((x) => t >= x && t < x + (o.dur || 4));
      if (a == null) { g.setAttribute("opacity", 0); return; }
      const u = ease.back(clamp((t - a) / 0.5)), out = 1 - prog(t, a + (o.dur || 4) - 0.4, 0.4);
      g.setAttribute("opacity", out);
      g.setAttribute("transform", `translate(${W - 410 * k} ${H - 235 * k + (1 - clamp(u)) * 160 * k}) scale(${k * Math.max(0.01, u)}) rotate(${Math.sin((t - a) * 10) * 6 * Math.exp(-(t - a) * 2)})`);
    });
  };
})();
