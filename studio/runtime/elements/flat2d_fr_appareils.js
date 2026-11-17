// Scènes de la chaîne FR, ép. 2 « chaque appareil de ta maison et ce qu'il te coûte » (17/11/2026) : même style
// « papier découpé » que flat2d_fr.js (chargé avant celui-ci, ordre alphabétique de studio/build.mjs), mêmes coordonnées
// natives 1920 × 1080, même contrat f(g, sh) → draw(t). Ajoute ~40 pictogrammes d'appareils au catalogue ICON (utilisables
// dans `pictos`) et 10 scènes : appart (fil rouge), classement, balance, regle, veille, frigo, machine, ballon,
// casserole, hiver, ecran, mitigeur, courbe. Catalogue et paramètres : studio/flat2d/SCENES.md §4 quinquies, schema.json.
// La clé commune `paul` (personnage de la chaîne, h 17/11) marche sur toutes ces scènes.
(() => {
  const FRX = HF.flat2dFR;
  if (!FRX) return;
  const { ICON, P, paper, paul } = FRX;
  const S = (tag, attrs, parent) => HF.svg(tag, attrs, parent);
  const clamp = HF.clamp, lerp = (a, b, u) => a + (b - a) * u;
  const ease = { out: (u) => 1 - (1 - u) ** 3, io: (u) => (u < 0.5 ? 4 * u ** 3 : 1 - (-2 * u + 2) ** 3 / 2),
    back: (u) => 1 + 2.70158 * (u - 1) ** 3 + 1.70158 * (u - 1) ** 2 };
  const prog = (t, at, dur = 0.45, f = ease.out) => (at == null ? 1 : f(clamp((t - at) / dur)));
  const pop = (t, at, dur = 0.5) => (at == null ? 1 : ease.back(clamp((t - at) / dur)));
  const kv = (keys, t, def = 0) => {
    if (keys == null) return def;
    if (typeof keys === "number") return keys;
    let v = keys.length ? keys[0].v ?? def : def;
    for (const k of keys) { if (t < k.at) break; v = lerp(v, k.v, ease.io(clamp((t - k.at) / (k.dur ?? 0.8)))); }
    return v;
  };
  const mix = (a, b, u) => {
    const q = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
    const A = q(a), B = q(b);
    return "#" + A.map((x, i) => Math.round(lerp(x, B[i], clamp(u))).toString(16).padStart(2, "0")).join("");
  };
  const font = (size, weight = 800) => ({ "font-family": "Inter Display", "font-weight": weight, "font-size": size });
  const text = (parent, x, y, s, size, fill, o = {}) => {
    const e = S("text", { x, y, fill, "text-anchor": o.anchor || "middle", "letter-spacing": o.ls ?? 0, ...font(size, o.w ?? 800) }, parent);
    e.textContent = s;
    return e;
  };
  function cut(parent, tag, attrs, o = {}) {
    const p = P(), d = o.d ?? 7;
    if (d) S(tag, { ...attrs, fill: p.shadow, opacity: o.so ?? 0.22, transform: `translate(${d * 0.6} ${d})${attrs.transform ? " " + attrs.transform : ""}`, stroke: "none" }, parent);
    return S(tag, attrs, parent);
  }
  const grp = (parent, attrs = {}) => S("g", attrs, parent);
  const place = (e, x, y, s = 1, r = 0) => e.setAttribute("transform", `translate(${x} ${y}) rotate(${r}) scale(${s})`);
  const icon = (parent, name, x, y, s = 1) => { const e = grp(parent); (ICON[name] || ICON.question)(e, P()); place(e, x, y, s); return e; };
  const halo = (t, at, out) => (at == null ? 0 : prog(t, at, 0.4) * (out == null ? 1 : 1 - prog(t, out, 0.35)));
  // étiquette lisible sur n'importe quel fond : liseré couleur papier
  const lisere = (e, p) => { e.setAttribute("stroke", p.bg); e.setAttribute("stroke-width", 12); e.setAttribute("paint-order", "stroke"); e.setAttribute("stroke-linejoin", "round"); return e; };

  // =====================================================================================================
  // Pictogrammes des appareils (boîte 200 × 200 centrée sur 0, 0)
  // =====================================================================================================
  // le texte dessiné sur un objet (horloge du four, « € » des pièces) est décor : data-deco le sort du contrôle de zone sûre
  const ic = (name, f) => { ICON[name] = (g, p) => { f(g, p); g.querySelectorAll("text").forEach((e) => e.setAttribute("data-deco", 1)); }; };
  ic("tele", (g, p) => { cut(g, "rect", { x: -95, y: -70, width: 190, height: 120, rx: 8, fill: p.ink }); S("rect", { x: -84, y: -60, width: 168, height: 100, rx: 4, fill: p.cold, opacity: 0.55 }, g); S("rect", { x: -12, y: 50, width: 24, height: 24, fill: p.ink2 }, g); S("rect", { x: -50, y: 72, width: 100, height: 10, rx: 5, fill: p.ink2 }, g); S("circle", { cx: 80, cy: 44, r: 5, fill: p.danger, "data-led": 1 }, g); });
  ic("box", (g, p) => { cut(g, "rect", { x: -80, y: -30, width: 160, height: 70, rx: 14, fill: p.paper }); S("rect", { x: -80, y: -30, width: 160, height: 70, rx: 14, fill: "none", stroke: p.ink2, "stroke-width": 6 }, g); for (let i = 0; i < 4; i++) S("circle", { cx: -50 + i * 22, cy: 6, r: 6, fill: i < 3 ? p.ok : p.cold, "data-led": 1 }, g); for (const x of [-50, 50]) S("path", { d: `M${x} -30 v-50`, stroke: p.ink2, "stroke-width": 8, "stroke-linecap": "round" }, g); });
  ic("multiprise", (g, p) => { cut(g, "rect", { x: -95, y: -28, width: 170, height: 56, rx: 12, fill: p.snow }); for (let i = 0; i < 3; i++) { S("circle", { cx: -66 + i * 46, cy: 0, r: 16, fill: p.paper2 }, g); S("circle", { cx: -72 + i * 46, cy: 0, r: 3, fill: p.ink2 }, g); S("circle", { cx: -60 + i * 46, cy: 0, r: 3, fill: p.ink2 }, g); } S("rect", { x: 70, y: -16, width: 22, height: 32, rx: 5, fill: p.danger, "data-led": 1 }, g); S("path", { d: "M-95 0 q-30 0 -30 40", stroke: p.ink2, "stroke-width": 8, fill: "none" }, g); });
  ic("chargeur", (g, p) => { cut(g, "rect", { x: -40, y: -60, width: 80, height: 70, rx: 12, fill: p.snow }); S("path", { d: "M-16 -60 v-26 M16 -60 v-26", stroke: p.ink2, "stroke-width": 9, "stroke-linecap": "round" }, g); S("path", { d: "M0 10 q0 50 50 60 q30 6 40 -10", stroke: p.ink2, "stroke-width": 8, fill: "none" }, g); S("circle", { cx: 0, cy: -24, r: 6, fill: p.ok, "data-led": 1 }, g); });
  ic("lampe", (g, p) => { cut(g, "path", { d: "M-55 -20 h110 l-24 -60 h-62z", fill: p.warm }); S("path", { d: "M0 -20 v80", stroke: p.ink2, "stroke-width": 9 }, g); cut(g, "ellipse", { cx: 0, cy: 70, rx: 50, ry: 12, fill: p.ink2 }); });
  ic("reveil", (g, p) => { cut(g, "rect", { x: -80, y: -40, width: 160, height: 80, rx: 16, fill: p.ink }); S("rect", { x: -62, y: -24, width: 124, height: 48, rx: 6, fill: p.night2 }, g); text(g, 0, 16, "07:00", 36, p.danger, { w: 900 }); });
  ic("brosse", (g, p) => { cut(g, "path", { d: "M-40 90 h80 l-10 -40 h-60z", fill: p.paper }); cut(g, "rect", { x: -16, y: -60, width: 32, height: 110, rx: 14, fill: p.cold }); S("rect", { x: -10, y: -96, width: 20, height: 40, rx: 6, fill: p.snow }, g); S("circle", { cx: 0, cy: 70, r: 5, fill: p.ok, "data-led": 1 }, g); });
  ic("ampoule", (g, p) => { cut(g, "circle", { cx: 0, cy: -20, r: 56, fill: p.warm }); S("rect", { x: -26, y: 34, width: 52, height: 44, rx: 6, fill: p.mist }, g); for (let i = 0; i < 3; i++) S("rect", { x: -26, y: 42 + i * 12, width: 52, height: 4, fill: p.ink2 }, g); S("path", { d: "M-16 -20 l10 20 l10 -26 l10 26", stroke: "#C8962A", "stroke-width": 5, fill: "none" }, g); });
  ic("four", (g, p) => { cut(g, "rect", { x: -90, y: -85, width: 180, height: 170, rx: 10, fill: p.snow }); S("rect", { x: -90, y: -85, width: 180, height: 34, rx: 10, fill: p.ink2 }, g); for (const x of [-60, -30]) S("circle", { cx: x, cy: -68, r: 9, fill: p.snow }, g); S("rect", { x: 20, y: -78, width: 52, height: 20, rx: 4, fill: p.night }, g); text(g, 46, -62, "12:00", 15, p.ok, { w: 900 }); cut(g, "rect", { x: -70, y: -36, width: 140, height: 100, rx: 8, fill: p.night2 }); S("rect", { x: -56, y: -24, width: 112, height: 76, rx: 6, fill: p.warm, opacity: 0.55, "data-glow": 1 }, g); S("rect", { x: -60, y: -46, width: 120, height: 8, rx: 4, fill: p.mist }, g); });
  ic("plaques", (g, p) => { cut(g, "rect", { x: -100, y: -60, width: 200, height: 120, rx: 12, fill: p.ink }); for (const [x, y, r] of [[-48, -18, 30], [48, -18, 22], [-48, 30, 20], [48, 28, 28]]) S("circle", { cx: x, cy: y, r, fill: "none", stroke: p.danger, "stroke-width": 6, opacity: 0.85 }, g); });
  ic("casserole", (g, p) => { cut(g, "path", { d: "M-70 -10 h140 v60 q0 26 -26 26 h-88 q-26 0 -26 -26z", fill: p.mist }); S("rect", { x: 70, y: -4, width: 70, height: 14, rx: 7, fill: p.ink }, g); S("rect", { x: -78, y: -18, width: 156, height: 12, rx: 6, fill: p.ink2 }, g); for (let i = 0; i < 3; i++) S("path", { d: `M${-30 + i * 30} -30 q-10 -16 0 -32 q10 -16 0 -32`, stroke: p.mist, "stroke-width": 7, fill: "none", "stroke-linecap": "round" }, g); });
  ic("couvercle", (g, p) => { cut(g, "path", { d: "M-85 20 q85 -70 170 0z", fill: p.mist }); S("rect", { x: -16, y: -34, width: 32, height: 16, rx: 8, fill: p.ink }, g); S("rect", { x: -90, y: 16, width: 180, height: 10, rx: 5, fill: p.ink2 }, g); });
  ic("frigo", (g, p) => { cut(g, "rect", { x: -60, y: -95, width: 120, height: 190, rx: 14, fill: p.snow }); S("path", { d: "M-60 -30 H60", stroke: p.mist, "stroke-width": 6 }, g); S("rect", { x: 38, y: -80, width: 9, height: 36, rx: 4, fill: p.ink2 }, g); S("rect", { x: 38, y: -16, width: 9, height: 60, rx: 4, fill: p.ink2 }, g); S("rect", { x: -60, y: -95, width: 120, height: 190, rx: 14, fill: "none", stroke: p.mist, "stroke-width": 5 }, g); });
  ic("congelateur", (g, p) => { cut(g, "rect", { x: -95, y: -50, width: 190, height: 120, rx: 12, fill: p.snow }); S("rect", { x: -100, y: -62, width: 200, height: 24, rx: 8, fill: p.mist }, g); S("rect", { x: -30, y: -46, width: 60, height: 10, rx: 5, fill: p.ink2 }, g); ICON.neige(grp(g, { transform: "translate(0 18) scale(0.32)" }), p); });
  ic("lave_linge", (g, p) => { cut(g, "rect", { x: -80, y: -90, width: 160, height: 180, rx: 12, fill: p.snow }); S("rect", { x: -80, y: -90, width: 160, height: 36, rx: 12, fill: p.paper2 }, g); S("circle", { cx: 50, cy: -72, r: 9, fill: p.ink2 }, g); S("circle", { cx: 0, cy: 18, r: 54, fill: p.ink2 }, g); S("circle", { cx: 0, cy: 18, r: 40, fill: p.cold, opacity: 0.7, "data-drum": 1 }, g); S("path", { d: "M-24 26 q24 -20 48 0", stroke: p.snow, "stroke-width": 6, fill: "none", opacity: 0.7 }, g); });
  ic("lave_vaisselle", (g, p) => { cut(g, "rect", { x: -80, y: -90, width: 160, height: 180, rx: 10, fill: p.snow }); S("rect", { x: -80, y: -90, width: 160, height: 30, rx: 10, fill: p.ink2 }, g); for (let i = 0; i < 3; i++) S("circle", { cx: -46 + i * 20, cy: -75, r: 5, fill: p.ok }, g); S("rect", { x: -40, y: -50, width: 80, height: 12, rx: 6, fill: p.mist }, g); for (let i = 0; i < 4; i++) S("ellipse", { cx: -42 + i * 28, cy: 30, rx: 10, ry: 40, fill: p.paper2, stroke: p.mist, "stroke-width": 4 }, g); });
  ic("seche_linge", (g, p) => { cut(g, "rect", { x: -80, y: -90, width: 160, height: 180, rx: 12, fill: p.snow }); S("rect", { x: -80, y: -90, width: 160, height: 36, rx: 12, fill: p.paper2 }, g); S("circle", { cx: 0, cy: 18, r: 54, fill: p.ink2 }, g); S("circle", { cx: 0, cy: 18, r: 40, fill: p.warm, opacity: 0.75 }, g); for (let i = 0; i < 3; i++) S("path", { d: `M${-18 + i * 18} 30 q-6 -10 0 -20 q6 -10 0 -20`, stroke: p.danger, "stroke-width": 5, fill: "none", "stroke-linecap": "round" }, g); });
  ic("ballon", (g, p) => { cut(g, "rect", { x: -58, y: -98, width: 116, height: 186, rx: 52, fill: p.snow }); S("rect", { x: -58, y: -98, width: 116, height: 186, rx: 52, fill: "none", stroke: p.mist, "stroke-width": 6 }, g); S("rect", { x: -30, y: 20, width: 60, height: 26, rx: 6, fill: p.paper2 }, g); S("circle", { cx: 14, cy: 33, r: 7, fill: p.danger }, g); S("rect", { x: -30, y: 86, width: 12, height: 18, fill: p.cold }, g); S("rect", { x: 18, y: 86, width: 12, height: 18, fill: p.danger }, g); });
  ic("mitigeur", (g, p) => { cut(g, "path", { d: "M-20 90 V-20 q0 -50 60 -50 h40 v26 h-40 q-30 0 -30 24 V90z", fill: p.mist }); cut(g, "rect", { x: -50, y: 80, width: 90, height: 20, rx: 6, fill: p.ink2 }); S("path", { d: "M-10 -46 l-60 -40", stroke: p.ink, "stroke-width": 14, "stroke-linecap": "round" }, g); S("circle", { cx: -10, cy: -40, r: 18, fill: p.ink2 }, g); });
  ic("douche", (g, p) => { S("path", { d: "M-70 100 V-50 q0 -40 50 -40 h40", stroke: p.mist, "stroke-width": 14, fill: "none", "stroke-linecap": "round" }, g); cut(g, "path", { d: "M10 -100 h70 q10 0 10 10 l-10 26 h-70z", fill: p.mist }); for (let i = 0; i < 5; i++) S("path", { d: `M${20 + i * 14} -56 l${-6 + i * 2} 80`, stroke: p.cold, "stroke-width": 6, "stroke-linecap": "round", opacity: 0.8 }, g); });
  ic("mousseur", (g, p) => { cut(g, "rect", { x: -40, y: -50, width: 80, height: 80, rx: 12, fill: p.mist }); for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) S("circle", { cx: -20 + c * 20, cy: -30 + r * 20, r: 5, fill: p.ink2 }, g); for (let i = 0; i < 4; i++) S("path", { d: `M${-24 + i * 16} 40 v40`, stroke: p.cold, "stroke-width": 6, "stroke-linecap": "round", opacity: 0.7 }, g); });
  ic("euro", (g, p) => { cut(g, "circle", { r: 78, fill: p.warm }); S("circle", { r: 62, fill: "none", stroke: "#C8962A", "stroke-width": 8 }, g); text(g, 0, 34, "€", 100, "#8A6420", { w: 900 }); });
  ic("pieces", (g, p) => { for (let i = 0; i < 5; i++) { cut(g, "ellipse", { cx: 0, cy: 70 - i * 26, rx: 72, ry: 22, fill: p.warm }, { d: 4 }); S("ellipse", { cx: 0, cy: 64 - i * 26, rx: 72, ry: 18, fill: "#F9D88E" }, g); } text(g, 0, -60, "€", 44, "#8A6420", { w: 900 }); });
  ic("billet", (g, p) => { cut(g, "rect", { x: -95, y: -50, width: 190, height: 100, rx: 10, fill: "#9CC29A" }); S("circle", { r: 32, fill: "#7AA878" }, g); text(g, 0, 16, "€", 44, p.snow, { w: 900 }); });
  ic("facture", (g, p) => { cut(g, "path", { d: "M-65 -95 h130 v175 l-16 -12 l-16 12 l-16 -12 l-16 12 l-16 -12 l-16 12 l-16 -12 l-18 12z", fill: p.snow }); text(g, 0, -60, "FACTURE", 22, p.ink, { w: 900 }); for (let i = 0; i < 5; i++) S("rect", { x: -48, y: -40 + i * 20, width: 96, height: 8, rx: 4, fill: p.ink2, opacity: 0.5 }, g); S("rect", { x: -48, y: 62, width: 96, height: 12, rx: 4, fill: p.danger }, g); });
  ic("console", (g, p) => { cut(g, "rect", { x: -40, y: -95, width: 80, height: 190, rx: 14, fill: p.snow }); S("rect", { x: -40, y: -95, width: 16, height: 190, rx: 8, fill: p.ink }, g); S("circle", { cx: 16, cy: -70, r: 6, fill: p.cold, "data-led": 1 }, g); });
  ic("manette", (g, p) => { cut(g, "path", { d: "M-80 20 q-10 -60 40 -60 h80 q50 0 40 60 q-6 40 -36 30 l-24 -20 h-40 l-24 20 q-30 10 -36 -30z", fill: p.ink }); S("path", { d: "M-50 -10 h28 M-36 -24 v28", stroke: p.mist, "stroke-width": 8, "stroke-linecap": "round" }, g); for (const [x, y, c] of [[40, -18, p.danger], [56, -2, p.ok], [24, -2, p.cold]]) S("circle", { cx: x, cy: y, r: 7, fill: c }, g); });
  ic("decodeur", (g, p) => { cut(g, "rect", { x: -95, y: -24, width: 190, height: 48, rx: 8, fill: p.ink }); S("rect", { x: -70, y: -10, width: 60, height: 20, rx: 4, fill: p.night2 }, g); text(g, -40, 7, "88", 18, p.danger, { w: 900 }); S("circle", { cx: 70, cy: 0, r: 6, fill: p.danger, "data-led": 1 }, g); });
  ic("imprimante", (g, p) => { cut(g, "rect", { x: -90, y: -30, width: 180, height: 90, rx: 12, fill: p.paper }); S("path", { d: "M-55 -30 V-80 H55 V-30", fill: p.snow, stroke: p.mist, "stroke-width": 5 }, g); S("rect", { x: -60, y: 30, width: 120, height: 10, rx: 4, fill: p.ink2 }, g); S("circle", { cx: 66, cy: -10, r: 6, fill: p.ok, "data-led": 1 }, g); });
  ic("enceinte", (g, p) => { cut(g, "rect", { x: -50, y: -90, width: 100, height: 180, rx: 14, fill: p.ink }); S("circle", { cx: 0, cy: -40, r: 22, fill: p.night2 }, g); S("circle", { cx: 0, cy: 34, r: 36, fill: p.night2 }, g); S("circle", { cx: 0, cy: 34, r: 12, fill: p.ink2 }, g); });
  ic("barre_son", (g, p) => { cut(g, "rect", { x: -100, y: -22, width: 200, height: 44, rx: 22, fill: p.ink }); for (let i = 0; i < 9; i++) S("circle", { cx: -72 + i * 18, cy: 0, r: 5, fill: p.night2 }, g); S("circle", { cx: 86, cy: 0, r: 5, fill: p.snow, "data-led": 1 }, g); });
  ic("expresso", (g, p) => { cut(g, "path", { d: "M-70 90 V-80 q0 -14 14 -14 h112 q14 0 14 14 V90z", fill: p.ink }); S("rect", { x: -40, y: -40, width: 80, height: 20, rx: 6, fill: p.ink2 }, g); cut(g, "path", { d: "M-24 30 h48 l-6 40 h-36z", fill: p.snow }); S("rect", { x: -60, y: 76, width: 120, height: 10, fill: p.ink2 }, g); S("circle", { cx: 40, cy: -70, r: 7, fill: p.ok, "data-led": 1 }, g); });
  ic("prise_prog", (g, p) => { cut(g, "rect", { x: -60, y: -80, width: 120, height: 150, rx: 18, fill: p.snow }); S("circle", { cx: 0, cy: -20, r: 44, fill: p.paper2 }, g); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; S("rect", { x: -3, y: -60, width: 6, height: 12, fill: i < 4 ? p.cold2 : p.mist, transform: `translate(0 -20) rotate(${i * 30}) translate(0 20)` }, g); } S("path", { d: "M0 -20 v-26", stroke: p.ink, "stroke-width": 6 }, g); for (const x of [-18, 18]) S("circle", { cx: x, cy: 44, r: 6, fill: p.ink2 }, g); });
  ic("ruban_led", (g, p) => { cut(g, "rect", { x: -100, y: -40, width: 200, height: 40, rx: 4, fill: p.wood }); for (let i = 0; i < 9; i++) { const c = [p.danger, p.ok, p.cold][i % 3]; S("circle", { cx: -84 + i * 21, cy: 8, r: 6, fill: c }, g); S("circle", { cx: -84 + i * 21, cy: 26, r: 18, fill: c, opacity: 0.18 }, g); } });
  ic("thermostat", (g, p) => { cut(g, "rect", { x: -70, y: -90, width: 140, height: 180, rx: 20, fill: p.snow }); S("circle", { cx: 0, cy: -10, r: 50, fill: p.paper2 }, g); text(g, 0, 6, "19°", 46, p.ink, { w: 900 }); S("path", { d: "M-30 60 l10 -10 l10 10 M10 50 l10 10 l10 -10", stroke: p.ink2, "stroke-width": 6, fill: "none" }, g); });
  ic("volet", (g, p) => { cut(g, "rect", { x: -80, y: -90, width: 160, height: 180, rx: 6, fill: p.wood2 }); for (let i = 0; i < 9; i++) S("rect", { x: -80, y: -84 + i * 20, width: 160, height: 4, fill: p.wood, opacity: 0.7 }, g); });
  ic("piscine", (g, p) => { cut(g, "rect", { x: -100, y: -30, width: 200, height: 90, rx: 14, fill: p.cold }); for (let i = 0; i < 3; i++) S("path", { d: `M-80 ${-6 + i * 22} q20 -10 40 0 t40 0 t40 0 t40 0`, stroke: p.snow, "stroke-width": 5, fill: "none", opacity: 0.7 }, g); S("path", { d: "M60 -30 v-50 q0 -14 14 -14 M84 -30 v-50 q0 -14 14 -14", stroke: p.mist, "stroke-width": 7, fill: "none" }, g); });
  ic("aquarium", (g, p) => { cut(g, "rect", { x: -95, y: -65, width: 190, height: 130, rx: 8, fill: p.cold, opacity: 0.75 }); S("rect", { x: -95, y: -75, width: 190, height: 16, rx: 6, fill: p.ink }, g); S("path", { d: "M-20 0 q20 -18 40 0 q-20 18 -40 0z M20 0 l14 -10 v20z", fill: p.warm }, g); S("path", { d: "M-70 60 q4 -40 -6 -60 M-50 60 q-6 -30 4 -50", stroke: p.ok, "stroke-width": 6, fill: "none" }, g); });
  ic("etendoir", (g, p) => { S("path", { d: "M-90 90 L0 -40 L90 90", stroke: p.mist, "stroke-width": 9, fill: "none" }, g); S("path", { d: "M-100 -40 H100", stroke: p.mist, "stroke-width": 8 }, g); cut(g, "path", { d: "M-80 -40 h50 v70 l-10 -8 l-10 8 l-10 -8 l-10 8 l-10 -8z", fill: p.cold }); cut(g, "path", { d: "M10 -40 h60 l-6 60 h-48z", fill: p.danger }); });
  ic("wattmetre", (g, p) => { cut(g, "rect", { x: -60, y: -80, width: 120, height: 160, rx: 16, fill: p.snow }); S("rect", { x: -44, y: -60, width: 88, height: 40, rx: 6, fill: p.night }, g); text(g, 0, -32, "1,2 W", 24, p.ok, { w: 900 }); for (const x of [-18, 18]) S("circle", { cx: x, cy: 30, r: 7, fill: p.ink2 }, g); });
  ic("ordinateur", (g, p) => { cut(g, "rect", { x: -80, y: -70, width: 160, height: 104, rx: 8, fill: p.ink }); S("rect", { x: -70, y: -60, width: 140, height: 84, rx: 4, fill: p.cold, opacity: 0.55 }, g); cut(g, "path", { d: "M-100 50 h200 l-14 20 h-172z", fill: p.ink2 }); });
  ic("telephone_fixe", (g, p) => { cut(g, "rect", { x: -80, y: -10, width: 160, height: 80, rx: 14, fill: p.ink }); for (let r = 0; r < 2; r++) for (let c = 0; c < 4; c++) S("rect", { x: -54 + c * 30, y: 10 + r * 26, width: 18, height: 14, rx: 4, fill: p.mist }, g); cut(g, "path", { d: "M-90 -30 q0 -40 90 -40 q90 0 90 40 l-30 10 q-10 -20 -60 -20 q-50 0 -60 20z", fill: p.ink }); });
  ic("magasin", (g, p) => { cut(g, "rect", { x: -95, y: -40, width: 190, height: 130, fill: p.paper }); S("path", { d: "M-100 -40 l20 -50 h160 l20 50z", fill: p.danger }, g); for (let i = 0; i < 5; i++) S("path", { d: `M${-100 + i * 40} -40 q20 26 40 0`, fill: i % 2 ? p.snow : p.danger }, g); S("rect", { x: -70, y: 0, width: 60, height: 90, fill: p.cold, opacity: 0.6 }, g); S("rect", { x: 10, y: 0, width: 60, height: 50, fill: p.cold, opacity: 0.6 }, g); });
  ic("housse", (g, p) => { ICON.ballon(g, p); S("rect", { x: -66, y: -86, width: 132, height: 166, rx: 50, fill: p.danger, opacity: 0.8 }, g); for (let i = 0; i < 5; i++) S("path", { d: `M-60 ${-60 + i * 30} q60 10 120 0`, stroke: p.danger2, "stroke-width": 4, fill: "none" }, g); });
  ic("savon", (g, p) => { cut(g, "rect", { x: -70, y: -30, width: 140, height: 70, rx: 30, fill: "#E8B3D0" }); for (const [x, y, r] of [[-50, -50, 18], [-14, -64, 12], [30, -54, 20], [60, -80, 10]]) S("circle", { cx: x, cy: y, r, fill: "none", stroke: p.cold, "stroke-width": 4 }, g); });
  ic("valise", (g, p) => { cut(g, "rect", { x: -80, y: -50, width: 160, height: 130, rx: 14, fill: p.danger }); S("path", { d: "M-30 -50 v-30 h60 v30", stroke: p.ink, "stroke-width": 10, fill: "none" }, g); for (const x of [-40, 40]) S("rect", { x: x - 5, y: -50, width: 10, height: 130, fill: p.danger2 }, g); });
  ic("batiment", (g, p) => { cut(g, "rect", { x: -95, y: -50, width: 190, height: 140, fill: p.paper }); S("path", { d: "M-105 -50 L0 -100 L105 -50z", fill: p.ok }, g); for (let i = 0; i < 4; i++) S("rect", { x: -70 + i * 42, y: -30, width: 18, height: 100, fill: p.paper2 }, g); S("rect", { x: -100, y: 84, width: 200, height: 12, fill: p.ink2 }, g); });
  ic("balance", (g, p) => { S("path", { d: "M0 -80 V80 M-50 90 h100", stroke: p.ink, "stroke-width": 10, "stroke-linecap": "round" }, g); S("path", { d: "M-90 -60 H90", stroke: p.ink, "stroke-width": 9, "stroke-linecap": "round" }, g); for (const x of [-80, 80]) { S("path", { d: `M${x} -60 l-26 60 h52z`, stroke: p.ink2, "stroke-width": 4, fill: "none" }, g); cut(g, "path", { d: `M${x - 36} 0 h72 q-8 22 -36 22 q-28 0 -36 -22z`, fill: p.warm }); } });
  ic("radiateur_elec", (g, p) => { cut(g, "rect", { x: -95, y: -60, width: 190, height: 120, rx: 12, fill: p.snow }); for (let i = 0; i < 9; i++) S("rect", { x: -80 + i * 18, y: -44, width: 8, height: 70, rx: 4, fill: p.mist }, g); S("rect", { x: 50, y: 34, width: 34, height: 14, rx: 4, fill: p.ink2 }, g); S("circle", { cx: 60, cy: 41, r: 4, fill: p.danger, "data-led": 1 }, g); });
  ic("lune_soleil", (g, p) => { S("circle", { cx: -40, cy: 0, r: 46, fill: p.warm }, g); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; S("path", { d: `M${-40 + 56 * Math.cos(a)} ${56 * Math.sin(a)} l${12 * Math.cos(a)} ${12 * Math.sin(a)}`, stroke: p.warm, "stroke-width": 7, "stroke-linecap": "round" }, g); } S("circle", { cx: 52, cy: 0, r: 42, fill: p.ink2 }, g); S("circle", { cx: 70, cy: -14, r: 36, fill: p.bg }, g); });
  ic("verre", (g, p) => { cut(g, "path", { d: "M-40 -80 h80 l-10 160 h-60z", fill: p.cold, opacity: 0.35 }); S("path", { d: "M-34 -10 h68 l-6 86 h-56z", fill: p.cold, opacity: 0.6 }, g); S("path", { d: "M-40 -80 h80 l-10 160 h-60z", fill: "none", stroke: p.ink2, "stroke-width": 5 }, g); });
  ic("drap", (g, p) => { cut(g, "path", { d: "M-80 90 q-10 -120 30 -170 q50 -30 100 0 q40 50 30 170 q-20 -14 -40 0 q-20 -14 -40 0 q-20 -14 -40 0 q-20 -14 -40 0z", fill: p.danger }); S("path", { d: "M-30 -50 q-10 60 0 130 M24 -60 q14 70 0 140", stroke: p.danger2, "stroke-width": 6, fill: "none" }, g); });
  ic("commentaire", (g, p) => { cut(g, "path", { d: "M-90 -60 q0 -20 20 -20 h140 q20 0 20 20 v80 q0 20 -20 20 h-90 l-40 34 v-34 h-10 q-20 0 -20 -20z", fill: p.snow }); for (let i = 0; i < 3; i++) S("rect", { x: -60, y: -50 + i * 26, width: i === 2 ? 70 : 120, height: 10, rx: 5, fill: p.ink2, opacity: 0.6 }, g); });

  // =====================================================================================================
  // appart : LE logement du fil rouge, en coupe (salon, cuisine, buanderie + placard fermé du ballon)
  //   night (true | [{at,v}] 0 jour → 1 nuit), lights_off_at (la lampe s'éteint), leds (true : voyants allumés),
  //   off_at (multiprise : voyants de la télé, console, décodeur s'éteignent), box_off_at, focus [{id, at, out}],
  //   tags [{id, at, out, text}] (ticket de prix au-dessus), heat [{id, at, out}] (ondes de chaleur), count [{id, at}],
  //   placard_open_at (la porte s'ouvre sur le ballon, lueur chaude), dim_at / undim_at (tout gris sauf `keep`),
  //   many_at (des dizaines de petits appareils entrent partout), label {text, at, x, y}
  //   ids : tele, box, console, lampe, chargeur, four, plaques, frigo, lave_linge, seche_linge, ballon, placard
  // =====================================================================================================
  const APP = {
    tele: [490, 690], box: [610, 752], console: [440, 812], lampe: [860, 640], chargeur: [760, 812],
    four: [1000, 700], plaques: [1120, 700], frigo: [1225, 685], lave_linge: [1375, 790], seche_linge: [1375, 668],
    placard: [1525, 665], ballon: [1525, 640],
  };
  function appart(g, sh) {
    const p = P();
    const nightK = sh.night === false ? 0 : sh.night == null || sh.night === true ? 1 : sh.night;
    const sky = S("rect", { x: -1200, y: -900, width: 4320, height: 2880, fill: "#2B3A4A" }, g);
    paper(grp(g, { opacity: 0.35 }), { seed: 31, fill: "none" });
    const stars = []; const r = HF.rng(77);
    for (let i = 0; i < 36; i++) stars.push(S("circle", { cx: r() * 1920, cy: r() * 200, r: 1.5 + r() * 2, fill: "#F3EADB", opacity: 0.5 }, g));
    // l'immeuble : un étage en coupe
    const B = grp(g);
    cut(B, "rect", { x: 300, y: 420, width: 1320, height: 470, fill: p.wall }, { d: 14 });
    cut(B, "rect", { x: 280, y: 400, width: 1360, height: 30, fill: p.wall2 }, { d: 6 });
    cut(B, "rect", { x: 280, y: 870, width: 1360, height: 40, fill: p.wall2 }, { d: 6 });
    const rooms = [[320, 440, 570, p.paper], [910, 440, 380, p.paper2], [1310, 440, 290, p.paper]].map(([x, y, w, c]) => S("rect", { x, y, width: w, height: 430, fill: c }, B));
    for (const x of [890, 1290]) S("rect", { x, y: 440, width: 20, height: 430, fill: p.wall2 }, B);
    // fenêtre du salon (lune)
    const win = grp(B); cut(win, "rect", { x: 640, y: 480, width: 160, height: 150, rx: 6, fill: "#2B3A4A" });
    const winSky = S("rect", { x: 646, y: 486, width: 148, height: 138, fill: "#9CC3D9" }, win);
    const moon = S("circle", { cx: 750, cy: 530, r: 22, fill: "#F3EADB" }, win);
    S("path", { d: "M720 480 V630 M640 555 H800", stroke: p.wood, "stroke-width": 8 }, win);
    const defs = S("defs", {}, g);
    let gid = 0;
    const rad = (c, o) => { const id = `frga${sh.at ?? 0}_${++gid}`.replace(".", "_"), rg = S("radialGradient", { id }, defs); S("stop", { offset: 0, "stop-color": c, "stop-opacity": o }, rg); S("stop", { offset: 1, "stop-color": c, "stop-opacity": 0 }, rg); return `url(#${id})`; };
    const lampGlow = S("ellipse", { cx: 860, cy: 640, rx: 230, ry: 230, fill: rad(p.warm, 0.5) }, B);
    const A = {};   // groupes d'appareils
    const mk = (id) => (A[id] = grp(B));
    // salon : meuble télé, télé, box, console, canapé, lampe, chargeur
    cut(B, "rect", { x: 360, y: 770, width: 300, height: 100, rx: 6, fill: p.wood });
    S("rect", { x: 380, y: 790, width: 120, height: 60, rx: 4, fill: p.wood2 }, B);
    let e = mk("tele"); cut(e, "rect", { x: 390, y: 610, width: 200, height: 125, rx: 8, fill: p.ink }); const screen = S("rect", { x: 400, y: 620, width: 180, height: 105, rx: 4, fill: p.night2 }, e); S("rect", { x: 480, y: 735, width: 20, height: 35, fill: p.ink2 }, e);
    e = mk("box"); cut(e, "rect", { x: 580, y: 742, width: 64, height: 28, rx: 6, fill: p.snow }); S("path", { d: "M592 742 v-22 M632 742 v-22", stroke: p.ink2, "stroke-width": 5, "stroke-linecap": "round" }, e);
    e = mk("console"); cut(e, "rect", { x: 405, y: 800, width: 80, height: 34, rx: 6, fill: p.snow }); S("rect", { x: 405, y: 800, width: 10, height: 34, fill: p.ink }, e);
    cut(B, "path", { d: "M690 780 h170 a18 18 0 0 1 18 18 v72 h-206 v-72 a18 18 0 0 1 18 -18z", fill: p.sofa });
    S("rect", { x: 676, y: 820, width: 214, height: 50, rx: 12, fill: p.sofa2 }, B);
    e = mk("lampe"); S("path", { d: "M860 870 V660", stroke: p.ink2, "stroke-width": 7 }, e); const shade = S("path", { d: "M825 660 H895 L880 620 H840Z", fill: p.warm }, e);
    e = mk("chargeur"); S("rect", { x: 744, y: 806, width: 30, height: 14, rx: 4, fill: p.snow }, e); S("path", { d: "M774 813 q30 0 40 20", stroke: p.ink2, "stroke-width": 4, fill: "none" }, e);
    // cuisine : four en colonne, plaques sur le plan, frigo
    e = mk("four"); cut(e, "rect", { x: 930, y: 600, width: 140, height: 270, fill: p.snow }); S("rect", { x: 945, y: 640, width: 110, height: 100, rx: 6, fill: p.night2 }, e); const ovenIn = S("rect", { x: 953, y: 648, width: 94, height: 84, rx: 4, fill: p.warm, opacity: 0 }, e); S("rect", { x: 1005, y: 612, width: 50, height: 20, rx: 3, fill: p.night }, e); S("rect", { x: 945, y: 760, width: 110, height: 90, rx: 6, fill: p.paper2 }, e);
    cut(B, "rect", { x: 1070, y: 730, width: 120, height: 140, fill: p.wood2 });
    e = mk("plaques"); S("rect", { x: 1066, y: 716, width: 128, height: 16, rx: 3, fill: p.ink }, e); const hob = [1100, 1158].map((x) => S("ellipse", { cx: x, cy: 718, rx: 22, ry: 5, fill: p.danger, opacity: 0 }, e));
    e = mk("frigo"); cut(e, "rect", { x: 1190, y: 520, width: 92, height: 350, rx: 10, fill: p.snow }); S("path", { d: "M1190 640 H1282", stroke: p.mist, "stroke-width": 5 }, e); S("rect", { x: 1266, y: 560, width: 7, height: 50, rx: 3, fill: p.ink2 }, e); S("rect", { x: 1266, y: 660, width: 7, height: 80, rx: 3, fill: p.ink2 }, e);
    // buanderie : sèche-linge sur lave-linge, placard du ballon (porte fermée)
    e = mk("lave_linge"); cut(e, "rect", { x: 1325, y: 730, width: 100, height: 140, rx: 8, fill: p.snow }); S("circle", { cx: 1375, cy: 805, r: 34, fill: p.ink2 }, e); const drum = S("circle", { cx: 1375, cy: 805, r: 25, fill: p.cold, opacity: 0.7 }, e);
    e = mk("seche_linge"); cut(e, "rect", { x: 1325, y: 600, width: 100, height: 126, rx: 8, fill: p.snow }); S("circle", { cx: 1375, cy: 670, r: 30, fill: p.ink2 }, e); S("circle", { cx: 1375, cy: 670, r: 21, fill: p.warm, opacity: 0.6 }, e);
    e = mk("ballon"); const ballGlow = S("ellipse", { cx: 1525, cy: 650, rx: 120, ry: 200, fill: rad(p.warm, 0.6), opacity: 0 }, e); S("rect", { x: 1450, y: 470, width: 150, height: 400, fill: p.wall2 }, e); cut(e, "rect", { x: 1480, y: 500, width: 90, height: 280, rx: 40, fill: p.snow }); S("rect", { x: 1505, y: 640, width: 40, height: 18, rx: 4, fill: p.paper2 }, e); S("path", { d: "M1500 780 v60 M1550 780 v60", stroke: p.ink2, "stroke-width": 8 }, e);
    const door = grp(B); cut(door, "rect", { x: 1450, y: 470, width: 150, height: 400, rx: 4, fill: p.wood }); S("rect", { x: 1466, y: 490, width: 118, height: 160, rx: 4, fill: p.wood2 }, door); S("rect", { x: 1466, y: 680, width: 118, height: 170, rx: 4, fill: p.wood2 }, door); S("circle", { cx: 1580, cy: 670, r: 8, fill: p.warm }, door);
    // voyants (veille) : [x, y, couleur, id, clignote]
    const LED = [[580, 727, p.danger, "tele", 0], [592, 756, p.ok, "box", 1], [604, 756, p.ok, "box", 1.7], [616, 756, p.ok, "box", 2.3], [474, 817, p.cold, "console", 0],
      [1030, 622, p.ok, "four", 0], [759, 813, p.ok, "chargeur", 0], [1410, 742, p.ok, "lave_linge", 0], [1410, 612, p.ok, "seche_linge", 0], [870, 851, p.danger, "multi", 0]];
    const leds = LED.map(([x, y, c, id, bl]) => ({ x, y, id, bl, glow: S("circle", { cx: x, cy: y, r: 16, fill: c, opacity: 0 }, B), dot: S("circle", { cx: x, cy: y, r: 5, fill: c, opacity: 0 }, B) }));
    const clock = text(B, 1030, 628, "12:00", 15, p.ok, { w: 900 }); clock.setAttribute("opacity", 0); clock.setAttribute("data-deco", 1);
    // voile de nuit sur les pièces (sous les voyants)
    const dark = S("rect", { x: 320, y: 440, width: 1280, height: 430, fill: "#0E1621", opacity: 0 }, B);
    for (const l of leds) { B.appendChild(l.glow); B.appendChild(l.dot); }
    B.appendChild(clock);
    // beaucoup de petits appareils (« près de cent »)
    const MANY = ["chargeur", "ampoule", "brosse", "reveil", "enceinte", "imprimante", "decodeur", "barre_son", "expresso", "ordinateur", "lampe", "manette", "telephone_fixe", "wattmetre", "ruban_led", "multiprise"];
    const rm = HF.rng(13), many = sh.many_at != null ? [...Array(46)].map((_, i) => { const x = 340 + rm() * 1240, y = 470 + rm() * 380; return { e: icon(B, MANY[i % MANY.length], x, y, 0.001), x, y, s: 0.22 + rm() * 0.12, d: rm() * 1.6 }; }) : [];
    // focus : halo chaud derrière l'appareil désigné ; tickets ; chaleur ; numéros
    const focusHalo = S("ellipse", { cx: 0, cy: 0, rx: 150, ry: 150, fill: rad(p.warm, 0.55), opacity: 0 }, g);
    g.insertBefore(focusHalo, B.nextSibling);
    const FG = grp(g);
    const tags = (sh.tags || []).map((tg) => {
      const e2 = grp(FG), [x, y] = APP[tg.id] || [960, 540], w = Math.max(120, tg.text.length * 26 + 40);
      cut(e2, "path", { d: `M${-w / 2} -40 h${w} v64 h${-w / 2 + 14} l-14 18 l-14 -18 h${-w / 2 + 14}z`, fill: p.snow }, { d: 5 });
      S("rect", { x: -w / 2, y: -40, width: 10, height: 64, fill: p.danger }, e2);
      text(e2, 5, 6, tg.text, 40, p.ink, { w: 900 });
      return { tg, e: e2, x, y: y - 130 };
    });
    const heats = (sh.heat || []).map((h) => { const [x, y] = APP[h.id] || [960, 540]; return { h, x, y, w: [...Array(3)].map(() => S("path", { d: "", stroke: p.danger, "stroke-width": 6, fill: "none", "stroke-linecap": "round", opacity: 0 }, FG)) }; });
    const counts = (sh.count || []).map((c, i) => { const e2 = grp(FG), [x, y] = APP[c.id] || [960, 540]; cut(e2, "circle", { r: 30, fill: p.danger }, { d: 4 }); text(e2, 0, 13, String(c.n ?? i + 1), 36, p.snow, { w: 900 }); return { c, e: e2, x: x + 40, y: y - 70 }; });
    const label = sh.label ? lisere(text(g, sh.label.x ?? 960, sh.label.y ?? 330, sh.label.text, sh.label.size ?? 60, p.danger, { w: 900, ls: 2 }), p) : null;
    const keep = new Set([].concat(sh.keep || []));
    return (t) => {
      const night = clamp(kv(nightK, t, 1));
      sky.setAttribute("fill", mix("#9CC3D9", "#2B3A4A", night));
      winSky.setAttribute("fill", mix("#9CC3D9", "#1B2638", night));
      moon.setAttribute("opacity", night);
      stars.forEach((s) => s.setAttribute("opacity", 0.5 * night));
      const off = sh.lights_off_at != null ? prog(t, sh.lights_off_at, 0.5) : (sh.lights === false ? 1 : 0);
      dark.setAttribute("opacity", night * (0.25 + 0.5 * off));
      lampGlow.setAttribute("opacity", night * (1 - off));
      shade.setAttribute("fill", off > 0.5 ? p.ink2 : p.warm);
      // voyants : visibles la nuit ou si `leds` ; la multiprise (off_at) coupe télé, console, décodeur, multiprise
      const ledOn = sh.leds != null ? (sh.leds === true ? 1 : prog(t, sh.leds, 0.4)) : night;
      leds.forEach((l) => {
        let v = ledOn;
        if (sh.off_at != null && ["tele", "console", "multi"].includes(l.id) && t >= sh.off_at) v = 0;
        if (sh.box_off_at != null && l.id === "box" && t >= sh.box_off_at && (sh.box_on_at == null || t < sh.box_on_at)) v = 0;
        if (l.bl) v *= (Math.sin(t * 5 + l.bl * 3) > -0.2 ? 1 : 0.25);
        l.dot.setAttribute("opacity", v); l.glow.setAttribute("opacity", v * 0.35 * (1 + 0.2 * Math.sin(t * 2 + l.x)));
      });
      clock.setAttribute("opacity", ledOn);
      screen.setAttribute("fill", sh.tv_on ? p.cold : p.night2);
      if (sh.tv_on) screen.setAttribute("opacity", 0.55 + 0.2 * Math.sin(t * 6) * Math.sin(t * 2.3));
      ovenIn.setAttribute("opacity", sh.oven_on ? 0.5 + 0.15 * Math.sin(t * 3) : 0);
      hob.forEach((h) => h.setAttribute("opacity", sh.hob_on ? 0.8 : 0));
      drum.setAttribute("transform", sh.wash_on ? `rotate(${t * 400} 1375 805)` : "");
      // placard du ballon
      const po = sh.placard_open_at != null ? prog(t, sh.placard_open_at, 0.9, ease.io) : (sh.placard_open ? 1 : 0);
      door.setAttribute("transform", `translate(${1450 * po} 0) scale(${1 - 0.92 * po} 1)`);
      ballGlow.setAttribute("opacity", po * (0.8 + 0.2 * Math.sin(t * 2)));
      // focus et gris
      let fx = null;
      for (const f of sh.focus || []) if (t >= f.at && (f.out == null || t < f.out)) fx = f;
      const dim = sh.dim_at != null ? prog(t, sh.dim_at, 0.6) * (sh.undim_at != null ? 1 - prog(t, sh.undim_at, 0.5) : 1) : 0;
      for (const [id, e2] of Object.entries(A)) {
        const isF = fx && (fx.id === id || (fx.id === "placard" && id === "ballon"));
        e2.setAttribute("opacity", fx ? (isF ? 1 : 0.45) : keep.has(id) ? 1 : 1 - 0.6 * dim);
      }
      if (fx) { const [x, y] = APP[fx.id] || [960, 540]; focusHalo.setAttribute("cx", x); focusHalo.setAttribute("cy", y); focusHalo.setAttribute("opacity", prog(t, fx.at, 0.4) * (0.85 + 0.15 * Math.sin(t * 3))); }
      else focusHalo.setAttribute("opacity", 0);
      tags.forEach((q, i) => { const u = pop(t, q.tg.at, 0.45), o = q.tg.out == null ? 1 : 1 - prog(t, q.tg.out, 0.3); q.e.setAttribute("opacity", t >= q.tg.at ? o : 0); place(q.e, q.x, q.y + Math.sin(t * 1.5 + i) * 4, Math.max(0.01, u)); });
      heats.forEach((q) => { const v = halo(t, q.h.at, q.h.out); q.w.forEach((w, i) => { const ph = (t * 0.6 + i / 3) % 1; w.setAttribute("d", `M${q.x - 30 + i * 30} ${q.y - 70 - ph * 80} q-12 -16 0 -32 q12 -16 0 -32`); w.setAttribute("opacity", v * Math.sin(Math.PI * ph)); }); });
      counts.forEach((q) => { const u = pop(t, q.c.at, 0.4); q.e.setAttribute("opacity", t >= q.c.at ? 1 : 0); place(q.e, q.x, q.y, Math.max(0.01, u)); });
      many.forEach((m) => { const u = pop(t, sh.many_at + m.d, 0.5); m.e.setAttribute("opacity", t >= sh.many_at + m.d ? 1 : 0); place(m.e, m.x, m.y, m.s * Math.max(0.01, u)); });
      if (label) label.setAttribute("opacity", prog(t, sh.label.at ?? sh.at, 0.4));
    };
  }

  // =====================================================================================================
  // classement : la liste du moins cher (en bas) au plus cher (en haut), barres proportionnelles aux euros par an
  //   items [{icon, label, euros, at, out}] dans l'ordre d'affichage, haut → bas ; max (euros de la barre pleine) ;
  //   drape {at, reveal_at, icon, label, euros} : la première place sous un drap rouge, retiré à reveal_at ;
  //   pulse [{i, at}] ; title, title_at ; hors {icon, label, euros, at} : une ligne « hors classement » grise en bas
  // =====================================================================================================
  function classement(g, sh) {
    const p = P();
    paper(g, { seed: 61 });
    const rows = [...(sh.drape ? [{ ...sh.drape, drape: true }] : []), ...(sh.items || [])];
    const n = rows.length + (sh.hors ? 1 : 0), top = sh.title ? 230 : 150, h = Math.min(110, (880 - top) / Math.max(1, n));
    const title = sh.title ? text(g, 960, 150, sh.title, 60, p.ink, { w: 900, ls: -1 }) : null;
    const max = sh.max || Math.max(1, ...rows.map((r) => r.euros || 0));
    const R = rows.map((r, i) => {
      const e = grp(g), y = top + h * (i + 0.5), s = Math.min(0.5, h / 230);
      text(e, 330, y + 16, String(r.rank ?? i + 1), 44, p.ink2, { w: 900 });
      const ic0 = grp(e); (ICON[r.icon] || ICON.question)(ic0, p); place(ic0, 430, y, s);
      let dr = null;
      if (r.drape) { dr = grp(e); ICON.drap(dr, p); place(dr, 430, y, s * 1.15); }
      const lab = text(e, 510, y + 14, r.label || "", (r.label || "").length > 14 ? 30 : 38, p.ink, { anchor: "start", w: 800 });
      cut(e, "rect", { x: 800, y: y - h * 0.28, width: 700, height: h * 0.56, rx: h * 0.28, fill: p.paper2 }, { d: 3 });
      const bar = S("rect", { x: 800, y: y - h * 0.28, width: 0, height: h * 0.56, rx: h * 0.28, fill: r.drape ? p.danger : p.warm }, e);
      const val = text(e, 1530, y + 14, r.euros != null ? `≈ ${r.euros} €` : "", 38, p.ink, { anchor: "start", w: 900 });
      return { r, e, ic0, dr, lab, bar, val, y, s };
    });
    let H = null;
    if (sh.hors) {
      const y = top + h * (rows.length + 0.5), e = grp(g, { opacity: 0 });
      S("path", { d: `M300 ${y - h * 0.5} H1700`, stroke: p.ink2, "stroke-width": 3, "stroke-dasharray": "12 10" }, e);
      icon(e, sh.hors.icon, 430, y, Math.min(0.5, h / 230));
      text(e, 510, y + 14, sh.hors.label || "", 38, p.ink2, { anchor: "start", w: 800 });
      text(e, 1640, y + 14, "hors classement", 34, p.ink2, { anchor: "end", w: 800 });
      H = { e, at: sh.hors.at };
    }
    return (t) => {
      if (title) title.setAttribute("opacity", prog(t, sh.title_at ?? sh.at, 0.5));
      R.forEach((q, i) => {
        const at = q.r.at ?? sh.at, u = prog(t, at, 0.4), out = q.r.out == null ? 1 : 1 - prog(t, q.r.out, 0.3);
        q.e.setAttribute("opacity", u * out); q.e.setAttribute("transform", `translate(${(1 - u) * -40} 0)`);
        const pl = (sh.pulse || []).find((x) => x.i === i && t >= x.at && t < x.at + 2.5);
        const k = pl ? 1 + 0.12 * Math.sin((t - pl.at) * 9) * Math.exp(-(t - pl.at)) : 1;
        place(q.ic0, 430, q.y, q.s * k);
        if (q.dr) {
          const rv = q.r.reveal_at != null ? prog(t, q.r.reveal_at, 0.7, ease.io) : 0;
          q.dr.setAttribute("opacity", 1 - rv); place(q.dr, 430 + rv * 60, q.y - rv * 140, q.s * 1.15, rv * 25);
          q.ic0.setAttribute("opacity", rv);
          q.lab.textContent = rv > 0.5 ? q.r.label || "" : "???";
          q.val.setAttribute("opacity", rv);
          q.bar.setAttribute("width", 700 * clamp((q.r.euros || 0) / max) * prog(t, q.r.reveal_at ?? 1e9, 1.2, ease.io));
          q.bar.setAttribute("opacity", rv > 0 ? 1 : 0);
        } else {
          q.bar.setAttribute("width", 700 * clamp((q.r.euros || 0) / max) * prog(t, at + 0.2, 1.0, ease.io));
          q.val.setAttribute("opacity", prog(t, at + 0.8, 0.4));
        }
      });
      if (H) H.e.setAttribute("opacity", prog(t, H.at ?? sh.at, 0.4));
    };
  }

  // =====================================================================================================
  // balance : balance à deux plateaux ; gauche/droite [{icon, at}] s'empilent ; tilt [{at, v}] (−1 gauche en bas,
  //   +1 droite en bas) ; left_label / right_label {text, at} sous chaque plateau ; title
  //   single : un seul appareil sur un plateau, des pièces sur l'autre (« X sur une balance ; pièces »)
  // =====================================================================================================
  function balance(g, sh) {
    const p = P();
    paper(g, { seed: 67 });
    const title = sh.title ? text(g, 960, 150, sh.title, 60, p.ink, { w: 900, ls: -1 }) : null;
    cut(g, "path", { d: "M900 930 h120 l-20 -40 h-80z", fill: p.ink }, { d: 8 });
    S("rect", { x: 950, y: 420, width: 20, height: 480, rx: 8, fill: p.ink }, g);
    const beam = grp(g);
    S("rect", { x: -560, y: -12, width: 1120, height: 24, rx: 12, fill: p.ink }, beam);
    S("circle", { r: 28, fill: p.ink2 }, beam);
    const pans = [-1, 1].map((sd) => {
      const e = grp(g);
      S("path", { d: "M0 0 L-170 260 M0 0 L170 260", stroke: p.ink2, "stroke-width": 5 }, e);
      cut(e, "path", { d: "M-210 260 h420 q-30 60 -210 60 q-180 0 -210 -60z", fill: p.warm }, { d: 8 });
      return { sd, e, items: [] };
    });
    const L = sh.left || [], Rt = sh.right || [];
    [L, Rt].forEach((list, k) => {
      const pan = pans[k], m = list.length;
      list.forEach((it, i) => {
        const e = grp(pan.e), cols = m > 4 ? 4 : m, row = Math.floor(i / cols), col = i % cols;
        const s = it.s ?? (m > 4 ? 0.5 : m > 1 ? 0.75 : 1.15);
        const x = (col - (Math.min(cols, m - row * cols) - 1) / 2) * (m > 4 ? 100 : 150);
        (ICON[it.icon] || ICON.question)(e, p);
        pan.items.push({ it, e, x, y: 250 - 100 * s - row * (m > 4 ? 105 : 120), s });
      });
    });
    const labs = [sh.left_label, sh.right_label].map((l, k) => l ? { l, e: lisere(text(g, k ? 1520 : 400, 870, l.text, 64, p.danger, { w: 900 }), p) } : null);
    return (t) => {
      if (title) title.setAttribute("opacity", prog(t, sh.title_at ?? sh.at, 0.5));
      const tilt = clamp(kv(sh.tilt, t, 0), -1, 1) * 9 + Math.sin(t * 1.3) * 0.6;
      place(beam, 960, 420, 1, tilt);
      const rr = (tilt * Math.PI) / 180;
      pans.forEach((pn) => {
        const x = 960 + pn.sd * 520 * Math.cos(rr), y = 420 + pn.sd * 520 * Math.sin(rr);
        place(pn.e, x, y, 1);
        pn.items.forEach((q) => { const u = pop(t, q.it.at ?? sh.at, 0.5); q.e.setAttribute("opacity", t >= (q.it.at ?? sh.at) ? 1 : 0); place(q.e, q.x, q.y - (1 - clamp(u)) * 80, q.s * Math.max(0.01, u)); });
      });
      labs.forEach((q) => { if (q) q.e.setAttribute("opacity", prog(t, q.l.at ?? sh.at, 0.4)); });
    };
  }

  // =====================================================================================================
  // regle : carton(s) « RÈGLE N° 1 / N° 2 » ; cards [{n, text (≤ 5 mots), icon, at, flip_at (retourné = règle à
  //   l'envers), blur (flou : annoncée, pas encore dite), unblur_at}] ; 1 ou 2 cartons côte à côte
  // =====================================================================================================
  function regle(g, sh) {
    const p = P();
    paper(g, { seed: 71 });
    const cards = (sh.cards || []).map((c, i, a) => {
      const e = grp(g), inner = grp(e);
      cut(inner, "rect", { x: -380, y: -260, width: 760, height: 520, rx: 22, fill: p.snow }, { d: 14 });
      S("rect", { x: -380, y: -260, width: 760, height: 96, rx: 22, fill: c.n === 2 ? p.cold2 : p.danger }, inner);
      S("rect", { x: -380, y: -190, width: 760, height: 26, fill: c.n === 2 ? p.cold2 : p.danger }, inner);
      text(inner, 0, -192, `RÈGLE N° ${c.n ?? i + 1}`, 52, p.snow, { w: 900, ls: 4 });
      if (c.icon) icon(inner, c.icon, 0, -30, 0.9);
      const words = (c.text || "").split(" "), lines = [];
      let cur = "";
      for (const w of words) { if ((cur + " " + w).trim().length > 20) { lines.push(cur.trim()); cur = w; } else cur += " " + w; }
      if (cur.trim()) lines.push(cur.trim());
      lines.forEach((l, k) => text(inner, 0, 130 + k * 64 - (lines.length - 1) * 20, l.toUpperCase(), 54, p.ink, { w: 900 }));
      const fog = c.blur ? S("rect", { x: -380, y: -164, width: 760, height: 424, rx: 22, fill: p.paper2, opacity: 0.94 }, inner) : null;
      if (fog) text(inner, 0, 80, "?", 200, p.ink2, { w: 900 }).setAttribute("data-fog", 1);
      return { c, e, inner, fog, x: a.length > 1 ? (i ? 1390 : 530) : 960, s: a.length > 1 ? 0.95 : 1.1 };
    });
    return (t) => cards.forEach((q, i) => {
      const u = pop(t, q.c.at ?? sh.at, 0.6), fl = q.c.flip_at != null ? prog(t, q.c.flip_at, 0.7, ease.io) : 0;
      q.e.setAttribute("opacity", clamp(prog(t, q.c.at ?? sh.at, 0.3)));
      place(q.e, q.x, 560 + (1 - clamp(u)) * 60, q.s * Math.max(0.01, u), (i ? 2 : -2) + Math.sin(t * 0.6 + i) * 0.6 + fl * 180);
      if (q.fog) { const v = q.c.unblur_at != null ? 1 - prog(t, q.c.unblur_at, 0.6) : 1; q.fog.setAttribute("opacity", 0.94 * v); q.inner.querySelectorAll("[data-fog]").forEach((x) => x.setAttribute("opacity", v)); }
    });
  }

  // =====================================================================================================
  // veille : une télé en coupe ; à l'intérieur, trois parties restent éveillées (horloge, récepteur infrarouge, wifi)
  //   parts_at [t1, t2, t3] (chacune s'allume), remote_at (une télécommande envoie son signal), flux_at (petite
  //   flèche d'énergie continue depuis la prise), cons (true : console à la place de la télé, barre de mise à jour la nuit)
  // =====================================================================================================
  function veille(g, sh) {
    const p = P();
    paper(g, { seed: 73, fill: "#2B3A4A" });
    const tv = grp(g);
    cut(tv, "rect", { x: 420, y: 230, width: 900, height: 540, rx: 20, fill: p.ink }, { d: 14 });
    S("rect", { x: 450, y: 260, width: 840, height: 480, rx: 10, fill: "#1B2638" }, tv);
    S("rect", { x: 830, y: 770, width: 80, height: 70, fill: p.ink2 }, tv);
    S("rect", { x: 700, y: 836, width: 340, height: 20, rx: 10, fill: p.ink2 }, tv);
    // circuit dessiné (coupe)
    for (let i = 0; i < 7; i++) S("path", { d: `M${500 + i * 110} 300 V${680 - (i % 3) * 60} H${560 + i * 110}`, stroke: p.night2, "stroke-width": 6, fill: "none" }, tv);
    const parts = [
      { x: 620, y: 480, name: "horloge", lab: "horloge" }, { x: 870, y: 520, name: "ir", lab: "récepteur" }, { x: 1120, y: 470, name: "wifi", lab: "réseau" },
    ].map((q, i) => {
      const e = grp(g), glow = S("circle", { cx: q.x, cy: q.y, r: 90, fill: p.warm, opacity: 0 }, e);
      cut(e, "rect", { x: q.x - 60, y: q.y - 50, width: 120, height: 100, rx: 12, fill: p.night2 }, { d: 5 });
      if (q.name === "horloge") text(e, q.x, q.y + 14, "12:00", 34, p.ok, { w: 900 });
      if (q.name === "ir") { S("circle", { cx: q.x, cy: q.y, r: 24, fill: p.danger }, e); }
      if (q.name === "wifi") for (let k = 0; k < 3; k++) S("path", { d: `M${q.x - 16 - k * 14} ${q.y + 10 - k * 10} q${16 + k * 14} ${-20 - k * 10} ${32 + k * 28} 0`, stroke: p.cold, "stroke-width": 7, fill: "none", "stroke-linecap": "round" }, e);
      const lab = lisere(text(e, q.x, q.y + 100, q.lab, 40, p.snow, { w: 800 }), { bg: "#2B3A4A" });
      return { ...q, e, glow, lab, at: (sh.parts_at || [])[i] };
    });
    const led = S("circle", { cx: 1270, cy: 750, r: 9, fill: p.danger }, g);
    const plug = grp(g); S("path", { d: "M1320 700 q120 0 140 120 V940", stroke: p.ink2, "stroke-width": 12, fill: "none" }, plug); cut(plug, "rect", { x: 1430, y: 930, width: 60, height: 50, rx: 8, fill: p.snow }, { d: 4 });
    const flux = [...Array(6)].map(() => S("circle", { r: 8, fill: p.warm, opacity: 0 }, g));
    const remote = grp(g); cut(remote, "rect", { x: -40, y: -110, width: 80, height: 220, rx: 30, fill: p.ink }, { d: 6 }); S("circle", { cx: 0, cy: -70, r: 14, fill: p.danger }, remote); for (let r = 0; r < 3; r++) for (let c = 0; c < 2; c++) S("circle", { cx: -16 + c * 32, cy: -20 + r * 34, r: 8, fill: p.mist }, remote);
    const wave = [...Array(3)].map(() => S("path", { d: "", stroke: p.danger, "stroke-width": 6, fill: "none", opacity: 0 }, g));
    return (t) => {
      led.setAttribute("opacity", 0.75 + 0.25 * Math.sin(t * 3));
      parts.forEach((q, i) => { const v = q.at == null ? 0 : prog(t, q.at, 0.4); q.e.setAttribute("opacity", 0.35 + 0.65 * v); q.glow.setAttribute("opacity", v * (0.28 + 0.08 * Math.sin(t * 3 + i))); q.lab.setAttribute("opacity", v); });
      const fv = sh.flux_at != null ? prog(t, sh.flux_at, 0.5) : 0;
      flux.forEach((f, i) => { const ph = (t * 0.4 + i / 6) % 1; f.setAttribute("cx", 1460 - ph * 140 * (ph < 0.7 ? 1 : 1)); f.setAttribute("cy", 930 - ph * 230); f.setAttribute("opacity", fv * Math.sin(Math.PI * ph)); });
      const rv = sh.remote_at != null ? prog(t, sh.remote_at, 0.5) : 0;
      remote.setAttribute("opacity", rv); place(remote, 1650, 700 + (1 - rv) * 120, 1, -24);
      wave.forEach((w, i) => { const ph = (t * 0.9 + i / 3) % 1; w.setAttribute("d", `M${1600 - ph * 600} ${600 - ph * 70} q-20 30 0 60`); w.setAttribute("opacity", rv * Math.sin(Math.PI * ph) * 0.8); });
    };
  }

  // =====================================================================================================
  // frigo : réfrigérateur en coupe (à gauche) ; la chaleur prise dedans voyage dans le tuyau et ressort par la grille
  //   noire à l'arrière. flow_at (les points rouges circulent), grille_at (grille désignée), wall [{at, v}] (0 loin,
  //   1 collé au mur : la chaleur s'entasse, le moteur transpire), four_at (un four chaud apparaît à côté),
  //   givre [{at, v}] (épaisseur 0-1 dans le congélateur du haut), manteau_at, moteur [{at, v}] (0-1, vibration),
  //   open_at (porte ouverte, lumière), hand_at (une main près de l'arrière, ondes tièdes), air_at (flèches d'air
  //   derrière, quand il est décollé), plat_at (plat fumant posé sur le plan de travail)
  // =====================================================================================================
  function frigo(g, sh) {
    const p = P();
    paper(g, { seed: 79 });
    cut(g, "rect", { x: -200, y: 900, width: 2400, height: 300, fill: p.wood2 }, { d: 0 });
    const wallX = (t) => lerp(1360, 1230, clamp(kv(sh.wall, t, 0)));
    const wall = S("rect", { x: 1360, y: -100, width: 900, height: 1000, fill: p.wall }, g);
    const F = grp(g);
    cut(F, "rect", { x: 620, y: 140, width: 480, height: 760, rx: 24, fill: p.snow }, { d: 12 });
    S("rect", { x: 650, y: 170, width: 420, height: 200, rx: 10, fill: "#DCEAF2" }, F);          // congélateur
    S("rect", { x: 650, y: 400, width: 420, height: 470, rx: 10, fill: "#E8F1F5" }, F);          // frigo
    for (const y of [520, 650, 770]) S("rect", { x: 660, y, width: 400, height: 8, rx: 4, fill: p.mist }, F);
    const food = [["bouteille_gaz", 720, 470, 0.35], ["oeuf", 870, 600, 0.3], ["assiette", 980, 620, 0.35], ["flacon", 760, 730, 0.3], ["bassine", 950, 845, 0.35]];
    for (const [n, x, y, s] of food) icon(F, n === "bouteille_gaz" ? "verre" : n, x, y, s);
    const ice = S("path", { d: "", fill: "#F7FBFD", stroke: "#BFDCEA", "stroke-width": 3 }, F);
    const coat = grp(F, { opacity: 0 }); S("path", { d: "M670 190 h380 v160 h-380z", fill: p.danger, opacity: 0.18 }, coat); text(coat, 860, 290, "manteau", 44, p.danger2, { w: 900 });
    // arrière : tuyau et grille noire, moteur en bas
    const back = grp(g);
    S("path", { d: "M1100 820 H1150 V200 H1180 V820 H1210 V200", stroke: p.ink, "stroke-width": 12, fill: "none", "stroke-linejoin": "round" }, back);
    for (let i = 0; i < 14; i++) S("rect", { x: 1132, y: 220 + i * 42, width: 96, height: 6, fill: p.ink }, back);
    const motor = grp(g); cut(motor, "rect", { x: 1040, y: 820, width: 110, height: 70, rx: 14, fill: p.ink }, { d: 5 }); S("circle", { cx: 1095, cy: 855, r: 18, fill: p.night2 }, motor);
    const sweat = [...Array(3)].map((_, i) => S("path", { d: `M${1050 + i * 40} 806 q8 14 0 22 q-8 -8 0 -22z`, fill: p.cold, opacity: 0 }, g));
    const grilleHi = S("rect", { x: 1120, y: 190, width: 120, height: 640, rx: 12, fill: "none", stroke: p.danger, "stroke-width": 8, opacity: 0 }, g);
    // chaleur : points rouges qui partent de l'intérieur, montent le tuyau, sortent derrière en ondes
    const dots = [...Array(18)].map(() => S("circle", { r: 9, fill: p.danger, opacity: 0 }, g));
    const waves = [...Array(5)].map(() => S("path", { d: "", stroke: p.danger, "stroke-width": 7, fill: "none", "stroke-linecap": "round", opacity: 0 }, g));
    const air = [...Array(3)].map(() => S("path", { d: "", stroke: p.cold, "stroke-width": 7, fill: "none", "stroke-linecap": "round", opacity: 0 }, g));
    const door = grp(g, { opacity: 0 }); cut(door, "path", { d: "M620 140 L420 220 V820 L620 900Z", fill: p.snow }, { d: 8 }); const light = S("rect", { x: 650, y: 400, width: 420, height: 470, fill: p.warm, opacity: 0 }, g);
    const oven = grp(g, { opacity: 0 }); ICON.four(oven, p);
    const hand = grp(g, { opacity: 0 }); S("path", { d: "M0 0 h-90 q-20 0 -20 -20 v-10 q0 -16 20 -16 h60", fill: p.skin, stroke: p.skin2, "stroke-width": 4 }, hand); S("rect", { x: 0, y: -50, width: 220, height: 60, rx: 20, fill: p.pull }, hand);
    const plat = grp(g, { opacity: 0 }); ICON.casserole(plat, p);
    return (t) => {
      const wx = wallX(t), wv = clamp(kv(sh.wall, t, 0));
      wall.setAttribute("x", wx);
      const fl = sh.flow_at != null ? prog(t, sh.flow_at, 0.5) : 0;
      const mot = clamp(kv(sh.moteur, t, 0.3 + 0.5 * wv));
      place(motor, (Math.sin(t * 40) * 3) * mot, 0, 1);
      sweat.forEach((s, i) => s.setAttribute("opacity", wv > 0.5 ? 0.8 * Math.sin(Math.PI * (((t * 0.8) + i / 3) % 1)) : 0));
      grilleHi.setAttribute("opacity", sh.grille_at != null ? prog(t, sh.grille_at, 0.4) * (0.6 + 0.4 * Math.sin(t * 4)) : 0);
      dots.forEach((d, i) => {
        const ph = (t * 0.22 + i / dots.length) % 1;
        let x, y;
        if (ph < 0.35) { const u = ph / 0.35; x = lerp(700 + (i % 5) * 70, 1100, u); y = lerp(450 + (i % 4) * 100, 820, u); }
        else if (ph < 0.8) { const u = (ph - 0.35) / 0.45; x = 1150 + (i % 2) * 30 + Math.sin(u * 20) * 4; y = lerp(820, 220, u); }
        else { const u = (ph - 0.8) / 0.2; x = 1240 + u * Math.max(20, (wx - 1240) * 0.9); y = 220 + (i % 6) * 100; }
        d.setAttribute("cx", x); d.setAttribute("cy", y); d.setAttribute("opacity", fl * 0.9);
      });
      waves.forEach((w, i) => { const ph = (t * 0.5 + i / 5) % 1, x0 = 1250, room = Math.max(30, wx - x0); w.setAttribute("d", `M${x0 + ph * room} ${260 + i * 120} q16 -14 0 -28 q-16 -14 0 -28`); w.setAttribute("opacity", fl * Math.sin(Math.PI * ph) * (0.5 + 0.5 * wv)); });
      const av = sh.air_at != null ? prog(t, sh.air_at, 0.5) : 0;
      air.forEach((a, i) => { const ph = (t * 0.6 + i / 3) % 1; a.setAttribute("d", `M${1260 + ph * 60} ${880 - ph * 700} l0 -40`); a.setAttribute("opacity", av * Math.sin(Math.PI * ph)); });
      const gv = clamp(kv(sh.givre, t, 0)), th = 6 + gv * 44;
      ice.setAttribute("d", gv <= 0 ? "" : `M650 170 h420 v200 h-420z M${650 + th} ${170 + th} v${200 - 2 * th} h${420 - 2 * th} v${-200 + 2 * th}z`);
      ice.setAttribute("fill-rule", "evenodd");
      coat.setAttribute("opacity", sh.manteau_at != null ? prog(t, sh.manteau_at, 0.5) : 0);
      const ov = sh.open_at != null ? prog(t, sh.open_at, 0.5) : 0;
      door.setAttribute("opacity", ov); light.setAttribute("opacity", ov * 0.25);
      const fo = sh.four_at != null ? prog(t, sh.four_at, 0.5) : 0;
      oven.setAttribute("opacity", fo); place(oven, 380, 720, 1.9 * Math.max(0.01, pop(t, sh.four_at ?? 0, 0.5)));
      const hv = sh.hand_at != null ? prog(t, sh.hand_at, 0.5) : 0;
      hand.setAttribute("opacity", hv); place(hand, 1250 + (1 - hv) * 300, 560, 1);
      const pv = sh.plat_at != null ? prog(t, sh.plat_at, 0.5) : 0;
      plat.setAttribute("opacity", pv); place(plat, 360, 820, 1.4);
    };
  }

  // =====================================================================================================
  // machine : lave-linge en coupe ; tambour qui tourne (spin [{at, v}] tours/s), eau froide qui entre (water_at),
  //   résistance sous le tambour qui rougit selon temp [{at, v}] (degrés : 20 froid … 60), cadran affiché, bars_at :
  //   deux barres d'énergie « tambour » (petite) et « chaleur » (énorme) ; essorage_at : eau chassée en gouttes ;
  //   seche (true : sèche-linge, air chaud), vapeur_at
  // =====================================================================================================
  function machine(g, sh) {
    const p = P();
    paper(g, { seed: 83 });
    const M = grp(g);
    cut(M, "rect", { x: 420, y: 160, width: 600, height: 760, rx: 26, fill: p.snow }, { d: 12 });
    S("rect", { x: 420, y: 160, width: 600, height: 120, rx: 26, fill: p.paper2 }, M);
    const dial = grp(M); S("circle", { cx: 900, cy: 220, r: 40, fill: p.snow, stroke: p.ink2, "stroke-width": 6 }, dial);
    const dialTxt = text(M, 760, 236, "30°", 48, p.ink, { w: 900 });
    S("circle", { cx: 720, cy: 590, r: 250, fill: p.ink2 }, M);
    const wclip = `mcw${Math.round((sh.at || 0) * 1000)}`;
    S("circle", { cx: 720, cy: 590, r: 236 }, S("clipPath", { id: wclip }, S("defs", {}, g)));
    const water = S("path", { d: "", fill: p.cold, opacity: 0.55, "clip-path": `url(#${wclip})` }, M);
    const drum = grp(M);
    S("circle", { r: 220, fill: "none", stroke: p.mist, "stroke-width": 10 }, drum);
    for (let i = 0; i < 3; i++) { const a = i * 2.094; S("rect", { x: -14, y: -220, width: 28, height: 50, rx: 8, fill: p.mist, transform: `rotate(${i * 120})` }, drum); }
    const cloth = [p.danger, p.warm, p.ok, p.cold2].map((c, i) => S("path", { d: `M${-110 + i * 60} 60 q30 -50 60 0 q-30 40 -60 0z`, fill: c, opacity: 0.85 }, drum));
    const res = S("rect", { x: 560, y: 850, width: 320, height: 26, rx: 13, fill: p.ink }, M);
    const resGlow = S("ellipse", { cx: 720, cy: 860, rx: 220, ry: 60, fill: p.danger, opacity: 0 }, M);
    const motor = grp(M); cut(motor, "rect", { x: 900, y: 780, width: 90, height: 80, rx: 12, fill: p.ink }, { d: 4 });
    const inlet = [...Array(5)].map(() => S("circle", { r: 9, fill: p.cold, opacity: 0 }, g));
    const drops = [...Array(14)].map(() => S("circle", { r: 7, fill: p.cold, opacity: 0 }, g));
    const steam = [...Array(4)].map(() => S("path", { d: "", stroke: p.mist, "stroke-width": 10, fill: "none", "stroke-linecap": "round", opacity: 0 }, g));
    // barres d'énergie (à droite)
    const bars = grp(g, { opacity: 0 });
    const bar1 = S("rect", { x: 1200, y: 760, width: 120, height: 0, rx: 10, fill: p.ink2 }, bars), bar2 = S("rect", { x: 1440, y: 760, width: 120, height: 0, rx: 10, fill: p.danger }, bars);
    lisere(text(bars, 1260, 830, "tambour", 40, p.ink, { w: 800 }), p); lisere(text(bars, 1500, 830, "chaleur", 40, p.danger, { w: 900 }), p);
    S("path", { d: "M1160 760 H1620", stroke: p.ink, "stroke-width": 5 }, bars);
    return (t) => {
      const temp = kv(sh.temp, t, 30), hot = clamp((temp - 20) / 40);
      dialTxt.textContent = `${Math.round(temp / 10) * 10}°`;
      dial.setAttribute("transform", `rotate(${-60 + hot * 120} 900 220)`);
      const spin = kv(sh.spin, t, 0.6), ang = (sh._a = (sh._a ?? 0)); // angle intégré approximatif
      drum.setAttribute("transform", `translate(720 590) rotate(${(t * spin * 360) % 360})`);
      cloth.forEach((c, i) => c.setAttribute("transform", spin > 2 ? `translate(${Math.sin(i * 1.6) * 120} ${Math.cos(i * 1.6) * 120})` : ""));
      const wl = sh.water_at != null ? prog(t, sh.water_at, 2.5, ease.io) : sh.water === false ? 0 : 1;
      const lvl = 840 - 170 * wl;
      water.setAttribute("d", wl <= 0 ? "" : `M480 ${lvl} q60 ${-10 * Math.sin(t * 3)} 120 0 t120 0 t120 0 t120 0 t120 0 V840 q-240 70 -480 0z`);
      water.setAttribute("fill", mix(p.cold, p.danger, hot * 0.55));
      resGlow.setAttribute("opacity", hot * (0.35 + 0.1 * Math.sin(t * 5)));
      res.setAttribute("fill", mix(p.ink, p.danger, hot));
      res.setAttribute("height", 26 + hot * 14);
      place(motor, Math.sin(t * 50) * 2, 0, 1);
      const wi = sh.water_at != null ? halo(t, sh.water_at, sh.water_at + 3) : 0;
      inlet.forEach((d, i) => { const ph = (t * 1.2 + i / 5) % 1; d.setAttribute("cx", 470 + ph * 90); d.setAttribute("cy", 300 + ph * 300); d.setAttribute("opacity", wi * 0.9); });
      const es = sh.essorage_at != null ? prog(t, sh.essorage_at, 0.4) : 0;
      drops.forEach((d, i) => { const ph = (t * 0.9 + i / 14) % 1, a = i * 0.45; d.setAttribute("cx", 720 + Math.cos(a) * (230 + ph * 260)); d.setAttribute("cy", 590 + Math.sin(a) * (230 + ph * 260)); d.setAttribute("opacity", es * (1 - ph)); });
      const sv = sh.vapeur_at != null ? prog(t, sh.vapeur_at, 0.5) : 0;
      steam.forEach((s, i) => { const ph = (t * 0.4 + i / 4) % 1; s.setAttribute("d", `M${600 + i * 80} ${160 - ph * 120} q-16 -20 0 -40 q16 -20 0 -40`); s.setAttribute("opacity", sv * Math.sin(Math.PI * ph) * 0.8); });
      const bv = sh.bars_at != null ? prog(t, sh.bars_at, 0.4) : 0;
      bars.setAttribute("opacity", bv);
      const h1 = 60 * prog(t, sh.bars_at ?? 1e9, 0.8), h2 = 480 * prog(t, (sh.bars2_at ?? (sh.bars_at ?? 1e9) + 0.8), 1.2, ease.io);
      bar1.setAttribute("y", 760 - h1); bar1.setAttribute("height", h1); bar2.setAttribute("y", 760 - h2); bar2.setAttribute("height", h2);
    };
  }

  // =====================================================================================================
  // ballon : chauffe-eau en coupe ; eau chaude (orange) en haut, froide en bas ; résistance en bas (chauffe [{at, v}]) ;
  //   leak_at (la chaleur fuit par la paroi, flèches) ; housse_at (couverture isolante : fuites réduites) ;
  //   tirage_at / tirage_out (l'eau chaude part par le haut, l'eau froide entre en bas et refroidit le ballon) ;
  //   compteur (true : petit compteur qui tourne) ; placard (true : cadre de placard autour, porte ouverte) ; night
  // =====================================================================================================
  function ballon(g, sh) {
    const p = P();
    paper(g, { seed: 89, fill: sh.night ? "#2B3A4A" : null });
    if (sh.placard) { cut(g, "rect", { x: 640, y: 80, width: 640, height: 900, rx: 6, fill: p.wall2 }, { d: 10 }); S("rect", { x: 670, y: 110, width: 580, height: 840, fill: p.wall }, g); }
    const T = grp(g);
    const housse = S("rect", { x: 738, y: 128, width: 444, height: 744, rx: 200, fill: p.danger, opacity: 0 }, T);
    cut(T, "rect", { x: 760, y: 150, width: 400, height: 700, rx: 180, fill: p.snow }, { d: 12 });
    const defs = S("defs", {}, g), id = `blg${Math.round((sh.at || 0) * 1000)}`;
    const lg = S("linearGradient", { id, x1: 0, y1: 0, x2: 0, y2: 1 }, defs);
    const st = [S("stop", { offset: 0, "stop-color": p.danger }, lg), S("stop", { offset: 0.65, "stop-color": p.warm }, lg), S("stop", { offset: 1, "stop-color": p.cold }, lg)];
    const clip = S("clipPath", { id: id + "c" }, defs); S("rect", { x: 790, y: 180, width: 340, height: 640, rx: 160 }, clip);
    const water = S("rect", { x: 790, y: 180, width: 340, height: 640, fill: `url(#${id})`, "clip-path": `url(#${id}c)` }, T);
    const res = S("path", { d: "M880 760 h160 v20 h-140 v20 h140", stroke: p.ink, "stroke-width": 12, fill: "none", "stroke-linejoin": "round" }, T);
    S("path", { d: "M860 850 v120 M1060 850 v120", stroke: p.ink2, "stroke-width": 18 }, T);
    S("path", { d: "M1060 970 h200", stroke: p.danger, "stroke-width": 18 }, T); S("path", { d: "M860 970 h-200", stroke: p.cold, "stroke-width": 18 }, T);
    const leaks = [...Array(8)].map(() => S("path", { d: "", stroke: p.danger, "stroke-width": 8, fill: "none", "stroke-linecap": "round", opacity: 0 }, g));
    const hotOut = [...Array(6)].map(() => S("circle", { r: 11, fill: p.danger, opacity: 0 }, g));
    const coldIn = [...Array(6)].map(() => S("circle", { r: 11, fill: p.cold, opacity: 0 }, g));
    const meter = sh.compteur ? grp(g) : null;
    if (meter) { cut(meter, "rect", { x: -120, y: -60, width: 240, height: 120, rx: 16, fill: p.ink }); meter.txt = text(meter, 0, 22, "00000", 60, p.ok, { w: 900 }); }
    return (t) => {
      const ch = clamp(kv(sh.chauffe, t, 0));
      res.setAttribute("stroke", mix(p.ink, p.danger, ch));
      const tir = sh.tirage_at != null ? halo(t, sh.tirage_at, sh.tirage_out) : 0;
      const cold = sh.tirage_at != null ? clamp((t - sh.tirage_at) / 4) * (sh.tirage_out != null ? 1 - prog(t, sh.tirage_out + (sh.rechauffe ?? 3), 2) : 1) : 0;
      st[1].setAttribute("offset", 0.65 - 0.4 * cold); st[2].setAttribute("offset", 1 - 0.3 * cold);
      const lk = sh.leak_at != null ? prog(t, sh.leak_at, 0.5) : 0, hs = sh.housse_at != null ? prog(t, sh.housse_at, 0.6) : 0;
      housse.setAttribute("opacity", hs * 0.85);
      leaks.forEach((l, i) => { const ph = (t * 0.45 + i / 8) % 1, sd = i % 2 ? 1 : -1, y = 240 + (i >> 1) * 140, x0 = sd > 0 ? 1170 : 750; l.setAttribute("d", `M${x0 + sd * ph * 160} ${y} q${sd * 14} -14 0 -28 q${sd * -14} -14 0 -28`); l.setAttribute("opacity", lk * Math.sin(Math.PI * ph) * (1 - 0.75 * hs) * (y < 600 ? 1 : 0.5)); });
      hotOut.forEach((d, i) => { const ph = (t * 0.7 + i / 6) % 1; d.setAttribute("cx", 1060 + ph * 300); d.setAttribute("cy", ph < 0.3 ? 860 + ph * 360 : 970); d.setAttribute("opacity", tir); });
      coldIn.forEach((d, i) => { const ph = (t * 0.7 + i / 6) % 1; d.setAttribute("cx", 560 + ph * 300); d.setAttribute("cy", ph > 0.7 ? 970 - (ph - 0.7) * 400 : 970); d.setAttribute("opacity", tir); });
      if (meter) { place(meter, 1540, 220, 1); meter.txt.textContent = String(Math.floor(1200 + t * 3.1)).padStart(5, "0"); }
    };
  }

  // =====================================================================================================
  // casserole : sur une plaque ; sans couvercle la chaleur s'envole avec la vapeur (flèches rouges) ; lid_at :
  //   le couvercle se pose ; jauge d'énergie à droite (100 % → 75 % au couvercle) ; off_at : la plaque s'éteint
  //   (bouton sur zéro), la cuisson continue sur la chaleur restante
  // =====================================================================================================
  function casserole(g, sh) {
    const p = P();
    paper(g, { seed: 97 });
    cut(g, "rect", { x: 300, y: 760, width: 1000, height: 220, rx: 10, fill: p.wood2 }, { d: 8 });
    cut(g, "rect", { x: 420, y: 720, width: 760, height: 50, rx: 8, fill: p.ink }, { d: 5 });
    const plate = S("ellipse", { cx: 800, cy: 722, rx: 240, ry: 18, fill: p.danger }, g);
    const pan = grp(g);
    cut(pan, "path", { d: "M560 470 h480 v190 q0 60 -60 60 h-360 q-60 0 -60 -60z", fill: p.mist }, { d: 8 });
    S("rect", { x: 1040, y: 520, width: 260, height: 30, rx: 15, fill: p.ink }, pan);
    S("rect", { x: 540, y: 455, width: 520, height: 28, rx: 14, fill: p.ink2 }, pan);
    const lid = grp(g); cut(lid, "path", { d: "M-270 0 q270 -170 540 0z", fill: p.mist }, { d: 6 }); S("rect", { x: -40, y: -110, width: 80, height: 34, rx: 17, fill: p.ink }, lid);
    const steam = [...Array(6)].map(() => S("path", { d: "", stroke: p.mist, "stroke-width": 16, fill: "none", "stroke-linecap": "round", opacity: 0 }, g));
    const arrows = [...Array(4)].map(() => S("path", { d: "", stroke: p.danger, "stroke-width": 10, fill: "none", "stroke-linecap": "round", "stroke-linejoin": "round", opacity: 0 }, g));
    const knob = grp(g); cut(knob, "circle", { r: 44, fill: p.snow }, { d: 4 }); S("path", { d: "M0 0 V-36", stroke: p.ink, "stroke-width": 10, "stroke-linecap": "round" }, knob);
    const gauge = grp(g); cut(gauge, "rect", { x: 0, y: 0, width: 110, height: 520, rx: 20, fill: p.paper2 }, { d: 5 }); const gFill = S("rect", { x: 0, y: 0, width: 110, height: 520, rx: 20, fill: p.danger }, gauge);
    const gTxt = lisere(text(gauge, 55, 590, "100 %", 50, p.ink, { w: 900 }), p);
    return (t) => {
      const l = sh.lid_at != null ? prog(t, sh.lid_at, 0.6, ease.io) : sh.lid ? 1 : 0;
      place(lid, 800 + (1 - l) * 520, 455 - (1 - l) * 40, 1, (1 - l) * 18);
      lid.setAttribute("opacity", sh.lid_at != null || sh.lid ? 1 : 0);
      const off = sh.off_at != null ? prog(t, sh.off_at, 1.2) : 0;
      plate.setAttribute("opacity", (0.85 + 0.1 * Math.sin(t * 6)) * (1 - 0.8 * off));
      steam.forEach((s, i) => { const ph = (t * 0.5 + i / 6) % 1; s.setAttribute("d", `M${640 + i * 64} ${430 - ph * 260} q-20 -30 0 -60 q20 -30 0 -60`); s.setAttribute("opacity", (1 - 0.85 * l) * Math.sin(Math.PI * ph) * 0.7); });
      const av = sh.arrows_at != null ? prog(t, sh.arrows_at, 0.4) : 0;
      arrows.forEach((a, i) => { const ph = (t * 0.6 + i / 4) % 1, x = 680 + i * 80; a.setAttribute("d", `M${x} ${400 - ph * 240} v-60 m-18 18 l18 -18 l18 18`); a.setAttribute("opacity", av * (1 - l) * Math.sin(Math.PI * ph)); });
      place(knob, 1240, 870, 1, -off * 120);
      gauge.setAttribute("opacity", sh.gauge === false ? 0 : 1); place(gauge, 1480, 200, 1);
      const lvl = 1 - 0.25 * l; gFill.setAttribute("y", 520 * (1 - lvl)); gFill.setAttribute("height", 520 * lvl);
      gTxt.textContent = `${Math.round(lvl * 100)} %`;
    };
  }

  // =====================================================================================================
  // hiver : maison en coupe, nuit d'hiver ; radiateurs rouges ; la chaleur fuit par les murs, d'autant plus que l'écart
  //   intérieur/extérieur est grand ; temp [{at, v}] (degrés intérieurs, affichés sur le thermostat), ext (défaut 0) ;
  //   humide_at (tache d'humidité), courant_at (courant d'air sous la porte), volets_at (volets fermés), coins_at
  //   (pièces qui s'envolent par les murs)
  // =====================================================================================================
  function hiver(g, sh) {
    const p = P();
    S("rect", { x: -1200, y: -900, width: 4320, height: 2880, fill: "#2B3A4A" }, g);
    paper(grp(g, { opacity: 0.3 }), { seed: 101, fill: "none" });
    cut(g, "path", { d: "M-600 880 Q480 850 960 872 T2520 860 V1600 H-600Z", fill: p.snow }, { d: 0 });
    const H = grp(g);
    cut(H, "rect", { x: 560, y: 340, width: 800, height: 540, fill: p.wall }, { d: 14 });
    cut(H, "path", { d: "M520 350 L960 120 L1400 350Z", fill: p.wood }, { d: 10 });
    S("rect", { x: 600, y: 380, width: 720, height: 470, fill: p.paper }, H);
    S("rect", { x: 950, y: 380, width: 20, height: 470, fill: p.wall2 }, H);
    const shutters = [700, 1100].map((x) => { const w = grp(H); cut(w, "rect", { x: x - 70, y: 440, width: 140, height: 130, rx: 4, fill: "#1B2638" }); const v = S("rect", { x: x - 70, y: 440, width: 140, height: 0, fill: p.wood2 }, w); return v; });
    const rads = [[700, 760], [1100, 760]].map(([x, y]) => { const e = grp(H); ICON.radiateur_elec(e, p); place(e, x, y, 0.8); return e; });
    const radGlow = [[700, 760], [1100, 760]].map(([x, y]) => S("ellipse", { cx: x, cy: y - 40, rx: 160, ry: 120, fill: p.danger, opacity: 0.15 }, H));
    const thermo = grp(g); cut(thermo, "rect", { x: -110, y: -140, width: 220, height: 280, rx: 30, fill: p.snow }, { d: 8 }); S("circle", { cy: -20, r: 80, fill: p.paper2 }, thermo); const tTxt = text(thermo, 0, 4, "20°", 76, p.ink, { w: 900 });
    const arrows = [...Array(10)].map(() => S("path", { d: "", stroke: p.danger, "stroke-linecap": "round", "stroke-linejoin": "round", fill: "none", opacity: 0 }, g));
    const humid = S("ellipse", { cx: 640, cy: 470, rx: 60, ry: 80, fill: "#7C8B6A", opacity: 0 }, g);
    const draft = [...Array(3)].map(() => S("path", { d: "", stroke: p.cold, "stroke-width": 7, fill: "none", "stroke-linecap": "round", opacity: 0 }, g));
    const coins = [...Array(8)].map(() => { const e = grp(g, { opacity: 0 }); ICON.euro(e, p); return e; });
    const flakes = [...Array(60)].map((_, i) => ({ e: S("circle", { r: 2 + (i % 4), fill: p.snow, opacity: 0.85 }, g), x: (i * 137) % 2000 - 40, y0: (i * 71) % 1080, v: 30 + (i % 7) * 8 }));
    return (t) => {
      const temp = kv(sh.temp, t, 20), ext = sh.ext ?? 0, k = clamp((temp - ext) / 20, 0, 1.3);
      tTxt.textContent = `${Math.round(temp)}°`;
      place(thermo, 1640, 360, 1);
      const fv = sh.fuite_at != null ? prog(t, sh.fuite_at, 0.6) : 1;
      arrows.forEach((a, i) => {
        const ph = (t * 0.45 + i / 10) % 1, sd = i % 2 ? 1 : -1, y = 420 + ((i >> 1) % 5) * 90, x0 = sd > 0 ? 1360 : 560;
        a.setAttribute("d", `M${x0 + sd * ph * 200} ${y} h${sd * 50} m${sd * -16} -14 l${sd * 16} 14 l${sd * -16} 14`);
        a.setAttribute("stroke-width", 4 + 12 * k); a.setAttribute("opacity", fv * Math.sin(Math.PI * ph) * clamp(k * 1.2));
      });
      radGlow.forEach((r) => r.setAttribute("opacity", 0.1 + 0.12 * k + 0.03 * Math.sin(t * 3)));
      const vo = sh.volets_at != null ? prog(t, sh.volets_at, 1.0, ease.io) : 0;
      shutters.forEach((v) => v.setAttribute("height", 130 * vo));
      humid.setAttribute("opacity", sh.humide_at != null ? 0.6 * prog(t, sh.humide_at, 0.8) : 0);
      const dv = sh.courant_at != null ? prog(t, sh.courant_at, 0.5) : 0;
      draft.forEach((d, i) => { const ph = (t * 0.8 + i / 3) % 1; d.setAttribute("d", `M${1380 - ph * 260} ${840 - i * 12} q-30 -10 -60 0`); d.setAttribute("opacity", dv * Math.sin(Math.PI * ph)); });
      const cv = sh.coins_at != null ? prog(t, sh.coins_at, 0.5) : 0;
      coins.forEach((c, i) => { const ph = (t * 0.35 + i / 8) % 1, sd = i % 2 ? 1 : -1; c.setAttribute("opacity", cv * Math.sin(Math.PI * ph)); place(c, (sd > 0 ? 1400 : 520) + sd * ph * 300, 500 + (i % 4) * 80 - ph * 200, 0.4); });
      flakes.forEach((f, i) => { f.e.setAttribute("cx", f.x + Math.sin(t * 0.8 + i) * 14); f.e.setAttribute("cy", (f.y0 + t * f.v) % 1100 - 20); });
    };
  }

  // =====================================================================================================
  // ecran : petite télé, puis la même avec la diagonale doublée ; diag_at (flèche diagonale qui double), w_at (largeur),
  //   h_at (hauteur), grid_at (la petite tient 4 fois dans la grande : carreaux), fill_at (les carreaux s'allument un à un)
  // =====================================================================================================
  function ecran(g, sh) {
    const p = P();
    paper(g, { seed: 103 });
    const X = 540, Y = 200, W = 840, Hh = 480;
    const big = grp(g); cut(big, "rect", { x: X - 20, y: Y - 20, width: W + 40, height: Hh + 40, rx: 16, fill: p.ink }, { d: 12 }); S("rect", { x: X, y: Y, width: W, height: Hh, fill: "#1B2638" }, big); S("rect", { x: X + W / 2 - 30, y: Y + Hh + 20, width: 60, height: 70, fill: p.ink2 }, big);
    const tiles = [0, 1, 2, 3].map((i) => S("rect", { x: X + (i % 2) * W / 2 + 6, y: Y + Math.floor(i / 2) * Hh / 2 + 6, width: W / 2 - 12, height: Hh / 2 - 12, rx: 6, fill: p.cold, opacity: 0 }, g));
    const grid = S("path", { d: `M${X + W / 2} ${Y} V${Y + Hh} M${X} ${Y + Hh / 2} H${X + W}`, stroke: p.warm, "stroke-width": 8, "stroke-dasharray": "18 12", opacity: 0 }, g);
    const small = grp(g); cut(small, "rect", { x: -10, y: -10, width: W / 2 + 20, height: Hh / 2 + 20, rx: 10, fill: p.ink }, { d: 8 }); S("rect", { x: 0, y: 0, width: W / 2, height: Hh / 2, fill: p.cold, opacity: 0.6 }, small);
    const arr = (d, c) => S("path", { d, stroke: c, "stroke-width": 12, fill: "none", "stroke-linecap": "round", opacity: 0 }, g);
    const diag = arr(`M${X} ${Y + Hh} L${X + W} ${Y}`, p.danger), wA = arr(`M${X} ${Y + Hh + 100} H${X + W}`, p.ink), hA = arr(`M${X - 70} ${Y} V${Y + Hh}`, p.ink);
    const lab = (x, y, s, c) => { const e = lisere(text(g, x, y, s, 56, c, { w: 900 }), p); e.setAttribute("opacity", 0); return e; };
    const dL = lab(X + W / 2 + 80, Y + Hh / 2 - 30, "× 2", p.danger), wL = lab(X + W / 2, Y + Hh + 165, "× 2", p.ink), hL = lab(X - 160, Y + Hh / 2 + 20, "× 2", p.ink), gL = lab(1600, 520, "× 4", p.danger);
    gL.setAttribute("font-size", 140);
    return (t) => {
      const bv = sh.big_at != null ? prog(t, sh.big_at, 0.6) : 1;
      big.setAttribute("opacity", bv);
      place(small, X + (sh.grid_at != null && t >= sh.grid_at ? 0 : W / 4), Y + (sh.grid_at != null && t >= sh.grid_at ? 0 : Hh / 4), 1);
      const dv = sh.diag_at != null ? prog(t, sh.diag_at, 0.8, ease.io) : 0;
      diag.setAttribute("opacity", dv > 0 ? 1 : 0); diag.setAttribute("stroke-dasharray", `${1000 * dv} 2000`); dL.setAttribute("opacity", prog(t, (sh.diag_at ?? 1e9) + 0.6, 0.4));
      const wv = sh.w_at != null ? prog(t, sh.w_at, 0.6) : 0; wA.setAttribute("opacity", wv); wL.setAttribute("opacity", wv);
      const hv = sh.h_at != null ? prog(t, sh.h_at, 0.6) : 0; hA.setAttribute("opacity", hv); hL.setAttribute("opacity", hv);
      const gv = sh.grid_at != null ? prog(t, sh.grid_at, 0.5) : 0; grid.setAttribute("opacity", gv); gL.setAttribute("opacity", gv);
      tiles.forEach((q, i) => q.setAttribute("opacity", sh.fill_at != null ? 0.6 * prog(t, sh.fill_at + i * 0.45, 0.3) * (0.85 + 0.15 * Math.sin(t * 5 + i)) : 0));
    };
  }

  // =====================================================================================================
  // mitigeur : robinet de cuisine, manette pos [{at, v}] (−1 chaud à gauche, 0 milieu, +1 froid à droite) ;
  //   open_at / close_at (l'eau coule) ; tuyau jusqu'au ballon (à droite) : eau chaude qui part (rouge) si pos < 0,5 ;
  //   refroidit_at (l'eau chaude bleuit dans le tuyau) ; cold_in_at (eau froide qui entre dans le ballon, résistance
  //   rouge) ; verre_at (un verre sous le robinet) ; hand_at (une main pousse la manette)
  // =====================================================================================================
  function mitigeur(g, sh) {
    const p = P();
    paper(g, { seed: 107 });
    cut(g, "rect", { x: 200, y: 700, width: 900, height: 60, rx: 10, fill: p.mist }, { d: 6 });
    cut(g, "path", { d: "M320 760 h600 l-30 160 h-540z", fill: p.paper2 }, { d: 6 });
    const tap = grp(g);
    cut(tap, "path", { d: "M600 700 V430 q0 -110 120 -110 h80 v50 h-80 q-60 0 -60 60 V700z", fill: p.mist }, { d: 8 });
    const handle = grp(g); S("path", { d: "M0 0 L0 -130", stroke: p.ink, "stroke-width": 26, "stroke-linecap": "round" }, handle); S("circle", { r: 34, fill: p.ink2 }, handle);
    const stream = S("rect", { x: 770, y: 370, width: 30, height: 0, rx: 12, fill: p.cold, opacity: 0.8 }, g);
    const glass = grp(g, { opacity: 0 }); ICON.verre(glass, p);
    const pipe = S("path", { d: "M630 760 V980 H1500 V820", stroke: p.ink2, "stroke-width": 26, fill: "none", "stroke-linejoin": "round" }, g);
    const flow = [...Array(10)].map(() => S("circle", { r: 11, fill: p.danger, opacity: 0 }, g));
    const tank = grp(g); ICON.ballon(tank, p); place(tank, 1500, 600, 2.1);
    const resG = S("ellipse", { cx: 1500, cy: 720, rx: 90, ry: 40, fill: p.danger, opacity: 0 }, g);
    const coldIn = [...Array(5)].map(() => S("circle", { r: 10, fill: p.cold, opacity: 0 }, g));
    const labs = [["CHAUD", 470, p.danger], ["FROID", 830, p.cold2]].map(([s, x, c]) => lisere(text(g, x, 250, s, 44, c, { w: 900 }), p));
    const hand = grp(g, { opacity: 0 }); S("circle", { r: 34, fill: p.skin, stroke: p.skin2, "stroke-width": 4 }, hand); S("rect", { x: 20, y: -30, width: 200, height: 60, rx: 22, fill: p.pull }, hand);
    return (t) => {
      const pos = clamp(kv(sh.pos, t, 0), -1, 1);
      place(handle, 660, 330, 1, pos * 50);
      const hv = sh.hand_at != null ? halo(t, sh.hand_at, sh.hand_at + 2.5) : 0;
      hand.setAttribute("opacity", hv); const a = (pos * 50 * Math.PI) / 180; place(hand, 660 + 130 * Math.sin(a), 330 - 130 * Math.cos(a), 1);
      const on = sh.open_at != null ? halo(t, sh.open_at, sh.close_at) : 0;
      stream.setAttribute("height", 330 * on);
      const hot = pos < 0.5;
      const ref = sh.refroidit_at != null ? prog(t, sh.refroidit_at, 1.2) : 0;
      stream.setAttribute("fill", hot ? mix(p.danger, p.cold, Math.max(ref, 0.6 * (pos + 1) / 1.5)) : p.cold);
      flow.forEach((f, i) => {
        const ph = (t * 0.35 + i / 10) % 1; let x, y;
        if (ph < 0.15) { x = 1500; y = 820 + ph / 0.15 * 160; } else if (ph < 0.85) { x = 1500 - (ph - 0.15) / 0.7 * 870; y = 980; } else { x = 630; y = 980 - (ph - 0.85) / 0.15 * 220; }
        f.setAttribute("cx", x); f.setAttribute("cy", y); f.setAttribute("opacity", on * (hot ? 0.9 : 0)); f.setAttribute("fill", mix(p.danger, p.cold, ref * clamp((1500 - x) / 870)));
      });
      const ci = sh.cold_in_at != null ? prog(t, sh.cold_in_at, 0.5) : 0;
      coldIn.forEach((c, i) => { const ph = (t * 0.6 + i / 5) % 1; c.setAttribute("cx", 1800 - ph * 250); c.setAttribute("cy", 760); c.setAttribute("opacity", ci * Math.sin(Math.PI * ph)); });
      resG.setAttribute("opacity", ci * (0.4 + 0.15 * Math.sin(t * 5)));
      glass.setAttribute("opacity", sh.verre_at != null ? prog(t, sh.verre_at, 0.4) : 0); place(glass, 785, 610, 0.9);
      labs.forEach((l) => l.setAttribute("opacity", sh.labels === false ? 0 : 1));
    };
  }

  // =====================================================================================================
  // courbe : puissance au fil d'une semaine ; le four = un pic très haut et très court (spike_at), la box = une ligne
  //   basse qui ne s'arrête jamais (line_at) ; aire_at : les deux aires se remplissent (l'énergie = surface) ;
  //   labels (true) ; compare_at : deux tas de pièces sous le graphe
  // =====================================================================================================
  function courbe(g, sh) {
    const p = P();
    paper(g, { seed: 109 });
    const X0 = 260, X1 = 1560, Y0 = 860, Ymax = 200;
    S("path", { d: `M${X0} ${Ymax - 20} V${Y0} H${X1 + 40}`, stroke: p.ink, "stroke-width": 8, fill: "none", "stroke-linecap": "round" }, g);
    lisere(text(g, X1 + 50, Y0 + 14, "temps", 40, p.ink2, { w: 800, anchor: "start" }), p);
    lisere(text(g, X0 + 10, Ymax - 40, "puissance", 40, p.ink2, { w: 800, anchor: "start" }), p);
    const sx = X0 + 0.42 * (X1 - X0), sw = 34;
    const spikeA = S("path", { d: `M${sx} ${Y0} V${Ymax + 40} h${sw} V${Y0}z`, fill: p.danger, opacity: 0 }, g);
    const spike = S("path", { d: `M${X0} ${Y0} H${sx} V${Ymax + 40} h${sw} V${Y0} H${X1}`, stroke: p.danger, "stroke-width": 10, fill: "none", "stroke-linejoin": "round" }, g);
    const lineY = Y0 - 55;
    const lineA = S("path", { d: `M${X0} ${Y0} V${lineY} H${X1} V${Y0}z`, fill: p.cold, opacity: 0 }, g);
    const line = S("path", { d: `M${X0} ${lineY} H${X1}`, stroke: p.cold2, "stroke-width": 10, fill: "none" }, g);
    const lf = lisere(text(g, sx + sw + 30, Ymax + 90, "four", 54, p.danger, { w: 900, anchor: "start" }), p);
    const lb = lisere(text(g, X1 - 20, lineY - 30, "box", 54, p.cold2, { w: 900, anchor: "end" }), p);
    const L1 = spike.getTotalLength ? 2600 : 2600;
    return (t) => {
      const s = sh.spike_at != null ? prog(t, sh.spike_at, 1.2, ease.io) : 0, l = sh.line_at != null ? prog(t, sh.line_at, 1.6, ease.io) : 0;
      spike.setAttribute("stroke-dasharray", `${L1 * s} ${L1}`); spike.setAttribute("opacity", s > 0 ? 1 : 0);
      line.setAttribute("stroke-dasharray", `${1400 * l} 2000`); line.setAttribute("opacity", l > 0 ? 1 : 0);
      lf.setAttribute("opacity", s); lb.setAttribute("opacity", l);
      const a = sh.aire_at != null ? prog(t, sh.aire_at, 0.8) : 0;
      spikeA.setAttribute("opacity", 0.45 * a); lineA.setAttribute("opacity", 0.45 * a);
    };
  }

  const NEW = { appart, classement, balance, regle, veille, frigo, machine, ballon, casserole, hiver, ecran, mitigeur, courbe };
  // même habillage que flat2d_fr.js : la clé `paul` pose le personnage par-dessus la scène
  const avecPaul = (f) => (g, sh) => {
    const d = f(g, sh);
    if (!sh.paul) return d;
    const ps = sh.paul.s || 1;
    const dp = paul(g, { y: 1086 - 210 * ps, s: ps, ...sh.paul });
    return (t) => { d(t); dp(t); };
  };
  HF.flat2dKinds = { ...(HF.flat2dKinds || {}), ...Object.fromEntries(Object.entries(NEW).map(([k, f]) => [k, avecPaul(f)])) };
})();
