// Chaîne FR, papier « enrichi » (h, 19/11, docs/chaine_fr/percer_longue_fr_2026-11-19.md §5.2) : des pièces pleines
// (mur en dégradé, sol, fenêtre au moment de la journée, meubles avec ombres) et Paul EN PIED qui fait l'action de la
// phrase (il marche, tend le bras, tient la télécommande, appuie sur l'interrupteur, s'assoit). Chargé après
// flat2d_fr.js et flat2d_fr_appareils.js (ordre alphabétique) : réutilise ICON, P, paper et le buste de `paul`.
// Scène `situation` ; paramètres : studio/flat2d/SCENES.md §4 sexies, schema.json.
(() => {
  const FRX = HF.flat2dFR;
  if (!FRX) return;
  const { ICON, P, paul } = FRX;
  const S = (tag, attrs, parent) => HF.svg(tag, attrs, parent);
  const clamp = HF.clamp, lerp = (a, b, u) => a + (b - a) * u;
  const io = (u) => (u < 0.5 ? 4 * u ** 3 : 1 - (-2 * u + 2) ** 3 / 2);
  const back = (u) => 1 + 2.70158 * (u - 1) ** 3 + 1.70158 * (u - 1) ** 2;
  const prog = (t, at, dur = 0.45) => (at == null ? 1 : 1 - (1 - clamp((t - at) / dur)) ** 3);
  const pop = (t, at, dur = 0.5) => (at == null ? 1 : back(clamp((t - at) / dur)));
  const grp = (parent, attrs = {}) => S("g", attrs, parent);
  const place = (e, x, y, s = 1, r = 0) => e.setAttribute("transform", `translate(${x} ${y}) rotate(${r}) scale(${s})`);
  const font = (size, w = 800) => ({ "font-family": "Inter Display", "font-weight": w, "font-size": size });
  const text = (parent, x, y, s, size, fill, o = {}) => { const e = S("text", { x, y, fill, "text-anchor": o.anchor || "middle", ...font(size, o.w ?? 800) }, parent); e.textContent = s; return e; };
  function cut(parent, tag, attrs, o = {}) {
    const p = P(), d = o.d ?? 7;
    if (d) S(tag, { ...attrs, fill: p.shadow, opacity: o.so ?? 0.22, transform: `translate(${d * 0.6} ${d})${attrs.transform ? " " + attrs.transform : ""}`, stroke: "none" }, parent);
    return S(tag, attrs, parent);
  }
  // valeur interpolée : nombre, ou [{at, v, dur}] (v nombre ou tableau de nombres)
  const kv = (keys, t, def) => {
    if (keys == null) return def;
    if (!Array.isArray(keys) || (keys.length && typeof keys[0] === "number")) return keys;
    let v = keys.length ? keys[0].v : def;
    for (const k of keys) {
      if (t < k.at) break;
      const u = io(clamp((t - k.at) / (k.dur ?? 0.6)));
      v = Array.isArray(k.v) ? k.v.map((x, i) => lerp((Array.isArray(v) ? v[i] : x), x, u)) : lerp(v, k.v, u);
    }
    return v;
  };
  const palier = (keys, t, def) => { let v = def; for (const k of keys || []) if (t >= k.at) v = k.v; return v; };
  let UID = 0;
  // télécommande (Paul la tient en c2)
  ICON.telecommande = ICON.telecommande || ((g, p) => { cut(g, "rect", { x: -32, y: -95, width: 64, height: 190, rx: 22, fill: p.ink }); S("circle", { cx: 0, cy: -60, r: 12, fill: p.danger }, g); for (let r = 0; r < 4; r++) for (let c = 0; c < 2; c++) S("rect", { x: -20 + c * 24, y: -30 + r * 26, width: 16, height: 14, rx: 4, fill: p.mist }, g); });

  // =====================================================================================================
  // Dégradés et lumière
  // =====================================================================================================
  function kit(g) {
    const defs = S("defs", {}, g), id0 = `sit${++UID}`;
    let n = 0;
    const lin = (stops, vertical = true) => {
      const id = `${id0}_${++n}`, lg = S("linearGradient", { id, x1: 0, y1: 0, x2: vertical ? 0 : 1, y2: vertical ? 1 : 0 }, defs);
      stops.forEach(([o, c, a]) => S("stop", { offset: o, "stop-color": c, "stop-opacity": a ?? 1 }, lg));
      return `url(#${id})`;
    };
    const rad = (c, a = 0.6) => {
      const id = `${id0}_${++n}`, rg = S("radialGradient", { id }, defs);
      S("stop", { offset: 0, "stop-color": c, "stop-opacity": a }, rg); S("stop", { offset: 0.55, "stop-color": c, "stop-opacity": a * 0.35 }, rg); S("stop", { offset: 1, "stop-color": c, "stop-opacity": 0 }, rg);
      return `url(#${id})`;
    };
    return { lin, rad };
  }
  const SKY = { jour: ["#9CC9E6", "#D8ECF4"], soir: ["#3E4F86", "#F2A46A"], nuit: ["#101A2E", "#2B3A5C"] };
  const WALL = { salon: ["#E7D7BC", "#D6C29F"], cuisine: ["#DDE5DF", "#C6D2CB"], bureau: ["#E3D9E6", "#CFC2D6"], entree: ["#E9D9C6", "#D3BFA6"] };
  const FLOOR = { salon: ["#A57A55", "#7E5A3C"], cuisine: ["#C9C2B4", "#A9A193"], bureau: ["#9C7A5B", "#76583F"], entree: ["#B08A66", "#86664A"] };
  const FY = 860;   // ligne du sol

  // fenêtre : ciel du moment, rideaux, lune ou soleil
  function fenetre(g, k, x, y, w, h, light) {
    const p = P();
    cut(g, "rect", { x: x - 16, y: y - 16, width: w + 32, height: h + 32, rx: 8, fill: "#F4EEE3" }, { d: 8 });
    S("rect", { x, y, width: w, height: h, fill: k.lin([[0, SKY[light][0]], [1, SKY[light][1]]]) }, g);
    if (light === "nuit") { S("circle", { cx: x + w * 0.7, cy: y + h * 0.3, r: 26, fill: "#F3EADB" }, g); const r = HF.rng(x); for (let i = 0; i < 9; i++) S("circle", { cx: x + r() * w, cy: y + r() * h * 0.7, r: 2, fill: "#F3EADB", opacity: 0.7 }, g); }
    else if (light === "soir") S("circle", { cx: x + w * 0.3, cy: y + h * 0.85, r: 34, fill: "#F7C873", opacity: 0.9 }, g);
    else { S("circle", { cx: x + w * 0.75, cy: y + h * 0.25, r: 28, fill: "#FFF3C4" }, g); S("ellipse", { cx: x + w * 0.3, cy: y + h * 0.35, rx: 50, ry: 16, fill: "#FFFFFF", opacity: 0.8 }, g); }
    // immeubles au loin
    const r = HF.rng(y + w);
    for (let i = 0; i < 5; i++) { const bw = w / 5, bh = h * (0.18 + r() * 0.3); S("rect", { x: x + i * bw, y: y + h - bh, width: bw - 4, height: bh, fill: light === "jour" ? "#B9C7D3" : "#1E2940", opacity: 0.9 }, g); if (light !== "jour") for (let j = 0; j < 3; j++) if (r() > 0.4) S("rect", { x: x + i * bw + 8 + j * 14, y: y + h - bh + 10, width: 8, height: 10, fill: "#F6C46A", opacity: 0.8 }, g); }
    S("path", { d: `M${x + w / 2} ${y} V${y + h} M${x} ${y + h / 2} H${x + w}`, stroke: "#F4EEE3", "stroke-width": 12 }, g);
    // rideaux
    for (const s of [0, 1]) cut(g, "path", { d: s ? `M${x + w + 10} ${y - 30} h70 v${h + 70} q-40 10 -70 -6z` : `M${x - 10} ${y - 30} h-70 v${h + 70} q40 10 70 -6z`, fill: k.lin([[0, "#C2553E"], [1, "#9E3F2D"]], false) }, { d: 6 });
    S("rect", { x: x - 100, y: y - 40, width: w + 200, height: 14, rx: 7, fill: p.wood }, g);
  }
  function tableau(g, x, y, w, h, c1, c2) {
    cut(g, "rect", { x, y, width: w, height: h, rx: 4, fill: "#6B4E37" }, { d: 6 });
    S("rect", { x: x + 10, y: y + 10, width: w - 20, height: h - 20, fill: c1 }, g);
    S("path", { d: `M${x + 10} ${y + h - 10} L${x + w * 0.4} ${y + h * 0.4} L${x + w * 0.6} ${y + h * 0.65} L${x + w * 0.75} ${y + h * 0.5} L${x + w - 10} ${y + h - 10}z`, fill: c2 }, g);
  }
  function plante(g, x, y, s = 1) {
    const e = grp(g, { transform: `translate(${x} ${y}) scale(${s})` });
    const r = HF.rng(x);
    for (let i = 0; i < 7; i++) { const a = -70 + i * 23 + r() * 10, L = 110 + r() * 60; S("path", { d: `M0 -60 q${Math.sin(a * Math.PI / 180) * L * 0.5} ${-L * 0.6} ${Math.sin(a * Math.PI / 180) * L} ${-L}`, stroke: i % 2 ? "#4E8F5A" : "#3E7A4A", "stroke-width": 16, fill: "none", "stroke-linecap": "round" }, e); }
    cut(e, "path", { d: "M-46 -64 h92 l-12 70 h-68z", fill: "#C9785A" }, { d: 6 });
  }
  function etagere(g, x, y, w) {
    const p = P(), r = HF.rng(x + y);
    cut(g, "rect", { x, y, width: w, height: 14, fill: p.wood }, { d: 5 });
    let cx = x + 10;
    while (cx < x + w - 30) { const bw = 16 + r() * 18, bh = 60 + r() * 40; S("rect", { x: cx, y: y - bh, width: bw, height: bh, rx: 2, fill: ["#C2553E", "#4F8FB0", "#4E8F5A", "#E0AF55", "#7A6E9C", "#5E6E7E"][Math.floor(r() * 6)] }, g); cx += bw + 3 + (r() > 0.8 ? 30 : 0); }
  }

  // =====================================================================================================
  // Les pièces ; chacune renvoie {anchors} : points où poser les appareils et où se tient Paul
  // =====================================================================================================
  const DECORS = {
    salon(g, k, sh) {
      const p = P();
      fenetre(g, k, 1180, 230, 360, 330, sh.light);
      tableau(g, 330, 270, 230, 170, "#9CC9E6", "#4E8F5A");
      etagere(g, 640, 360, 300);
      // lampe sur pied (allumée le soir)
      S("path", { d: "M1660 860 V470", stroke: p.ink2, "stroke-width": 9 }, g); cut(g, "ellipse", { cx: 1660, cy: 860, rx: 50, ry: 12, fill: p.ink2 }, { d: 3 });
      cut(g, "path", { d: "M1600 470 h120 l-26 -80 h-68z", fill: "#F6D28C" }, { d: 6 });
      // tapis
      S("ellipse", { cx: 900, cy: 960, rx: 520, ry: 70, fill: k.lin([[0, "#B9583F"], [1, "#9C4733"]]) }, g);
      S("ellipse", { cx: 900, cy: 960, rx: 470, ry: 52, fill: "none", stroke: "#E7C08A", "stroke-width": 6, opacity: 0.7 }, g);
      // meuble télé + télé
      cut(g, "rect", { x: 240, y: 700, width: 520, height: 160, rx: 10, fill: k.lin([[0, "#8C6A4E"], [1, "#6E5139"]]) }, { d: 10 });
      for (let i = 0; i < 3; i++) S("rect", { x: 262 + i * 168, y: 722, width: 152, height: 116, rx: 6, fill: "#7E5E44" }, g);
      S("rect", { x: 480, y: 670, width: 40, height: 32, fill: p.ink }, g);
      cut(g, "rect", { x: 300, y: 430, width: 400, height: 240, rx: 12, fill: p.ink }, { d: 10 });
      const screen = S("rect", { x: 314, y: 444, width: 372, height: 212, rx: 6, fill: k.lin([[0, "#3B4D60"], [1, "#24324A"]]) }, g);
      S("path", { d: "M330 456 l70 0 l-60 120z", fill: "#FFFFFF", opacity: 0.06 }, g);
      // canapé
      cut(g, "path", { d: "M1000 640 h540 q40 0 40 40 v120 h-620 v-120 q0 -40 40 -40z", fill: k.lin([[0, "#5E7FA8"], [1, "#4A6890"]]) }, { d: 12 });
      S("rect", { x: 940, y: 760, width: 660, height: 100, rx: 22, fill: "#557599" }, g);
      for (const x of [1010, 1290]) S("rect", { x, y: 690, width: 250, height: 80, rx: 20, fill: "#6A8BB4" }, g);
      cut(g, "rect", { x: 1180, y: 680, width: 90, height: 80, rx: 18, fill: "#F6C46A", transform: "rotate(-8 1225 720)" }, { d: 4 });
      for (const x of [960, 1580]) S("rect", { x: x - 10, y: 860, width: 20, height: 22, fill: "#3C2A1E" }, g);
      plante(g, 150, 860, 1.1);
      return { tele: [500, 550], box: [640, 690], console: [360, 690], decodeur: [400, 790], barre_son: [500, 690], canape: [1260, 760], lampe: [1660, 430], screen };
    },
    // le mur de la télé en plan rapproché : grand écran, barre de son, enceintes, meuble à cases, ruban de LED dessous
    meuble_tv(g, k, sh) {
      const p = P();
      tableau(g, 120, 250, 200, 260, "#F2A46A", "#C2553E");
      etagere(g, 1600, 330, 240);
      cut(g, "rect", { x: 300, y: 700, width: 1320, height: 140, rx: 10, fill: k.lin([[0, "#EFE6D6"], [1, "#D9CCB6"]]) }, { d: 12 });
      for (let i = 0; i < 4; i++) S("rect", { x: 320 + i * 325, y: 716, width: 305, height: 108, rx: 6, fill: "#E2D6C2" }, g);
      for (const x of [330, 1590]) S("rect", { x, y: 840, width: 18, height: 20, fill: "#3C2A1E" }, g);
      const ruban = S("rect", { x: 320, y: 840, width: 1280, height: 10, rx: 5, fill: "#7A6E9C", opacity: 0 }, g);
      const rubanGlow = S("ellipse", { cx: 960, cy: 870, rx: 760, ry: 50, fill: k.rad("#B07CFF", 0.8), opacity: 0 }, g);
      S("rect", { x: 930, y: 660, width: 60, height: 42, fill: p.ink }, g);
      cut(g, "rect", { x: 560, y: 230, width: 800, height: 440, rx: 14, fill: p.ink }, { d: 12 });
      const screen = S("rect", { x: 578, y: 248, width: 764, height: 404, rx: 6, fill: k.lin([[0, "#3B4D60"], [1, "#24324A"]]) }, g);
      S("path", { d: "M600 266 l150 0 l-130 240z", fill: "#FFFFFF", opacity: 0.06 }, g);
      plante(g, 1760, 860, 1.05);
      return { tele: [960, 450], barre_son: [960, 640], enceinte_g: [200, 760], enceinte_d: [1720, 760], console: [490, 770], decodeur: [1420, 770], multiprise: [1180, 930], centre: [960, 770], screen, ruban, rubanGlow };
    },
    cuisine(g, k, sh) {
      const p = P();
      // carrelage
      const tile = grp(g);
      for (let x = 160; x < 1760; x += 60) for (let y = 560; y < 720; y += 40) S("rect", { x: x + ((y / 40) % 2) * 30, y, width: 56, height: 36, rx: 3, fill: (x + y) % 120 ? "#F1F4EF" : "#E3EAE4" }, tile);
      fenetre(g, k, 760, 230, 320, 260, sh.light);
      // placards hauts
      for (const [x, w] of [[160, 520], [1180, 580]]) { cut(g, "rect", { x, y: 230, width: w, height: 250, rx: 6, fill: k.lin([[0, "#7FA7B8"], [1, "#6890A2"]]) }, { d: 8 }); for (let i = 0; i < Math.round(w / 130); i++) { S("rect", { x: x + 12 + i * (w / Math.round(w / 130)), y: 244, width: w / Math.round(w / 130) - 24, height: 222, rx: 4, fill: "#89B0C0" }, g); S("rect", { x: x + (i + 0.5) * (w / Math.round(w / 130)) - 4, y: 420, width: 8, height: 36, rx: 4, fill: p.ink2 }, g); } }
      // plan de travail et placards bas
      cut(g, "rect", { x: 140, y: 700, width: 1640, height: 30, rx: 6, fill: "#E9E2D3" }, { d: 6 });
      S("rect", { x: 160, y: 730, width: 1600, height: 130, fill: k.lin([[0, "#6890A2"], [1, "#557C8E"]]) }, g);
      for (let i = 0; i < 10; i++) { S("rect", { x: 172 + i * 160, y: 742, width: 144, height: 108, rx: 4, fill: "#7FA7B8" }, g); S("rect", { x: 236 + i * 160, y: 752, width: 16, height: 6, rx: 3, fill: p.ink2 }, g); }
      // évier, pot d'ustensiles, bol de fruits
      S("rect", { x: 1300, y: 702, width: 200, height: 12, rx: 6, fill: "#B8C2C8" }, g);
      cut(g, "path", { d: "M1400 702 v-60 q0 -24 30 -24 h20", stroke: "#B8C2C8", "stroke-width": 12, fill: "none" }, { d: 0 });
      cut(g, "path", { d: "M300 700 h60 l-8 -60 h-44z", fill: "#C9785A" }, { d: 4 }); for (let i = 0; i < 3; i++) S("path", { d: `M${316 + i * 14} 640 v-50`, stroke: "#8A6B5A", "stroke-width": 7, "stroke-linecap": "round" }, g);
      cut(g, "path", { d: "M1600 700 q60 0 70 -40 h-140 q10 40 70 40z", fill: "#F3EADB" }, { d: 4 }); for (const [x, c] of [[1572, "#D2452B"], [1600, "#F6C46A"], [1628, "#4E8F5A"]]) S("circle", { cx: x, cy: 650, r: 16, fill: c }, g);
      // suspension
      S("path", { d: "M960 -40 V150", stroke: p.ink2, "stroke-width": 4 }, g); cut(g, "path", { d: "M900 190 q60 -70 120 0z", fill: "#2F6E91" }, { d: 4 });
      return { expresso: [620, 620], frigo: [1700, 560], plan: [960, 700], four: [1110, 790] };
    },
    bureau(g, k, sh) {
      const p = P();
      fenetre(g, k, 260, 230, 300, 300, sh.light);
      etagere(g, 1180, 300, 420); etagere(g, 1180, 470, 420);
      tableau(g, 700, 260, 200, 150, "#F2A46A", "#7A6E9C");
      // bureau
      cut(g, "rect", { x: 560, y: 640, width: 900, height: 34, rx: 6, fill: k.lin([[0, "#A88F6E"], [1, "#8C7356"]]) }, { d: 10 });
      for (const x of [590, 1400]) S("rect", { x, y: 674, width: 34, height: 186, fill: "#7A5A44" }, g);
      cut(g, "rect", { x: 1220, y: 674, width: 210, height: 150, rx: 6, fill: "#8C7356" }, { d: 6 }); S("rect", { x: 1240, y: 700, width: 170, height: 40, rx: 4, fill: "#A88F6E" }, g); S("rect", { x: 1240, y: 760, width: 170, height: 40, rx: 4, fill: "#A88F6E" }, g);
      // chaise
      cut(g, "path", { d: "M330 560 h140 q20 0 20 20 v130 h-180 v-130 q0 -20 20 -20z", fill: "#4A6890" }, { d: 8 }); S("rect", { x: 300, y: 700, width: 200, height: 30, rx: 12, fill: "#557599" }, g); S("path", { d: "M400 730 v100 M330 860 l70 -30 l70 30", stroke: p.ink, "stroke-width": 10, fill: "none" }, g);
      // lampe de bureau
      S("path", { d: "M640 640 l40 -120 l90 40", stroke: p.ink2, "stroke-width": 10, fill: "none", "stroke-linecap": "round" }, g); cut(g, "path", { d: "M750 540 l70 30 l-20 40 l-70 -30z", fill: "#D2452B" }, { d: 4 });
      plante(g, 1650, 860, 1);
      return { ordinateur: [960, 560], imprimante: [1330, 590], enceinte: [1130, 570], console: [760, 590], chaise: [400, 700] };
    },
    entree(g, k, sh) {
      const p = P();
      // porte d'entrée
      cut(g, "rect", { x: 1360, y: 280, width: 300, height: 580, rx: 6, fill: k.lin([[0, "#8C6A4E"], [1, "#6E5139"]]) }, { d: 10 });
      for (const y of [310, 590]) S("rect", { x: 1390, y, width: 240, height: 240, rx: 6, fill: "#7E5E44" }, g);
      S("circle", { cx: 1620, cy: 580, r: 12, fill: "#E0AF55" }, g);
      // miroir, porte-manteau
      cut(g, "ellipse", { cx: 480, cy: 340, rx: 110, ry: 135, fill: "#C9D8E0" }, { d: 6 }); S("ellipse", { cx: 480, cy: 340, rx: 110, ry: 135, fill: "none", stroke: "#E0AF55", "stroke-width": 12 }, g); S("path", { d: "M430 270 l40 -40", stroke: "#FFFFFF", "stroke-width": 10, opacity: 0.6, "stroke-linecap": "round" }, g);
      S("rect", { x: 1080, y: 300, width: 200, height: 14, rx: 7, fill: p.wood }, g);
      for (const [x, c] of [[1120, "#C2553E"], [1230, "#4F8FB0"]]) cut(g, "path", { d: `M${x} 314 q-40 40 -30 220 h70 q10 -180 -40 -220z`, fill: c }, { d: 6 });
      // console d'entrée (box, téléphone, clés)
      cut(g, "rect", { x: 300, y: 620, width: 520, height: 26, rx: 6, fill: "#A88F6E" }, { d: 8 });
      for (const x of [320, 780]) S("rect", { x, y: 646, width: 20, height: 214, fill: "#7A5A44" }, g);
      S("rect", { x: 330, y: 780, width: 460, height: 14, rx: 6, fill: "#8C7356" }, g);
      cut(g, "path", { d: "M720 620 l20 -30 l30 30z", fill: "#E0AF55" }, { d: 3 });
      // paillasson
      S("rect", { x: 1350, y: 900, width: 320, height: 40, rx: 8, fill: "#8A6B5A" }, g);
      plante(g, 960, 860, 0.9);
      return { box: [470, 592], telephone_fixe: [640, 594], prise: [560, 760], porte: [1510, 560] };
    },
  };

  // =====================================================================================================
  // Paul en pied : jambes + buste de `paul` (tête, expressions, clignement, bulles) + bras droit articulé
  //   paul : {x | [{at, v}], s, at, out, flip, expr, bulle, assis, arm: [{at, v: [épaule, coude]}] ou nom,
  //           tient: {icon, at, out, s}, pas (true : il marche quand x change)}
  //   bras nommés : repos, tend (vers l'avant), haut, appuie (vers le bas devant), montre (vers le haut), tient
  // =====================================================================================================
  const ARMS = { repos: [8, 6], tend: [82, 6], haut: [150, 10], appuie: [55, -35], montre: [120, 30], tient: [62, 70], pense: [40, 140] };
  const armV = (keys, t) => {
    if (keys == null) return ARMS.repos;
    if (typeof keys === "string") return ARMS[keys] || ARMS.repos;
    return kv(keys.map((k) => ({ ...k, v: typeof k.v === "string" ? ARMS[k.v] || ARMS.repos : k.v })), t, ARMS.repos);
  };
  function paulPied(parent, o) {
    const p = P(), root = grp(parent), body = grp(root);
    const legs = grp(body);
    const leg = (side) => {
      const e = grp(legs);
      cut(e, "rect", { x: -17, y: 0, width: 34, height: 196, rx: 14, fill: "#3E5C7E" }, { d: 0 });
      cut(e, "path", { d: `M-20 186 h${side > 0 ? 58 : 50} q10 0 10 14 v8 h-68z`, fill: "#2B2420" }, { d: 0 });
      return e;
    };
    const L1 = leg(-1), L2 = leg(1);
    const top = paul(body, { x: 0, y: 0, s: 1, flip: !!o.flip, expr: o.expr, pose: [{ at: -1, v: "aucune" }], bulle: o.bulle });
    // bras droit (côté spectateur droit, ou gauche si flip), dessiné par-dessus le buste
    const arm = grp(body), upper = grp(arm), fore = grp(upper);
    cut(upper, "path", { d: "M0 0 V66", stroke: p.pull, "stroke-width": 30, "stroke-linecap": "round" }, { d: 0 });
    cut(fore, "path", { d: "M0 0 V60", stroke: p.pull2, "stroke-width": 26, "stroke-linecap": "round" }, { d: 0 });
    const hand = grp(fore); S("circle", { cx: 0, cy: 66, r: 16, fill: p.skin }, hand);
    const held = o.tient ? grp(hand) : null;
    if (held) { (ICON[o.tient.icon] || ICON.question)(held, p); }
    const seed = (typeof o.x === "number" ? o.x : 0) * 0.01;
    let lastX = null, lastT = null, phase = 0;
    return (t) => {
      const vis = (o.at == null ? 1 : prog(t, o.at, 0.35)) * (o.out == null ? 1 : 1 - prog(t, o.out, 0.3));
      root.setAttribute("opacity", vis);
      const s = o.s ?? 1.15, x = kv(o.x, t, 960), sitting = palier(o.assis_keys, t, !!o.assis);
      // pas : la phase avance avec le déplacement
      if (lastT != null && t > lastT && t - lastT < 0.5) phase += Math.abs(x - lastX) / 26;
      const moving = lastT != null && Math.abs(x - lastX) > 0.4 && t - lastT < 0.5;
      lastX = x; lastT = t;
      const fy = o.y ?? FY, legH = sitting ? 110 : 210;
      const y = fy - (legH + 196) * s + (sitting ? 70 * s : 0);
      const bob = moving ? Math.abs(Math.sin(phase)) * -8 : Math.sin(t * 2.1 + seed) * 1.5;
      place(root, x, y + bob, s);
      const sw = moving ? Math.sin(phase) * 24 : 0;
      if (sitting) { place(L1, -24, 196, 1, -80); place(L2, 24, 196, 1, -80); }
      else { place(L1, -24, 196, 1, sw); place(L2, 24, 196, 1, -sw); }
      legs.setAttribute("transform", o.flip ? "scale(-1 1)" : "");
      const [a1, a2] = armV(o.arm, t);
      arm.setAttribute("transform", `${o.flip ? "scale(-1 1) " : ""}translate(54 104)`);
      upper.setAttribute("transform", `rotate(${-a1})`);
      fore.setAttribute("transform", `translate(0 66) rotate(${-a2})`);
      if (held) {
        const hv = (o.tient.at == null ? 1 : prog(t, o.tient.at, 0.25)) * (o.tient.out == null ? 1 : 1 - prog(t, o.tient.out, 0.2));
        held.setAttribute("opacity", hv);
        place(held, 0, 66 + 30 * (o.tient.s ?? 0.45), (o.tient.s ?? 0.45), a1 + a2 + (o.tient.r ?? 0));
      }
      top(t);
    };
  }

  // =====================================================================================================
  // situation : une pièce pleine + Paul en pied + appareils posés + étiquettes de prix
  //   decor (salon | cuisine | bureau | entree), light (jour | soir | nuit), dark_at (la pièce s'éteint),
  //   tv_on (bool) ou tv_on_at / tv_off_at, props [{icon, at|anchor, x, y, s, at, out, led (couleur), glow, pulse_at}],
  //   tags [{text, x, y, at, out, color}], count [{x, y, n, at}], paul {…, voir paulPied}, title {text, at}
  // =====================================================================================================
  function situation(g, sh) {
    const p = P(), k = kit(g), decor = sh.decor || "salon", light = sh.light || "jour";
    S("rect", { x: -1200, y: -900, width: 4320, height: 2880, fill: k.lin([[0, (WALL[decor] || WALL.salon)[0]], [1, (WALL[decor] || WALL.salon)[1]]]) }, g);
    S("rect", { x: -1200, y: FY, width: 4320, height: 1200, fill: k.lin([[0, (FLOOR[decor] || FLOOR.salon)[0]], [0.4, (FLOOR[decor] || FLOOR.salon)[1]]]) }, g);
    for (let i = -10; i < 30; i++) S("path", { d: `M${i * 110} ${FY} l${(i - 9) * 40} 300`, stroke: "#000000", "stroke-width": 2, opacity: 0.08 }, g);
    S("rect", { x: -1200, y: FY - 26, width: 4320, height: 26, fill: "#F4EEE3" }, g);
    S("rect", { x: -1200, y: FY - 2, width: 4320, height: 6, fill: "#000000", opacity: 0.12 }, g);
    const room = grp(g);
    const A = (DECORS[decor] || DECORS.salon)(room, k, { light });
    // lumière : le soir, halo chaud de la lampe ; la nuit, voile bleu
    const warm = S("ellipse", { cx: A.lampe ? A.lampe[0] : 960, cy: A.lampe ? A.lampe[1] + 60 : 400, rx: 520, ry: 420, fill: k.rad("#FFC96B", 0.55), opacity: light === "soir" ? 1 : 0 }, g);
    const tvGlow = A.screen ? S("ellipse", { cx: A.tele[0], cy: A.tele[1] + 60, rx: 620, ry: 420, fill: k.rad("#9FD3FF", 0.5), opacity: 0 }, g) : null;
    const props = (sh.props || []).map((pr) => {
      const e = grp(g), [x, y] = pr.anchor && A[pr.anchor] ? A[pr.anchor] : [pr.x ?? 960, pr.y ?? 600];
      const glow = pr.glow ? S("ellipse", { cx: 0, cy: 0, rx: 150, ry: 150, fill: k.rad(pr.glow === true ? "#FFC96B" : pr.glow, 0.7), opacity: 0 }, e) : null;
      const ic = grp(e); (ICON[pr.icon] || ICON.question)(ic, p);
      return { pr, e, ic, glow, x: x + (pr.dx || 0), y: y + (pr.dy || 0), s: pr.s ?? 0.6 };
    });
    const dark = S("rect", { x: -1200, y: -900, width: 4320, height: 2880, fill: "#0B1424", opacity: light === "nuit" ? 0.62 : 0 }, g);
    // voyants de veille par-dessus le voile : visibles dans le noir
    const leds = [];
    for (const q of props) if (q.pr.led) { const c = q.pr.led === true ? p.danger : q.pr.led; leds.push({ q, halo: S("circle", { r: 26, fill: k.rad(c, 0.9) }, g), dot: S("circle", { r: 7, fill: c }, g) }); }
    const pied = sh.paul ? paulPied(g, sh.paul) : null;
    const FG = grp(g);
    const tags = (sh.tags || []).map((tg) => {
      const e = grp(FG), w = Math.max(140, tg.text.length * 27 + 50), c = tg.color === "ok" ? p.ok : p.danger;
      cut(e, "path", { d: `M${-w / 2} -44 h${w} v70 h${-w / 2 + 16} l-16 20 l-16 -20 h${-w / 2 + 16}z`, fill: p.snow }, { d: 6 });
      S("rect", { x: -w / 2, y: -44, width: 12, height: 70, fill: c }, e);
      text(e, 6, 6, tg.text, 44, p.ink, { w: 900 });
      return { tg, e };
    });
    const counts = (sh.count || []).map((c, i) => { const e = grp(FG); cut(e, "circle", { r: 34, fill: p.danger }, { d: 4 }); text(e, 0, 14, String(c.n ?? i + 1), 40, p.snow, { w: 900 }); return { c, e }; });
    const title = sh.title ? (() => { const e = grp(FG); const w = sh.title.text.length * 30 + 80; cut(e, "rect", { x: 960 - w / 2, y: 120, width: w, height: 90, rx: 45, fill: p.snow }, { d: 6 }); text(e, 960, 182, sh.title.text, 52, p.ink, { w: 900 }); return e; })() : null;
    return (t) => {
      const dk = sh.dark_at != null ? prog(t, sh.dark_at, 0.4) : 0, lt = sh.light_at != null ? prog(t, sh.light_at, 0.4) : 0;
      dark.setAttribute("opacity", Math.max(0, (light === "nuit" ? 0.62 : 0) + 0.62 * dk - 0.62 * lt));
      if (light === "soir") warm.setAttribute("opacity", 1 - dk);
      const tvOn = sh.tv_on_at != null ? t >= sh.tv_on_at && (sh.tv_off_at == null || t < sh.tv_off_at) : !!sh.tv_on && (sh.tv_off_at == null || t < sh.tv_off_at);
      if (A.screen) { A.screen.setAttribute("fill", tvOn ? "#7FB6E0" : k.lin([[0, "#3B4D60"], [1, "#24324A"]])); tvGlow.setAttribute("opacity", tvOn ? 0.8 + 0.2 * Math.sin(t * 7) : 0); }
      if (A.ruban) { const rv = sh.ruban_at != null && t >= sh.ruban_at && (sh.ruban_off_at == null || t < sh.ruban_off_at) ? 1 : 0; const hue = ["#B07CFF", "#FF7CC8", "#7CC8FF"][Math.floor(t * 1.2) % 3]; A.ruban.setAttribute("opacity", rv); A.ruban.setAttribute("fill", hue); A.rubanGlow.setAttribute("opacity", rv * (0.8 + 0.2 * Math.sin(t * 5))); }
      for (const q of props) {
        const u = pop(t, q.pr.at ?? sh.at, 0.5), out = q.pr.out == null ? 1 : 1 - prog(t, q.pr.out, 0.3);
        q.e.setAttribute("opacity", (t >= (q.pr.at ?? sh.at ?? -1) ? 1 : 0) * out);
        const pl = q.pr.pulse_at != null && t >= q.pr.pulse_at ? 1 + 0.15 * Math.sin((t - q.pr.pulse_at) * 8) * Math.exp(-(t - q.pr.pulse_at) * 1.2) : 1;
        place(q.e, q.x, q.y, 1);
        place(q.ic, 0, 0, q.s * Math.max(0.01, u) * pl);
        if (q.glow) q.glow.setAttribute("opacity", (q.pr.glow_at != null ? prog(t, q.pr.glow_at, 0.4) : 1) * (0.75 + 0.25 * Math.sin(t * 3)));
      }
      for (const l of leds) {
        const on = (l.q.pr.led_off_at == null || t < l.q.pr.led_off_at) && t >= (l.q.pr.at ?? sh.at ?? -1);
        const f = on ? 0.75 + 0.25 * Math.sin(t * 4 + l.q.x) : 0;
        const lx = l.q.x + (l.q.pr.led_dx ?? 0) * l.q.s, ly = l.q.y + (l.q.pr.led_dy ?? 0) * l.q.s;
        l.halo.setAttribute("cx", lx); l.halo.setAttribute("cy", ly); l.dot.setAttribute("cx", lx); l.dot.setAttribute("cy", ly);
        l.halo.setAttribute("opacity", f); l.dot.setAttribute("opacity", on ? 1 : 0);
      }
      if (pied) pied(t);
      for (const q of tags) { const u = pop(t, q.tg.at ?? sh.at, 0.45), out = q.tg.out == null ? 1 : 1 - prog(t, q.tg.out, 0.3); q.e.setAttribute("opacity", (t >= (q.tg.at ?? sh.at ?? -1) ? 1 : 0) * out); place(q.e, q.tg.x ?? 960, (q.tg.y ?? 300) - (1 - clamp(u)) * 30, Math.max(0.01, u)); }
      for (const q of counts) { const u = pop(t, q.c.at, 0.4); q.e.setAttribute("opacity", t >= q.c.at ? 1 : 0); place(q.e, q.c.x, q.c.y, Math.max(0.01, u)); }
      if (title) title.setAttribute("opacity", prog(t, sh.title.at ?? sh.at, 0.4));
    };
  }

  HF.flat2dKinds = { ...(HF.flat2dKinds || {}), situation };
})();
