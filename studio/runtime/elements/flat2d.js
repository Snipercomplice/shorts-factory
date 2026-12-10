// Fond « motion design 2D » (style flat2d, essai du 29/10 sur l'ép. 9) : une seule image SVG 1080×1920 pour tout
// l'épisode, découpée en plans (`shots`, coupes franches) qui piochent dans une petite bibliothèque dessinée ici :
// décor de rue au petit matin, voiture dessinée (signature, dessin original), vue en coupe du moteur, graphe,
// schéma de flux, téléphone, habitacle/airbag (ép. 11), personnage récurrent (raton laveur mécano, 1/11). Le chrono (`watch`) est l'indicateur persistant, au-dessus des plans.
// Charte : studio/flat2d/CHARTE.md. Heures absolues (résolues par build.mjs) ; tout se recalcule à chaque image
// depuis t, rien ne dépend de l'image d'avant (rendu image par image dans n'importe quel ordre).
(() => {
  const C = { night: "#0E1621", night2: "#16223A", slate: "#24324A", slate2: "#33445F", mist: "#5B6B82", fog: "#8FA0B8",
    cream: "#F4F1EA", cream2: "#D9D3C4", orange: "#FF6B1A", orange2: "#C9480B", cold: "#6FD3F7", cold2: "#2E8DB8",
    glass: "#1A2638", snow: "#DDE5EE", snow2: "#B9C7D6", road: "#1B2638" };
  const S = (tag, attrs, parent) => HF.svg(tag, attrs, parent);
  // palette « jour » (ép. 10, recette des shorts explicatifs viraux : décor clair, ciel bleu) ; `day: true` sur un plan
  const DAY = { sky0: "#3F8FD8", sky1: "#9FD3F5", far: "#7FB0D6", walk: "#C4CCD8", road: "#545D6D", verge: "#78A65A",
    floor: "#2B5E96", inset: "#3A86D0", inset2: "#2C6CB0" };
  // `paper: true` (ép. 12, recette duvetnomade 30/10) : papier crème à grain pour les plans « mécanisme / règle », qui
  // alternent avec les plans « vécu » sur fond nuit ; le changement de fond signale le changement d'idée
  const PAPER = { bg: "#F4F1EA", ink: "#0E1621", ink2: "#5B6B82", line: "#D9D3C4" };
  const paper = (g) => {
    const r = S("rect", { x: -400, y: -600, width: 1880, height: 2600, fill: PAPER.bg }, g);
    const gr = S("g", { opacity: 0.5 }, g);
    for (let y = 60; y < 1920; y += 60) S("rect", { x: -400, y, width: 1880, height: 2, fill: PAPER.line }, gr);
    const pr = HF.rng(17);
    for (let i = 0; i < 260; i++) S("circle", { cx: pr() * 1080, cy: pr() * 1920, r: 1 + pr() * 1.6, fill: PAPER.ink2, opacity: 0.12 + pr() * 0.12 }, g);
    return r;
  };
  const backdrop = (g, sh) => {
    if (sh.paper) return paper(g);
    if (!sh.day) return S("rect", { x: -400, y: -600, width: 1880, height: 2600, fill: C.night }, g);
    const defs = S("defs", {}, g);
    const id = "f2rad" + (++gid), rg = S("radialGradient", { id, cx: 0.5, cy: 0.42, r: 0.75 }, defs);
    S("stop", { offset: 0, "stop-color": "#8CCBF5" }, rg); S("stop", { offset: 1, "stop-color": DAY.inset2 }, rg);
    return S("rect", { x: -400, y: -600, width: 1880, height: 2600, fill: `url(#${id})` }, g);
  };
  const clamp = HF.clamp, lerp = (a, b, u) => a + (b - a) * u;
  const ease = { out: (u) => 1 - (1 - u) ** 3, io: (u) => (u < 0.5 ? 4 * u ** 3 : 1 - (-2 * u + 2) ** 3 / 2),
    back: (u) => 1 + 2.70158 * (u - 1) ** 3 + 1.70158 * (u - 1) ** 2, in: (u) => u ** 3 };
  const prog = (t, at, dur = 0.4, f = ease.out) => (at == null ? 1 : f(clamp((t - at) / dur)));
  // images clés [{at, ...valeurs}] : valeur interpolée (io) entre deux clés, `dur` = durée de la transition vers la clé
  const kf = (keys, t, prop, def) => {
    if (!keys || !keys.length) return def;
    let v = keys[0][prop] ?? def;
    for (const k of keys) {
      if (k[prop] == null) continue;
      if (t < k.at) break;
      const u = ease.io(clamp((t - k.at) / (k.dur ?? 0.6)));
      v = lerp(v, k[prop], u);
    }
    return v;
  };
  const mix = (a, b, u) => {
    const p = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
    const A = p(a), B = p(b);
    return "#" + A.map((x, i) => Math.round(lerp(x, B[i], clamp(u))).toString(16).padStart(2, "0")).join("");
  };
  const font = (size, weight = 900) => ({ "font-family": "Inter Display", "font-weight": weight, "font-size": size });
  let gid = 0;
  const grad = (defs, stops, x2 = 0, y2 = 1) => {
    const id = `f2g${++gid}`;
    const g = S("linearGradient", { id, x1: 0, y1: 0, x2, y2 }, defs);
    for (const [o, c, a = 1] of stops) S("stop", { offset: o, "stop-color": c, "stop-opacity": a }, g);
    return `url(#${id})`;
  };

  // ---------------------------------------------------------------- voiture dessinée (regarde vers la droite)
  // Repère local : 0..800 × 0..300, sol à y = 300, roues en (170, 250) et (630, 250), r 54.
  const BODY = "M24 262 C14 250 12 214 18 190 C22 168 34 156 56 150 L150 140 C190 134 214 108 248 84 C276 66 300 60 340 58 " +
    "L500 58 C536 58 556 66 580 84 L632 124 C664 134 718 140 752 150 C778 158 790 174 792 200 L794 236 C794 252 788 262 772 262 " +
    "L700 262 A72 72 0 0 0 560 262 L240 262 A72 72 0 0 0 100 262 Z";
  const ROOF_SHADE = "M24 262 C14 250 12 214 18 190 L794 214 L794 236 C794 252 788 262 772 262 L700 262 A72 72 0 0 0 560 262 L240 262 A72 72 0 0 0 100 262 Z";
  const WIN_R = "M232 136 C252 112 276 88 306 78 C320 74 336 72 352 72 L430 72 L430 136 Z";
  const WIN_F = "M446 72 L498 72 C530 72 548 80 566 94 L606 128 L600 136 L446 136 Z";
  function car(parent, o = {}) {
    const root = S("g", {}, parent);
    const shadow = S("ellipse", { cx: 400, cy: 304, rx: 400, ry: 16, fill: "#000", opacity: 0.35 }, root);
    const beam = S("path", { d: "M780 176 L1500 110 L1500 330 Z", fill: grad(root, [[0, C.cream, 0.55], [1, C.cream, 0]], 1, 0), opacity: 0 }, root);
    const body = S("g", {}, root);
    S("path", { d: BODY, fill: o.color || C.cream }, body);
    S("path", { d: ROOF_SHADE, fill: o.shade || C.cream2, "clip-path": "none" }, body);
    S("path", { d: BODY, fill: "none", stroke: "#000", "stroke-opacity": 0.08, "stroke-width": 2 }, body);
    // vitres + reflet
    const glass = S("g", {}, body);
    S("path", { d: WIN_R, fill: C.glass }, glass);
    S("path", { d: WIN_F, fill: C.glass }, glass);
    S("path", { d: "M300 136 L360 72 L392 72 L332 136 Z M470 136 L530 72 L548 72 L488 136 Z", fill: C.cream, opacity: 0.12 }, glass);
    const frost = S("g", { opacity: 0 }, glass);
    S("path", { d: WIN_F, fill: C.snow, opacity: 0.75 }, frost);
    S("path", { d: WIN_R, fill: C.snow, opacity: 0.75 }, frost);
    const fr = HF.rng(7);
    for (let i = 0; i < 26; i++) {
      const x = 250 + fr() * 350, y = 80 + fr() * 50, r = 4 + fr() * 7;
      S("path", { d: `M${x - r} ${y}L${x + r} ${y}M${x} ${y - r}L${x} ${y + r}M${x - r * 0.7} ${y - r * 0.7}L${x + r * 0.7} ${y + r * 0.7}M${x - r * 0.7} ${y + r * 0.7}L${x + r * 0.7} ${y - r * 0.7}`, stroke: "#fff", "stroke-width": 1.6, opacity: 0.7 }, frost);
    }
    // portières, poignées, ligne de caisse
    S("path", { d: "M438 140 L438 252 M240 150 C236 190 238 230 244 256 M632 140 C636 180 634 220 628 256", stroke: "#000", "stroke-opacity": 0.12, "stroke-width": 3, fill: "none" }, body);
    S("rect", { x: 380, y: 160, width: 34, height: 8, rx: 4, fill: "#000", opacity: 0.18 }, body);
    S("rect", { x: 578, y: 160, width: 34, height: 8, rx: 4, fill: "#000", opacity: 0.18 }, body);
    S("path", { d: "M30 206 L790 214", stroke: C.cream, "stroke-width": 3, opacity: 0.5 }, body);
    // feux
    const tail = S("rect", { x: 14, y: 168, width: 14, height: 30, rx: 5, fill: "#9C2F3E" }, body);
    const head = S("path", { d: "M752 160 C770 162 784 168 788 180 L760 182 C752 176 750 168 752 160 Z", fill: C.slate2 }, body);
    const headGlow = S("circle", { cx: 776, cy: 174, r: 26, fill: C.cream, opacity: 0 }, body);
    // pot d'échappement
    S("rect", { x: 26, y: 258, width: 30, height: 10, rx: 4, fill: C.slate2 }, body);
    // capot en coupe (vue moteur) : se superpose quand `cut` > 0
    const cut = S("g", { opacity: 0 }, root);
    S("path", { d: "M632 124 C664 134 718 140 752 150 C778 158 790 174 792 200 L794 236 C794 252 788 262 772 262 L700 262 A72 72 0 0 0 600 230 L600 128 Z", fill: C.night2 }, cut);
    S("path", { d: "M632 124 C664 134 718 140 752 150 C778 158 790 174 792 200 L794 236", fill: "none", stroke: C.cream, "stroke-width": 4, "stroke-dasharray": "14 10", opacity: 0.7 }, cut);
    const engine = S("g", {}, cut);
    const block = S("rect", { x: 628, y: 150, width: 128, height: 92, rx: 12, fill: C.cold }, engine);
    const blockShade = S("rect", { x: 628, y: 214, width: 128, height: 28, rx: 10, fill: "#000", opacity: 0.18 }, engine);
    const pistons = [0, 1, 2, 3].map((k) => S("rect", { x: 638 + k * 29, y: 136, width: 22, height: 26, rx: 4, fill: C.slate2 }, engine));
    const oil = S("path", { d: "M640 232 L744 232 L744 160 L640 160 Z", fill: "none", stroke: C.cream, "stroke-width": 5, "stroke-linecap": "round", "stroke-dasharray": "10 22", opacity: 0 }, engine);
    const crystals = S("g", {}, engine);
    const cr = HF.rng(11);
    for (let i = 0; i < 9; i++) {
      const x = 640 + cr() * 104, y = 168 + cr() * 60, r = 6 + cr() * 6;
      S("path", { d: `M${x - r} ${y}L${x + r} ${y}M${x} ${y - r}L${x} ${y + r}M${x - r * 0.7} ${y - r * 0.7}L${x + r * 0.7} ${y + r * 0.7}M${x - r * 0.7} ${y + r * 0.7}L${x + r * 0.7} ${y - r * 0.7}`, stroke: "#fff", "stroke-width": 2.4, "stroke-linecap": "round" }, crystals);
    }
    const waves = S("g", {}, engine);
    const waveEls = [0, 1, 2].map((k) => S("path", { d: "", fill: "none", stroke: C.orange, "stroke-width": 7, "stroke-linecap": "round" }, waves));
    // roues
    const wheels = [170, 630].map((cx) => {
      const g = S("g", {}, root);
      S("circle", { cx, cy: 250, r: 54, fill: "#121A28" }, g);
      S("circle", { cx, cy: 250, r: 32, fill: C.mist }, g);
      const spokes = S("g", {}, g);
      for (let k = 0; k < 5; k++) S("rect", { x: cx - 5, y: 222, width: 10, height: 26, rx: 4, fill: C.slate, transform: `rotate(${k * 72} ${cx} 250)` }, spokes);
      S("circle", { cx, cy: 250, r: 9, fill: C.cream2 }, g);
      return { spokes, cx };
    });
    return {
      root, body,
      // état complet à l'instant t : lights 0-1, frost 0-1, cut 0-1, temp 0 (froid) → 1 (neutre) → 2 (chaud), oil 0-1,
      // run (moteur qui tourne, vibration), roll = distance parcourue (px locaux) pour tourner les roues
      set(t, s) {
        beam.setAttribute("opacity", 0.9 * (s.lights || 0));
        headGlow.setAttribute("opacity", 0.9 * (s.lights || 0));
        head.setAttribute("fill", mix(C.slate2, C.cream, s.lights || 0));
        tail.setAttribute("fill", s.brake ? "#FF4D63" : mix("#5E2430", "#E0475B", s.lights || 0));
        tail.setAttribute("width", s.brake ? 20 : 14);
        frost.setAttribute("opacity", s.frost || 0);
        cut.setAttribute("opacity", s.cut || 0);
        const T = s.temp ?? 1;
        block.setAttribute("fill", T <= 1 ? mix(C.cold, C.cream2, T) : mix(C.cream2, C.orange, T - 1));
        crystals.setAttribute("opacity", clamp(1 - T * 2.2));
        crystals.setAttribute("transform", "");
        const vib = s.run ? Math.sin(t * 90) * 1.2 * s.run : 0;
        body.setAttribute("transform", `translate(0 ${vib})`);
        pistons.forEach((p, k) => p.setAttribute("y", 132 + (s.run ? Math.sin(t * 28 + k * Math.PI * (k % 2 ? 1 : 0.5)) * 8 * s.run : 0)));
        oil.setAttribute("opacity", s.oil || 0);
        oil.setAttribute("stroke-dashoffset", -t * 160);
        const heat = clamp(T - 1.3) / 0.7;
        waveEls.forEach((w, k) => {
          const x = 656 + k * 34, ph = (t * 1.6 + k * 0.33) % 1;
          let d = `M${x} ${140 - ph * 70}`;
          for (let j = 1; j <= 6; j++) d += ` L${x + Math.sin(j * 1.4 + t * 6 + k) * 7} ${140 - ph * 70 - j * 12}`;
          w.setAttribute("d", d);
          w.setAttribute("opacity", heat * (1 - ph) * 0.9);
        });
        for (const w of wheels) w.spokes.setAttribute("transform", `rotate(${((s.roll || 0) / 54) * 57.3} ${w.cx} 250)`);
      },
    };
  }

  // ---------------------------------------------------------------- fumée du pot (fil rouge : blanche → orange)
  function smoke(parent, seed = 1) {
    const g = S("g", {}, parent);
    const N = 26, L = 2.0, dt = L / N;
    const puffs = Array.from({ length: N }, () => S("circle", { r: 0, fill: C.cream }, g));
    return (t, x, y, s) => {   // s : { on (0-1), hot (0-1), drift (vitesse du vent vers la gauche) }
      puffs.forEach((p, i) => {
        const phase = (((t - i * dt) % L) + L) % L, cycle = Math.floor((t - i * dt) / L);
        const r = HF.rng((i + 1) * 7919 + (cycle + 99) * 104729 + seed)();
        const a = phase / L;
        p.setAttribute("cx", x - phase * (70 + (s.drift || 0)) - r * 30);
        p.setAttribute("cy", y - phase * (34 + r * 30) - a * a * 30);
        p.setAttribute("r", 10 + phase * 42 + r * 10);
        p.setAttribute("fill", mix(C.cream, C.orange, s.hot || 0));
        p.setAttribute("opacity", (s.on || 0) * 0.55 * (1 - a) ** 1.4);
      });
    };
  }

  // ---------------------------------------------------------------- décors : 12 arrière-plans selon le mood (1/11 soir, h : « changer d'arrière-plan,
  // on n'est pas encore dans la neige et c'est toujours la même ; au moins 10 plans différents en fonction du mood »)
  // Un décor = ciel (dégradé), astre, étoiles, lointain (houses | city | hills | pines | mesas | none, 3 tuiles pour la
  // parallaxe), rangée du milieu (trees | bare | cactus | none), couleurs du sol (walk trottoir, road, verge), réverbères,
  // fenêtres allumées, particules (leaves | snow | rain | fog). Paramètre commun `decor` sur street, road, station ;
  // défaut : jour → suburb_day, nuit → night_suburb ; la neige seulement sur `decor: "snow"` (ou `snow: true`).
  // Table mood → décor : SCENES.md §4 ter. Jamais de brand orange dans un ciel : l'orange reste à ce qui coûte.
  const DECORS = {
    night_suburb:  { mood: "calme, nuit ordinaire", day: false, sky: [[0, "#0B1220"], [0.62, C.night2], [1, "#2B3D5C"]], far: "houses", farFill: "#1A2742", roof: "#1A2742", hill: "#14203A", mid: "trees", tree: "#101A2E", walk: C.slate2, road: C.road, verge: "#1F2D45", lamps: false, stars: true, moon: true, windows: true },
    suburb_day:    { mood: "neutre, plein jour", day: true, sky: [[0, DAY.sky0], [0.75, DAY.sky1], [1, "#CFE8F8"]], far: "houses", farFill: "#C9B8A2", roof: "#6B4E3D", hill: "#6F9D63", mid: "trees", tree: "#2F6B3F", walk: DAY.walk, road: DAY.road, verge: DAY.verge, sun: "high" },
    autumn:        { mood: "automne, feuilles, un peu mélancolique", day: true, sky: [[0, "#6E7FA6"], [0.7, "#D9C9B8"], [1, "#EADFD2"]], far: "houses", farFill: "#B59A80", roof: "#6B4E3D", hill: "#8A7A55", mid: "bare", tree: "#6B4A32", walk: "#B9B2A6", road: "#4C5260", verge: "#9A8355", particles: "leaves" },
    dawn:          { mood: "petit matin, départ au travail", day: true, sky: [[0, "#3B3F6E"], [0.55, "#B98AA8"], [1, "#F0C9B3"]], far: "hills", farFill: "#5A5478", hill: "#4A4668", mid: "trees", tree: "#2E2E4A", walk: "#9A94A8", road: "#3D4254", verge: "#6B6A5A", lamps: true, sun: "low" },
    sunset:        { mood: "fin de journée, retour", day: false, sky: [[0, "#2A1E4A"], [0.5, "#7A3E6E"], [1, "#D98A7A"]], far: "city", farFill: "#1E1A33", mid: "none", walk: "#4A4458", road: "#2A2638", verge: "#3A2E44", windows: true, sun: "low" },
    night_city:    { mood: "ville la nuit, tension", day: false, sky: [[0, "#070B14"], [0.7, "#101A2E"], [1, "#1E2C48"]], far: "city", farFill: "#16223A", mid: "none", walk: C.slate2, road: C.road, verge: "#1A2538", lamps: true, stars: true, windows: true },
    rainy:         { mood: "pluie, gris, danger", day: true, sky: [[0, "#4A5568"], [0.7, "#7D8A9C"], [1, "#9AA6B8"]], far: "city", farFill: "#5E6C82", mid: "none", walk: "#7E8794", road: "#3B4556", verge: "#5A6A5E", particles: "rain", wet: true },
    fog:           { mood: "brume, on ne voit rien", day: true, sky: [[0, "#9AA6B8"], [0.6, "#C9D1DB"], [1, "#DDE3EA"]], far: "hills", farFill: "#B9C2CE", hill: "#AEB8C6", mid: "trees", tree: "#8E9AAA", walk: "#B9C0CA", road: "#5A6372", verge: "#8E9A8C", particles: "fog" },
    forest:        { mood: "route de campagne, vacances", day: true, sky: [[0, DAY.sky0], [0.8, "#9FD3F5"], [1, "#D9EEF8"]], far: "pines", farFill: "#2F5E3B", hill: "#4E7A52", mid: "trees", tree: "#245A33", walk: "#A3A58E", road: "#4E5660", verge: "#5F8F4A", sun: "high" },
    desert:        { mood: "chaleur, long trajet", day: true, sky: [[0, "#5FA7DD"], [0.7, "#C9DFF0"], [1, "#EFE4CF"]], far: "mesas", farFill: "#B07A5A", hill: "#D9B48A", mid: "cactus", tree: "#5E8A5A", walk: "#D8C7A6", road: "#5A5A5E", verge: "#D2B88E", sun: "high" },
    snow:          { mood: "hiver, neige (à partir de décembre)", day: false, sky: [[0, "#0B1220"], [0.62, C.night2], [1, "#2B3D5C"]], far: "houses", farFill: "#1A2742", roof: "#1A2742", hill: "#14203A", mid: "trees", tree: "#101A2E", walk: C.snow, road: C.road, verge: "#1F2D45", stars: true, moon: true, windows: true, particles: "snow", snowRoofs: true },
    highway_night: { mood: "autoroute la nuit, fatigue", day: false, sky: [[0, "#06090F"], [0.7, "#0E1621"], [1, "#18243A"]], far: "none", mid: "none", walk: C.slate2, road: C.road, verge: "#121A28", lamps: true, stars: true },
  };
  const decorOf = (sh, dayDefault) => DECORS[sh.decor] || (sh.snow === true ? DECORS.snow : (sh.day ?? dayDefault) ? DECORS.suburb_day : DECORS.night_suburb);
  // ciel + astre + étoiles + lointain + rangée du milieu + particules ; `tick(t, follow)` fait défiler (parallaxe 0,25 / 0,55)
  function drawDecor(g, defs, d, seed = 5) {
    const world = S("g", {}, g);
    S("rect", { x: -400, y: -600, width: 1880, height: 2400, fill: grad(defs, d.sky) }, world);
    const sunY = d.sun === "low" ? 1040 : 360, sunX = d.sun === "low" ? 300 : 880;
    const sun = d.sun ? S("circle", { cx: sunX, cy: sunY, r: d.sun === "low" ? 110 : 64, fill: d.sun === "low" ? "#F7D9B0" : "#FFE9A8", opacity: d.sun === "low" ? 0.85 : 1 }, world) : null;
    const stars = S("g", { opacity: d.stars ? 1 : 0 }, world);
    const sr = HF.rng(seed);
    for (let i = 0; i < 40; i++) S("circle", { cx: sr() * 1080, cy: 240 + sr() * 600, r: 1.2 + sr() * 2.2, fill: C.cream, opacity: 0.25 + sr() * 0.5 }, stars);
    if (d.moon) { S("circle", { cx: 820, cy: 420, r: 46, fill: C.cream, opacity: 0.9 }, stars); S("circle", { cx: 840, cy: 408, r: 42, fill: "#0F1828" }, stars); }
    const far = S("g", {}, world), wins = [];
    const fr = HF.rng(seed + 12);
    const farTile = (dx) => {
      const t = S("g", { transform: `translate(${dx} 0)` }, far);
      if (d.far === "houses") {
        S("path", { d: "M-20 1120 C160 1040 300 1060 460 1080 C640 1100 760 1020 1100 1060 L1100 1300 L-20 1300 Z", fill: d.hill }, t);
        for (const [x, w, h] of [[60, 170, 150], [300, 210, 190], [610, 160, 140], [840, 200, 170]]) {
          S("rect", { x, y: 1150 - h, width: w, height: h + 60, fill: d.farFill }, t);
          S("path", { d: `M${x - 14} ${1152 - h} L${x + w / 2} ${1080 - h} L${x + w + 14} ${1152 - h} Z`, fill: d.roof || d.farFill }, t);
          if (d.snowRoofs) S("path", { d: `M${x - 14} ${1152 - h} L${x + w / 2} ${1080 - h} L${x + w + 14} ${1152 - h} L${x + w} ${1162 - h} L${x + w / 2} ${1094 - h} L${x} ${1162 - h} Z`, fill: C.snow2, opacity: 0.85 }, t);
          for (const [fx, o] of [[0.22, 0.85], [0.6, 0.35]]) wins.push(S("rect", { x: x + w * fx, y: 1180 - h, width: 34, height: 40, rx: 4, fill: "#F2D9A6", opacity: d.windows ? o : 0.08 }, t));
        }
      } else if (d.far === "city") {
        let x = 0;
        while (x < 1080) {
          const w = 80 + fr() * 120, h = 160 + fr() * 300;
          S("rect", { x, y: 1180 - h, width: w - 10, height: h + 260, fill: d.farFill }, t);
          for (let wy = 1200 - h; wy < 1150; wy += 46) for (let wx = x + 14; wx < x + w - 34; wx += 36)
            if (fr() < 0.28) wins.push(S("rect", { x: wx, y: wy, width: 16, height: 22, rx: 3, fill: d.day ? "#E6F2FB" : "#F2D9A6", opacity: (d.windows ? 0.25 : 0.1) + fr() * (d.windows ? 0.5 : 0.2) }, t));
          x += w;
        }
      } else if (d.far === "hills" || d.far === "pines") {
        S("path", { d: "M-20 1100 C140 980 320 1000 520 1060 C700 1110 860 980 1100 1040 L1100 1300 L-20 1300 Z", fill: d.farFill }, t);
        S("path", { d: "M-20 1180 C200 1100 420 1120 600 1150 C780 1180 920 1120 1100 1140 L1100 1300 L-20 1300 Z", fill: d.hill }, t);
        if (d.far === "pines") for (let x = -10; x < 1100; x += 70) { const h = 90 + fr() * 70; S("path", { d: `M${x} 1200 L${x + 28} ${1200 - h} L${x + 56} 1200 Z`, fill: d.tree }, t); }
      } else if (d.far === "mesas") {
        for (const [x, w, h, top] of [[-40, 260, 160, 140], [330, 180, 110, 90], [600, 320, 200, 150], [1000, 160, 120, 80]]) {
          S("path", { d: `M${x} 1240 L${x + 40} ${1240 - h} L${x + 40 + top} ${1240 - h} L${x + w} 1240 Z`, fill: d.farFill }, t);
          S("path", { d: `M${x + 40} ${1240 - h} L${x + 40 + top} ${1240 - h} L${x + 40 + top - 8} ${1240 - h + 18} L${x + 48} ${1240 - h + 18} Z`, fill: d.hill }, t);
        }
        S("rect", { x: -20, y: 1236, width: 1120, height: 80, fill: d.hill }, t);
      }
    };
    farTile(0); farTile(1080); farTile(-1080);
    const mid = S("g", {}, world);
    const tr = HF.rng(seed + 30);
    for (let i = -6; i < 14; i++) {
      const x = i * 190 + tr() * 80, h = 150 + tr() * 90;
      if (d.mid === "trees") {
        S("path", { d: `M${x} 1240 L${x + 48} ${1240 - h} L${x + 96} 1240 Z`, fill: d.tree }, mid);
        if (d.snowRoofs) S("path", { d: `M${x + 22} ${1240 - h * 0.55} L${x + 48} ${1240 - h} L${x + 74} ${1240 - h * 0.55} L${x + 60} ${1240 - h * 0.5} L${x + 48} ${1240 - h * 0.62} L${x + 36} ${1240 - h * 0.5} Z`, fill: C.snow2, opacity: 0.8 }, mid);
      } else if (d.mid === "bare") {
        S("path", { d: `M${x + 48} 1240 L${x + 48} ${1240 - h * 0.55} M${x + 48} ${1240 - h * 0.45} L${x + 10} ${1240 - h * 0.8} M${x + 48} ${1240 - h * 0.55} L${x + 86} ${1240 - h} M${x + 48} ${1240 - h * 0.5} L${x + 60} ${1240 - h * 0.95}`, stroke: d.tree, "stroke-width": 10, "stroke-linecap": "round", fill: "none" }, mid);
      } else if (d.mid === "cactus" && i % 3 === 0) {
        S("rect", { x: x + 38, y: 1240 - h * 0.7, width: 22, height: h * 0.7, rx: 11, fill: d.tree }, mid);
        S("path", { d: `M${x + 49} ${1240 - h * 0.45} L${x + 20} ${1240 - h * 0.45} L${x + 20} ${1240 - h * 0.6} M${x + 49} ${1240 - h * 0.35} L${x + 80} ${1240 - h * 0.35} L${x + 80} ${1240 - h * 0.55}`, stroke: d.tree, "stroke-width": 14, "stroke-linecap": "round", fill: "none" }, mid);
      }
    }
    // particules au-dessus du monde : feuilles, neige, pluie, brume
    const px = S("g", {}, g), pr = HF.rng(seed + 9), parts = [];
    if (d.particles === "leaves") for (let i = 0; i < 34; i++) parts.push({ el: S("rect", { width: 14 + pr() * 10, height: 9 + pr() * 6, rx: 4, fill: ["#B8763A", "#A6552E", "#C9A24A"][i % 3], opacity: 0.85 }, px), x: pr() * 1180 - 50, y: pr() * 1920, v: 90 + pr() * 80, w: pr() * 6, r: pr() * 360 });
    if (d.particles === "snow") for (let i = 0; i < 70; i++) parts.push({ el: S("circle", { r: 2 + pr() * 4, fill: "#fff", opacity: 0.35 + pr() * 0.5 }, px), x: pr() * 1180 - 50, y: pr() * 1920, v: 50 + pr() * 70, w: pr() * 6 });
    if (d.particles === "rain") for (let i = 0; i < 80; i++) parts.push({ el: S("rect", { width: 4, height: 54 + pr() * 40, rx: 2, fill: C.cold, opacity: 0.22 + pr() * 0.25 }, px), x: pr() * 1300 - 110, y: pr() * 1920, v: 1500 + pr() * 700, rain: true });
    let fog = null;
    if (d.particles === "fog") {
      const id = "f2dfog" + (++gid), lg = S("linearGradient", { id, x1: 0, y1: 0, x2: 0, y2: 1 }, defs);
      S("stop", { offset: 0, "stop-color": C.fog, "stop-opacity": 0 }, lg); S("stop", { offset: 0.45, "stop-color": C.fog, "stop-opacity": 0.2 }, lg); S("stop", { offset: 1, "stop-color": "#DDE3EA", "stop-opacity": 0.55 }, lg);
      fog = S("rect", { x: -200, y: 0, width: 1480, height: 1920, fill: `url(#${id})` }, px);
    }
    return {
      d, world, far, mid, stars, sun, wins,
      tick(t, follow = 0) {
        far.setAttribute("transform", `translate(${-((follow * 0.25) % 1080)} 0)`);
        mid.setAttribute("transform", `translate(${-((follow * 0.55) % 1140)} 0)`);
        if (fog) fog.setAttribute("x", -200 + 60 * Math.sin(t * 0.4));
        for (const f of parts) {
          if (f.rain) { const y = ((f.y + t * f.v) % 2100) - 120; f.el.setAttribute("transform", `translate(${f.x - (y + 120) * 0.25} ${y}) rotate(14)`); continue; }
          const y = (f.y + t * f.v) % 1960 - 20, x = ((((f.x + 50 + Math.sin(t * 0.8 + f.w) * 18 - follow * 0.9) % 1180) + 1180) % 1180) - 50;
          if (f.r != null) f.el.setAttribute("transform", `translate(${x} ${y}) rotate(${f.r + t * 90})`);
          else { f.el.setAttribute("cx", x); f.el.setAttribute("cy", y); }
        }
      },
    };
  }

  // ---------------------------------------------------------------- décor de rue (ép. 9 ; décors selon le mood depuis le 1/11 soir)
  // `decor` (DECORS) choisit ciel, lointain, sol, particules ; `daylight` [{at, v}] fond vers le plein jour ; `dawn` lueur d'aube ;
  // `snow: true` = décor snow. Combinable avec `light`/`green_at` (feu), `follow`, `drive_at`.
  function street(g, sh) {
    const defs = S("defs", {}, g);
    const d0 = decorOf(sh, false);
    const dec = drawDecor(g, defs, d0, sh.seed || 5);
    const world = dec.world;
    // `daylight` [{at, v}] : fondu du décor courant vers suburb_day (31/10, ép. 16) ; `dawn` : lueur d'aube
    const dayDec = sh.daylight ? drawDecor(g, defs, DECORS.suburb_day, sh.seed || 5) : null;
    if (dayDec) dayDec.world.setAttribute("opacity", 0);
    const rg = S("radialGradient", { id: "f2dawn" + (++gid) }, defs);
    S("stop", { offset: 0, "stop-color": "#F7D9B0", "stop-opacity": 1 }, rg); S("stop", { offset: 1, "stop-color": "#F7D9B0", "stop-opacity": 0 }, rg);
    const dawn = S("ellipse", { cx: 540, cy: 1150, rx: 1000, ry: 560, fill: `url(#f2dawn${gid})`, opacity: 0 }, g);
    // sol : trottoir + route + tirets (parallaxe 1), couleurs du décor (fondu vers le jour avec daylight)
    const gnd = [];
    gnd.push([S("rect", { x: -400, y: 1232, width: 1880, height: 40, fill: d0.walk }, g), d0.walk, DAY.walk]);
    gnd.push([S("rect", { x: -400, y: 1268, width: 1880, height: 14, fill: d0.snowRoofs ? C.snow2 : C.slate }, g), d0.snowRoofs ? C.snow2 : C.slate, "#9AA6B8"]);
    gnd.push([S("rect", { x: -400, y: 1282, width: 1880, height: 700, fill: d0.road }, g), d0.road, DAY.road]);
    const dashes = S("g", {}, g);
    for (let i = -6; i < 14; i++) S("rect", { x: i * 180, y: 1470, width: 96, height: 12, rx: 6, fill: C.cream, opacity: 0.55 }, dashes);
    gnd.push([S("rect", { x: -400, y: 1660, width: 1880, height: 400, fill: d0.verge }, g), d0.verge, DAY.verge]);
    S("rect", { x: -400, y: 1660, width: 1880, height: 10, fill: d0.snowRoofs ? C.snow2 : C.slate2, opacity: 0.5 }, g);
    if (d0.wet) S("rect", { x: -400, y: 1282, width: 1880, height: 700, fill: grad(defs, [[0, "#9AA6B8", 0.22], [1, "#9AA6B8", 0]]) }, g);   // route mouillée : reflet
    // réverbères du décor (parallaxe 1)
    if (d0.lamps) { const lamps = S("g", {}, g); for (let i = -2; i < 6; i++) { const x = i * 520 + 60;
      S("rect", { x, y: 900, width: 12, height: 340, fill: C.slate2 }, lamps);
      S("path", { d: `M${x + 6} 904 C${x + 6} 880 ${x + 30} 872 ${x + 70} 874`, stroke: C.slate2, "stroke-width": 10, fill: "none" }, lamps);
      S("ellipse", { cx: x + 74, cy: 880, rx: 22, ry: 8, fill: "#F2D9A6" }, lamps);
      S("path", { d: `M${x + 54} 884 L${x - 40} 1236 L${x + 190} 1236 L${x + 94} 884 Z`, fill: "#F2D9A6", opacity: 0.05 }, lamps); } }
    // feu tricolore (ép. 12) : `light` "red" (défaut si le paramètre est là), `green_at` = passe au vert
    let tl = null;
    if (sh.light) {
      const lx = sh.light_x ?? 880;
      tl = S("g", {}, g);
      S("rect", { x: lx - 9, y: 760, width: 18, height: 480, fill: C.slate2 }, tl);
      S("rect", { x: lx - 46, y: 560, width: 92, height: 230, rx: 22, fill: "#0A0F18", stroke: C.slate2, "stroke-width": 6 }, tl);
      tl.red = S("circle", { cx: lx, cy: 610, r: 30, fill: "#FF3B30" }, tl);
      tl.amb = S("circle", { cx: lx, cy: 675, r: 30, fill: "#3A2A10" }, tl);
      tl.grn = S("circle", { cx: lx, cy: 740, r: 30, fill: "#10301C" }, tl);
      tl.halo = S("circle", { cx: lx, cy: 610, r: 80, fill: "#FF3B30", opacity: 0.18 }, tl);
    }
    const carG = S("g", {}, g);
    const smk = smoke(carG, sh.seed || 1);
    const auto = car(carG, {});
    let lastDl = -1;
    return (t) => {
      const lights = sh.lights_at == null ? 0 : prog(t, sh.lights_at, 0.25);
      // départ : distance parcourue (accélération douce puis vitesse constante)
      const v = sh.speed || 900, a = sh.accel || 0.9;
      const tt = sh.drive_at == null ? 0 : Math.max(0, t - sh.drive_at);
      const dist = tt < a ? (v * tt * tt) / (2 * a) : v * (tt - a / 2);
      const follow = sh.follow ? dist : 0;   // caméra qui suit : le décor défile, la voiture reste
      const carX = (sh.car_x ?? 140) + (dist - follow) * (sh.car_scale ?? 1);
      const sc = sh.car_scale ?? 1;
      dec.tick(t, follow);
      if (dayDec) dayDec.tick(t, follow);
      dashes.setAttribute("transform", `translate(${-((follow * sc) % 180)} 0)`);
      const dl = clamp(kf(sh.daylight, t, "v", 0));
      dawn.setAttribute("opacity", kf(sh.dawn, t, "v", 0) * 0.45 * (1 - dl));
      dec.stars.setAttribute("opacity", (d0.stars ? 1 : 0) * (1 - kf(sh.dawn, t, "v", 0) * 0.8) * (1 - dl));
      if (dl !== lastDl) { if (dayDec) dayDec.world.setAttribute("opacity", dl); for (const [el, a, b] of gnd) el.setAttribute("fill", mix(a, b, dl)); for (const w of dec.wins) { if (w.dataset.o == null) w.dataset.o = w.getAttribute("opacity"); w.setAttribute("opacity", +w.dataset.o * (1 - dl)); } lastDl = dl; }
      carG.setAttribute("transform", `translate(${carX} ${1430 - 300 * sc}) scale(${sc})`);
      // `off_at` : le moteur se coupe (vibration et fumée s'arrêtent) ; `on_at` : il repart (petite secousse, fumée)
      const eng = sh.off_at == null || t < sh.off_at ? 1 : sh.on_at != null && t >= sh.on_at ? 1 : 1 - prog(t, sh.off_at, 0.25);
      const on = (sh.smoke_at == null ? 0 : prog(t, sh.smoke_at, 0.3) * (sh.drive_at != null && t > sh.drive_at ? 1 - 0.75 * prog(t, sh.drive_at, 1.2) : 1)) * eng;
      if (sh.on_at != null && t >= sh.on_at) carG.setAttribute("transform", carG.getAttribute("transform") + ` translate(0 ${-6 * Math.sin(Math.PI * clamp((t - sh.on_at) / 0.25))})`);
      if (tl) {
        const gr = sh.green_at != null && t >= sh.green_at;
        tl.red.setAttribute("fill", gr ? "#3A1410" : "#FF3B30"); tl.grn.setAttribute("fill", gr ? "#34C759" : "#10301C");
        tl.halo.setAttribute("cy", gr ? 740 : 610); tl.halo.setAttribute("fill", gr ? "#34C759" : "#FF3B30");
      }
      smk(t, 36, 262, { on, hot: sh.hot_at == null ? 0 : prog(t, sh.hot_at, 0.8, ease.io), drift: dist > 0 ? 160 : 0 });
      auto.set(t, { lights: lights || (d0.day ? 0 : 0), frost: sh.frost ? 1 - 0.3 * prog(t, sh.lights_at, 3) : 0, run: sh.lights_at != null && t > sh.lights_at ? eng : 0, roll: dist });
    };
  }

  // ---------------------------------------------------------------- vue en coupe : la voiture, capot ôté, le moteur
  function cutaway(g, sh) {
    S("rect", { x: -400, y: -600, width: 1880, height: 2600, fill: C.night }, g);
    // fond de blueprint discret
    const grid = S("g", { opacity: 0.07 }, g);
    for (let x = 0; x <= 1080; x += 60) S("rect", { x, y: 0, width: 2, height: 1920, fill: C.cream }, grid);
    for (let y = 0; y <= 1920; y += 60) S("rect", { x: 0, y, width: 1080, height: 2, fill: C.cream }, grid);
    S("rect", { x: -400, y: 1236, width: 1880, height: 8, rx: 4, fill: C.slate2 }, g);
    const carG = S("g", { transform: "translate(140 936)" }, g);
    const auto = car(carG, {});
    return (t) => {
      auto.set(t, { cut: prog(t, sh.cut_at, 0.5), temp: kf(sh.temp, t, "v", 0), oil: prog(t, sh.oil_at, 0.4), run: 1, lights: 1 });
    };
  }

  // ---------------------------------------------------------------- graphe : température du moteur selon le temps
  function graph(g, sh) {
    backdrop(g, sh);
    const ink = sh.paper ? PAPER.ink : C.cream;   // encre : nuit sur papier, crème sur fond sombre
    const X0 = 150, Y0 = 1180, W = 800, H = 570;   // origine en bas à gauche
    const axes = S("path", { d: `M${X0} ${Y0 - H - 30} L${X0} ${Y0} L${X0 + W + 20} ${Y0}`, fill: "none", stroke: ink, "stroke-width": 7, "stroke-linecap": "round", "stroke-linejoin": "round" }, g);
    const axLen = H + 30 + W + 20;
    axes.setAttribute("stroke-dasharray", `${axLen} ${axLen}`);
    // étiquette de l'axe x à x 820 (pas 970) : à y ≈ 1150 elle entrait dans la bande droite des boutons (qa_video, 30/10)
    const xl = S("text", { x: X0 + W - 130, y: Y0 - 24, "text-anchor": "end", fill: sh.paper ? PAPER.ink2 : sh.day ? C.cream : C.fog, ...font(38, 800), "letter-spacing": 3 }, g); xl.textContent = sh.x_label || "TIME";
    const yl = S("text", { x: X0 - 40, y: Y0 - H - 50, fill: sh.paper ? PAPER.ink2 : sh.day ? C.cream : C.fog, ...font(38, 800), "letter-spacing": 3 }, g); yl.textContent = sh.y_label || "ENGINE TEMP";
    const icons = S("g", {}, g);   // flocon en bas, flamme en haut de l'axe vertical
    S("path", { d: `M${X0 - 60} ${Y0 - 40}l24 0m-12 -12l0 24m-8.5 -20.5l17 17m0 -17l-17 17`, stroke: C.cold, "stroke-width": 4, "stroke-linecap": "round" }, icons);
    const band = S("rect", { x: X0 + 6, y: Y0 - H, width: W, height: 110, fill: ink, opacity: 0 }, g);
    const bandT = S("text", { x: sh.band?.right ? X0 + W - 20 : X0 + 30, y: Y0 - H + 72, "text-anchor": sh.band?.right ? "end" : "start", fill: C.night, ...font(44, 900), "letter-spacing": 3, opacity: 0 }, g); bandT.textContent = sh.band?.label || "WARM";
    const curves = (sh.curves || []).map((c) => {
      const pts = c.pts.map(([x, y]) => [X0 + x * W, Y0 - y * H]);
      let d = `M${pts[0][0]} ${pts[0][1]}`;
      for (let i = 1; i < pts.length; i++) {   // courbe lissée (Catmull-Rom → Bézier)
        const p0 = pts[i - 2] || pts[i - 1], p1 = pts[i - 1], p2 = pts[i], p3 = pts[i + 1] || p2;
        d += ` C${p1[0] + (p2[0] - p0[0]) / 6} ${p1[1] + (p2[1] - p0[1]) / 6} ${p2[0] - (p3[0] - p1[0]) / 6} ${p2[1] - (p3[1] - p1[1]) / 6} ${p2[0]} ${p2[1]}`;
      }
      const col = c.color === "orange" ? C.orange : c.color === "fog" ? (sh.paper ? C.mist : sh.day ? "#1E4A80" : C.fog) : ink;
      const path = S("path", { d, fill: "none", stroke: col, "stroke-width": c.width || 12, "stroke-linecap": "round" }, g);
      const len = path.getTotalLength();
      const head = S("circle", { r: (c.width || 12) * 1.2, fill: col }, g);
      const lab = S("text", { fill: col, ...font(46, 900), "letter-spacing": 2 }, g); lab.textContent = c.label || "";
      // `strike_at` (2/11, ép. 22) : la croyance est barrée (trait sur l'étiquette + croix sur la tête) et pâlit,
      // pour qu'aucune image prise seule ne montre la courbe du mythe comme si c'était le vrai
      const strike = c.strike_at != null ? S("path", { fill: "none", stroke: ink, "stroke-width": 9, "stroke-linecap": "round", opacity: 0 }, g) : null;
      return { c, path, len, head, lab, dash: c.dash, strike };
    });
    const marks = (sh.marks || []).map((m) => {
      const x = X0 + m.x * W;
      const ln = S("path", { d: `M${x} ${Y0} L${x} ${Y0 - H}`, stroke: ink, "stroke-width": 4, "stroke-dasharray": "4 14", "stroke-linecap": "round" }, g);
      const tx = S("text", { x, y: Y0 + 60, "text-anchor": "middle", fill: ink, ...font(44, 900) }, g); tx.textContent = m.label;
      return { m, ln, tx };
    });
    return (t) => {
      const a = prog(t, sh.axes_at ?? sh.at, 0.5, ease.io);
      axes.setAttribute("stroke-dashoffset", axLen * (1 - a));
      xl.setAttribute("opacity", a); yl.setAttribute("opacity", a); icons.setAttribute("opacity", a);
      const b = sh.band ? prog(t, sh.band.at, 0.4) : 0;
      band.setAttribute("opacity", 0.14 * b); bandT.setAttribute("opacity", b);
      bandT.setAttribute("fill", ink);
      for (const k of curves) {
        const u = prog(t, k.c.draw_at, k.c.dur ?? 1.2, k.c.ease === "in" ? ease.in : ease.io);
        const L = k.len * u;
        if (k.dash) { k.path.setAttribute("stroke-dasharray", dashTrace(k.len, L)); k.path.setAttribute("stroke-dashoffset", 0); }
        else { k.path.setAttribute("stroke-dasharray", `${k.len} ${k.len}`); k.path.setAttribute("stroke-dashoffset", k.len - L); }
        const p = k.path.getPointAtLength(Math.max(0.01, L));
        k.head.setAttribute("cx", p.x); k.head.setAttribute("cy", p.y);
        // étiquette hors de la bande droite des boutons (x > 850 entre y 900 et 1440) : bornée à 840 (qa_video, 30/10)
        const ly = p.y + (k.c.ly ?? 14), lx = p.x + (k.c.lx ?? 26);
        // et jamais hors cadre à gauche quand l'étiquette naît avec un `lx` négatif (ép. 22 : « NK » coupé au 1er px)
        k.lab.setAttribute("x", Math.max(k.c.label_end ? 0 : 40, ly > 860 && ly < 1480 ? Math.min(lx, k.c.label_end ? 840 : 700) : lx)); k.lab.setAttribute("y", ly);
        const la = k.c.label_end ? clamp((u - 0.85) / 0.15) : prog(t, k.c.label_at ?? k.c.draw_at, 0.3);
        k.lab.setAttribute("opacity", u > 0 ? la : 0);
        k.lab.setAttribute("text-anchor", k.c.label_end ? "end" : "start");
        const st = k.strike ? prog(t, k.c.strike_at, 0.3, ease.io) : 0;
        const fade = (k.c.fade_at != null ? 1 - 0.75 * prog(t, k.c.fade_at, 0.5) : 1) * (1 - 0.55 * st);
        k.path.setAttribute("opacity", (u > 0 ? 1 : 0) * fade); k.head.setAttribute("opacity", (u > 0 ? 1 : 0) * fade); k.lab.setAttribute("opacity", (u > 0 ? la : 0) * fade);
        if (k.strike) {
          // trait sur toute la largeur de l'étiquette, puis croix sur la tête de la courbe ; l'encre reste pleine
          const bx = k.lab.getBBox(), w = bx.width + 24, x0 = bx.x - 12, y = bx.y + bx.height * 0.55;
          const hx = p.x, hy = p.y, r = 34;
          const d = `M${x0} ${y} L${x0 + w} ${y} M${hx - r} ${hy - r} L${hx + r} ${hy + r} M${hx + r} ${hy - r} L${hx - r} ${hy + r}`;
          k.strike.setAttribute("d", d);
          const tot = w + 4 * r * Math.SQRT2;
          k.strike.setAttribute("stroke-dasharray", `${tot} ${tot}`); k.strike.setAttribute("stroke-dashoffset", tot * (1 - st));
          k.strike.setAttribute("opacity", u > 0 && st > 0 ? 1 : 0);
        }
      }
      for (const m of marks) {
        const u = prog(t, m.m.at, 0.35, ease.back);
        m.ln.setAttribute("opacity", clamp(u)); m.tx.setAttribute("opacity", clamp(u));
        m.tx.setAttribute("transform", `translate(0 ${(1 - u) * 20})`);
      }
    };
  }
  // pointillé « 22 vide 20 » limité aux L premiers px du tracé
  function dashTrace(len, L) {
    const out = [];
    let s = 0;
    while (s + 42 < L) { out.push(22, 20); s += 42; }
    const rest = L - s;
    out.push(Math.min(22, rest), len + 100);
    return out.join(" ");
  }

  // ---------------------------------------------------------------- schéma de flux : l'essence payée → chaleur
  function flow(g, sh) {
    S("rect", { x: -400, y: -600, width: 1880, height: 2600, fill: C.night }, g);
    // bidon d'essence (orange = ce qui coûte) avec pièces
    const can = S("g", { transform: "translate(540 470)" }, g);
    S("path", { d: "M-80 -90 L50 -90 L90 -50 L90 110 C90 120 82 128 72 128 L-72 128 C-82 128 -90 120 -90 110 L-90 -80 C-90 -86 -86 -90 -80 -90 Z", fill: C.orange }, can);
    S("path", { d: "M-40 -90 L-40 -124 L10 -124 L10 -90", fill: "none", stroke: C.orange, "stroke-width": 16, "stroke-linejoin": "round" }, can);
    const dol = S("text", { x: 0, y: 70, "text-anchor": "middle", fill: C.night, ...font(150, 900) }, can); dol.textContent = "$";
    // moteur au centre
    const eng = S("g", { transform: "translate(540 860)" }, g);
    S("rect", { x: -120, y: -80, width: 240, height: 160, rx: 22, fill: C.cream2 }, eng);
    for (let k = 0; k < 4; k++) S("rect", { x: -100 + k * 52, y: -112, width: 40, height: 44, rx: 6, fill: C.mist }, eng);
    const pipe1 = S("path", { d: "M540 610 L540 760", stroke: C.orange, "stroke-width": 30, "stroke-linecap": "round", fill: "none" }, g);
    // sortie 1 : les roues (rien)
    const toWheels = S("path", { d: "M440 940 C380 1020 300 1050 250 1120", stroke: C.mist, "stroke-width": 10, "stroke-dasharray": "4 18", "stroke-linecap": "round", fill: "none" }, g);
    const wheel = S("g", { transform: "translate(230 1230)" }, g);
    S("circle", { r: 90, fill: "#121A28" }, wheel);
    S("circle", { r: 52, fill: C.mist }, wheel);
    S("circle", { r: 14, fill: C.cream2 }, wheel);
    const zero = S("text", { x: 230, y: 1400, "text-anchor": "middle", fill: C.fog, ...font(84, 900) }, g); zero.textContent = "0 %";
    const zeroSub = S("text", { x: 230, y: 1440, "text-anchor": "middle", fill: C.fog, ...font(32, 800), "letter-spacing": 3 }, g); zeroSub.textContent = "WHEELS";
    // sortie 2 : la chaleur (tout)
    const toHeat = S("path", { d: "M640 940 C700 1020 760 1060 800 1120", stroke: C.orange, "stroke-width": 44, "stroke-linecap": "round", fill: "none" }, g);
    const heat = S("g", { transform: "translate(810 1240)" }, g);
    const hw = [0, 1, 2].map((k) => S("path", { d: "", fill: "none", stroke: C.orange, "stroke-width": 16, "stroke-linecap": "round" }, heat));
    const heatT = S("text", { x: 810, y: 1420, "text-anchor": "middle", fill: C.orange, ...font(64, 900), "letter-spacing": 3 }, g); heatT.textContent = "HEAT";
    const len1 = 150, lenH = toHeat.getTotalLength(), lenW = toWheels.getTotalLength();
    return (t) => {
      const a = prog(t, sh.gas_at, 0.4, ease.back);
      can.setAttribute("transform", `translate(540 ${470 + (1 - a) * 40}) scale(${0.6 + 0.4 * a})`);
      can.setAttribute("opacity", clamp(a * 2));
      const p1 = prog(t, sh.gas_at + 0.2, 0.5, ease.io);
      pipe1.setAttribute("stroke-dasharray", `${len1} ${len1}`); pipe1.setAttribute("stroke-dashoffset", len1 * (1 - p1));
      eng.setAttribute("opacity", prog(t, sh.gas_at, 0.3));
      const w = prog(t, sh.wheels_at, 0.4);
      toWheels.setAttribute("opacity", w); wheel.setAttribute("opacity", 0.35 + 0 * w); wheel.setAttribute("opacity", w * 0.7);
      zero.setAttribute("opacity", w); zeroSub.setAttribute("opacity", w);
      const h = prog(t, sh.heat_at, 0.6, ease.io);
      toHeat.setAttribute("stroke-dasharray", `${lenH} ${lenH}`); toHeat.setAttribute("stroke-dashoffset", lenH * (1 - h));
      const hh = prog(t, sh.heat_at + 0.35, 0.4, ease.back);
      heatT.setAttribute("opacity", clamp(hh)); heatT.setAttribute("transform", `translate(810 1420) scale(${0.7 + 0.3 * hh}) translate(-810 -1420)`);
      hw.forEach((p, k) => {
        const x = -60 + k * 60, ph = (t * 1.3 + k * 0.33) % 1;
        let d = `M${x} ${60 - ph * 40}`;
        for (let j = 1; j <= 7; j++) d += ` L${x + Math.sin(j * 1.3 + t * 5 + k) * 14} ${60 - ph * 40 - j * 20}`;
        p.setAttribute("d", d);
        p.setAttribute("opacity", clamp(hh) * (0.35 + 0.65 * Math.sin(Math.PI * ph)));
      });
      // pièces qui tombent du bidon dans le moteur
      void lenW;
    };
  }

  // ---------------------------------------------------------------- téléphone : envoyer la vidéo
  function phone(g, sh) {
    backdrop(g, sh);
    const ph = S("g", {}, g);
    S("rect", { x: 300, y: 330, width: 480, height: 940, rx: 64, fill: C.slate }, ph);
    S("rect", { x: 324, y: 354, width: 432, height: 892, rx: 46, fill: C.night2 }, ph);
    S("rect", { x: 480, y: 372, width: 120, height: 26, rx: 13, fill: C.slate }, ph);
    // bulle de message : la voiture qui part + chrono 30 s
    const bub = S("g", {}, ph);
    S("rect", { x: 380, y: 700, width: 340, height: 220, rx: 36, fill: C.cream }, bub);
    S("path", { d: "M680 900 L730 950 L700 900 Z", fill: C.cream }, bub);
    const mini = S("g", { transform: "translate(410 760) scale(0.34)" }, bub);
    S("path", { d: BODY, fill: C.mist }, mini);
    for (const cx of [170, 630]) S("circle", { cx, cy: 250, r: 54, fill: C.night }, mini);
    const plane = S("g", {}, g);
    S("path", { d: "M0 0 L120 -46 L56 40 L48 6 Z M48 6 L120 -46", fill: C.orange, stroke: C.orange, "stroke-width": 6, "stroke-linejoin": "round" }, plane);
    const btn = S("circle", { cx: 540, cy: 1140, r: 56, fill: C.orange }, ph);
    const arrow = S("path", { d: "M518 1162 L562 1118 M532 1118 L562 1118 L562 1148", stroke: C.night, "stroke-width": 10, "stroke-linecap": "round", "stroke-linejoin": "round", fill: "none" }, ph);
    return (t) => {
      const a = prog(t, sh.at, 0.45, ease.back);
      ph.setAttribute("transform", `translate(0 ${(1 - a) * 400})`);
      const press = prog(t, sh.send_at, 0.12) * (1 - prog(t, sh.send_at + 0.15, 0.2));
      btn.setAttribute("r", 56 - 8 * press);
      const fly = prog(t, sh.send_at + 0.1, 1.0, ease.in);
      bub.setAttribute("transform", `translate(${fly * 700} ${-fly * 900}) rotate(${fly * 20} 550 810)`);
      bub.setAttribute("opacity", 1 - fly);
      const f2 = prog(t, sh.send_at + 0.1, 1.6, ease.io);
      plane.setAttribute("transform", `translate(${560 + f2 * 520} ${1100 - f2 * 1000}) rotate(-20)`);
      plane.setAttribute("opacity", t > sh.send_at ? 1 - prog(t, sh.send_at + 1.4, 0.3) : 0);
      void arrow;
    };
  }

  // ---------------------------------------------------------------- chrono (indicateur persistant)
  function watch(parent, p) {
    const g = S("g", { opacity: 0 }, parent);
    S("rect", { x: -16, y: -132, width: 32, height: 26, rx: 6, fill: C.cream2 }, g);
    S("rect", { x: 62, y: -106, width: 22, height: 18, rx: 5, fill: C.cream2, transform: "rotate(40)" }, g);
    S("circle", { r: 104, fill: C.cream }, g);
    S("circle", { r: 88, fill: C.night }, g);
    const arc = S("path", { d: "", fill: "none", stroke: C.cream, "stroke-width": 14, "stroke-linecap": "round" }, g);
    for (let k = 0; k < 12; k++) S("rect", { x: -3, y: -84, width: 6, height: k % 3 ? 10 : 18, rx: 3, fill: C.mist, transform: `rotate(${k * 30})` }, g);
    const hand = S("rect", { x: -4, y: -74, width: 8, height: 78, rx: 4, fill: C.cream }, g);
    S("circle", { r: 9, fill: C.cream }, g);
    const txt = S("text", { y: 168, "text-anchor": "middle", fill: C.cream, ...font(64, 900) }, g);
    const sweep = (u) => {
      if (u <= 0.0001) return "";
      const a = Math.min(u, 0.9999) * 2 * Math.PI, r = 66;
      return `M0 ${-r} A${r} ${r} 0 ${a > Math.PI ? 1 : 0} 1 ${r * Math.sin(a)} ${-r * Math.cos(a)}`;
    };
    // p.keys : [{at, x, y, s, dur}] place ; p.runs : [{at, from, to, dur, label, q, ok, color}] valeur (s)
    HF.onTick((t) => {
      let vis = prog(t, p.at, 0.35, ease.back) * (p.out != null ? 1 - prog(t, p.out, 0.25) : 1);
      for (const h of p.hide || []) if (t >= h.at && t < h.out) vis = 0;
      const x = kf(p.keys, t, "x", 880), y = kf(p.keys, t, "y", 420), s = kf(p.keys, t, "s", 1);
      g.setAttribute("opacity", clamp(vis * 1.5));
      g.setAttribute("transform", `translate(${x} ${y}) scale(${s * (0.6 + 0.4 * vis)})`);
      let val = 0, run = null;
      for (const r of p.runs || []) if (t >= r.at) run = r;
      if (run) {
        const u = clamp((t - run.at) / (run.dur || 1));
        val = lerp(run.from || 0, run.to, run.ease === "lin" ? u : run.ease === "out" ? ease.out(u) : ease.io(u));
      }
      const hot = run && run.color === "orange";
      const col = hot ? C.orange : C.cream;
      arc.setAttribute("d", sweep((val % 60) / 60 + (val >= 60 && val % 60 < 0.01 ? 1 : 0)));
      arc.setAttribute("stroke", col);
      hand.setAttribute("transform", `rotate(${(val / 60) * 360})`);
      const m = Math.floor(val / 60), sec = Math.floor(val % 60);
      const done = run && t >= run.at + (run.dur || 1);
      txt.textContent = run ? (run.label && done ? run.label : `${m}:${String(sec).padStart(2, "0")}`) + (run.q && done ? "?" : "") : "0:00";
      txt.setAttribute("fill", col);
      // petit sursaut quand la valeur se pose
      const pop = run && run.ok ? Math.sin(Math.PI * clamp((t - run.at - (run.dur || 1)) / 0.3)) : 0;
      txt.setAttribute("transform", `scale(${1 + 0.18 * pop})`);
    });
  }


  // ================================================================ ép. 10 (ABS) : route de nuit, pédale, roue, vue de dessus
  // Mouvement freiné : vitesse v jusqu'à b (début du freinage), puis décélération `dec` ; `gaps` = [[t0, t1]…] où le pied
  // est levé (aucun freinage). Renvoie la distance parcourue à l'instant t (intégration fine, rendu image par image).
  function travel(t, o) {
    const v0 = o.speed || 900, b = o.brake_at == null ? null : Math.max(0, o.brake_at), dec = o.dec || 900;
    if (b == null || t <= b) return v0 * t;
    let d = v0 * b, v = v0;
    const N = Math.ceil((t - b) / 0.004), dt = (t - b) / N;
    for (let i = 0; i < N && v > 0; i++) {
      const tt = b + i * dt;
      const lifted = (o.gaps || []).some(([g0, g1]) => tt >= g0 && tt < g1);
      if (!lifted) v = Math.max(0, v - dec * dt);
      d += v * dt;
    }
    return d;
  }

  // ---------------------------------------------------------------- route de nuit, vue de profil (ville au loin)
  function road(g, sh) {
    const defs = S("defs", {}, g);
    const d0 = decorOf(sh, false);
    const dec = drawDecor(g, defs, d0, 13);
    const world = dec.world, far = dec.far;
    // réverbères (parallaxe 1)
    const lamps = S("g", { opacity: !d0.lamps || sh.slope ? 0 : 1 }, g);
    for (let i = -4; i < 16; i++) {
      const x = i * 520;
      S("rect", { x, y: 900, width: 12, height: 340, fill: C.slate2 }, lamps);
      S("path", { d: `M${x + 6} 904 C${x + 6} 880 ${x + 30} 872 ${x + 70} 874`, stroke: C.slate2, "stroke-width": 10, fill: "none" }, lamps);
      S("ellipse", { cx: x + 74, cy: 880, rx: 22, ry: 8, fill: "#F2D9A6" }, lamps);
      S("path", { d: `M${x + 54} 884 L${x - 40} 1236 L${x + 190} 1236 L${x + 94} 884 Z`, fill: "#F2D9A6", opacity: 0.05 }, lamps);
    }
    // slope (degrés, ép. 14) : le sol et les voitures penchent autour de (540, 1300), la ville reste droite = une descente
    const ground = S("g", sh.slope ? { transform: `rotate(${sh.slope} 540 1300)` } : {}, g);
    S("rect", { x: -900, y: 1232, width: 2880, height: 40, fill: d0.walk }, ground);
    S("rect", { x: -900, y: 1272, width: 2880, height: 700, fill: d0.road }, ground);
    if (d0.wet) S("rect", { x: -900, y: 1272, width: 2880, height: 700, fill: grad(defs, [[0, "#9AA6B8", 0.22], [1, "#9AA6B8", 0]]) }, ground);
    const dashes = S("g", {}, ground);
    for (let i = -6; i < 30; i++) S("rect", { x: i * 180, y: 1470, width: 96, height: 12, rx: 6, fill: C.cream, opacity: 0.5 }, dashes);
    S("rect", { x: -900, y: 1660, width: 2880, height: 1400, fill: d0.verge }, ground);
    const skid = S("path", { d: "", stroke: "#05080D", "stroke-width": 18, "stroke-linecap": "round", fill: "none", opacity: 0.85 }, ground);
    const leadG = S("g", { opacity: sh.no_lead ? 0 : 1 }, ground);
    const lead = car(leadG, { color: C.mist, shade: C.slate2 });
    const meG = S("g", {}, ground);
    const me = car(meG, {});
    const glowL = S("ellipse", { rx: 70, ry: 40, fill: "#E0475B", opacity: 0 }, ground);
    return (t) => {
      const sc = sh.car_scale ?? 0.62;
      const meD = travel(t - (sh.t0_at ?? sh.t0 ?? sh.at), { speed: sh.speed || 900, brake_at: sh.brake_at != null ? sh.brake_at - (sh.t0_at ?? sh.t0 ?? sh.at) : null, dec: sh.dec || 700 });
      const leadD = (sh.gap ?? 900) + travel(t - (sh.t0_at ?? sh.t0 ?? sh.at), { speed: sh.speed || 900, brake_at: sh.lead_stop_at != null ? sh.lead_stop_at - (sh.t0_at ?? sh.t0 ?? sh.at) : null, dec: sh.lead_dec || 2600 });
      const camX = meD;   // caméra qui suit la voiture crème
      const baseX = sh.car_x ?? 60;
      dec.tick(t, camX);
      lamps.setAttribute("transform", `translate(${-(camX % 520)} 0)`);
      dashes.setAttribute("transform", `translate(${-(camX % 180)} 0)`);
      const y = 1430 - 300 * sc;
      meG.setAttribute("transform", `translate(${baseX} ${y}) scale(${sc})`);
      const lx = baseX + (leadD - meD) * 1;
      leadG.setAttribute("transform", `translate(${lx} ${y}) scale(${sc})`);
      const leadBrake = sh.lead_stop_at != null && t >= sh.lead_stop_at ? 1 : 0;
      const meBrake = sh.brake_at != null && t >= sh.brake_at ? 1 : 0;
      lead.set(t, { lights: d0.day ? 0 : 1, brake: leadBrake, roll: leadD / sc, run: 0 });
      me.set(t, { lights: d0.day ? 0 : 1, brake: meBrake, roll: (sh.lock_at != null && t > sh.lock_at ? travel(sh.lock_at - (sh.t0_at ?? sh.t0 ?? sh.at), { speed: sh.speed || 900 }) : meD) / sc, run: 0 });
      glowL.setAttribute("cx", lx + 20 * sc); glowL.setAttribute("cy", y + 182 * sc);
      glowL.setAttribute("opacity", 0.45 * leadBrake * (0.85 + 0.15 * Math.sin(t * 9)));
      skid.setAttribute("d", sh.lock_at != null && t > sh.lock_at ? `M${baseX + (170 * sc) - (meD - travel(sh.lock_at - (sh.t0_at ?? sh.t0 ?? sh.at), { speed: sh.speed || 900, brake_at: sh.brake_at - (sh.t0_at ?? sh.t0 ?? sh.at), dec: sh.dec || 700 }))} ${y + 304 * sc} L${baseX + 170 * sc} ${y + 304 * sc}` : "");
    };
  }

  // ---------------------------------------------------------------- gros plan : le pied sur la pédale de frein (refonte 31/10)
  // Le juge Gemini voyait « une pédale qui flotte dans un espace bleu, sans plancher ni pied » (ép. 17, mode jour) : le
  // plancher avait la couleur du ciel et la chaussure était 200 px au-dessus. Désormais : un vrai bas d'habitacle (dessous
  // du tableau de bord, tablier incliné, tapis nervuré, seuil de porte éclairé), une jambe en jean et une chaussure dont
  // le talon reste au sol, un accélérateur à droite pour situer le pied gauche/droit. press : images clés [{at, v}]
  // (0 = pédale haute, 1 = enfoncée) ; ghost_at : pied fantôme en pointillé qui pompe (ce qu'on croit) ; buzz_at : la
  // pédale vibre (l'ABS travaille) ; lift_at : [t…] le pied se lève (orange = perdu) ; sink_at : la pédale s'enfonce
  // mollement jusqu'au tablier (freins qui lâchent, ép. 17) + étiquette `sink_label` (« TO THE FLOOR »).
  function pedal(g, sh) {
    const wall = sh.day ? "#3A4C68" : C.night2, floorC = sh.day ? "#232F45" : "#121C2E", rib = sh.day ? "#2F3E58" : "#1A2740";
    const FLOOR = 1090;
    S("rect", { x: -400, y: -600, width: 1880, height: 2600, fill: wall }, g);
    // seuil de porte à gauche : la lumière entre par là (lecture du relief)
    S("rect", { x: -400, y: -600, width: 560, height: 2600, fill: grad(S("defs", {}, g), [[0, C.cream, sh.day ? 0.16 : 0.07], [1, C.cream, 0]], 1, 0) }, g);
    // tablier (pare-feu) incliné à droite : le fond de la course de la pédale
    S("path", { d: `M980 370 L1120 ${FLOOR} L1480 ${FLOOR} L1480 370 Z`, fill: sh.day ? "#2E3F5C" : "#101A2B" }, g);
    S("path", { d: `M980 370 L1120 ${FLOOR}`, stroke: C.slate2, "stroke-width": 6 }, g);
    // plancher : moquette + tapis nervuré
    S("rect", { x: -400, y: FLOOR, width: 1880, height: 1000, fill: floorC }, g);
    S("rect", { x: -400, y: FLOOR - 4, width: 1880, height: 8, fill: C.slate2 }, g);
    S("rect", { x: 40, y: FLOOR + 30, width: 900, height: 620, rx: 26, fill: rib, opacity: 0.9 }, g);
    for (let y = FLOOR + 60; y < FLOOR + 640; y += 30) S("rect", { x: 70, y, width: 840, height: 6, rx: 3, fill: C.cream, opacity: 0.07 }, g);
    // dessous du tableau de bord : lèvre arrondie d'où sortent les pédales
    S("rect", { x: -400, y: 220, width: 1880, height: 150, rx: 0, fill: C.slate }, g);
    S("path", { d: "M-400 370 L1480 370", stroke: C.cream, "stroke-width": 4, opacity: 0.25 }, g);
    S("circle", { cx: 640, cy: 340, r: 26, fill: C.mist }, g);
    // accélérateur (à droite, articulé au sol) : situe la pédale de frein
    const gas = S("g", {}, g);
    S("rect", { x: 884, y: 820, width: 32, height: FLOOR - 820, rx: 14, fill: C.mist, transform: `rotate(-10 900 ${FLOOR})` }, gas);
    S("rect", { x: 870, y: 800, width: 60, height: 150, rx: 16, fill: C.slate2, transform: `rotate(-10 900 ${FLOOR})` }, gas);
    // pédale de frein : bras depuis l'axe (640, 340), patin (610, 966)
    const arm = S("g", {}, g);
    S("path", { d: "M640 340 C650 560 640 760 600 960", stroke: C.mist, "stroke-width": 34, "stroke-linecap": "round", fill: "none" }, arm);
    const pad = S("rect", { x: 574, y: 866, width: 72, height: 200, rx: 20, fill: C.cream2, transform: "rotate(12 610 966)" }, arm);
    for (let k = 0; k < 4; k++) S("rect", { x: 586, y: 884 + k * 44, width: 48, height: 28, rx: 6, fill: C.mist, opacity: 0.55, transform: "rotate(12 610 966)" }, arm);
    const buzz = S("g", { opacity: 0 }, arm);
    for (const [dx, dy] of [[-150, 0], [150, -40], [-130, 70]]) S("path", { d: `M${610 + dx} ${966 + dy} l14 -14 l14 14 l14 -14 l14 14`, stroke: C.cream, "stroke-width": 7, "stroke-linecap": "round", "stroke-linejoin": "round", fill: "none" }, buzz);
    // chaussure en repère local : talon à (0, 0) posé au sol, pointe vers +x (longueur L), semelle crème, tige sombre
    const L = 440;
    const SHOE = `M0 0 C-30 -10 -36 -50 -10 -72 L40 -96 C120 -128 260 -116 340 -78 C396 -52 430 -30 ${L} -12 C${L + 8} 0 ${L - 10} 10 ${L - 30} 10 L10 12 C0 12 -4 6 0 0 Z`;
    const SOLE = `M-4 6 L${L - 26} 2 C${L - 8} 4 ${L - 6} 20 ${L - 30} 24 L4 28 C-10 28 -12 12 -4 6 Z`;
    const ghost = S("path", { d: SHOE, fill: "none", stroke: sh.day ? "#FFFFFF" : C.fog, "stroke-width": 9, "stroke-dasharray": "18 14", opacity: 0 }, g);
    // jambe (jean) : cuisse hors champ à gauche → genou → tibia → cheville ; dessinée avant la chaussure
    const leg = S("g", {}, g);
    const thigh = S("path", { stroke: "#2F4A6E", "stroke-width": 170, "stroke-linecap": "round", fill: "none" }, leg);
    const shin = S("path", { stroke: "#2F4A6E", "stroke-width": 140, "stroke-linecap": "round", fill: "none" }, leg);
    const seam = S("path", { stroke: C.cream, "stroke-width": 4, "stroke-linecap": "round", fill: "none", opacity: 0.35 }, leg);
    const shoe = S("g", {}, g);
    S("path", { d: SOLE, fill: C.cream2 }, shoe);
    S("path", { d: SHOE, fill: sh.day ? "#1B2433" : "#0B111C" }, shoe);
    S("path", { d: "M70 -90 L100 -60 M120 -104 L150 -74 M170 -112 L200 -82", stroke: C.cream, "stroke-width": 6, "stroke-linecap": "round", opacity: 0.6 }, shoe);   // lacets
    S("path", { d: `M300 -84 C340 -70 400 -40 ${L - 30} -18`, stroke: C.cream, "stroke-width": 5, "stroke-linecap": "round", opacity: 0.3 }, shoe);   // reflet de la pointe
    const lift = S("text", { x: 540, y: 1150, "text-anchor": "middle", fill: C.orange, ...font(72, 900), "letter-spacing": 4, opacity: 0 }, g); lift.textContent = sh.lift_label || "NO BRAKING";   // centrée à 540 (640 débordait à droite, qa_video 30/10)
    const sink = S("text", { x: 540, y: 1150, "text-anchor": "middle", fill: C.orange, ...font(72, 900), "letter-spacing": 4, opacity: 0 }, g); sink.textContent = sh.sink_label || "TO THE FLOOR";
    const MAX = sh.max_angle ?? 16, SINK = sh.sink_angle ?? 34;
    const rot = (x, y, a) => { const r = (a * Math.PI) / 180; return [640 + (x - 640) * Math.cos(r) - (y - 340) * Math.sin(r), 340 + (x - 640) * Math.sin(r) + (y - 340) * Math.cos(r)]; };
    return (t) => {
      let v = kf(sh.press, t, "v", 0);
      const lifts = sh.lift_at || [];
      let lifted = 0;
      for (const Lt of lifts) lifted = Math.max(lifted, prog(t, Lt, 0.12) * (1 - prog(t, Lt + (sh.lift_dur || 0.45), 0.15)));
      v = v * (1 - lifted);
      const sk = sh.sink_at != null ? prog(t, sh.sink_at, sh.sink_dur ?? 0.7, ease.in) : 0;   // la pédale cède jusqu'au tablier
      const b = sh.buzz_at != null && t >= sh.buzz_at && lifted < 0.1 ? 1 : 0;
      const jit = b ? Math.sin(t * 2 * Math.PI * 15) * 0.035 : 0;
      const ang = -lerp((v + jit) * MAX, SINK, sk);
      arm.setAttribute("transform", `rotate(${ang} 640 340)`);
      buzz.setAttribute("opacity", b * (0.55 + 0.45 * Math.sin(t * 40)));
      pad.setAttribute("fill", lifted > 0.5 || sk > 0.6 ? C.orange : C.cream2);
      // pied : la pointe suit le patin (point de contact un peu à gauche du centre), le talon reste au sol
      const [px, py] = rot(596, 990, ang);
      const toeX = px - 10 - lifted * 60, toeY = py + 6 - lifted * 110;
      const dy = FLOOR - toeY, dx = Math.sqrt(Math.max(L * L - dy * dy, 10000));
      const heelX = toeX - dx, heelY = FLOOR - lifted * 40;
      const th = (Math.atan2(toeY - heelY, toeX - heelX) * 180) / Math.PI;
      shoe.setAttribute("transform", `translate(${heelX} ${heelY}) rotate(${th})`);
      // jambe : cheville au-dessus du talon, genou en haut à gauche, cuisse vers le siège (hors champ)
      const ankle = [heelX + 60 + 20 * (1 - lifted), heelY - 70 - lifted * 30];
      const knee = [ankle[0] - 230 + 70 * v, 520 - 20 * v];
      shin.setAttribute("d", `M${ankle[0]} ${ankle[1]} L${knee[0]} ${knee[1]}`);
      thigh.setAttribute("d", `M${knee[0]} ${knee[1]} L${knee[0] - 420} ${knee[1] + 120}`);
      seam.setAttribute("d", `M${ankle[0] + 30} ${ankle[1] - 10} L${knee[0] + 40} ${knee[1] + 10}`);
      // fantôme qui pompe (ce qu'on croit) : même chaussure en pointillé, talon au sol, qui bat à 1,6 Hz
      const gp = sh.ghost_at != null && t >= sh.ghost_at ? prog(t, sh.ghost_at, 0.3) * (sh.ghost_out != null ? 1 - prog(t, sh.ghost_out, 0.25) : 1) : 0;
      const gph = (Math.sin((t - (sh.ghost_at || 0)) * Math.PI * 2 * 1.6) + 1) / 2;
      ghost.setAttribute("opacity", gp * 0.9);
      ghost.setAttribute("transform", `translate(${heelX - 40} ${FLOOR}) rotate(${th - 6 - gph * 16})`);
      lift.setAttribute("opacity", lifted);
      lift.setAttribute("transform", `translate(540 1150) scale(${0.85 + 0.15 * lifted}) translate(-540 -1150)`);
      const so = sk > 0.5 ? clamp((sk - 0.5) / 0.3) : 0;
      sink.setAttribute("opacity", so);
      sink.setAttribute("transform", `translate(540 1150) scale(${0.85 + 0.15 * so}) translate(-540 -1150)`);
    };
  }

  // ---------------------------------------------------------------- gros plan : roue, disque, étrier qui pulse
  function wheel(g, sh) {
    backdrop(g, sh);
    const grid = S("g", { opacity: sh.day ? 0 : 0.06 }, g);
    for (let x = 0; x <= 1080; x += 60) S("rect", { x, y: 0, width: 2, height: 1920, fill: C.cream }, grid);
    for (let y = 0; y <= 1920; y += 60) S("rect", { x: 0, y, width: 1080, height: 2, fill: C.cream }, grid);
    const CX = 540, CY = 860, R = 330;
    S("rect", { x: -400, y: CY + R, width: 1880, height: 1200, fill: sh.day ? DAY.road : C.road }, g);
    const dashes = S("g", {}, g);
    for (let i = -8; i < 16; i++) S("rect", { x: i * 220, y: CY + R + 90, width: 110, height: 14, rx: 7, fill: C.cream, opacity: 0.45 }, dashes);
    const rot = S("g", {}, g);
    S("circle", { cx: CX, cy: CY, r: R, fill: "#121A28" }, rot);
    for (let k = 0; k < 24; k++) S("rect", { x: CX - 12, y: CY - R, width: 24, height: 34, rx: 6, fill: "#1D2840", transform: `rotate(${k * 15} ${CX} ${CY})` }, rot);
    S("circle", { cx: CX, cy: CY, r: R - 62, fill: C.slate }, rot);
    S("circle", { cx: CX, cy: CY, r: 210, fill: C.mist }, rot);   // disque
    for (let k = 0; k < 18; k++) S("circle", { cx: CX + 160 * Math.cos(k / 18 * 6.283), cy: CY + 160 * Math.sin(k / 18 * 6.283), r: 9, fill: C.slate }, rot);
    const spokes = S("g", {}, rot);
    for (let k = 0; k < 5; k++) S("path", { d: `M${CX - 26} ${CY - 60} L${CX - 40} ${CY - 250} L${CX + 40} ${CY - 250} L${CX + 26} ${CY - 60} Z`, fill: C.cream2, transform: `rotate(${k * 72} ${CX} ${CY})` }, spokes);
    S("circle", { cx: CX, cy: CY, r: 74, fill: C.cream }, rot);
    for (let k = 0; k < 5; k++) S("circle", { cx: CX + 40 * Math.cos(k * 1.2566), cy: CY + 40 * Math.sin(k * 1.2566), r: 10, fill: C.mist }, rot);
    // point lourd (9/12, ép. 143) : masse orange collée sur la jante, qui tourne avec la roue ; `hop` (px) = la roue
    // saute une fois par tour quand la masse passe en bas
    if (sh.heavy) S("rect", { x: CX - 50, y: CY + R - 100, width: 100, height: 42, rx: 10, fill: C.orange }, rot);
    // étrier (fixe, en haut à gauche du disque) : les plaquettes serrent puis relâchent ; `caliper: false` le retire
    const cal = S("g", { transform: `rotate(-38 ${CX} ${CY})`, display: sh.caliper === false ? "none" : "inline" }, g);
    const calBody = S("rect", { x: CX - 70, y: CY - 250, width: 140, height: 120, rx: 30, fill: C.orange }, cal);
    const padA = S("rect", { x: CX - 56, y: CY - 214, width: 112, height: 16, rx: 6, fill: C.cream }, cal);
    const rings = S("g", {}, g);
    const ringEls = [0, 1, 2].map(() => S("circle", { cx: CX + (R - 40) * Math.cos(-2.24), cy: CY + (R - 40) * Math.sin(-2.24), r: 0, fill: "none", stroke: C.cream, "stroke-width": 6 }, rings));
    const cnt = S("text", { x: 540, y: 420, "text-anchor": "middle", fill: C.cream, ...font(150, 900) }, g);
    const cntSub = S("text", { x: 540, y: 490, "text-anchor": "middle", fill: C.fog, ...font(46, 800), "letter-spacing": 6 }, g); cntSub.textContent = "PER SECOND";
    return (t) => {
      const v = sh.locked ? 0 : (sh.spin ?? 1);
      // lock_at : la roue se bloque (elle ne tourne plus) pendant que la route continue de défiler dessous (glissade)
      const tl = sh.lock_at != null ? Math.min(t, sh.lock_at) : t;
      const ang = ((tl * 260 * v) % 360);
      const hop = sh.hop ? -sh.hop * Math.max(0, Math.cos(ang * Math.PI / 180)) ** 4 : 0;
      rot.setAttribute("transform", `translate(0 ${hop}) rotate(${ang} ${CX} ${CY})`);
      dashes.setAttribute("transform", `translate(${-((t * 900 * (sh.locked ? 0 : 1)) % 220)} 0)`);
      const on = sh.pulse_at != null && t >= sh.pulse_at;
      // 15 serrages par seconde : un cycle = 1/15 s (4 images à 60 i/s)
      const ph = on ? ((t - sh.pulse_at) * 15) % 1 : 0;
      const squeeze = on ? (ph < 0.5 ? 1 : 0) : prog(t, sh.squeeze_at ?? sh.lock_at, 0.15);
      padA.setAttribute("y", CY - 214 + 14 * squeeze);
      calBody.setAttribute("fill", C.orange);
      ringEls.forEach((el, k) => {
        const u = on ? (((t - sh.pulse_at) * 3 + k / 3) % 1) : 0;
        el.setAttribute("r", 40 + u * 170); el.setAttribute("opacity", on ? (1 - u) * 0.7 : 0);
      });
      const c = sh.count_at != null ? clamp((t - sh.count_at) / 1.0) : 0;
      cnt.textContent = `${Math.round(15 * c)}×`;
      const show = sh.count_at != null ? prog(t, sh.count_at, 0.2) : 0;
      cnt.setAttribute("opacity", show); cntSub.setAttribute("opacity", show);
      const pop = Math.sin(Math.PI * clamp((t - (sh.count_at ?? 0) - 1.0) / 0.3));
      cnt.setAttribute("transform", `translate(540 420) scale(${1 + 0.15 * (c >= 1 ? pop : 0)}) translate(-540 -420)`);
    };
  }

  // ---------------------------------------------------------------- vue de dessus : freinage devant une voiture arrêtée
  // lanes : [{x (centre de la route), mode "lock" | "abs" | "pump", label, ghost (pointillé = ce qu'on croit)}]
  // La voiture monte vers le haut ; l'obstacle est à y_obs ; `brake_at` début du freinage, `steer_at` l'esquive (abs).
  function carTop(parent, color, shade) {
    const g = S("g", {}, parent);
    S("rect", { x: -62, y: -118, width: 124, height: 236, rx: 40, fill: color }, g);
    S("path", { d: "M-46 -60 C-30 -74 30 -74 46 -60 L40 -24 L-40 -24 Z", fill: C.glass }, g);
    S("path", { d: "M-42 52 L42 52 L46 80 C30 90 -30 90 -46 80 Z", fill: C.glass }, g);
    S("rect", { x: -40, y: -20, width: 80, height: 68, rx: 12, fill: shade }, g);
    const wheels = [[-66, -70], [66, -70], [-66, 74], [66, 74]].map(([x, y]) => S("rect", { x: x - 14, y: y - 26, width: 28, height: 52, rx: 8, fill: "#0B111C" }, g));
    const lightsF = [-40, 40].map((x) => S("rect", { x: x - 14, y: -122, width: 28, height: 10, rx: 5, fill: C.cream }, g));
    const lightsR = [-40, 40].map((x) => S("rect", { x: x - 16, y: 112, width: 32, height: 10, rx: 5, fill: "#5E2430" }, g));
    S("path", { d: "M-62 -118 L62 -118", stroke: "none" }, g);
    void lightsF;
    return { g, wheels, lightsR };
  }
  function top(g, sh) {
    S("rect", { x: -600, y: -900, width: 2280, height: 3600, fill: sh.day ? DAY.verge : "#152033" }, g);   // bas-côtés
    const L = (sh.lanes || [{ x: 540, mode: "abs" }]).map((ln, i) => {
      const W = ln.w || 460, X = ln.x;
      const lg = S("g", {}, g);
      S("rect", { x: X - W / 2, y: -900, width: W, height: 3600, fill: sh.day ? DAY.road : C.road }, lg);
      S("rect", { x: X - W / 2 - 10, y: -900, width: 10, height: 3600, fill: C.slate2 }, lg);
      S("rect", { x: X + W / 2, y: -900, width: 10, height: 3600, fill: C.slate2 }, lg);
      const dash = S("g", {}, lg);
      for (let k = -6; k < 20; k++) S("rect", { x: X - 6, y: k * 150, width: 12, height: 80, rx: 6, fill: C.cream, opacity: 0.45 }, dash);
      const trail = S("g", {}, lg);
      const obs = carTop(lg, C.mist, C.slate2);
      const obsX = X + W / 4, obsY = sh.y_obs ?? 520;
      obs.g.setAttribute("transform", `translate(${obsX} ${obsY})`);
      obs.lightsR.forEach((l) => l.setAttribute("fill", "#E0475B"));
      const obsGlow = S("ellipse", { cx: obsX, cy: obsY + 150, rx: 80, ry: 40, fill: "#E0475B", opacity: 0.25 }, lg);
      const me = carTop(lg, ln.ghost ? "none" : C.cream, ln.ghost ? "none" : C.cream2);
      const hit = S("circle", { cx: obsX, cy: obsY + 118, r: 0, fill: "none", stroke: C.orange, "stroke-width": 10 }, lg);
      const lab = S("text", { x: X, y: sh.label_y ?? 1360, "text-anchor": "middle", fill: ln.mode === "abs" ? C.cream : C.orange, ...font(ln.size || 56, 900), "letter-spacing": 3 }, lg); lab.textContent = ln.label || "";
      void obsGlow; void i;
      return { ln, X, W, obsX, obsY, trail, me, hit, lab, marks: [] };
    });
    const y0 = sh.y_start ?? 1500;
    return (t) => {
      const t0 = sh.t0_at ?? sh.t0 ?? sh.at;
      for (const l of L) {
        const mode = l.ln.mode;
        const gaps = mode === "pump" ? (sh.gaps_at || []).map(([a, b]) => [a - t0, b - t0]) : [];
        const bAt = sh.brake_at != null ? sh.brake_at - t0 : null;
        // stop_before (2/11) : la voiture s'arrête d'elle-même à `gap` px du pare-chocs de l'obstacle (true = 70) ;
        // la décélération se calcule (dichotomie sur travel), plus besoin de régler y_start / dec à la main.
        const sb = l.ln.stop_before ?? (mode === "abs" ? sh.stop_before : null);   // au niveau du plan : voies abs seulement
        let dec = mode === "lock" ? (sh.dec_lock || 520) : (sh.dec || 900);
        if (sb != null && sb !== false && bAt != null) {
          if (l.decSB == null) {
            const want = y0 - (l.obsY + 236 + (sb === true ? 70 : sb));
            const far = (dd) => travel(bAt + 30, { speed: sh.speed || 800, brake_at: bAt, dec: dd, gaps });
            let lo = 50, hi = 20000;
            if (far(hi) > want) l.decSB = hi;   // freinage trop tardif : arrêt le plus court possible
            else { for (let k = 0; k < 40; k++) { const m = (lo + hi) / 2; if (far(m) > want) lo = m; else hi = m; } l.decSB = hi; }
          }
          dec = l.decSB;
        }
        let d = travel(t - t0, { speed: sh.speed || 800, brake_at: bAt, dec, gaps });
        const lateral = mode === "abs" && sh.steer_at != null ? -l.W / 2 * ease.io(clamp((t - sh.steer_at) / 0.9)) * (sh.steer_dir ?? 1) * -1 : 0;
        const xStart = l.X + l.W / 4;
        let x = xStart - Math.abs(lateral) * 1 * (lateral !== 0 ? 1 : 0);
        let y = y0 - d;
        const stopY = l.obsY + 236 + 6;   // pare-chocs contre pare-chocs
        let crashed = false;
        if (mode !== "abs" && y < stopY) { y = stopY; crashed = true; }
        if (sb != null && sb !== false && y < stopY) y = stopY;   // jamais à travers l'obstacle
        l.me.g.setAttribute("transform", `translate(${x} ${y}) rotate(${mode === "abs" ? -18 * Math.sin(Math.PI * clamp((t - (sh.steer_at ?? 1e9)) / 0.9)) : 0})`);
        const braking = bAt != null && t - t0 >= bAt && !gaps.some(([a, b]) => t - t0 >= a && t - t0 < b);
        l.me.lightsR.forEach((e) => e.setAttribute("fill", braking ? "#E0475B" : "#5E2430"));
        // roues avant braquées (inutile en mode lock : la voiture file tout droit)
        const steerA = mode === "lock" && sh.steer_at != null ? -24 * prog(t, sh.steer_at, 0.3) : 0;
        l.me.wheels.slice(0, 2).forEach((w, k) => w.setAttribute("transform", `rotate(${steerA} ${k ? 66 : -66} -70)`));
        // traces : roue bloquée = trace noire continue ; pump = trace orange là où le pied est levé (freinage perdu)
        const tb = bAt != null ? y0 - travel(bAt, { speed: sh.speed || 800 }) : y0;
        while (l.trail.firstChild) l.trail.removeChild(l.trail.firstChild);
        if (mode === "lock" && t - t0 > bAt) for (const dx of [-66, 66]) S("rect", { x: xStart + dx - 13, y: y + 74, width: 26, height: Math.max(0, tb - y - 74 + 74), fill: "#05080D", opacity: 0.9 }, l.trail);
        if (mode === "pump") for (const [a, b] of gaps) {
          if (t - t0 < a) continue;
          const ya = y0 - travel(a, { speed: sh.speed || 800, brake_at: bAt, dec, gaps });
          const yb = y0 - travel(Math.min(b, t - t0), { speed: sh.speed || 800, brake_at: bAt, dec, gaps });
          for (const dx of [-66, 66]) S("rect", { x: xStart + dx - 12, y: Math.max(yb, stopY) + 74, width: 24, height: Math.max(0, ya - Math.max(yb, stopY)), rx: 10, fill: C.orange, opacity: 0.8 }, l.trail);
        }
        if (l.ln.ghost) l.me.g.querySelectorAll("rect, path").forEach((e) => { e.setAttribute("stroke", C.fog); e.setAttribute("stroke-dasharray", "12 10"); e.setAttribute("stroke-width", 5); });
        const hp = crashed ? clamp((t - (l.tHit ??= t)) / 0.5) : 0;
        l.hit.setAttribute("r", 20 + hp * 110); l.hit.setAttribute("opacity", crashed ? (1 - hp) : 0);
        l.lab.setAttribute("opacity", prog(t, l.ln.label_at ?? sh.label_at, 0.3));
      }
    };
  }

  // ---------------------------------------------------------------- indicateur persistant : la pédale de frein
  // keys : place [{at, x, y, s}] ; press [{at, v}] 0-1 ; lift_at [t…] (orange = pied levé) ; label [{at, text}]
  function brakeMeter(parent, p) {
    const g = S("g", { opacity: 0 }, parent);
    S("rect", { x: -70, y: -150, width: 140, height: 300, rx: 34, fill: C.night2, opacity: 0.85 }, g);
    S("rect", { x: -26, y: -120, width: 52, height: 220, rx: 18, fill: C.slate }, g);
    const fill = S("rect", { x: -26, y: 100, width: 52, height: 0, rx: 18, fill: C.cream }, g);
    const tx = S("text", { y: 200, "text-anchor": "middle", fill: C.cream, ...font(44, 900), "letter-spacing": 2 }, g);
    const ic = S("text", { y: -170, "text-anchor": "middle", fill: C.cream, ...font(34, 800), "letter-spacing": 4 }, g); ic.textContent = p.title || "BRAKE";   // `title` (ép. 32) : « PEDAL » quand un frein de stationnement est aussi à l'écran
    HF.onTick((t) => {
      let vis = prog(t, p.at, 0.35, ease.back) * (p.out != null ? 1 - prog(t, p.out, 0.25) : 1);
      for (const h of p.hide || []) if (t >= h.at && t < h.out) vis = 0;
      const x = kf(p.keys, t, "x", 900), y = kf(p.keys, t, "y", 420), s = kf(p.keys, t, "s", 0.8);
      g.setAttribute("opacity", clamp(vis * 1.5));
      g.setAttribute("transform", `translate(${x} ${y}) scale(${s * (0.6 + 0.4 * vis)})`);
      let v = kf(p.press, t, "v", 0), lifted = 0;
      for (const L of p.lift_at || []) lifted = Math.max(lifted, prog(t, L, 0.1) * (1 - prog(t, L + (p.lift_dur || 0.45), 0.12)));
      v *= 1 - lifted;
      const buzz = p.buzz_at != null && t >= p.buzz_at && lifted < 0.1 ? Math.sin(t * 2 * Math.PI * 15) * 6 : 0;
      fill.setAttribute("height", 220 * v); fill.setAttribute("y", 100 - 220 * v + buzz);
      fill.setAttribute("fill", lifted > 0.3 ? C.orange : C.cream);
      let lab = "";
      for (const l of p.label || []) if (t >= l.at) lab = l.text;
      tx.textContent = lifted > 0.3 ? "OFF" : lab;
      tx.setAttribute("fill", lifted > 0.3 ? C.orange : C.cream);
    });
  }

  // ---------------------------------------------------------------- carton final : fond noir + son texte (h, 30/10). Refonte V2
  // (9/12/2026) : aucun texte par défaut, le découpage écrit le sien (« fin.text ») ou n'a pas de carton.
  function endcard(g, sh) {
    if (sh.carte) return carte(g, sh);
    S("rect", { x: -400, y: -600, width: 1880, height: 2600, fill: "#000" }, g);
    const tx = S("text", { x: 540, y: 850, "text-anchor": "middle", fill: C.cream, ...font(88, 900), "letter-spacing": 2 }, g);   // y 850 : au-dessus de la bande droite des boutons (y ≥ 900), qa_video 30/10
    tx.textContent = sh.text || "";
    return (t) => {
      const u = prog(t, sh.at + 0.1, 0.4, ease.back);
      tx.setAttribute("opacity", clamp(u * 1.5));
      tx.setAttribute("transform", `translate(540 820) scale(${0.8 + 0.2 * u}) translate(-540 -820)`);
    };
  }

  // ---------------------------------------------------------------- carte « À retenir » (ép. 12, recette duvetnomade) : remplace le
  // carton noir ; une règle en une ou deux lignes sur papier, à garder en capture d'écran. `kicker` (petites capitales),
  // `text` (lignes séparées par \n, la 1re ligne en nuit, la 2e en orange = la valeur qui compte), `brand`.
  function carte(g, sh) {
    paper(g);
    const box = S("g", {}, g);
    S("rect", { x: 110, y: 470, width: 860, height: 520, rx: 36, fill: "#FFFFFF", stroke: PAPER.line, "stroke-width": 4 }, box);
    const k = S("text", { x: 170, y: 570, fill: PAPER.ink2, ...font(40, 800), "letter-spacing": 8 }, box); k.textContent = sh.kicker || "REMEMBER";
    const lines = String(sh.text || "").split("\n");
    const fs = Math.min(lines.length > 2 ? 72 : 88, Math.floor(740 / (0.62 * Math.max(...lines.map((l) => l.length)))));   // tient dans la carte
    const tx = lines.map((l, i) => {
      const e = S("text", { x: 170, y: 700 + i * 120, fill: i === 1 ? C.orange : PAPER.ink, ...font(fs, 900) }, box);
      e.textContent = l; return e;
    });
    const ul = S("path", { d: "M170 880 C 360 868 560 892 760 874", fill: "none", stroke: C.orange, "stroke-width": 10, "stroke-linecap": "round" }, box);
    const ulL = 600; ul.setAttribute("stroke-dasharray", `${ulL} ${ulL}`);
    const br = S("text", { x: 540, y: 1120, "text-anchor": "middle", fill: PAPER.ink2, ...font(40, 900), "letter-spacing": 10 }, g); br.textContent = sh.brand || "UNDER THE HOOD";
    return (t) => {
      const u = prog(t, sh.at, 0.4, ease.back);
      box.setAttribute("transform", `translate(540 730) scale(${0.85 + 0.15 * u}) translate(-540 -730)`);
      box.setAttribute("opacity", clamp(u * 1.5));
      tx.forEach((e, i) => e.setAttribute("opacity", prog(t, sh.at + 0.15 + i * 0.2, 0.3)));
      ul.setAttribute("stroke-dashoffset", ulL * (1 - prog(t, sh.at + 0.55, 0.45, ease.io)));
      br.setAttribute("opacity", prog(t, sh.at + 0.6, 0.4));
    };
  }

  // ---------------------------------------------------------------- annotations au feutre (ép. 12, recette duvetnomade) :
  // le faux est barré, le vrai est entouré. `notes` [{at, out, text, x, y, size, ink cream|night|orange, strike_at,
  // circle_at, w, h}] au-dessus des plans ; sans `text`, `circle_at` entoure un point (x, y) de taille w × h (le chrono).
  function notes(parent, list) {
    const items = list.map((n, i) => {
      const g = S("g", { opacity: 0 }, parent);
      const col = n.ink === "night" ? PAPER.ink : n.ink === "orange" ? C.orange : C.cream;
      const size = n.size || 64;
      let w = n.w || 0, h = n.h || size * 1.6;
      if (n.text && n.plate) {   // `plate` (1/11, ép. 23 v3) : bandeau nuit derrière le texte, lisible sur un fond clair ou chargé
        const pw = Math.min(980, n.text.length * size * 0.62) + 60;
        S("rect", { x: n.x - pw / 2, y: n.y - size * 1.02, width: pw, height: size * 1.32, rx: size * 0.3, fill: C.night, opacity: 0.88 }, g);
      }
      if (n.text) {
        const e = S("text", { x: n.x, y: n.y, "text-anchor": "middle", fill: col, ...font(size, 900) }, g); e.textContent = n.text;
        w = n.w || Math.min(900, n.text.length * size * 0.62);
      }
      // trait de feutre : légèrement penché, un peu plus long que le texte
      const st = S("path", { d: `M${n.x - w / 2 - 20} ${n.y - size * 0.28} C ${n.x - w / 6} ${n.y - size * 0.40} ${n.x + w / 6} ${n.y - size * 0.30} ${n.x + w / 2 + 20} ${n.y - size * 0.44}`, fill: "none", stroke: n.strike_ink === "orange" ? C.orange : col, "stroke-width": Math.max(8, size * 0.14), "stroke-linecap": "round" }, g);
      const stL = w + 80; st.setAttribute("stroke-dasharray", `${stL} ${stL}`); st.setAttribute("stroke-dashoffset", stL);
      // cercle à main levée : un tour et quart, rayon qui varie un peu (graine = rang de la note)
      const rx = w / 2 + 50, ry = h / 2 + 30, cy = n.text ? n.y - size * 0.34 : n.y, r = HF.rng(31 + i);
      let d = "";
      for (let k = 0; k <= 48; k++) {
        const a = -2.2 + (k / 48) * Math.PI * 2.35, j = 1 + (r() - 0.5) * 0.05;
        d += `${k ? "L" : "M"}${(n.x + Math.cos(a) * rx * j).toFixed(1)} ${(cy + Math.sin(a) * ry * j).toFixed(1)} `;
      }
      const ci = S("path", { d, fill: "none", stroke: C.orange, "stroke-width": 10, "stroke-linecap": "round", "stroke-linejoin": "round" }, g);
      const ciL = ci.getTotalLength(); ci.setAttribute("stroke-dasharray", `${ciL} ${ciL}`); ci.setAttribute("stroke-dashoffset", ciL);
      return { n, g, st, stL, ci, ciL };
    });
    HF.onTick((t) => {
      for (const it of items) {
        const n = it.n;
        const vis = prog(t, n.at, 0.3, ease.back) * (n.out != null ? 1 - prog(t, n.out, 0.25) : 1);
        it.g.setAttribute("opacity", clamp(vis * 1.5));
        it.g.setAttribute("transform", `translate(0 ${(1 - clamp(vis)) * 24})`);
        it.st.setAttribute("stroke-dashoffset", n.strike_at == null ? it.stL : it.stL * (1 - prog(t, n.strike_at, 0.3, ease.io)));
        it.ci.setAttribute("stroke-dashoffset", n.circle_at == null ? it.ciL : it.ciL * (1 - prog(t, n.circle_at, 0.45, ease.io)));
      }
    });
  }

  // ---------------------------------------------------------------- volant tenu par deux mains : `turn` [{at, v}] en degrés
  // 5/11 (sujet hands1002) : `grip` "9-3" (défaut, mains à 9 h et 3 h, avant-bras vers l'extérieur) ou "10-2" (mains en
  // haut, avant-bras qui croisent le devant du moyeu). `fire_at` : étincelle orange au moyeu, le sac crème sort du centre
  // et gonfle en `fill_dur` (0,5 s). `hit_at` (heure absolue, à donner) : en 10-2, le sac chasse mains et avant-bras vers
  // le haut et vers la caméra (= le visage du conducteur), éclair orange en haut de l'image et secousse ; en 9-3, les
  // mains s'écartent à peine, le sac passe entre les bras. Rien de gore. `face_label` + `face_at` : mot crème/orange en
  // haut (ex. « YOUR FACE »). Le volant ne tourne plus après `fire_at`.
  function steering(g, sh) {
    g = S("g", {}, g);   // la secousse se pose sur ce groupe, jamais sur celui de la caméra (leçon 1/11)
    backdrop(g, sh);
    S("rect", { x: -400, y: 1250, width: 1880, height: 900, fill: sh.day ? DAY.floor : "#121C2E" }, g);   // tableau de bord
    S("rect", { x: 440, y: 1000, width: 200, height: 320, rx: 30, fill: C.slate }, g);   // colonne
    const CX = 540, CY = 860, R = 330;
    const ten = sh.grip === "10-2";
    const wh = S("g", {}, g);
    S("circle", { cx: CX, cy: CY, r: R, fill: "none", stroke: C.slate, "stroke-width": 64 }, wh);
    S("circle", { cx: CX, cy: CY, r: R, fill: "none", stroke: C.slate2, "stroke-width": 16, opacity: 0.6 }, wh);
    for (const a of [90, 210, 330]) S("rect", { x: 520, y: CY, width: 40, height: 300, rx: 18, fill: C.slate, transform: `rotate(${a - 90} ${CX} ${CY})` }, wh);
    const hub = S("circle", { cx: CX, cy: CY, r: 96, fill: C.slate2 }, wh);
    S("rect", { x: 524, y: 520, width: 32, height: 26, rx: 8, fill: C.cream }, wh);   // repère du haut
    // sac : sous les bras (dessiné avant eux) ; étincelle au moyeu
    const bag = S("g", { opacity: 0 }, wh);
    const bagC = S("circle", { cx: CX, cy: CY, r: 96, fill: C.cream, stroke: "#D8D2C4", "stroke-width": 10 }, bag);
    const bagF = S("path", { d: "", fill: "none", stroke: "#D8D2C4", "stroke-width": 8, "stroke-linecap": "round" }, bag);
    const spark = S("g", { opacity: 0 }, wh);
    for (let k = 0; k < 8; k++) {
      const a = k * Math.PI / 4;
      S("line", { x1: CX + Math.cos(a) * 60, y1: CY + Math.sin(a) * 60, x2: CX + Math.cos(a) * 150, y2: CY + Math.sin(a) * 150, stroke: C.orange, "stroke-width": 16, "stroke-linecap": "round" }, spark);
    }
    // mains : angle depuis midi (sens horaire) ; avant-bras = manche qui descend vers le bas de l'image
    const arms = [];
    const hand = (deg, side) => {
      const a = deg * Math.PI / 180, hx = CX + Math.sin(a) * R, hy = CY - Math.cos(a) * R;
      const outer = S("g", {}, wh), h = S("g", {}, outer);
      // coude hors cadre : en 10-2 il revient vers le centre (l'avant-bras passe devant le moyeu), en 9-3 il reste dehors
      const ex = ten ? CX + side * 30 : hx + side * 40, ey = 1900;
      const ang = Math.atan2(ey - hy, ex - hx) * 180 / Math.PI - 90, len = Math.hypot(ex - hx, ey - hy);
      S("rect", { x: hx - 80, y: hy + 40, width: 160, height: len, rx: 60, fill: C.cream, transform: `rotate(${ang} ${hx} ${hy})` }, h);   // manche
      S("rect", { x: hx - 70, y: hy - 80, width: 140, height: 160, rx: 60, fill: "#E7B892" }, h);
      for (let k = 0; k < 4; k++) S("rect", { x: hx - 66 + k * 34, y: hy - 94, width: 30, height: 70, rx: 15, fill: "#D9A37C" }, h);
      // impact (10-2, au choc) : éclats orange autour de la main et trait de fracture au poignet, rien de gore
      const boom = S("g", { opacity: 0 }, h);
      for (let k = 0; k < 7; k++) {
        const a = -Math.PI / 2 + (k - 3) * 0.42;
        S("line", { x1: hx + Math.cos(a) * 105, y1: hy - 20 + Math.sin(a) * 105, x2: hx + Math.cos(a) * 170, y2: hy - 20 + Math.sin(a) * 170, stroke: C.orange, "stroke-width": 14, "stroke-linecap": "round" }, boom);
      }
      S("path", { d: `M${hx - 60} ${hy + 120} l 30 -22 l 22 26 l 30 -24 l 26 22`, fill: "none", stroke: C.orange, "stroke-width": 12, "stroke-linecap": "round", "stroke-linejoin": "round" }, boom);
      arms.push({ outer, h, hx, hy, side, boom });
    };
    if (ten) { hand(-60, -1); hand(60, 1); } else { hand(-90, -1); hand(90, 1); }
    // éclair « visage » en haut de l'image (coordonnées de scène, au-dessus de tout)
    const face = S("g", { opacity: 0 }, g);
    S("rect", { x: -400, y: -200, width: 1880, height: 520, fill: C.orange, opacity: 0.85 }, face);
    const faceT = S("text", { x: 540, y: 250, "text-anchor": "middle", fill: C.night, ...font(84, 900), "letter-spacing": 4 }, face);
    faceT.textContent = sh.face_label || "";
    const lab = S("text", { x: 540, y: 380, "text-anchor": "middle", fill: C.orange, ...font(64, 900), "letter-spacing": 3, opacity: 0 }, g); lab.textContent = sh.label || "";
    const fire = sh.fire_at, fd = sh.fill_dur || 0.5, hit = sh.hit_at;
    return (t) => {
      const turnT = fire != null ? Math.min(t, fire) : t;
      wh.setAttribute("transform", `rotate(${kf(sh.turn, turnT, "v", 0)} ${CX} ${CY})`);
      lab.setAttribute("opacity", sh.label_at != null ? prog(t, sh.label_at, 0.3) : 0);
      let shake = 0;
      if (fire != null && t >= fire) {
        const u = clamp((t - fire) / fd), e = 1 - Math.pow(1 - u, 3);
        spark.setAttribute("opacity", clamp(1 - (t - fire) / 0.25));
        bag.setAttribute("opacity", 1);
        const r = 96 + e * 224;   // le bord du volant reste visible
        bagC.setAttribute("r", r);
        bagF.setAttribute("d", `M${CX - r * 0.55} ${CY - r * 0.2} Q ${CX} ${CY + r * 0.1} ${CX + r * 0.55} ${CY - r * 0.2} M${CX - r * 0.4} ${CY + r * 0.45} Q ${CX} ${CY + r * 0.3} ${CX + r * 0.4} ${CY + r * 0.45}`);
        hub.setAttribute("opacity", 0);
      } else { spark.setAttribute("opacity", 0); bag.setAttribute("opacity", 0); hub.setAttribute("opacity", 1); }
      for (const A of arms) {
        if (hit != null && t >= hit) {
          const v = clamp((t - hit) / 0.35), e = 1 - Math.pow(1 - v, 3);
          if (ten) {
            // vers le haut et vers la caméra : montée, grossissement, rotation vers l'extérieur
            const sc = 1 + e * 0.6;
            A.boom.setAttribute("opacity", clamp((t - hit - 0.2) / 0.06) * clamp(1 - (t - hit - 1.4) / 0.4));
            A.outer.setAttribute("transform", `translate(${A.side * e * 60} ${-e * 620}) translate(${A.hx} ${A.hy}) scale(${sc}) rotate(${-A.side * e * 18}) translate(${-A.hx} ${-A.hy})`);
          } else {
            A.outer.setAttribute("transform", `translate(${A.side * e * 50} 0)`);
          }
        } else { A.outer.setAttribute("transform", ""); A.boom.setAttribute("opacity", 0); }
      }
      if (ten && hit != null && t >= hit + 0.18) {
        const w = t - hit - 0.18;
        face.setAttribute("opacity", clamp(w / 0.08) * (0.55 + 0.45 * Math.exp(-w * 3)));
        shake = Math.exp(-w * 6) * Math.sin(w * 60) * 26;
      } else face.setAttribute("opacity", sh.face_at != null && t >= sh.face_at ? prog(t, sh.face_at, 0.25) : 0);
      g.setAttribute("transform", `translate(${shake} ${shake * 0.5})`);
    };
  }

  // ---------------------------------------------------------------- habitacle de profil, côté passager (ép. 11, airbag)
  // On regarde vers la droite : siège à gauche, passager crème, tableau de bord à droite (dessus plat d'où sort le sac),
  // pare-brise incliné, ciel au-dessus du capot. `feet` keys [{at, v}] : 0 pieds au plancher, 1 pieds sur le tableau
  // de bord. Extérieur de jour qui défile derrière le pare-brise et la vitre, arrêté net au choc. `crash_at` : secousse + corps projeté vers l'avant. `fire_at` : étincelle orange puis le sac sort du DESSUS
  // du tableau de bord et gonfle en `fill_dur` (0,6 s = ralenti). `fold_at` (pieds en haut) : le sac renvoie genoux et
  // tibias vers le visage, zone genou/visage en orange (rien de gore). `catch_at` (pieds au sol) : le sac reçoit torse et
  // tête proprement. `label` + `label_at` (FEET UP / FEET DOWN, crème), `slowmo_label_at` (SLOW MOTION).
  function cabin(g, sh) {
    g = S("g", {}, g);   // 1/11 (ép. 23) : la secousse du choc se pose sur ce groupe, plus sur celui de la caméra (elle écrasait `cam`)
    backdrop(g, sh);
    const dark = sh.day ? DAY.floor : "#121C2E", body = sh.day ? "#1F3F66" : C.slate, body2 = sh.day ? "#2B5E96" : C.slate2;
    // extérieur de jour qui défile (monde réel, 30/10) : collines, bas-côté, route, poteaux et arbres ; s'arrête net au choc
    const far = S("g", {}, g);
    S("rect", { x: -400, y: 820, width: 1880, height: 70, fill: sh.day ? DAY.far : C.slate }, far);
    S("rect", { x: -400, y: 880, width: 1880, height: 50, fill: sh.day ? DAY.verge : C.slate2 }, far);
    S("rect", { x: -400, y: 920, width: 1880, height: 400, fill: sh.day ? DAY.road : C.road }, far);
    const scroll = S("g", {}, far);
    const PERIOD = 1600;
    for (let k = 0; k < 2; k++) {   // deux copies pour un défilement sans couture
      const o = k * PERIOD;
      for (let i = 0; i < 8; i++) S("rect", { x: o + i * 200, y: 968, width: 100, height: 10, rx: 5, fill: C.cream, opacity: 0.5 }, scroll);   // pointillés de la route
      for (const [x, h] of [[120, 300], [640, 260], [1180, 320]]) {   // arbres : tronc + boule
        S("rect", { x: o + x - 12, y: 900 - h * 0.35, width: 24, height: h * 0.35, fill: sh.day ? "#4E6A3E" : C.slate }, scroll);
        S("circle", { cx: o + x, cy: 900 - h * 0.35 - h * 0.3, r: h * 0.34, fill: sh.day ? "#5F9B48" : C.slate2 }, scroll);
      }
      for (const x of [380, 900, 1420]) S("rect", { x: o + x - 8, y: 560, width: 16, height: 340, fill: sh.day ? "#9AA6B8" : C.mist }, scroll);   // poteaux
    }
    // extérieur : capot à droite, sous le pare-brise
    S("path", { d: "M1060 1040 L1480 1090 L1480 1200 L1060 1140 Z", fill: body2 }, g);
    // pare-brise : bande de verre inclinée, du haut du tableau de bord au toit
    S("path", { d: "M1060 1040 L690 480 L640 480 L1010 1040 Z", fill: sh.day ? "#D8EEFC" : "#9FC9E8", opacity: 0.85 }, g);
    S("path", { d: "M1075 1040 L705 480", stroke: body, "stroke-width": 26, "stroke-linecap": "round" }, g);   // montant A
    // portière opposée vue de l'intérieur : vitre ouverte sur l'extérieur, panneau de porte en bas
    S("rect", { x: -400, y: 760, width: 1120, height: 700, fill: body }, g);
    S("rect", { x: -400, y: 760, width: 1120, height: 22, fill: body2 }, g);   // ceinture de caisse
    S("rect", { x: -400, y: 1040, width: 1120, height: 80, rx: 20, fill: body2 }, g);   // accoudoir
    // toit et plancher (coupe de l'habitacle)
    S("rect", { x: -400, y: 420, width: 1110, height: 72, rx: 10, fill: body }, g);
    S("rect", { x: -400, y: 1440, width: 1480, height: 700, fill: dark }, g);
    S("path", { d: "M-400 1440 L1080 1440", stroke: body2, "stroke-width": 10 }, g);
    // tableau de bord : dessus plat (y 1040), face vers le passager, boîte à gants
    S("path", { d: "M760 1040 L1080 1040 L1080 1440 L820 1440 C790 1300 740 1200 760 1040 Z", fill: body }, g);
    S("rect", { x: 760, y: 1026, width: 320, height: 28, rx: 12, fill: body2 }, g);   // dessus plat
    S("rect", { x: 830, y: 1150, width: 200, height: 110, rx: 22, fill: body2 }, g);   // boîte à gants
    const hatch = S("rect", { x: 900, y: 1022, width: 130, height: 16, rx: 6, fill: C.cream2, opacity: 0.55 }, g);   // trappe du sac
    // siège : assise, dossier incliné, appui-tête
    S("path", { d: "M120 1090 L470 1090 C520 1090 530 1120 520 1150 L500 1210 L110 1210 C70 1210 60 1180 70 1150 Z", fill: body2 }, g);
    S("path", { d: "M200 600 L300 600 L330 1100 L200 1100 C160 1000 160 800 200 600 Z", fill: body2 }, g);
    S("rect", { x: 190, y: 500, width: 120, height: 110, rx: 40, fill: body2 }, g);
    S("rect", { x: 170, y: 1210, width: 300, height: 60, rx: 14, fill: body }, g);   // rail
    // sac : sort de la trappe, gonfle vers le haut et vers le passager ; deux valeurs (crème + ombre)
    const bag = S("g", { opacity: 0 }, g);
    const bagShadow = S("ellipse", { cx: 0, cy: 0, rx: 1, ry: 1, fill: C.cream2 }, bag);
    const bagBody = S("ellipse", { cx: 0, cy: 0, rx: 1, ry: 1, fill: C.cream }, bag);
    const bagHi = S("ellipse", { cx: 0, cy: 0, rx: 1, ry: 1, fill: "#FFFFFF", opacity: 0.55 }, bag);
    const spark = S("g", { opacity: 0 }, g);
    for (let k = 0; k < 6; k++) S("path", { d: `M965 1030 l${Math.cos(k * 1.05 + 0.4) * 60} ${-Math.abs(Math.sin(k * 1.05 + 0.4)) * 60 - 20}`, stroke: C.orange, "stroke-width": 10, "stroke-linecap": "round" }, spark);
    S("circle", { cx: 965, cy: 1030, r: 22, fill: C.orange }, spark);
    // passager : traits épais arrondis, 2 valeurs : torse crème, jambes crème 2 (plus sombres) liserées crème, dessinées
    // DEVANT le torse (jambe proche) pour rester lisibles quand les genoux montent au visage (fold).
    const torso = S("g", {}, g);
    S("path", { d: "M0 0 L-20 -380", stroke: C.cream, "stroke-width": 150, "stroke-linecap": "round", fill: "none" }, torso);
    S("path", { d: "M-40 -60 L-55 -340", stroke: C.cream2, "stroke-width": 60, "stroke-linecap": "round", fill: "none", opacity: 0.6 }, torso);   // ombre côté dossier
    S("path", { d: "M0 -300 L170 -140", stroke: C.cream, "stroke-width": 56, "stroke-linecap": "round", fill: "none" }, torso);   // bras
    S("circle", { cx: -10, cy: -510, r: 78, fill: C.cream }, torso);   // tête
    S("circle", { cx: -36, cy: -520, r: 60, fill: C.cream2, opacity: 0.35 }, torso);
    S("circle", { cx: 30, cy: -520, r: 9, fill: C.night }, torso);   // œil (regarde devant)
    const legs = S("g", {}, g);
    const thighB = S("path", { stroke: C.cream, "stroke-width": 100, "stroke-linecap": "round", fill: "none" }, legs);
    const shinB = S("path", { stroke: C.cream, "stroke-width": 84, "stroke-linecap": "round", fill: "none" }, legs);
    const thigh = S("path", { stroke: C.cream2, "stroke-width": 84, "stroke-linecap": "round", fill: "none" }, legs);
    const shin = S("path", { stroke: C.cream2, "stroke-width": 68, "stroke-linecap": "round", fill: "none" }, legs);
    const foot = S("path", { stroke: C.cream, "stroke-width": 44, "stroke-linecap": "round", fill: "none" }, legs);
    // zone de contact genou/visage (orange, une seule chose orange du plan)
    const zone = S("circle", { cx: 0, cy: 0, r: 120, fill: C.orange, opacity: 0 }, g);
    const zoneRing = S("circle", { cx: 0, cy: 0, r: 150, fill: "none", stroke: C.orange, "stroke-width": 10, opacity: 0 }, g);
    // étiquettes (crème : l'orange est réservé à l'étincelle et à la zone de contact)
    const lab = S("text", { x: 540, y: 380, "text-anchor": "middle", fill: C.cream, ...font(64, 900), "letter-spacing": 3, opacity: 0 }, g); lab.textContent = sh.label || "";
    const slow = S("text", { x: 540, y: 300, "text-anchor": "middle", fill: C.cream2, ...font(34, 800), "letter-spacing": 8, opacity: 0 }, g); slow.textContent = "SLOW MOTION";
    const pass = sh.passenger === false ? 0 : 1;   // `passenger: false` (1/11 soir) : personne dessinée, le siège est libre pour `perso` in_scene (seat)
    if (!pass) { torso.setAttribute("opacity", 0); legs.setAttribute("opacity", 0); }
    const HIP = [400, 1100];   // bassin sur l'assise, dos (x 325) contre le dossier (x 300-330), tête devant l'appui-tête
    const P = (a, b) => `M${a[0]} ${a[1]} L${b[0]} ${b[1]}`;
    const L = (a, b, u) => [lerp(a[0], b[0], u), lerp(a[1], b[1], u)];
    return (t) => {
      const up = kf(sh.feet, t, "v", 0);                                            // 0 au sol, 1 sur le tableau de bord
      const crash = sh.crash_at != null ? prog(t, sh.crash_at, 0.28, ease.out) : 0;  // corps projeté vers l'avant
      const shake = sh.crash_at != null && t >= sh.crash_at ? Math.exp(-(t - sh.crash_at) * 6) * Math.sin((t - sh.crash_at) * 60) * 22 : 0;
      const fire = sh.fire_at != null ? prog(t, sh.fire_at, sh.fill_dur || 0.6, ease.out) : 0;
      const sparkOn = sh.fire_at != null ? (1 - prog(t, sh.fire_at, 0.16, ease.in)) * (t >= sh.fire_at ? 1 : 0) : 0;
      const fold = sh.fold_at != null ? prog(t, sh.fold_at, 0.45, ease.out) : 0;
      const catchP = sh.catch_at != null ? prog(t, sh.catch_at, 0.35, ease.out) : 0;
      g.setAttribute("transform", `translate(${shake} ${shake * 0.5})`);
      const tt = sh.crash_at != null ? Math.min(t, sh.crash_at) : t;   // l'extérieur défile puis s'arrête net au choc
      scroll.setAttribute("transform", `translate(${-((tt * 520) % PERIOD)} 0)`);
      // sac : centre de la trappe (965, 1030) → (780, 820), rayons 0 → (235, 205)
      const bx = lerp(965, 780, fire), by = lerp(1030, 820, fire), rx = 235 * fire + 1, ry = 205 * fire + 1;
      const dent = 1 - 0.1 * catchP;   // le sac s'écrase un peu quand il reçoit la tête
      bag.setAttribute("opacity", fire > 0 ? 1 : 0);
      for (const [el, dx, dy, k] of [[bagShadow, 14, 18, 1], [bagBody, 0, 0, 1], [bagHi, -50, -60, 0.45]]) {
        el.setAttribute("cx", bx + dx); el.setAttribute("cy", by + dy); el.setAttribute("rx", rx * k * dent); el.setAttribute("ry", ry * k);
      }
      hatch.setAttribute("opacity", fire > 0 ? 0 : 0.55);
      spark.setAttribute("opacity", sparkOn);
      spark.setAttribute("transform", `translate(965 1030) scale(${0.6 + 0.9 * (1 - sparkOn)}) translate(-965 -1030)`);
      // torse : penche vers l'avant au choc ; le sac le reçoit (catch) → s'arrête contre le sac
      // au catch le buste bascule jusqu'au sac, qui reçoit la tête ; au fold le sac le replaque contre le dossier
      const lean = lerp(crash * 14 + catchP * 16, 0, fold);   // fold : dos droit contre le dossier, tête devant l'appui-tête
      const push = lerp(crash * 90 - catchP * 50, 0, fold);
      torso.setAttribute("transform", `translate(${HIP[0] + push} ${HIP[1]}) rotate(${lean})`);
      // jambes : pieds au sol (hanche → genou (640, 1070) → pied (690, 1410)) ou en haut (genou (600, 790) → pied (900, 1040)) ;
      // au choc, les jambes glissent vers l'avant ; au fold, le sac renvoie genou et pied vers le visage
      let knee = L([700, 1070], [660, 790], up), ft = L([750, 1410], [940, 1040], up), toe = L([840, 1410], [1000, 980], up);
      knee = L(knee, [knee[0] + 40, knee[1] + 10 * (1 - up)], crash);
      ft = L(ft, [ft[0] + 30 * (1 - up), ft[1]], crash);
      if (fold > 0) {   // pieds en haut : le sac soulève les tibias, les genoux montent au visage
        knee = L(knee, [500, 650], fold); ft = L(ft, [800, 540], fold); toe = L(toe, [860, 520], fold);
      }
      thighB.setAttribute("d", P(HIP, knee)); thigh.setAttribute("d", P(HIP, knee));
      shinB.setAttribute("d", P(knee, ft)); shin.setAttribute("d", P(knee, ft));
      foot.setAttribute("d", P(ft, toe));
      const headX = HIP[0] + push - 10 + Math.sin((lean * Math.PI) / 180) * 510, headY = HIP[1] - Math.cos((lean * Math.PI) / 180) * 510;
      const zx = lerp(knee[0], headX, 0.45), zy = lerp(knee[1], headY, 0.45);   // point de contact genou/visage
      zone.setAttribute("cx", zx); zone.setAttribute("cy", zy); zoneRing.setAttribute("cx", zx); zoneRing.setAttribute("cy", zy);
      const zo = fold > 0.6 ? (fold - 0.6) / 0.4 : 0;
      zone.setAttribute("opacity", zo * 0.35 * pass); zoneRing.setAttribute("opacity", zo * (0.7 + 0.3 * Math.sin(t * 18)) * pass);
      zoneRing.setAttribute("r", 120 + 16 * Math.sin(t * 18));
      lab.setAttribute("opacity", sh.label_at != null ? prog(t, sh.label_at, 0.3) : 0);
      slow.setAttribute("opacity", sh.slowmo_label_at != null ? prog(t, sh.slowmo_label_at, 0.3) * (0.7 + 0.3 * Math.sin(t * 6)) : 0);
    };
  }

  // ---------------------------------------------------------------- station-service en coupe (31/10, ép. 16 « plein le matin »)
  // En haut le ciel et l'auvent, au milieu la pompe (à gauche) et la voiture crème (à droite, trappe à carburant vers la
  // pompe), en bas le sol ouvert en coupe : la cuve enterrée, son niveau de carburant (orange = ce qu'on paie) et le tuyau
  // qui remonte vers la pompe. `nozzle_at` : le pistolet quitte la pompe et entre dans la trappe ; `flow_at` : le carburant
  // circule (tirets dans le tuyau et le flexible, compteur $ qui défile sur l'écran) ; `level` keys 0-1 (niveau de la cuve,
  // 0,7) ; `hour` keys 0 (matin frais, soleil bas) → 1 (après-midi chaud, soleil haut) ; `heat_at` : l'air tremble au-dessus
  // du bitume (chaleur) ; `tank_label` + `tank_label_at` : étiquette sur la cuve (« 55°F ALL DAY ») ; `label` + `label_at` :
  // étiquette haute (y 380). `cut: false` cache la coupe (sol plein). Sol de la station y 1200 ; cuve centre (540, 1430).
  function station(g, sh) {
    const defs = S("defs", {}, g);
    const G = 1200;
    const d0 = decorOf(sh, true), day = d0.day;
    const dec = drawDecor(g, defs, d0, 23);
    const sun = dec.sun || S("circle", { r: 64, fill: "#FFE9A8", opacity: 0 }, g);
    // auvent + piliers + enseigne (sans marque)
    S("rect", { x: 100, y: 660, width: 52, height: G - 660, fill: C.slate2 }, g);
    S("rect", { x: 930, y: 660, width: 52, height: G - 660, fill: C.slate2 }, g);
    S("rect", { x: -60, y: 560, width: 1200, height: 90, rx: 14, fill: C.cream2 }, g);
    S("rect", { x: -60, y: 630, width: 1200, height: 24, fill: C.slate }, g);
    for (const x of [200, 540, 880]) S("rect", { x: x - 60, y: 652, width: 120, height: 10, rx: 5, fill: day ? C.cream : "#F2D9A6" }, g);
    // sol de la station (dalle) puis la coupe du sous-sol
    S("rect", { x: -400, y: G, width: 1880, height: 60, fill: d0.road }, g);
    S("rect", { x: -400, y: G - 10, width: 1880, height: 10, fill: d0.walk }, g);
    const under = S("g", { opacity: sh.cut === false ? 0 : 1 }, g);
    S("rect", { x: -400, y: G + 60, width: 1880, height: 1200, fill: "#2A2320" }, under);
    const sr = HF.rng(29);
    for (let i = 0; i < 160; i++) S("circle", { cx: sr() * 1080, cy: G + 80 + sr() * 700, r: 2 + sr() * 5, fill: C.cream, opacity: 0.06 + sr() * 0.08 }, under);
    S("rect", { x: -400, y: G + 56, width: 1880, height: 8, fill: C.cream2, opacity: 0.7 }, under);
    // cuve : cylindre couché, carburant orange dedans (clip), tuyau de remontée vers la pompe
    const TX = 540, TY = 1430, TW = 680, TH = 220;
    const clipId = "f2tank" + (++gid);
    const cp = S("clipPath", { id: clipId }, defs);
    S("rect", { x: TX - TW / 2, y: TY - TH / 2, width: TW, height: TH, rx: TH / 2 }, cp);
    S("rect", { x: TX - TW / 2, y: TY - TH / 2, width: TW, height: TH, rx: TH / 2, fill: C.slate }, under);
    const fuel = S("path", { d: "", fill: C.orange, "clip-path": `url(#${clipId})` }, under);
    S("rect", { x: TX - TW / 2, y: TY - TH / 2, width: TW, height: TH, rx: TH / 2, fill: "none", stroke: C.cream2, "stroke-width": 6 }, under);
    const riser = S("rect", { x: 160, y: G + 60, width: 26, height: TY - TH / 2 - G - 60, fill: C.mist }, under);
    S("rect", { x: 140, y: TY - TH / 2 - 10, width: 66, height: 20, rx: 6, fill: C.mist }, under);
    const riserFlow = S("path", { d: `M173 ${TY - TH / 2} L173 ${G + 60}`, stroke: C.orange, "stroke-width": 10, "stroke-dasharray": "14 18", "stroke-linecap": "round", fill: "none", opacity: 0 }, under);
    const tankLab = S("text", { x: TX, y: TY - TH / 2 - 36, "text-anchor": "middle", fill: C.cream, ...font(56, 900), "letter-spacing": 3, opacity: 0 }, under); tankLab.textContent = sh.tank_label || "";   // au-dessus de la cuve (y 1284) : loin des sous-titres (y 1370 écran)
    void riser;
    // pompe (à gauche) : îlot, corps, écran, flexible, pistolet
    S("rect", { x: 60, y: G - 30, width: 240, height: 30, rx: 8, fill: C.cream2 }, g);
    S("rect", { x: 90, y: 820, width: 180, height: G - 30 - 820, rx: 18, fill: C.slate }, g);
    S("rect", { x: 90, y: 820, width: 180, height: 34, rx: 12, fill: C.slate2 }, g);
    S("rect", { x: 110, y: 870, width: 140, height: 110, rx: 10, fill: C.night }, g);
    const price = S("text", { x: 180, y: 942, "text-anchor": "middle", fill: C.cream, ...font(44, 900) }, g); price.textContent = "$0.00";
    S("rect", { x: 262, y: 1000, width: 30, height: 70, rx: 8, fill: C.slate2 }, g);   // support du pistolet
    const hose = S("path", { d: "", stroke: "#0B111C", "stroke-width": 22, "stroke-linecap": "round", fill: "none" }, g);
    const hoseFlow = S("path", { d: "", stroke: C.orange, "stroke-width": 8, "stroke-dasharray": "14 18", "stroke-linecap": "round", fill: "none", opacity: 0 }, g);
    // voiture crème : trappe à carburant (local (84, 168)) tournée vers la pompe
    const sc = sh.car_scale ?? 0.62, carX = sh.car_x ?? 330;
    const carG = S("g", { transform: `translate(${carX} ${G - 300 * sc}) scale(${sc})` }, g);
    const auto = car(carG, {});
    S("rect", { x: 70, y: 156, width: 34, height: 30, rx: 6, fill: C.cream2, stroke: "#000", "stroke-opacity": 0.15, "stroke-width": 2 }, carG);   // trappe
    const flap = [carX + 87 * sc, G - 300 * sc + 171 * sc];
    const nozzle = S("g", {}, g);
    S("path", { d: "M0 0 L0 -70 L34 -70 L34 -40 L70 -40 L70 -20 L34 -20 L34 0 Z", fill: C.night, stroke: C.cream2, "stroke-width": 4 }, nozzle);
    // chaleur au-dessus du bitume (après-midi)
    const heat = S("g", {}, g);
    const heatEls = [0, 1, 2, 3, 4].map((k) => S("path", { d: "", fill: "none", stroke: C.orange, "stroke-width": 6, "stroke-linecap": "round" }, heat));
    const lab = S("text", { x: 540, y: 380, "text-anchor": "middle", fill: C.cream, ...font(64, 900), "letter-spacing": 3, opacity: 0 }, g); lab.textContent = sh.label || "";
    const rest = [292, 1010];   // pistolet au repos sur la pompe
    return (t) => {
      const hour = clamp(kf(sh.hour, t, "v", 0));
      if (sh.hour) { sun.setAttribute("cx", 160 + hour * 620); sun.setAttribute("cy", 560 - hour * 320); sun.setAttribute("r", 64 + hour * 20); }
      dec.tick(t, 0);
      const n = sh.nozzle_at != null ? prog(t, sh.nozzle_at, 0.9, ease.io) : 0;
      const nx = lerp(rest[0], flap[0] - 30, n), ny = lerp(rest[1], flap[1] + 8, n);
      nozzle.setAttribute("transform", `translate(${nx} ${ny}) rotate(${lerp(-90, 0, n)})`);
      const d = `M268 1030 C ${lerp(268, 220, n)} ${lerp(1140, 1180, n)} ${lerp(300, nx - 40, n)} ${ny + 120} ${nx} ${ny}`;
      hose.setAttribute("d", d); hoseFlow.setAttribute("d", d);
      const f = sh.flow_at != null && t >= sh.flow_at ? 1 : 0;
      const ft = f ? t - sh.flow_at : 0;
      hoseFlow.setAttribute("opacity", f * 0.9); hoseFlow.setAttribute("stroke-dashoffset", -ft * 220);
      riserFlow.setAttribute("opacity", f * 0.9); riserFlow.setAttribute("stroke-dashoffset", -ft * 220);
      price.textContent = `$${(ft * (sh.price_rate ?? 1.1)).toFixed(2)}`;
      price.setAttribute("fill", f ? C.orange : C.cream);
      const lv = clamp(kf(sh.level, t, "v", 0.7)) - f * ft * 0.004;
      const top = TY + TH / 2 - TH * lv;
      let fd = `M${TX - TW / 2 - 10} ${top}`;
      for (let x = TX - TW / 2; x <= TX + TW / 2 + 10; x += 20) fd += ` L${x} ${top + Math.sin(x / 40 + t * 2) * 3}`;
      fd += ` L${TX + TW / 2 + 10} ${TY + TH} L${TX - TW / 2 - 10} ${TY + TH} Z`;
      fuel.setAttribute("d", fd);
      tankLab.setAttribute("opacity", sh.tank_label_at != null ? prog(t, sh.tank_label_at, 0.3) : 0);
      const hz = sh.heat_at != null ? prog(t, sh.heat_at, 1.0) : 0;
      heatEls.forEach((p, k) => {
        const x = 420 + k * 120, ph = (t * 0.9 + k * 0.2) % 1;
        let dd = `M${x} ${G - 10 - ph * 120}`;
        for (let j = 1; j <= 6; j++) dd += ` L${x + Math.sin(j * 1.3 + t * 5 + k) * 10} ${G - 10 - ph * 120 - j * 14}`;
        p.setAttribute("d", dd); p.setAttribute("opacity", hz * (1 - ph) * 0.6);
      });
      auto.set(t, { lights: 0, run: 0, roll: 0 });
      lab.setAttribute("opacity", sh.label_at != null ? prog(t, sh.label_at, 0.3) : 0);
    };
  }

  // ---------------------------------------------------------------- pneu sur route mouillée, pluie, aquaplaning (31/10)
  // Gros plan de profil : la roue avant (centre (540, 820), r 300) roule vers la droite sur une route couverte d'une
  // pellicule d'eau (`depth` px, 14). Les rainures du pneu (`tread` 0 lisse → 1 neuf) évacuent l'eau : jets cyan de part
  // et d'autre du contact. `plane_at` : l'eau fait coin devant le pneu et le soulève (aquaplaning) : un film d'eau
  // apparaît entre la gomme et la route, le pneu tourne dans le vide, cercle orange sur le contact + `label`
  // (« NO GRIP ») ; `grip_at` : il retombe. `speed` (px/s, 700) fait défiler la route et pencher la pluie ; `rain` 0-1.
  function rain(g, sh) {
    const defs = S("defs", {}, g);
    const day = sh.day !== false;
    S("rect", { x: -400, y: -600, width: 1880, height: 2600, fill: day ? grad(defs, [[0, "#5B6B82"], [1, "#9AA6B8"]]) : grad(defs, [[0, "#0B1220"], [1, "#2B3D5C"]]) }, g);
    const CX = 540, CY = 820, R = 300, ROAD = CY + R;
    const far = S("g", {}, g);
    const fr = HF.rng(37);
    for (let x = -300; x < 1500; x += 0) { const w = 80 + fr() * 160, h = 120 + fr() * 260; S("rect", { x, y: ROAD - 60 - h, width: w - 10, height: h + 60, fill: day ? "#6F7F96" : "#16223A", opacity: 0.8 }, far); x += w; }
    const roadG = S("g", {}, g);
    S("rect", { x: -400, y: ROAD, width: 1880, height: 1200, fill: day ? "#3B4556" : "#141C2B" }, roadG);
    const dashes = S("g", {}, roadG);
    for (let i = -8; i < 16; i++) S("rect", { x: i * 220, y: ROAD + 120, width: 110, height: 14, rx: 7, fill: C.cream, opacity: 0.35 }, dashes);
    // pellicule d'eau sur la route (cyan translucide) + reflets
    const depth = sh.depth ?? 14;
    S("rect", { x: -400, y: ROAD - depth, width: 1880, height: depth + 6, fill: C.cold, opacity: 0.55 }, g);
    const wedge = S("path", { d: "", fill: C.cold, opacity: 0.85 }, g);   // coin d'eau devant le pneu
    const film = S("rect", { x: CX - 150, y: ROAD - depth, width: 300, height: depth, fill: C.cold, opacity: 0 }, g);   // film sous le pneu (aquaplaning)
    // roue : pneu, sculptures, jante
    const wheel = S("g", {}, g);
    const rot = S("g", {}, wheel);
    S("circle", { cx: CX, cy: CY, r: R, fill: "#121A28" }, rot);
    const tread = clamp(sh.tread ?? 1);
    for (let k = 0; k < 28; k++) S("rect", { x: CX - 14, y: CY - R, width: 28, height: 6 + 34 * tread, rx: 3, fill: "#2A3447", transform: `rotate(${k * (360 / 28)} ${CX} ${CY})` }, rot);
    S("circle", { cx: CX, cy: CY, r: R - 62, fill: C.slate }, rot);
    S("circle", { cx: CX, cy: CY, r: 170, fill: C.mist }, rot);
    for (let k = 0; k < 5; k++) S("path", { d: `M${CX - 26} ${CY - 50} L${CX - 38} ${CY - 150} L${CX + 38} ${CY - 150} L${CX + 26} ${CY - 50} Z`, fill: C.cream2, transform: `rotate(${k * 72} ${CX} ${CY})` }, rot);
    S("circle", { cx: CX, cy: CY, r: 60, fill: C.cream }, rot);
    // jets d'eau évacués par les rainures (de chaque côté du contact)
    const jets = S("g", {}, g);
    const jetEls = [-1, 1].map((side) => S("path", { d: "", fill: "none", stroke: C.cold, "stroke-width": 10, "stroke-linecap": "round", opacity: 0 }, jets));
    const spray = S("g", {}, g);
    const sprayEls = Array.from({ length: 14 }, () => S("circle", { r: 6, fill: C.cold, opacity: 0 }, spray));
    const ring = S("circle", { cx: CX, cy: ROAD, r: 90, fill: "none", stroke: C.orange, "stroke-width": 10, opacity: 0 }, g);
    const lab = S("text", { x: 540, y: 380, "text-anchor": "middle", fill: C.orange, ...font(64, 900), "letter-spacing": 3, opacity: 0 }, g); lab.textContent = sh.label || "NO GRIP";
    // pluie : traits qui tombent, penchés par la vitesse
    const rainG = S("g", {}, g);
    const rr = HF.rng(41), drops = [];
    for (let i = 0; i < 110; i++) drops.push({ el: S("rect", { width: 4, height: 60 + rr() * 60, rx: 2, fill: C.cold, opacity: 0.25 + rr() * 0.35 }, rainG), x: rr() * 1500 - 200, y: rr() * 1920, v: 1400 + rr() * 800 });
    return (t) => {
      const v = sh.speed ?? 700, rn = sh.rain ?? 1;
      const pl = sh.plane_at != null ? prog(t, sh.plane_at, 0.5, ease.out) * (sh.grip_at != null ? 1 - prog(t, sh.grip_at, 0.4) : 1) : 0;
      const liftY = pl * depth;
      rot.setAttribute("transform", `rotate(${(t * v * (1 + 0.6 * pl) / R) * 57.3} ${CX} ${CY})`);
      wheel.setAttribute("transform", `translate(0 ${-liftY})`);
      dashes.setAttribute("transform", `translate(${-((t * v) % 220)} 0)`);
      far.setAttribute("transform", `translate(${-((t * v * 0.25) % 1200)} 0)`);
      // coin d'eau devant le pneu : grossit avec la vitesse, s'engage sous le pneu à l'aquaplaning
      const wl = 120 + v * 0.12 + pl * 80, wh = depth + 18 + pl * 40;
      wedge.setAttribute("d", `M${CX + 40 - pl * 120} ${ROAD} C ${CX + 80} ${ROAD - wh} ${CX + wl * 0.7} ${ROAD - wh * 1.3} ${CX + wl} ${ROAD - wh * 0.4} L${CX + wl} ${ROAD} Z`);
      film.setAttribute("opacity", pl * 0.95); film.setAttribute("height", Math.max(1, liftY + 2)); film.setAttribute("y", ROAD - liftY - 1);
      // jets latéraux : forts quand la gomme touche et que les rainures sont profondes, nuls en aquaplaning
      const jet = (1 - pl) * (0.3 + 0.7 * tread) * Math.min(1, v / 500);
      jetEls.forEach((p, i) => {
        const side = i ? 1 : -1, ph = (t * 3) % 1;
        p.setAttribute("d", `M${CX + side * 90} ${ROAD - 4} C ${CX + side * (160 + ph * 40)} ${ROAD - 60 - ph * 40} ${CX + side * 230} ${ROAD - 50} ${CX + side * (260 + ph * 60)} ${ROAD - 10}`);
        p.setAttribute("opacity", jet * (0.9 - ph * 0.5));
      });
      sprayEls.forEach((c, i) => {
        const ph = ((t * 1.4 + i / 14) % 1), r = HF.rng(i + 3)();
        c.setAttribute("cx", CX - 120 - ph * (260 + r * 120) - 0 * v); c.setAttribute("cy", ROAD - 10 - Math.sin(Math.PI * ph) * (120 + r * 100));
        c.setAttribute("r", 4 + r * 6); c.setAttribute("opacity", (1 - ph) * 0.7 * Math.min(1, v / 500) * (0.4 + 0.6 * pl));
      });
      ring.setAttribute("opacity", pl > 0.6 ? (pl - 0.6) / 0.4 * (0.7 + 0.3 * Math.sin(t * 18)) : 0);
      ring.setAttribute("r", 90 + 14 * Math.sin(t * 18));
      lab.setAttribute("opacity", sh.label_at != null ? prog(t, sh.label_at, 0.3) : pl > 0.7 ? (pl - 0.7) / 0.3 : 0);
      const tilt = Math.min(45, v / 25);
      drops.forEach((d) => {
        const y = (d.y + t * d.v) % 1980 - 60, x = d.x - (y / 1920) * tilt * 8 - ((t * v * 0.3) % 1500);
        d.el.setAttribute("transform", `translate(${((x % 1500) + 1500) % 1500 - 200} ${y}) rotate(${-tilt})`);
        d.el.setAttribute("opacity", rn * (0.25 + 0.35 * HF.rng(d.v | 0)()));
      });
    };
  }

  // ---------------------------------------------------------------- circuit de freinage : liquide, chaleur, bulles de vapeur (1/11, ép. 17)
  // Schéma de profil : pédale (axe (170, 420), patin (150, 835)) à gauche au-dessus du plancher (y 1000) ; le tablier incliné
  // (de (540, 1000) à (314, 600)) est la butée de la pédale ; la tige le traverse et pousse le piston du maître-cylindre
  // (bocal au-dessus, x 330-580, y 520-612) ; la conduite (liquide crème) descend jusqu'à l'étrier orange posé sur le
  // disque (centre (660, 1230), r 210). `press` keys 0-1 : la pédale pousse, le
  // piston avance, des tirets courent dans la conduite et les plaquettes serrent le disque. `heat` keys 0-1 : le disque
  // passe du gris à l'orange, ondes de chaleur, le liquide près de l'étrier chauffe (crème → orange). `boil_at` : des
  // bulles de vapeur naissent dans l'étrier et remontent la conduite (1,2 s) ; `sink_at` : la pédale s'enfonce jusqu'au
  // tablier, les bulles s'écrasent, les plaquettes ne serrent plus (`sink_label`, « TO THE FLOOR », y 380, remplace `label`).
  // `label` + `label_at` : étiquette haute (y 380, orange). `temp_label` + `temp_at` : valeur près de l'étrier (« 400°F »).
  // Fond = backdrop (`paper` conseillé : schéma ; nuit et jour lisibles). Cadrer x 540 y 900 s 1,0 ; zoom bulles x 700 y 800 s 1,5.
  function brakefluid(g, sh) {
    backdrop(g, sh);
    const ink = sh.paper ? PAPER.ink : C.cream, ink2 = sh.paper ? PAPER.ink2 : C.fog;
    const metal = sh.paper ? "#5B6B82" : C.mist, dark = sh.paper ? "#24324A" : "#0B111C";
    const FLOOR = 1000, CX = 660, CY = 1230, R = 210;
    // plancher sous la pédale
    S("rect", { x: -400, y: FLOOR, width: 940, height: 26, rx: 6, fill: metal }, g);
    S("path", { d: `M540 ${FLOOR + 6} L314 600`, stroke: metal, "stroke-width": 22, "stroke-linecap": "round" }, g);   // tablier = butée
    for (let k = 0; k < 9; k++) { const u = k / 9, x = 540 - 226 * u, y = FLOOR - 400 * u; S("path", { d: `M${x} ${y} l34 -6`, stroke: metal, "stroke-width": 5, opacity: 0.6 }, g); }
    for (let x = -380; x < 520; x += 40) S("path", { d: `M${x} ${FLOOR + 26} l-24 30`, stroke: metal, "stroke-width": 5, opacity: 0.6 }, g);
    // maître-cylindre + bocal de liquide (niveau crème)
    S("rect", { x: 380, y: 414, width: 140, height: 100, rx: 14, fill: "none", stroke: ink2, "stroke-width": 8 }, g);
    S("rect", { x: 388, y: 454, width: 124, height: 52, rx: 8, fill: C.cream2, opacity: 0.85 }, g);
    S("rect", { x: 430, y: 504, width: 40, height: 20, fill: ink2 }, g);
    S("rect", { x: 330, y: 520, width: 250, height: 92, rx: 20, fill: metal }, g);
    S("rect", { x: 348, y: 538, width: 214, height: 56, rx: 12, fill: dark }, g);
    const mcFluid = S("rect", { x: 360, y: 546, width: 196, height: 40, rx: 8, fill: C.cream2 }, g);
    const piston = S("rect", { x: 348, y: 540, width: 30, height: 52, rx: 6, fill: C.cream }, g);
    // conduite : du maître-cylindre jusqu'à l'étrier (en haut du disque)
    const LINE = `M570 566 L800 566 Q840 566 840 606 L840 920 Q840 960 800 960 L${CX + 70} 960`;
    S("path", { d: LINE, fill: "none", stroke: metal, "stroke-width": 44, "stroke-linecap": "round", "stroke-linejoin": "round" }, g);
    S("path", { d: LINE, fill: "none", stroke: dark, "stroke-width": 30, "stroke-linecap": "round", "stroke-linejoin": "round" }, g);
    const fluidG = grad(S("defs", {}, g), [[0, C.cream2], [1, C.cream2]], 1, 0);
    const fluid = S("path", { d: LINE, fill: "none", stroke: fluidG, "stroke-width": 22, "stroke-linecap": "round", "stroke-linejoin": "round" }, g);
    const gstops = [...g.querySelectorAll("linearGradient")].pop().querySelectorAll("stop");
    const flowDash = S("path", { d: LINE, fill: "none", stroke: C.cold2, "stroke-width": 8, "stroke-dasharray": "18 46", "stroke-linecap": "round", opacity: 0 }, g);
    // disque + moyeu (le disque tourne lentement, chauffe en orange)
    const discG = S("g", {}, g);
    const disc = S("circle", { cx: CX, cy: CY, r: R, fill: metal }, discG);
    for (let k = 0; k < 16; k++) S("circle", { cx: CX + 150 * Math.cos(k / 16 * 6.283), cy: CY + 150 * Math.sin(k / 16 * 6.283), r: 9, fill: dark, opacity: 0.6 }, discG);
    S("circle", { cx: CX, cy: CY, r: 86, fill: sh.paper ? C.cream2 : C.slate2 }, discG);
    for (let k = 0; k < 5; k++) S("circle", { cx: CX + 46 * Math.cos(k * 1.2566), cy: CY + 46 * Math.sin(k * 1.2566), r: 11, fill: dark }, discG);
    const glow = S("circle", { cx: CX, cy: CY, r: R + 18, fill: "none", stroke: C.orange, "stroke-width": 16, opacity: 0 }, g);
    const waves = S("g", { opacity: 0 }, g);
    const waveEls = [-1, 0, 1].map((dx) => S("path", { d: "", fill: "none", stroke: C.orange, "stroke-width": 7, "stroke-linecap": "round" }, waves));
    // étrier (sur le haut du disque) : corps orange, plaquettes crème qui serrent
    S("rect", { x: CX - 100, y: 950, width: 200, height: 110, rx: 30, fill: C.orange }, g);
    const caliperFluid = S("rect", { x: CX - 70, y: 968, width: 140, height: 30, rx: 10, fill: C.cream2 }, g);
    const padL = S("rect", { x: CX - 76, y: 1020, width: 152, height: 18, rx: 6, fill: C.cream }, g);
    // bulles de vapeur : naissent dans l'étrier, remontent la conduite (abscisse curviligne depuis l'étrier)
    const lp = S("path", { d: `M${CX + 70} 960 L800 960 Q840 960 840 920 L840 606 Q840 566 800 566 L570 566`, fill: "none", stroke: "none" }, g);
    const bubG = S("g", {}, g);
    const bubs = Array.from({ length: 22 }, (_, i) => ({ el: S("circle", { r: 0, fill: sh.paper ? "#FFFFFF" : C.cream, stroke: C.orange, "stroke-width": 4, opacity: 0 }, bubG), s: HF.rng(i + 11)(), k: i / 22 }));
    // pédale (dessinée au-dessus de la conduite) : bras depuis l'axe, patin, tige vers le piston
    const rod = S("path", { d: "", stroke: ink2, "stroke-width": 16, "stroke-linecap": "round" }, g);
    const arm = S("g", {}, g);
    S("path", { d: "M170 420 C180 560 172 700 150 830", stroke: metal, "stroke-width": 30, "stroke-linecap": "round", fill: "none" }, arm);
    const pad = S("rect", { x: 120, y: 760, width: 60, height: 150, rx: 16, fill: C.cream2, transform: "rotate(5 150 835)" }, arm);
    S("circle", { cx: 170, cy: 420, r: 22, fill: ink2 }, g);
    const lab = S("text", { x: 540, y: 380, "text-anchor": "middle", fill: C.orange, ...font(70, 900), "letter-spacing": 3, opacity: 0 }, g); lab.textContent = sh.label || "FLUID BOILS";
    const temp = S("text", { x: 200, y: 1150, "text-anchor": "middle", fill: C.orange, ...font(64, 900), opacity: 0 }, g); temp.textContent = sh.temp_label || "";
    const sink = S("text", { x: 540, y: 380, "text-anchor": "middle", fill: C.orange, ...font(72, 900), "letter-spacing": 4, opacity: 0 }, g); sink.textContent = sh.sink_label || "TO THE FLOOR";
    const L = lp.getTotalLength ? lp.getTotalLength() : 760;
    const rotP = (x, y, a) => { const r = (a * Math.PI) / 180; return [170 + (x - 170) * Math.cos(r) - (y - 420) * Math.sin(r), 420 + (x - 170) * Math.sin(r) + (y - 420) * Math.cos(r)]; };
    return (t) => {
      const v = kf(sh.press, t, "v", 0), h = clamp(kf(sh.heat, t, "v", 0));
      const sk = sh.sink_at != null ? prog(t, sh.sink_at, sh.sink_dur ?? 0.8, ease.in) : 0;
      const bo = sh.boil_at != null ? clamp((t - sh.boil_at) / 1.2) : 0;
      // pédale : -14° pressée, -32° contre le tablier (au plancher)
      const ang = -lerp(v * 14, 32, sk);
      arm.setAttribute("transform", `rotate(${ang} 170 420)`);
      pad.setAttribute("fill", sk > 0.6 ? C.orange : C.cream2);
      const [rx, ry] = rotP(161, 604, ang);
      const px = 348 + 40 * v * (1 - sk) + 120 * sk;
      piston.setAttribute("x", px);
      rod.setAttribute("d", `M${rx} ${ry} L${px} 566`);
      mcFluid.setAttribute("x", px + 12); mcFluid.setAttribute("width", Math.max(10, 556 - px - 12));
      // pression : tirets qui courent vers l'étrier tant qu'on pousse (et que le liquide transmet)
      const flowOn = Math.max(v, sk) * (1 - 0.7 * bo);
      flowDash.setAttribute("opacity", flowOn * 0.9);
      flowDash.setAttribute("stroke-dashoffset", -t * 160);
      // plaquettes : serrent avec la pression, ne serrent plus quand la vapeur s'écrase
      const squeeze = v * (1 - sk * bo);
      padL.setAttribute("y", 1020 + 10 * squeeze);
      // chaleur : disque orange, halo, ondes, liquide de l'étrier qui chauffe
      disc.setAttribute("fill", mix(sh.paper ? "#5B6B82" : C.mist, C.orange, h * 0.85));
      discG.setAttribute("transform", `rotate(${(t * 40 * (1 - squeeze * 0.8)) % 360} ${CX} ${CY})`);
      glow.setAttribute("opacity", h * (0.45 + 0.25 * Math.sin(t * 6)));
      waves.setAttribute("opacity", h);
      waveEls.forEach((p, i) => {
        const ph = (t * 0.8 + i / 3) % 1, x = CX + (i - 1) * 270, y0 = 1360 - ph * 60 + (i === 1 ? 110 : 0);
        p.setAttribute("d", `M${x} ${y0} q 22 -30 0 -60 q -22 -30 0 -60`);
        p.setAttribute("opacity", (1 - ph) * 0.8);
      });
      const hot = mix(C.cream2, C.orange, h);
      caliperFluid.setAttribute("fill", hot);
      gstops[0].setAttribute("stop-color", C.cream2); gstops[1].setAttribute("stop-color", mix(C.cream2, C.orange, h * 0.8));
      fluid.setAttribute("stroke", fluidG);
      // bulles : front qui remonte la conduite pendant 1,2 s, frémissent ; écrasées par la pédale au plancher
      bubs.forEach((b) => {
        const s = b.k * 0.92;
        const on = bo > s * 0.95 ? clamp((bo - s * 0.95) / 0.15) : 0;
        let r = (7 + b.s * 9) * on * (1 + 0.08 * Math.sin(t * 20 + b.k * 30)) * (1 - 0.55 * sk);
        if (!on) { b.el.setAttribute("opacity", 0); return; }
        const pt = lp.getPointAtLength ? lp.getPointAtLength(s * L) : { x: CX + 70 + s * 300, y: 960 };
        b.el.setAttribute("cx", pt.x + (b.s - 0.5) * 8); b.el.setAttribute("cy", pt.y + (b.s - 0.5) * 8);
        b.el.setAttribute("r", Math.max(0, r)); b.el.setAttribute("opacity", 0.95);
      });
      const so = sk > 0.5 ? clamp((sk - 0.5) / 0.3) : 0;
      lab.setAttribute("opacity", (sh.label_at != null ? prog(t, sh.label_at, 0.3) : 0) * (1 - so));
      temp.setAttribute("opacity", sh.temp_at != null ? prog(t, sh.temp_at, 0.3) : 0);
      sink.setAttribute("opacity", so);
      sink.setAttribute("transform", `translate(540 360) scale(${0.85 + 0.15 * so}) translate(-540 -360)`);
    };
  }

  // ---------------------------------------------------------------- vidange (2/11, ép. 24) : avant de voiture capot levé,
  // moteur en coupe, carter d'huile dessous, bac de vidange au sol. Sol du garage y 1300. Le raton laveur se place
  // DANS la scène à gauche (`perso.in_scene`, x 200, y 1300, s 0,5) et verse avec la pose `pour` : son filet tombe dans le
  // bouchon de remplissage (repère (470, 800)). `pour_at` : bouchon ôté, l'huile entre (le niveau du carter monte) ;
  // `drain_at` : le bouchon de vidange (660, 1132) tombe, un filet d'huile coule dans le bac (niveau qui monte), des billets
  // orange `$` tombent avec l'huile (`money`, défaut true) ; `dirty` keys 0 (huile neuve dorée) → 1 (noire) ; `level` keys
  // 0-1 (niveau du carter, 0,6) ; `label` + `label_at` (orange, y 380) ; `bucket_label` (crème, sur le bac : « STILL CLEAN »).
  function oilchange(g, sh) {
    const G = 1300, day = !!sh.day;
    const wall = day ? "#C9D3DF" : C.night2, floor = day ? "#8C96A6" : C.slate, ink = day ? C.night : C.cream;
    S("rect", { x: -400, y: -600, width: 1880, height: 2600, fill: wall }, g);
    // mur du garage : panneau perforé + outils (silhouettes), néon
    const peg = S("g", { opacity: day ? 0.35 : 0.5 }, g);
    S("rect", { x: 60, y: 430, width: 960, height: 300, rx: 14, fill: day ? "#AEB9C8" : C.slate }, peg);
    for (let x = 90; x < 1010; x += 40) for (let y = 455; y < 720; y += 40) S("circle", { cx: x, cy: y, r: 4, fill: day ? "#8F9BAD" : C.night }, peg);
    for (const [x, h] of [[180, 170], [260, 120], [340, 190], [760, 150], [840, 110], [920, 170]]) S("rect", { x: x - 12, y: 480, width: 24, height: h, rx: 10, fill: day ? "#6F7C90" : C.mist }, peg);
    S("rect", { x: 300, y: 300, width: 480, height: 18, rx: 9, fill: day ? C.cream : "#F2E6C2", opacity: 0.9 }, g);
    S("rect", { x: -400, y: G, width: 1880, height: 800, fill: floor }, g);
    S("rect", { x: -400, y: G, width: 1880, height: 8, fill: "#000", opacity: 0.18 }, g);
    for (let x = -380; x < 1460; x += 180) S("path", { d: `M${x} ${G + 8} L${x - 120} ${G + 700}`, stroke: "#000", "stroke-width": 4, opacity: 0.12 }, g);
    // avant de la voiture (crème), capot levé, baie moteur ouverte en coupe
    const body = "M300 1150 L300 900 C300 870 320 850 350 850 L820 850 C880 850 930 870 960 900 L1010 960 C1030 990 1040 1030 1040 1070 L1040 1150 Z";
    S("path", { d: body, fill: C.cream }, g);
    S("rect", { x: 330, y: 862, width: 500, height: 280, rx: 18, fill: "#0B111C" }, g);                           // baie ouverte
    S("path", { d: "M330 862 L830 862", stroke: C.cream, "stroke-width": 4, "stroke-dasharray": "14 10", opacity: 0.6 }, g);
    S("path", { d: "M340 852 L880 600 L905 628 L360 866 Z", fill: C.cream2 }, g);                                   // capot levé
    S("path", { d: "M612 728 L612 860", stroke: C.mist, "stroke-width": 8 }, g);                                       // béquille
    S("rect", { x: 990, y: 1000, width: 60, height: 36, rx: 10, fill: "#FFE9A8" }, g);                                  // phare
    // roue avant
    S("circle", { cx: 880, cy: 1200, r: 100, fill: "#0B111C" }, g);
    S("circle", { cx: 880, cy: 1200, r: 52, fill: C.mist }, g);
    S("circle", { cx: 880, cy: 1200, r: 18, fill: C.slate2 }, g);
    // moteur : couvre-culasse, bloc, carter d'huile (en coupe : on voit l'huile dedans)
    S("rect", { x: 400, y: 820, width: 330, height: 56, rx: 16, fill: C.mist }, g);
    S("rect", { x: 380, y: 870, width: 370, height: 210, rx: 22, fill: C.slate2 }, g);
    for (let k = 0; k < 4; k++) S("rect", { x: 410 + k * 85, y: 896, width: 60, height: 90, rx: 10, fill: C.slate }, g);
    S("rect", { x: 535, y: 796, width: 70, height: 30, rx: 6, fill: C.mist }, g);                                     // goulot de remplissage
    S("rect", { x: 548, y: 798, width: 44, height: 14, rx: 4, fill: "#0B111C" }, g);
    const capOn = S("rect", { x: 540, y: 776, width: 60, height: 30, rx: 8, fill: C.orange2 }, g);                    // bouchon de remplissage
    const capOff = S("rect", { x: 640, y: 792, width: 60, height: 30, rx: 8, fill: C.orange2, opacity: 0, transform: "rotate(20 670 807)" }, g);
    if (sh.stool !== false) {                                                                                          // marchepied du raton
      S("rect", { x: 110, y: 1150, width: 200, height: 30, rx: 8, fill: C.orange2 }, g);
      S("path", { d: "M130 1180 L115 1300 M290 1180 L305 1300 M122 1240 L298 1240", stroke: C.mist, "stroke-width": 14, "stroke-linecap": "round" }, g);
    }
    const defs = S("defs", {}, g), pid = "f2pan" + (++gid), cp = S("clipPath", { id: pid }, defs);
    const PAN = "M420 1080 L710 1080 L690 1132 L440 1132 Z";
    S("path", { d: PAN }, cp);
    S("path", { d: PAN, fill: C.slate }, g);
    const panOil = S("rect", { x: 400, width: 330, height: 80, "clip-path": `url(#${pid})` }, g);
    S("path", { d: PAN, fill: "none", stroke: C.cream2, "stroke-width": 5 }, g);
    // flèches d'huile qui circulent dans le bloc (crème, discrètes)
    const circ = S("path", { d: "M420 1060 L420 900 L710 900 L710 1060", stroke: C.cream, "stroke-width": 5, "stroke-dasharray": "10 22", fill: "none", opacity: 0.5 }, g);
    // bouchon de vidange + bac au sol
    const plug = S("rect", { x: 646, y: 1130, width: 28, height: 22, rx: 5, fill: C.cream2 }, g);
    const stream = S("path", { d: "", stroke: "#E8B33A", "stroke-width": 20, "stroke-linecap": "round", fill: "none", opacity: 0 }, g);
    const bid = "f2bkt" + (++gid), bcp = S("clipPath", { id: bid }, defs);
    const BKT = "M560 1210 L760 1210 L740 1300 L580 1300 Z";
    S("path", { d: BKT }, bcp);
    S("path", { d: BKT, fill: C.slate2 }, g);
    const bktOil = S("rect", { x: 540, width: 240, height: 100, "clip-path": `url(#${bid})` }, g);
    const bills = S("g", {}, g);
    const billEls = Array.from({ length: 6 }, () => {
      const b = S("g", { opacity: 0 }, bills);
      S("rect", { x: -34, y: -20, width: 68, height: 40, rx: 6, fill: C.orange, stroke: C.orange2, "stroke-width": 4 }, b);
      const tx = S("text", { x: 0, y: 12, "text-anchor": "middle", fill: C.night, ...font(32, 900) }, b); tx.textContent = "$";
      return b;
    });
    S("path", { d: BKT, fill: "none", stroke: C.cream2, "stroke-width": 6 }, g);
    S("path", { d: "M552 1210 L768 1210", stroke: C.cream2, "stroke-width": 10, "stroke-linecap": "round" }, g);
    const bLab = S("text", { x: 560, y: 1360, "text-anchor": "middle", fill: ink, ...font(40, 900), opacity: 0 }, g); bLab.textContent = sh.bucket_label || "";
    const lab = S("text", { x: 540, y: 380, "text-anchor": "middle", fill: C.orange, ...font(64, 900), "letter-spacing": 3, opacity: 0 }, g); lab.textContent = sh.label || "";
    return (t) => {
      const dirty = clamp(kf(sh.dirty, t, "v", 0)), col = mix("#E8B33A", "#2A1E14", dirty);
      const pour = sh.pour_at != null && t >= sh.pour_at;
      capOn.setAttribute("opacity", pour ? 0 : 1); capOff.setAttribute("opacity", pour ? 1 : 0);
      const dr = sh.drain_at != null ? t - sh.drain_at : -1;
      let lv = clamp(kf(sh.level, t, "v", 0.6));
      if (pour && (dr < 0)) lv = clamp(lv + Math.min(t - sh.pour_at, 2) * 0.12);
      if (dr >= 0) lv = clamp(lv - dr * 0.25);
      const top = 1132 - 52 * lv;
      panOil.setAttribute("y", top); panOil.setAttribute("fill", col);
      circ.setAttribute("stroke-dashoffset", -t * 120); circ.setAttribute("opacity", dr >= 0 ? 0.15 : 0.5);
      // bouchon qui tombe (0,35 s) dans le bac
      const pf = dr >= 0 ? clamp(dr / 0.35) : 0;
      plug.setAttribute("y", 1130 + pf * pf * 120); plug.setAttribute("opacity", dr >= 0.35 ? 0 : 1);
      const on = dr >= 0.05 && lv > 0.02;
      const wob = Math.sin(t * 17) * 5;
      stream.setAttribute("opacity", on ? 1 : 0); stream.setAttribute("stroke", col);
      stream.setAttribute("d", `M660 1134 Q${664 + wob} 1175 ${662} ${1215 + Math.min(dr, 1) * 40}`);
      const fill = dr >= 0 ? clamp(dr * 0.22) : clamp(kf(sh.bucket, t, "v", 0));
      bktOil.setAttribute("y", 1300 - 88 * fill); bktOil.setAttribute("fill", col);
      bLab.setAttribute("opacity", sh.bucket_label && dr >= 0 ? prog(t, sh.drain_at + 0.6, 0.3) : 0);
      billEls.forEach((b, i) => {
        const s0 = 0.3 + i * 0.4, u = sh.money !== false && dr >= s0 ? clamp((dr - s0) / 0.6) : -1;
        if (u < 0) { b.setAttribute("opacity", 0); return; }
        const x = 660 + Math.sin(i * 2.1 + u * 4) * 40, y = 1140 + u * u * 120, r = (i % 2 ? 1 : -1) * (20 + u * 60);
        b.setAttribute("opacity", 1); b.setAttribute("transform", `translate(${x} ${y}) rotate(${r}) scale(${1 - 0.25 * u})`);
      });
      lab.setAttribute("opacity", sh.label_at != null ? prog(t, sh.label_at, 0.3) : 0);
    };
  }

  // ---------------------------------------------------------------- vue arrière de nuit : feux arrière allumés ou éteints (31/10)
  // On suit une voiture par l'arrière, de nuit, sur une route qui fuit vers le point (540, 760). `tail` keys 0-1 : feux
  // arrière éteints (0, la voiture se confond avec la nuit) ou allumés (1, deux feux rouges + reflet sur la route).
  // `drl: true` (défaut) : les feux de jour AVANT éclairent la route devant la voiture (lueur crème au-delà du toit),
  // c'est le piège : le tableau de bord est allumé, l'avant éclaire, l'arrière est noir. `reveal_at` : nos propres phares
  // atteignent la voiture (la silhouette sort du noir, tard) ; `brake_at` : feux stop (plus forts) ; `label` + `label_at`
  // (orange, « NO TAIL LIGHTS »), `speed` (défilement des tirets). Cadrer x 540 y 960 s 1,0.
  function rear(g, sh) {
    const defs = S("defs", {}, g);
    const VX = 540, VY = 760;
    S("rect", { x: -400, y: -600, width: 1880, height: 2600, fill: grad(defs, [[0, "#070C15"], [0.45, "#0B1220"], [1, "#1A2638"]]) }, g);
    const stars = S("g", {}, g);
    const sr = HF.rng(43);
    for (let i = 0; i < 40; i++) S("circle", { cx: sr() * 1080, cy: 120 + sr() * 560, r: 1 + sr() * 2, fill: C.cream, opacity: 0.2 + sr() * 0.5 }, stars);
    // route en perspective : chaussée, bords, tirets qui fuient
    S("path", { d: `M${VX - 30} ${VY} L${VX + 30} ${VY} L1500 2000 L-420 2000 Z`, fill: "#141C2B" }, g);
    for (const s of [-1, 1]) S("path", { d: `M${VX + s * 30} ${VY} L${VX + s * 960} 2000`, stroke: C.cream, "stroke-width": 6, opacity: 0.35 }, g);
    const dashes = S("g", {}, g);
    const dashEls = Array.from({ length: 9 }, () => S("rect", { fill: C.cream, opacity: 0.5 }, dashes));
    // lueur des feux de jour avant sur la route, au-delà de la voiture
    const drlGlow = S("ellipse", { cx: VX, cy: 900, rx: 260, ry: 70, fill: C.cream, opacity: 0 }, g);
    // voiture vue de l'arrière : silhouette (noire d'abord), lunette, feux, plaque, roues, reflet des feux au sol
    const carG = S("g", { transform: "translate(540 1120)" }, g);
    const sil = S("g", {}, carG);
    const bodyR = S("path", { d: "M-270 120 L-270 -40 C-270 -70 -250 -90 -220 -96 L-150 -200 C-130 -230 -100 -240 -60 -240 L60 -240 C100 -240 130 -230 150 -200 L220 -96 C250 -90 270 -70 270 -40 L270 120 C270 140 255 150 240 150 L-240 150 C-255 150 -270 140 -270 120 Z", fill: "#0B111C" }, sil);
    const winR = S("path", { d: "M-140 -200 C-120 -222 -95 -228 -60 -228 L60 -228 C95 -228 120 -222 140 -200 L190 -110 L-190 -110 Z", fill: "#060A12" }, sil);
    const trim = S("path", { d: "M-270 0 L270 0", stroke: C.mist, "stroke-width": 4, opacity: 0 }, sil);
    const plate = S("rect", { x: -70, y: 30, width: 140, height: 50, rx: 6, fill: C.cream2, opacity: 0 }, sil);
    for (const s of [-1, 1]) S("rect", { x: s * 200 - 36, y: 120, width: 72, height: 70, rx: 10, fill: "#05080D" }, sil);   // roues
    const tails = [-1, 1].map((s) => S("rect", { x: s * 200 - 60, y: -70, width: 120, height: 50, rx: 14, fill: "#3A1218" }, carG));
    const halos = [-1, 1].map((s) => S("circle", { cx: s * 200, cy: -45, r: 110, fill: "#FF3B30", opacity: 0 }, carG));
    const refl = S("ellipse", { cx: 0, cy: 240, rx: 300, ry: 60, fill: "#FF3B30", opacity: 0 }, carG);
    const lab = S("text", { x: 540, y: 380, "text-anchor": "middle", fill: C.orange, ...font(64, 900), "letter-spacing": 3, opacity: 0 }, g); lab.textContent = sh.label || "NO TAIL LIGHTS";
    return (t) => {
      const tail = clamp(kf(sh.tail, t, "v", 1));
      const brake = sh.brake_at != null ? prog(t, sh.brake_at, 0.1) * (sh.brake_dur != null ? 1 - prog(t, sh.brake_at + sh.brake_dur, 0.2) : 1) : 0;
      const rv = sh.reveal_at != null ? prog(t, sh.reveal_at, 0.8, ease.io) : 0;   // nos phares la révèlent
      const lit = Math.max(tail * 0.5, rv);
      bodyR.setAttribute("fill", mix("#0B111C", C.slate, lit)); winR.setAttribute("fill", mix("#060A12", C.glass, lit));
      trim.setAttribute("opacity", lit * 0.8); plate.setAttribute("opacity", lit);
      const red = Math.max(tail, brake);
      tails.forEach((e) => { e.setAttribute("fill", mix("#3A1218", brake > 0.5 ? "#FF4D63" : "#FF3B30", red)); e.setAttribute("height", 50 + 10 * brake); });
      halos.forEach((e) => e.setAttribute("opacity", 0.22 * red + 0.15 * brake));
      refl.setAttribute("opacity", 0.25 * red);
      drlGlow.setAttribute("opacity", sh.drl === false ? 0 : 0.35 + 0.05 * Math.sin(t * 7));
      // tirets qui fuient vers le point de fuite (perspective : plus loin = plus petit, plus près du point)
      const v = sh.speed ?? 0.5;
      dashEls.forEach((d, i) => {
        const u = ((i / 9 + t * v) % 1);   // 0 loin → 1 près
        const z = u * u, y = VY + z * 1300, w = 8 + z * 60, h = 20 + z * 160;
        d.setAttribute("x", VX - w / 2); d.setAttribute("y", y); d.setAttribute("width", w); d.setAttribute("height", h);
        d.setAttribute("opacity", 0.1 + 0.45 * u);
      });
      lab.setAttribute("opacity", sh.label_at != null ? prog(t, sh.label_at, 0.3) : 0);
    };
  }

  // ---------------------------------------------------------------- ambiance d'un plan (31/10, variété des plans)
  // Variantes « sans dessin neuf » : le même décor change d'heure ou de temps. Dessinées en coordonnées ÉCRAN au-dessus
  // de la scène (sous les indicateurs et les notes). `tint` : dusk (crépuscule violet-rose), cold (bleu froid), warm
  // (lumière dorée), dim (plus sombre) ; `weather` : rain (pluie penchée), snow (flocons), fog (brume en bas d'image).
  // Une teinte reste légère (≤ 0,3) : l'orange de la charte doit rester la seule chose qui ressort.
  const TINTS = { dusk: [["#3B2A6B", 0.34], ["#FF8A5C", 0.16]], cold: [["#2E8DB8", 0.2], ["#6FD3F7", 0.08]],
    warm: [["#FFC37A", 0.08], ["#FFB060", 0.18]], dim: [["#05080F", 0.38], ["#05080F", 0.3]] };
  function ambiance(g, sh) {
    if (!sh.tint && !sh.weather) return null;
    const lay = S("g", { "pointer-events": "none" }, g);
    if (sh.tint) {
      const tn = TINTS[sh.tint] || TINTS.dim, defs = S("defs", {}, lay), id = "f2tint" + (++gid);
      const lg = S("linearGradient", { id, x1: 0, y1: 0, x2: 0, y2: 1 }, defs);
      S("stop", { offset: 0, "stop-color": tn[0][0], "stop-opacity": tn[0][1] }, lg);
      S("stop", { offset: 1, "stop-color": tn[1][0], "stop-opacity": tn[1][1] }, lg);
      S("rect", { x: 0, y: 0, width: 1080, height: 1920, fill: `url(#${id})` }, lay);
    }
    const rng = HF.rng(sh.seed ?? 11), drops = [];
    if (sh.weather === "rain") for (let i = 0; i < 90; i++)
      drops.push({ x: rng() * 1300 - 110, y: rng() * 1920, v: 1500 + rng() * 700, el: S("rect", { width: 4, height: 54 + rng() * 40, rx: 2, fill: C.cold, opacity: 0.25 + rng() * 0.3 }, lay) });
    if (sh.weather === "snow") for (let i = 0; i < 70; i++)
      drops.push({ x: rng() * 1080, y: rng() * 1920, v: 70 + rng() * 90, ph: rng() * 6.3, el: S("circle", { r: 3 + rng() * 6, fill: C.snow, opacity: 0.5 + rng() * 0.4 }, lay) });
    if (sh.weather === "fog") {
      const defs = S("defs", {}, lay), id = "f2fog" + (++gid);
      const lg = S("linearGradient", { id, x1: 0, y1: 0, x2: 0, y2: 1 }, defs);
      S("stop", { offset: 0, "stop-color": C.fog, "stop-opacity": 0 }, lg); S("stop", { offset: 0.45, "stop-color": C.fog, "stop-opacity": 0.12 }, lg);
      S("stop", { offset: 1, "stop-color": C.cream2, "stop-opacity": 0.42 }, lg);
      drops.push({ fog: S("rect", { x: -200, y: 0, width: 1480, height: 1920, fill: `url(#${id})` }, lay) });
    }
    return (t) => {
      const tt = t - sh.at;
      for (const d of drops) {
        if (d.fog) { d.fog.setAttribute("x", -200 + 60 * Math.sin(tt * 0.4)); continue; }
        if (sh.weather === "rain") {
          const y = ((d.y + tt * d.v) % 2100) - 120, x = d.x - (y + 120) * 0.25;
          d.el.setAttribute("transform", `translate(${x} ${y}) rotate(14)`);
        } else {
          const y = ((d.y + tt * d.v) % 1980) - 30, x = d.x + 18 * Math.sin(tt * 1.3 + d.ph);
          d.el.setAttribute("cx", x); d.el.setAttribute("cy", y);
        }
      }
    };
  }

  // ---------------------------------------------------------------- personnage récurrent (1/11, essai radical n° 1, h : « un perso 2D pour créer un lien »)
  // Raton laveur mécano « UH » : dessin original (aucune licence tierce), deux valeurs par matière (fourrure crème 2 +
  // ventre crème, masque et pattes ardoise, salopette brume avec monogramme UH), pas de contour, RIEN d'orange (l'orange
  // reste à ce qui coûte). Il VIT la scène : la voix reste hors champ (Kore), donc la bouche n'articule pas, elle exprime
  // (sourire, « o », moue, rictus, vague de panique). Repère local : pieds en (0, 0), tête centre (0, -760) r 150, mains
  // levées jusqu'à y -960 ; hauteur ≈ 950 px à l'échelle 1. Poses nommées (POSES) interpolées en 0,35 s (bras avec
  // dépassement), gestes dans le temps (saut, secouer, hocher) comptés depuis l'heure de la pose.
  // HÉROS MUET (h 1/11 16:13Z, carte « Héros muet, gestes drôles » ; écart au viral §4 : le personnage FAIT l'erreur de
  // l'épisode et la SUBIT en comique) : `actions` [{at, action, dur, dir, dist, liquid, fail_at}] (ACTIONS) pilotent le
  // corps dans le temps et des effets dessinés par-dessus les poses : slip (glisse, chute sur les fesses, poussière,
  // étoiles), smoke (bouffée noire au visage, suie, poils roussis, toux), splash (gerbe depuis `dir`, fourrure mouillée,
  // oreilles basses, frisson, gouttes qui coulent), thrown (projeté de `dist` px vers `dir`, arrêt sec, secousse,
  // étoiles), sweat (sueur qui gicle, tremblement, pupilles minuscules), pride (fier mains sur les hanches + éclats, puis
  // choc et affaissement à `fail_at`). États assis : `sit` (par terre, jambes devant) et `seat` (sur un siège, jambes
  // qui pendent) ; `dir` du personnage = côté vers lequel vont les jambes assises et la glissade.
  // Trois usages : la scène `personnage` (plein cadre), `perso` en médaillon (coordonnées écran) et `perso.in_scene`
  // (dessiné DANS la scène, en coordonnées de scène : la caméra le zoome, il a l'échelle du décor ; repères par scène
  // dans SCENES.md §4).
  const POSES = {
    idle:     { lean: 0,  head: 0,  armL: [-250, -430], armR: [250, -430], browL: 0,   browR: 0,   eye: 1,    pupil: [0, 0],     mouth: "smile", hop: 0 },
    point:    { lean: 4,  head: -6, armL: [-220, -410], armR: [520, -720], browL: -6,  browR: 6,   eye: 1,    pupil: [12, -4],   mouth: "o",     hop: 0 },
    shock:    { lean: -5, head: 0,  armL: [-440, -950], armR: [440, -950], browL: 16,  browR: -16, eye: 1.45, pupil: [0, 0],     mouth: "o",     hop: 1 },
    think:    { lean: 0,  head: 8,  armL: [-250, -430], armR: [95, -700],  browL: 12,  browR: -8,  eye: 0.85, pupil: [-10, -12], mouth: "flat",  hop: 0 },
    no:       { lean: 0,  head: 0,  armL: [-330, -560], armR: [330, -560], browL: -12, browR: 12,  eye: 0.8,  pupil: [0, 0],     mouth: "flat",  hop: 0, shake: 1 },
    yes:      { lean: 0,  head: 0,  armL: [-250, -430], armR: [250, -430], browL: -4,  browR: -4,  eye: 1,    pupil: [0, 0],     mouth: "grin",  hop: 0, nod: 1 },
    wrench:   { lean: 2,  head: -4, armL: [-260, -440], armR: [340, -860], browL: -4,  browR: 4,   eye: 1,    pupil: [0, 0],     mouth: "grin",  hop: 0, prop: "wrench", wink: 1 },
    facepalm: { lean: 6,  head: 18, armL: [-250, -430], armR: [70, -820],  browL: 10,  browR: 10,  eye: 0.35, pupil: [0, 10],    mouth: "frown", hop: 0 },
    send:     { lean: 0,  head: -4, armL: [-250, -430], armR: [300, -660], browL: -4,  browR: -4,  eye: 1,    pupil: [0, 0],     mouth: "grin",  hop: 0, prop: "phone" },
    cheer:    { lean: 0,  head: 0,  armL: [-400, -970], armR: [400, -970], browL: -8,  browR: -8,  eye: 1.1,  pupil: [0, 0],     mouth: "grin",  hop: 1 },
    // verser (2/11, scène oilchange) : bidon d'huile tenu haut dans la main droite, penché, filet doré qui tombe droit
    pour:     { lean: 3,  head: -10, armL: [-240, -430], armR: [380, -900], browL: -8, browR: -8,  eye: 0.2,  pupil: [8, 4],     mouth: "grin",  hop: 0, prop: "jug" },
    // poses comiques (1/11 soir) : fier, dégonflé, panique, sonné, moulinets, mains au sol
    hips:     { lean: -4, head: -12, armL: [-225, -400], armR: [225, -400], browL: -8, browR: -8, eye: 0.14, pupil: [0, 0],   mouth: "grin",  hop: 0 },
    slump:    { lean: 9,  head: 24,  armL: [-235, -290], armR: [235, -290], browL: 14, browR: 14, eye: 0.5,  pupil: [0, 12],  mouth: "frown", hop: 0, ear: 1 },
    panic:    { lean: -3, head: 0,   armL: [-125, -690], armR: [125, -690], browL: 16, browR: -16, eye: 1.5, pupil: [0, 0],   mouth: "wavy",  hop: 0, pupilS: 0.55, tremble: 1 },
    dazed:    { lean: 2,  head: 12,  armL: [-250, -430], armR: [250, -430], browL: 8,  browR: -12, eye: 0.7, pupil: [8, 6],   mouth: "wavy",  hop: 0, stars: 1 },
    windmill: { lean: -16, head: -8, armL: [-460, -930], armR: [460, -930], browL: 16, browR: -16, eye: 1.5, pupil: [0, -6],  mouth: "o",     hop: 0 },
    brace:    { lean: -6, head: 10,  armL: [-330, -380], armR: [330, -380], browL: 8,  browR: -12, eye: 0.7, pupil: [8, 6],   mouth: "wavy",  hop: 0, stars: 1 },
    // tend la patte droite vers une commande devant lui, assis (3/11, ép. 28 : la molette du chauffage de la scène heater)
    reach:    { lean: 6,  head: -6,  armL: [-235, -400], armR: [467, -563], browL: -8, browR: -8, eye: 0.5, pupil: [14, 8],  mouth: "grin",  hop: 0 },
    grit:     { lean: 2,  head: 0,   armL: [-300, -520], armR: [300, -520], browL: -14, browR: 14, eye: 0.6, pupil: [0, 0],   mouth: "teeth", hop: 0 },
  };
  const NUMS = ["lean", "head", "browL", "browR", "eye"];
  const mirrorPose = (p) => ({ ...p, lean: -p.lean, head: -p.head, armL: [-p.armR[0], p.armR[1]], armR: [-p.armL[0], p.armL[1]],
    browL: p.browR, browR: p.browL, pupil: [-p.pupil[0], p.pupil[1]], mirror: true });
  const poseOf = (k) => { const p = POSES[k.pose] || POSES.idle; return (k.dir || "right") === "left" ? mirrorPose(p) : p; };
  // état interpolé à l'instant t depuis la liste de clés [{at, pose, dir, dur}] (avant la 1re clé : la 1re pose, figée)
  function poseState(keys, t) {
    const ks = keys && keys.length ? keys : [{ at: 0, pose: "idle" }];
    let i = 0; while (i + 1 < ks.length && t >= ks[i + 1].at) i++;
    const cur = ks[i], prev = ks[i - 1] || cur, A = poseOf(prev), B = poseOf(cur);
    const since = Math.max(0, t - cur.at), u = i > 0 ? clamp(since / (cur.dur || 0.35)) : 1, uo = ease.out(u), ub = ease.back(u);
    const st = { since, hop: B.hop, shake: B.shake, nod: B.nod, mirror: B.mirror, mouth: u < 0.5 ? A.mouth : B.mouth, prop: u < 0.5 ? A.prop : B.prop,
      wink: u >= 0.5 ? B.wink : A.wink, pupil: [lerp(A.pupil[0], B.pupil[0], uo), lerp(A.pupil[1], B.pupil[1], uo)],
      armL: [lerp(A.armL[0], B.armL[0], ub), lerp(A.armL[1], B.armL[1], ub)], armR: [lerp(A.armR[0], B.armR[0], ub), lerp(A.armR[1], B.armR[1], ub)],
      pupilS: lerp(A.pupilS ?? 1, B.pupilS ?? 1, uo), stars: (B.stars || 0) * uo, ear: lerp(A.ear || 0, B.ear || 0, uo), tremble: (B.tremble || 0) * uo,
      sit: 0, seat: 0, kick: 0, soot: 0, wet: 0, push: 0, dust: -1, sweat: 0, sparkle: 0, burst: -1, splash: -1, drip: 0, cough: 0, hopY: 0, jolt: 0, liquid: "water", side: 1 };
    for (const k of NUMS) st[k] = lerp(A[k], B[k], uo);
    return st;
  }
  // ACTIONS : durée de maintien par défaut (`dur`) ; après `dur`, retour à la pose courante en 0,45 s
  const ACTIONS = { slip: { dur: 2.2 }, smoke: { dur: 4 }, splash: { dur: 4 }, thrown: { dur: 1.6 }, sweat: { dur: 4 }, pride: { dur: 3 } };
  const LIQUIDS = { water: C.cold, fuel: C.orange, oil: C.night, gold: "#D98E04", mud: "#6B4E3D", coffee: "#7A4A22" };
  // mélange une pose d'action dans l'état courant, avec le poids w
  function blendPose(st, p, w, ds) {
    if (w <= 0) return;
    const P = ds < 0 ? mirrorPose(p) : p;
    for (const k of NUMS) st[k] = lerp(st[k], P[k], w);
    st.armL = [lerp(st.armL[0], P.armL[0], w), lerp(st.armL[1], P.armL[1], w)];
    st.armR = [lerp(st.armR[0], P.armR[0], w), lerp(st.armR[1], P.armR[1], w)];
    st.pupil = [lerp(st.pupil[0], P.pupil[0], w), lerp(st.pupil[1], P.pupil[1], w)];
    st.pupilS = lerp(st.pupilS, P.pupilS ?? 1, w);
    if (w >= 0.5) { st.mouth = P.mouth; st.wink = P.wink; st.prop = P.prop; }
    st.stars = Math.max(st.stars, (P.stars || 0) * w); st.ear = Math.max(st.ear, (P.ear || 0) * w); st.tremble = Math.max(st.tremble, (P.tremble || 0) * w);
  }
  // applique les actions en cours à l'état `st` (u = temps depuis `at` ; hold = 1 pendant l'action, puis fond à 0 en 0,45 s)
  function applyActions(st, list, t) {
    for (const k of list || []) {
      const spec = ACTIONS[k.action];
      if (!spec) continue;
      const dur = k.dur ?? spec.dur, u = t - k.at;
      if (u < 0 || u > dur + 0.5) continue;
      const ds = (k.dir || "right") === "left" ? -1 : 1, hold = u > dur ? 1 - ease.in(clamp((u - dur) / 0.45)) : 1;
      st.side = ds;
      switch (k.action) {
        case "slip": {   // 0-0,3 moulinets et petit saut ; 0,3-0,55 chute sur les fesses, jambes en l'air ; 0,55 impact : poussière, étoiles
          if (u < 0.3) { const w = ease.out(u / 0.3); blendPose(st, POSES.windmill, w, 1); st.hopY = -70 * Math.sin(Math.PI * u / 0.3); st.kick = 0.4 * w; }
          else if (u < 0.55) { const f = ease.in((u - 0.3) / 0.25); blendPose(st, POSES.windmill, 1 - f * 0.6, 1); st.sit = f; st.kick = 0.4 + 0.6 * f; st.lean += -16 * (1 - f); }
          else { blendPose(st, POSES.brace, Math.min(1, (u - 0.55) / 0.3) * hold, 1); st.sit = hold; st.kick = Math.max(0, 1 - (u - 0.55) / 0.45) * hold;
            st.dust = u < 1.3 ? (u - 0.55) / 0.75 : -1; st.stars = Math.max(st.stars, hold); st.jolt = u < 0.75 ? Math.sin(Math.PI * (u - 0.55) / 0.2) : 0; }
          break;
        }
        case "smoke": {   // bouffée noire au visage, puis suie et poils roussis ; toux à 0,9 et 1,4 s
          st.burst = u < 0.7 ? u / 0.7 : -1;
          st.soot = Math.max(st.soot, clamp(u / 0.3) * hold);
          if (u < 0.7) blendPose(st, POSES.shock, 0.7 * ease.out(u / 0.25), 1);
          else { blendPose(st, POSES.dazed, 0.6 * hold, 1); st.stars = 0; }
          for (const c0 of [0.9, 1.4]) if (u > c0 && u < c0 + 0.25) st.cough = Math.sin(Math.PI * (u - c0) / 0.25);
          if (st.cough > 0) st.mouth = "o";
          break;
        }
        case "splash": {   // gerbe depuis le côté `dir`, fourrure mouillée, oreilles basses, frisson 1,6 s, gouttes qui coulent
          st.liquid = k.liquid || "water";
          st.splash = u < 0.6 ? u / 0.6 : -1;
          const w = ease.out(clamp(u / 0.4)) * hold;
          st.wet = Math.max(st.wet, w); st.ear = Math.max(st.ear, w);
          blendPose(st, u < 0.8 ? POSES.grit : POSES.slump, u < 0.8 ? ease.out(clamp((u - 0.15) / 0.2)) : 0.55 * hold, ds);
          st.tremble = Math.max(st.tremble, u > 0.3 && u < 1.9 ? w : 0);
          st.drip = u > 0.35 && u < 2.4 ? 1 : 0;
          break;
        }
        case "thrown": {   // projeté de `dist` px vers `dir` en 0,22 s, bras et tête à la traîne, arrêt sec puis secousse
          const dist = k.dist ?? 120, p = ease.out(clamp(u / 0.22));
          st.push += ds * dist * p * hold;
          const lag = Math.max(0, 1 - u / 0.5);
          st.lean += -ds * 26 * lag * hold; st.head += -ds * 14 * lag * hold;
          st.armL = [lerp(st.armL[0], -ds * 420 - 60, lag), lerp(st.armL[1], -800, lag)];
          st.armR = [lerp(st.armR[0], -ds * 420 + 60, lag), lerp(st.armR[1], -860, lag)];
          if (u < 0.22) { st.eye = 1.5; st.mouth = "o"; }
          if (u >= 0.22) { st.jolt = Math.max(st.jolt, Math.exp(-(u - 0.22) * 7) * Math.sin((u - 0.22) * 55) * 1.2); if (u > 0.4) blendPose(st, POSES.dazed, 0.7 * hold, 1); }
          break;
        }
        case "sweat": {   // sueur et panique : mains aux joues, gouttes qui giclent, tremblement, pupilles minuscules
          blendPose(st, POSES.panic, ease.out(clamp(u / 0.3)) * hold, 1);
          st.sweat = Math.max(st.sweat, hold);
          break;
        }
        case "pride": {   // fierté ratée : mains sur les hanches + éclats jusqu'à fail_at (défaut at + 1 s) ; puis choc 0,3 s et affaissement
          const fail = k.fail_at ?? k.at + 1.0;
          if (t < fail) { blendPose(st, POSES.hips, ease.out(clamp(u / 0.35)), 1); st.sparkle = Math.max(st.sparkle, clamp((u - 0.1) / 0.3)); }
          else { const v = t - fail;
            if (v < 0.3) blendPose(st, POSES.shock, 1, 1);
            else blendPose(st, POSES.slump, ease.io(clamp((v - 0.3) / 0.5)) * hold, 1);
            if (v < 0.3) { st.sparkle = Math.max(st.sparkle, 1 - v / 0.25); st.hopY = -30 * Math.sin(Math.PI * clamp(v / 0.3)); } }
          break;
        }
      }
    }
    return st;
  }
  // état complet d'un personnage décrit par `o` ({poses, actions, sit, seat, dir}) à l'instant t
  function stateAt(o, t) {
    const st = applyActions(poseState(o.poses, t), o.actions, t);
    if (o.sit) st.sit = Math.max(st.sit, 1);
    if (o.seat) st.seat = Math.max(st.seat, 1);
    if (o.sit_at != null && t >= o.sit_at) st.sit = 1;   // reste assis par terre à partir de sit_at (après une chute `slip`, 3/11)
    // `sweaty` (3/11, ép. 28) : trempé de sueur SANS changer de pose (gouttes, fourrure mouillée, ruissellement) ; nombre 0-1 ou keys [{at, v}]
    if (o.sweaty != null) {
      const v = typeof o.sweaty === "number" ? o.sweaty : kf(o.sweaty, t, "v", 0);
      st.sweat = Math.max(st.sweat, v); st.sweatS = 1 + 1.4 * v; st.wet = Math.max(st.wet, 0.6 * v); if (v > 0.3) st.drip = 1;
    }
    // doudoune `coat` : true ou {at, flat_at, off_at} ; ceinture `belt` : true ou {at, over_coat, snug_at} (1/11, ép. 23)
    if (o.coat) {
      const c = o.coat === true ? {} : o.coat;
      st.coatOn = (c.at != null ? prog(t, c.at, 0.3) : 1) * (c.off_at != null ? 1 - prog(t, c.off_at, 0.35, ease.in) : 1);
      st.puff = c.flat_at != null ? lerp(1, 0.12, prog(t, c.flat_at, 0.12)) : 1;
      // bouffée d'air chassée de la doudoune au choc (1/11 soir, ép. 23 v2) : 0 → 1 sur 0,7 s après flat_at
      st.airOut = c.flat_at != null && t >= c.flat_at && t < c.flat_at + 0.7 ? (t - c.flat_at) / 0.7 : -1;
    }
    if (o.belt) {
      const b = o.belt === true ? {} : o.belt, over = b.over_coat ?? !!o.coat;
      st.beltOn = b.at != null ? prog(t, b.at, 0.25) : 1;
      // `click_at` : la boucle claque (rebond + éclats), 0 → 1 sur 0,4 s (1/11 soir, ép. 23 v2)
      st.click = b.click_at != null && t >= b.click_at && t < b.click_at + 0.4 ? (t - b.click_at) / 0.4 : -1;
      st.buckleIn = b.click_at != null ? prog(t, b.click_at - 0.3, 0.3, ease.in) : 1;
      const snug = b.snug_at != null ? prog(t, b.snug_at, 0.4, ease.io) : 0;
      const puff = st.coatOn ? (st.puff ?? 1) : 0;
      st.beltW = lerp(over ? 290 : 196, 196, snug);
      st.slack = over ? clamp((1 - puff) / 0.88) * (1 - snug) : 0;
      // `pinch_at` (1/11, ép. 23 v3, test du pincement) : la patte droite va pincer la sangle sous l'épaule ; sangle lâche =
      // un pli se forme entre les doigts (trop lâche) ; sangle plaquée = les doigts glissent, rien à pincer
      if (b.pinch_at != null && t >= b.pinch_at - 0.4) {
        const k = prog(t, b.pinch_at - 0.4, 0.4, ease.io), bw = st.beltW, sl = st.slack;
        const a0 = [-bw + 30, -700], a2 = [bw, -330], a1 = [(a0[0] + a2[0]) / 2 + 120 * sl, (a0[1] + a2[1]) / 2 + 260 * sl], u = 0.3;
        const q = (i) => (1 - u) * (1 - u) * a0[i] + 2 * u * (1 - u) * a1[i] + u * u * a2[i];
        const dq = (i) => 2 * (1 - u) * (a1[i] - a0[i]) + 2 * u * (a2[i] - a1[i]);
        st.pinchP = [q(0), q(1)]; st.pinchT = Math.atan2(dq(1), dq(0)); st.pinchK = k;
        st.pinchFold = sl * prog(t, b.pinch_at, 0.35, ease.back);
        st.armL = [lerp(st.armL[0], st.pinchP[0] - 10, k), lerp(st.armL[1], st.pinchP[1] + 10, k)];   // la patte du même côté que l'épaule
      }
    }
    st.face = (o.dir || "right") === "left" ? -1 : 1;
    st.t = t; st.pourLen = o.pour_len;   // filet du bidon (pose pour) : ondule avec t, longueur en unités locales
    return st;
  }
  // dessine le personnage dans `parent` (repère local) ; `set(t, st, bubble)` le met à jour
  function persoDraw(parent, bubbleParent) {
    const fur = C.cream2, belly = C.cream, dark = C.slate, cloth = C.mist, cloth2 = C.slate2;
    const root = S("g", {}, parent);
    const shadow = S("ellipse", { cx: 0, cy: 8, rx: 230, ry: 24, fill: "#000", opacity: 0.3 }, root);
    const body = S("g", {}, root);                                   // tout ce qui respire, saute, penche (pivot : les pieds)
    const furEls = [], bellyEls = [];
    const tail = S("g", {}, body);                                   // queue rayée derrière : fourrure + anneaux ardoise (pointillé)
    const TAIL = "M-110 -330 C-340 -330 -430 -540 -320 -720";
    furEls.push(S("path", { d: TAIL, stroke: fur, "stroke-width": 94, "stroke-linecap": "round", fill: "none" }, tail));
    S("path", { d: TAIL, stroke: dark, "stroke-width": 94, fill: "none", "stroke-dasharray": "56 60", "stroke-dashoffset": -20 }, tail);
    // jambes (salopette) en trois points hanche → genou → pied, et bottes ardoise : debout, assis par terre (`sit`),
    // assis sur un siège (`seat`, jambes qui pendent) ou en l'air (`kick`, pendant la glissade)
    const legs = {};
    for (const side of ["L", "R"]) {
      const sx = side === "L" ? -1 : 1;
      const p = S("path", { stroke: cloth, "stroke-width": 96, "stroke-linecap": "round", "stroke-linejoin": "round", fill: "none" }, body);
      const boot = S("rect", { width: 150, height: 74, rx: 32, fill: dark }, body);
      legs[side] = { p, boot, sx };
    }
    furEls.push(S("rect", { x: -178, y: -680, width: 356, height: 420, rx: 130, fill: fur }, body));      // buste et épaules
    bellyEls.push(S("ellipse", { cx: 0, cy: -600, rx: 112, ry: 96, fill: belly }, body));                  // ventre clair
    S("rect", { x: -182, y: -520, width: 364, height: 270, rx: 72, fill: cloth }, body);     // salopette
    S("rect", { x: -112, y: -628, width: 224, height: 160, rx: 30, fill: cloth }, body);     // bavette
    S("path", { d: "M-92 -628 L-140 -720 M92 -628 L140 -720", stroke: cloth, "stroke-width": 36, "stroke-linecap": "round", fill: "none" }, body);
    S("rect", { x: -70, y: -440, width: 140, height: 90, rx: 18, fill: cloth2 }, body);      // poche ventrale
    S("path", { d: "M-182 -300 L182 -300", stroke: cloth2, "stroke-width": 8 }, body);
    const mono = S("text", { x: 0, y: -538, "text-anchor": "middle", fill: belly, ...font(60, 900), "letter-spacing": 2 }, body); mono.textContent = "UH";
    const sootBody = S("g", { opacity: 0 }, body);                   // suie sur la bavette et le ventre (smoke)
    for (const [cx, cy, r] of [[-40, -640, 44], [60, -590, 38], [-10, -540, 30]]) S("circle", { cx, cy, r, fill: C.night, opacity: 0.55 }, sootBody);
    // doudoune (`coat`, 1/11 ép. 23) : veste matelassée cyan par-dessus la salopette ; `puff` 1 = gonflée, ~0,12 = écrasée au choc
    const coatG = S("g", { opacity: 0 }, body);
    const coatBox = S("rect", { rx: 150, fill: C.cold2 }, coatG);
    const coatHi = S("rect", { rx: 120, fill: C.cold, opacity: 0.55 }, coatG);
    const quilts = [-620, -540, -460, -380].map((y) => S("path", { stroke: C.night2, "stroke-width": 9, "stroke-linecap": "round", opacity: 0.5, fill: "none", "data-y": y }, coatG));
    const collar = S("ellipse", { cx: 0, cy: -700, ry: 52, fill: C.cold2 }, coatG);
    const zip = S("path", { d: "M0 -690 L0 -270", stroke: C.night2, "stroke-width": 8, opacity: 0.6 }, coatG);
    // bras : du haut des épaules (±150, -600) à la main (patte ardoise) ; le bras droit porte l'outil
    const arms = {};
    for (const side of ["L", "R"]) {
      const sx = side === "L" ? -1 : 1;
      const a = S("path", { stroke: fur, "stroke-width": 68, "stroke-linecap": "round", fill: "none" }, body);
      furEls.push(a);
      const sleeve = S("path", { stroke: C.cold2, "stroke-linecap": "round", fill: "none", opacity: 0 }, body);   // manche de doudoune
      const hand = S("circle", { r: 42, fill: dark }, body);
      arms[side] = { a, hand, sx, sleeve };
    }
    // ceinture de sécurité (`belt`, 1/11 ép. 23) : baudrier + sangle ventrale ; bouclée sur la doudoune, elle reste à la largeur
    // de la doudoune gonflée : quand la doudoune s'écrase, la sangle pend dans le vide (le jeu se voit)
    const beltG = S("g", { opacity: 0 }, body);
    const beltEls = [];
    for (const [w, c] of [[48, C.fog], [34, "#1A1D22"]]) for (let i = 0; i < 2; i++) beltEls.push(S("path", { stroke: c, "stroke-width": w, "stroke-linecap": "round", fill: "none" }, beltG));
    const receiver = S("rect", { width: 70, height: 96, rx: 14, fill: C.night, stroke: C.slate2, "stroke-width": 6 }, beltG);   // boîtier fixe côté siège (v3)
    const buckle = S("rect", { width: 60, height: 44, rx: 8, fill: C.cream2 }, beltG);
    const pinchG = S("g", { opacity: 0 }, beltG);                    // pli de sangle pincé + deux doigts (test du pincement)
    const pinchFold = S("path", { fill: C.orange, stroke: "#1A1D22", "stroke-width": 6 }, pinchG);
    const pinchF = [0, 1].map(() => S("ellipse", { rx: 40, ry: 24, fill: C.slate, stroke: C.night, "stroke-width": 6 }, pinchG));
    const clickG = S("g", { opacity: 0 }, beltG);                    // éclats du « clic » autour de la boucle
    const clickRays = [0, 1, 2, 3, 4, 5].map(() => S("path", { stroke: C.cream, "stroke-width": 12, "stroke-linecap": "round", fill: "none" }, clickG));
    // bouffée d'air qui sort de la doudoune quand elle s'écrase : nuages + traits de vitesse, de part et d'autre du buste
    const airG = S("g", { opacity: 0 }, body);
    const airPuffs = Array.from({ length: 8 }, () => S("circle", { fill: C.cream, opacity: 0.85 }, airG));
    const airLines = Array.from({ length: 6 }, () => S("path", { stroke: C.cream, "stroke-width": 10, "stroke-linecap": "round", fill: "none" }, airG));
    // bras DEVANT la ceinture (1/11 soir : le juge lisait la sangle qui passe sur le bras comme un défaut de calque)
    for (const side of ["L", "R"]) for (const el of [arms[side].sleeve, arms[side].a, arms[side].hand]) body.appendChild(el);
    body.appendChild(pinchG);   // le pincement se voit par-dessus la patte qui pince
    const prop = S("g", {}, body);                                   // outil dans la main droite (clé à molette ou téléphone)
    const wrench = S("g", { opacity: 0 }, prop);
    S("path", { d: "M0 0 L0 -250", stroke: cloth2, "stroke-width": 44, "stroke-linecap": "round", fill: "none" }, wrench);
    S("path", { d: "M-60 -250 A64 64 0 1 1 60 -250 L34 -230 L34 -300 L-34 -300 L-34 -230 Z", fill: cloth2 }, wrench);
    S("path", { d: "M-8 -30 L-8 -220", stroke: fur, "stroke-width": 8, opacity: 0.5 }, wrench);
    // bidon d'huile (pose `pour`, 2/11) : poignée dans la main, bec vers +x ; penché de 58°, le filet doré part du bec et
    // tombe droit (il ne tourne pas avec le bidon) sur `st.pourLen` unités locales (430 par défaut)
    const jugG = S("g", { opacity: 0 }, body);
    const jugTilt = S("g", {}, jugG);
    S("rect", { x: -30, y: -150, width: 230, height: 270, rx: 34, fill: C.cream }, jugTilt);
    S("rect", { x: -30, y: -40, width: 230, height: 110, fill: C.orange }, jugTilt);
    const jugTxt = S("text", { x: 85, y: 34, "text-anchor": "middle", fill: C.night, ...font(64, 900) }, jugTilt); jugTxt.textContent = "OIL";
    S("path", { d: "M10 -150 L10 -210 L120 -210 L120 -150", stroke: C.cream2, "stroke-width": 26, fill: "none", "stroke-linejoin": "round" }, jugTilt);
    S("rect", { x: 150, y: -230, width: 60, height: 90, rx: 10, fill: C.cream2 }, jugTilt);
    const jugStream = S("path", { d: "", stroke: "#E8B33A", "stroke-width": 30, "stroke-linecap": "round", fill: "none" }, jugG);
    const phone = S("g", { opacity: 0 }, prop);
    S("rect", { x: -70, y: -230, width: 140, height: 250, rx: 22, fill: C.night }, phone);
    S("rect", { x: -56, y: -206, width: 112, height: 196, rx: 10, fill: belly }, phone);
    S("path", { d: "M-30 -130 L30 -130 L30 -90 L-30 -90 Z M-30 -70 L30 -70 L30 -30 L-30 -30 Z", fill: C.slate2, opacity: 0.6 }, phone);
    // tête : oreilles (groupes : elles tombent quand il est mouillé ou dégonflé), crâne, masque, yeux, sourcils, museau, nez, bouche
    const head = S("g", {}, body);
    const ears = {};
    for (const sx of [-1, 1]) {
      const e = S("g", {}, head);
      furEls.push(S("path", { d: `M${sx * 40} -110 L${sx * 118} -225 L${sx * 150} -92 Z`, fill: fur }, e));
      S("path", { d: `M${sx * 66} -124 L${sx * 112} -192 L${sx * 128} -110 Z`, fill: dark }, e);
      ears[sx] = e;
    }
    furEls.push(S("circle", { r: 150, fill: fur }, head));
    S("path", { d: "M-148 -14 C-118 -72 -42 -74 0 -40 C42 -74 118 -72 148 -14 C150 44 104 76 62 66 C32 60 10 44 0 32 C-10 44 -32 60 -62 66 C-104 76 -150 44 -148 -14 Z", fill: dark }, head);
    const eyes = {};
    for (const side of ["L", "R"]) {
      const sx = side === "L" ? -1 : 1, g = S("g", {}, head);
      S("ellipse", { rx: 34, ry: 38, fill: belly }, g);
      const pupil = S("circle", { r: 15, fill: C.night }, g);
      const hi = S("circle", { r: 5, fill: belly }, g);
      const brow = S("path", { d: "M-34 -58 L34 -58", stroke: fur, "stroke-width": 12, "stroke-linecap": "round" }, head);
      furEls.push(brow);
      eyes[side] = { g, pupil, hi, brow, sx };
    }
    bellyEls.push(S("ellipse", { cx: 0, cy: 74, rx: 78, ry: 58, fill: belly }, head));
    S("circle", { cx: 0, cy: 54, r: 18, fill: C.night }, head);
    S("circle", { cx: -6, cy: 48, r: 5, fill: belly, opacity: 0.7 }, head);
    const mouths = {
      smile: S("path", { d: "M-32 96 Q0 126 32 96", stroke: C.night, "stroke-width": 9, "stroke-linecap": "round", fill: "none" }, head),
      grin: S("path", { d: "M-40 94 Q0 146 40 94 Z", fill: C.night }, head),
      o: S("ellipse", { cx: 0, cy: 108, rx: 15, ry: 20, fill: C.night }, head),
      flat: S("path", { d: "M-26 104 L26 104", stroke: C.night, "stroke-width": 9, "stroke-linecap": "round" }, head),
      frown: S("path", { d: "M-32 114 Q0 88 32 114", stroke: C.night, "stroke-width": 9, "stroke-linecap": "round", fill: "none" }, head),
      wavy: S("path", { d: "M-36 106 Q-27 92 -18 106 T0 106 T18 106 T36 106", stroke: C.night, "stroke-width": 9, "stroke-linecap": "round", fill: "none" }, head),
      teeth: S("g", {}, head),
    };
    S("rect", { x: -38, y: 90, width: 76, height: 30, rx: 9, fill: C.night }, mouths.teeth);
    S("rect", { x: -30, y: 98, width: 60, height: 12, rx: 3, fill: belly }, mouths.teeth);
    S("path", { d: "M-15 98 L-15 110 M0 98 L0 110 M15 98 L15 110", stroke: C.night, "stroke-width": 3 }, mouths.teeth);
    const sootHead = S("g", { opacity: 0 }, head);                   // suie sur le visage + poils roussis dressés
    for (const [cx, cy, r] of [[-62, -44, 46], [70, 18, 40], [-6, 96, 34], [96, -70, 26]]) S("circle", { cx, cy, r, fill: C.night, opacity: 0.55 }, sootHead);
    S("path", { d: "M-70 -136 L-96 -214 M-28 -148 L-34 -236 M22 -148 L36 -232 M66 -134 L96 -206", stroke: dark, "stroke-width": 9, "stroke-linecap": "round", fill: "none" }, sootHead);
    // effets (par-dessus le corps) : poussière aux pieds, étoiles autour de la tête, sueur, éclats, gerbe, bouffée, gouttes, toux
    const fx = S("g", {}, root);
    const fxr = HF.rng(41);
    const dust = Array.from({ length: 7 }, () => S("circle", { fill: C.cream, opacity: 0 }, fx));
    const STAR = "M0 -22 L6 -6 L22 0 L6 6 L0 22 L-6 6 L-22 0 L-6 -6 Z";
    const stars = Array.from({ length: 3 }, () => S("path", { d: STAR, fill: "#FFE9A8", opacity: 0 }, fx));
    const sweat = Array.from({ length: 5 }, () => S("path", { d: "M0 -16 C9 -5 11 4 7 11 C3 18 -3 18 -7 11 C-11 4 -9 -5 0 -16 Z", fill: C.cold, opacity: 0 }, fx));
    const sparkle = Array.from({ length: 5 }, () => S("path", { d: "M0 -30 L7 -7 L30 0 L7 7 L0 30 L-7 7 L-30 0 L-7 -7 Z", fill: belly, opacity: 0 }, fx));
    const splashDrops = Array.from({ length: 18 }, () => ({ el: S("circle", { opacity: 0 }, fx), oy: fxr() * 420 - 210, v: 0.8 + fxr() * 0.45, r: 9 + fxr() * 12 }));
    const splat = S("circle", { fill: "none", "stroke-width": 16, opacity: 0 }, fx);
    const burst = Array.from({ length: 11 }, () => ({ el: S("circle", { fill: "#1A1D22", opacity: 0 }, fx), a: fxr() * 6.28, d: 120 + fxr() * 220, r: 1 + fxr() * 0.8 }));
    const drips = Array.from({ length: 6 }, () => ({ el: S("ellipse", { rx: 10, ry: 26, opacity: 0 }, body), x: fxr() * 300 - 150, ph: fxr() }));
    const cough = Array.from({ length: 3 }, () => S("circle", { fill: "#1A1D22", opacity: 0 }, fx));
    // bulle (« ? », « ! » ou 1-2 mots) au-dessus de la tête, centrée, encre nuit sur crème ; `bubbleParent` permet de la
    // dessiner hors du rond du médaillon (elle dépasse du cercle)
    const bub = S("g", { opacity: 0 }, bubbleParent || root);
    const bubBox = S("rect", { x: -100, y: -1150, width: 200, height: 160, rx: 44, fill: belly }, bub);
    S("path", { d: "M-20 -1000 L50 -930 L60 -1000 Z", fill: belly }, bub);
    const bubTxt = S("text", { x: 0, y: -1032, "text-anchor": "middle", fill: C.night, ...font(104, 900) }, bub);
    const P = (a, b) => `M${a[0]} ${a[1]} L${b[0]} ${b[1]}`;
    const L2 = (a, b, u) => [lerp(a[0], b[0], u), lerp(a[1], b[1], u)];
    let lastTint = "";
    return {
      root,
      set(t, st, bubble) {
        const blink = ((t * 1000 + 700) % 3300) < 110 ? 0.08 : 1;                       // clignement toutes les 3,3 s
        const breath = 1 + 0.012 * Math.sin(t * 2.4);
        const h = st.hop && st.since < 0.55 ? -120 * Math.sin(Math.PI * clamp(st.since / 0.55)) : 0;   // petit saut à la pose
        const squash = (st.hop && st.since > 0.55 && st.since < 0.75 ? 1 - 0.08 * Math.sin(Math.PI * (st.since - 0.55) / 0.2) : 1) * (1 - 0.08 * Math.max(0, st.jolt));
        const dy = 300 * clamp(st.sit) + 270 * clamp(st.seat);                              // assis : le corps descend, les jambes se replient
        const trem = st.tremble ? 4 * Math.sin(t * 60) * st.tremble : 0;
        body.setAttribute("transform", `translate(${(st.push || 0) + trem + 10 * st.jolt} ${h + (st.hopY || 0) + dy}) rotate(${st.lean}) scale(1 ${breath * squash})`);
        shadow.setAttribute("cx", (st.push || 0) * 0.9); shadow.setAttribute("rx", 230 + 90 * st.sit + 40 * st.seat);
        tail.setAttribute("transform", `rotate(${4 * Math.sin(t * 1.7) - 30 * st.sit - 50 * st.seat} -110 -330)`);
        const shake = st.shake && st.since < 1.3 ? 14 * Math.sin(st.since * 21) * Math.exp(-st.since * 2.2) : 0;
        const nod = st.nod && st.since < 1.2 ? 26 * Math.abs(Math.sin(st.since * 9)) * Math.exp(-st.since * 2.4) : 0;
        head.setAttribute("transform", `translate(0 ${-760 + nod + 6 * Math.sin(t * 2.4) + 18 * st.cough}) rotate(${st.head + shake + 6 * st.jolt + 10 * st.cough})`);
        for (const sx of [-1, 1]) ears[sx].setAttribute("transform", `rotate(${sx * 38 * clamp(st.ear)} ${sx * 95} -100)`);
        const f = st.face || 1;
        for (const side of ["L", "R"]) {
          const lg = legs[side], sx = lg.sx, hip = [sx * 72, -340];
          let knee = L2([sx * 80, -205], [sx * 40 + f * 150, -330], st.sit), foot = L2([sx * 86, -70], [sx * 40 + f * 300, -372 + sx * 10], st.sit);
          knee = L2(knee, [sx * 40 + f * 200, -330], st.seat); foot = L2(foot, [sx * 40 + f * 230, -60 + sx * 10], st.seat);
          knee = L2(knee, [sx * 40 + f * 120, -480], st.kick); foot = L2(foot, [sx * 40 + f * 280, -600 + sx * 30], st.kick);
          lg.p.setAttribute("d", `M${hip[0]} ${hip[1]} L${knee[0]} ${knee[1]} L${foot[0]} ${foot[1]}`);
          lg.boot.setAttribute("x", foot[0] - 75 + sx * 10); lg.boot.setAttribute("y", foot[1] - 4);
          const ar = arms[side], hx = st["arm" + side][0], hy = st["arm" + side][1];
          ar.a.setAttribute("d", P([ar.sx * 150, -600], [hx, hy]));
          ar.hand.setAttribute("cx", hx); ar.hand.setAttribute("cy", hy);
          const e = eyes[side], open = clamp(st.eye * blink * (st.wink && ((side === "R") !== !!st.mirror) ? 0.08 : 1), 0.06, 1.6);
          e.g.setAttribute("transform", `translate(${e.sx * 58} 0) scale(${Math.min(1.25, Math.max(1, st.eye))} ${open})`);
          e.pupil.setAttribute("cx", st.pupil[0]); e.pupil.setAttribute("cy", st.pupil[1]); e.pupil.setAttribute("r", 15 * (st.pupilS ?? 1));
          e.hi.setAttribute("cx", st.pupil[0] - 5); e.hi.setAttribute("cy", st.pupil[1] - 6);
          e.brow.setAttribute("transform", `translate(${e.sx * 58} ${-6 * Math.abs(st["brow" + side]) / 10}) rotate(${e.sx * -st["brow" + side]})`);
        }
        // doudoune et ceinture
        const pf = st.puff ?? 1, cw = 178 + 100 * pf;
        coatG.setAttribute("opacity", st.coatOn || 0);
        if (st.coatOn) {
          coatBox.setAttribute("x", -cw); coatBox.setAttribute("width", 2 * cw); coatBox.setAttribute("y", -700 - 30 * pf); coatBox.setAttribute("height", 450 + 50 * pf);
          coatHi.setAttribute("x", -cw + 30); coatHi.setAttribute("width", cw); coatHi.setAttribute("y", -680 - 30 * pf); coatHi.setAttribute("height", 200 + 40 * pf);
          collar.setAttribute("rx", 120 + 60 * pf);
          quilts.forEach((q) => { const y = +q.getAttribute("data-y"); q.setAttribute("d", `M${-cw + 30} ${y} Q0 ${y + 26 * pf} ${cw - 30} ${y}`); q.setAttribute("opacity", 0.15 + 0.4 * pf); });
        }
        for (const side of ["L", "R"]) { const ar = arms[side]; ar.sleeve.setAttribute("opacity", st.coatOn || 0);
          if (st.coatOn) { const hx = st["arm" + side][0], hy = st["arm" + side][1], sx0 = ar.sx * 150, sy0 = -600;
            ar.sleeve.setAttribute("d", P([sx0, sy0], [lerp(sx0, hx, 0.82), lerp(sy0, hy, 0.82)])); ar.sleeve.setAttribute("stroke-width", 72 + 70 * pf); } }
        beltG.setAttribute("opacity", st.beltOn || 0);
        if (st.beltOn) {
          const bw = st.beltW || 200, sl = st.slack || 0;
          const sh0 = [-bw + 30, -700], hipR = [bw, -330], lapL = [-bw, -330];
          const dia = `M${sh0[0]} ${sh0[1]} Q${(sh0[0] + hipR[0]) / 2 + 120 * sl} ${(sh0[1] + hipR[1]) / 2 + 260 * sl} ${hipR[0]} ${hipR[1]}`;
          const lap = `M${lapL[0]} ${lapL[1]} Q0 ${-330 + 230 * sl} ${hipR[0]} ${hipR[1]}`;
          beltEls.forEach((el, i) => el.setAttribute("d", i % 2 ? lap : dia));
          const inkB = mix("#1A1D22", C.orange, clamp(sl * 1.6));   // la sangle lâche vire à l'orange : c'est le danger (une seule chose orange)
          beltEls[2].setAttribute("stroke", inkB); beltEls[3].setAttribute("stroke", inkB);
          const bi = st.buckleIn ?? 1, bx = hipR[0] + 90 * (1 - bi), by = hipR[1] - 60 * (1 - bi);
          const cp = st.click ?? -1, bs = cp >= 0 ? 1 + 0.55 * Math.sin(Math.PI * Math.min(1, cp * 2)) : 1;
          receiver.setAttribute("x", hipR[0] - 20); receiver.setAttribute("y", hipR[1] - 10);
          buckle.setAttribute("x", bx - 30 * bs); buckle.setAttribute("y", by - 22 * bs);
          buckle.setAttribute("width", 60 * bs); buckle.setAttribute("height", 44 * bs);
          clickG.setAttribute("opacity", cp >= 0 ? 1 - cp : 0);
          if (cp >= 0) clickRays.forEach((r, i) => { const a = (i / 6) * 2 * Math.PI + 0.3, r0 = 50 + 40 * cp, r1 = r0 + 46;
            r.setAttribute("d", `M${bx + r0 * Math.cos(a)} ${by + r0 * Math.sin(a)} L${bx + r1 * Math.cos(a)} ${by + r1 * Math.sin(a)}`); });
        }
        pinchG.setAttribute("opacity", st.pinchK ? clamp(st.pinchK * 1.5) : 0);
        if (st.pinchK) {
          const [px, py] = st.pinchP, th = st.pinchT, nx = Math.sin(th), ny = -Math.cos(th), tx = Math.cos(th), ty = Math.sin(th);
          const f = st.pinchFold || 0, L = 180 * f, gap = 30 + 16 * (1 - f);
          pinchFold.setAttribute("d", f > 0.02 ? `M${px - tx * 30} ${py - ty * 30} C${px - tx * 60 + nx * L} ${py - ty * 60 + ny * L} ${px + tx * 60 + nx * L} ${py + ty * 60 + ny * L} ${px + tx * 30} ${py + ty * 30} Z` : "");
          pinchF.forEach((e, i) => { const sd = i ? 1 : -1, cx = px + tx * sd * gap + nx * (20 + 40 * f), cy = py + ty * sd * gap + ny * (20 + 40 * f);
            e.setAttribute("cx", cx); e.setAttribute("cy", cy); e.setAttribute("transform", `rotate(${(th * 180) / Math.PI + 90} ${cx} ${cy})`); });
        }
        const ap = st.airOut ?? -1;
        airG.setAttribute("opacity", ap >= 0 ? 1 - ap * ap : 0);
        if (ap >= 0) {
          airPuffs.forEach((c, i) => { const sx = i % 2 ? 1 : -1, k = 0.7 + (i >> 1) * 0.18, y = -640 + (i >> 1) * 95;
            c.setAttribute("cx", sx * (230 + 330 * ap * k)); c.setAttribute("cy", y - 40 * ap * k); c.setAttribute("r", 34 + 70 * ap * k); });
          airLines.forEach((l, i) => { const sx = i % 2 ? 1 : -1, y = -610 + (i >> 1) * 120, x0 = sx * (300 + 260 * ap);
            l.setAttribute("d", `M${x0} ${y} L${x0 + sx * 150} ${y - 10}`); });
        }
        const handR = st.mirror ? st.armL : st.armR;                                       // la main qui tient l'outil
        prop.setAttribute("transform", `translate(${handR[0]} ${handR[1]}) rotate(${st.mirror ? -30 : 30})`);   // l'outil penche vers la tête
        wrench.setAttribute("opacity", st.prop === "wrench" ? 1 : 0);
        phone.setAttribute("opacity", st.prop === "phone" ? 1 : 0);
        jugG.setAttribute("opacity", st.prop === "jug" ? 1 : 0);
        if (st.prop === "jug") {
          const sg = st.mirror ? -1 : 1, a = (58 * Math.PI) / 180 * sg;
          jugTilt.setAttribute("transform", `translate(${handR[0]} ${handR[1]}) scale(${sg} 1) rotate(58)`);
          const bx = 180, by = -230;                                                // bec, repère du bidon
          const ex = handR[0] + sg * (bx * Math.cos(Math.abs(a)) - by * Math.sin(Math.abs(a))), ey = handR[1] + bx * Math.sin(Math.abs(a)) + by * Math.cos(Math.abs(a));
          const L = st.pourLen ?? 430, wob = Math.sin(st.t * 19) * 6;
          jugStream.setAttribute("d", `M${ex} ${ey} Q${ex + sg * 40 + wob} ${ey + L * 0.35} ${ex + sg * 50} ${ey + L}`);
        }
        for (const k in mouths) mouths[k].setAttribute("opacity", k === st.mouth ? 1 : 0);
        // suie et fourrure mouillée : recolorer seulement quand ça change
        const tint = `${st.soot.toFixed(2)}|${st.wet.toFixed(2)}`;
        if (tint !== lastTint) {
          lastTint = tint;
          const f1 = mix(mix(fur, "#3A3C40", 0.6 * st.soot), C.mist, 0.4 * st.wet), b1 = mix(mix(belly, "#5A5C60", 0.5 * st.soot), C.fog, 0.35 * st.wet);
          for (const el of furEls) el.setAttribute(el.tagName === "path" && el.getAttribute("fill") === "none" ? "stroke" : "fill", f1);
          for (const el of bellyEls) el.setAttribute("fill", b1);
          sootHead.setAttribute("opacity", st.soot); sootBody.setAttribute("opacity", st.soot);
        }
        // effets
        dust.forEach((d, i) => { const p = st.dust, on = p >= 0 && p <= 1; d.setAttribute("opacity", on ? 0.85 * (1 - p) : 0);
          if (on) { const sx = i % 2 ? 1 : -1, k = 0.6 + (i / 7) * 0.8; d.setAttribute("cx", sx * (50 + 240 * p * k)); d.setAttribute("cy", -10 - 90 * p * (1 - p) * k - 20 * (i % 3)); d.setAttribute("r", 14 + 44 * p * k); } });
        stars.forEach((s, i) => { s.setAttribute("opacity", clamp(st.stars)); if (st.stars > 0) { const a = t * 4.2 + i * 2.094;
          s.setAttribute("transform", `translate(${(st.push || 0) + 200 * Math.cos(a)} ${-1050 + dy + 60 * Math.sin(a)}) scale(${0.8 + 0.3 * Math.sin(a * 2)})`); } });
        sweat.forEach((d, i) => { if (!st.sweat) { d.setAttribute("opacity", 0); return; } const sx = i % 2 ? 1 : -1, p = ((t * 1.7 + i * 0.21) % 1);
          d.setAttribute("opacity", st.sweat * (1 - p)); d.setAttribute("transform", `translate(${(st.push || 0) + sx * (140 + 150 * p)} ${-760 + dy - 60 - 160 * p + 300 * p * p}) scale(${(1.2 - 0.4 * p) * (st.sweatS || 1)})`); });
        sparkle.forEach((s, i) => { s.setAttribute("opacity", clamp(st.sparkle) * (0.6 + 0.4 * Math.sin(t * 9 + i * 1.3))); if (st.sparkle > 0) { const a = i * 1.257 + 0.4;
          s.setAttribute("transform", `translate(${(st.push || 0) + 270 * Math.cos(a)} ${-760 + dy - 60 + 180 * Math.sin(a)}) scale(${1.0 + 0.8 * clamp(st.sparkle) * (0.7 + 0.3 * Math.sin(t * 7 + i))})`); } });
        const liq = LIQUIDS[st.liquid] || C.cold, ds = st.side || 1;
        splashDrops.forEach((d) => { const p = st.splash >= 0 ? st.splash * d.v : -1, on = p >= 0 && p <= 1; d.el.setAttribute("opacity", on ? 0.9 * (1 - p * 0.6) : 0);
          if (on) { d.el.setAttribute("fill", liq); d.el.setAttribute("cx", ds * (560 - 760 * p)); d.el.setAttribute("cy", -700 + d.oy - 180 * p + 420 * p * p + dy); d.el.setAttribute("r", d.r); } });
        { const p = st.splash >= 0 ? (st.splash - 0.35) / 0.65 : -1, on = p >= 0 && p <= 1; splat.setAttribute("opacity", on ? 0.5 * (1 - p) : 0);
          if (on) { splat.setAttribute("stroke", liq); splat.setAttribute("cx", (st.push || 0)); splat.setAttribute("cy", -600 + dy); splat.setAttribute("r", 120 + 320 * p); } }
        burst.forEach((b) => { const p = st.burst, on = p >= 0 && p <= 1; b.el.setAttribute("opacity", on ? 0.8 * (1 - p) : 0);
          if (on) { b.el.setAttribute("cx", Math.cos(b.a) * b.d * p); b.el.setAttribute("cy", -760 + dy + Math.sin(b.a) * b.d * p - 160 * p); b.el.setAttribute("r", (20 + 80 * p) * b.r); } });
        drips.forEach((d) => { if (!st.drip) { d.el.setAttribute("opacity", 0); return; } const p = ((t * 0.9 + d.ph) % 1);
          d.el.setAttribute("fill", liq); d.el.setAttribute("opacity", 0.8 * st.wet * (1 - p)); d.el.setAttribute("cx", d.x); d.el.setAttribute("cy", -720 + 640 * p); });
        cough.forEach((c, i) => { const k = st.cough; c.setAttribute("opacity", k > 0 ? 0.6 * (1 - k) : 0);
          if (k > 0) { c.setAttribute("cx", f * (60 + 150 * k + 30 * i)); c.setAttribute("cy", -660 + dy - 40 * k + 20 * i); c.setAttribute("r", 12 + 26 * k); } });
        let bo = 0;
        if (bubble) {
          const w = Math.max(200, 60 + 58 * bubble.text.length);
          bubBox.setAttribute("width", w); bubBox.setAttribute("x", -w / 2); bubTxt.textContent = bubble.text;
          bubTxt.setAttribute("font-size", bubble.text.length > 2 ? 64 : 104);
          bo = prog(t, bubble.at, 0.3, ease.back) * (bubble.out != null ? 1 - prog(t, bubble.out, 0.2, ease.in) : 1);
          bub.setAttribute("transform", `translate(${st.push || 0} ${-1000 + dy}) scale(${bo}) translate(0 1000)`);
        }
        bub.setAttribute("opacity", bo > 0.02 ? 1 : 0);
      },
    };
  }
  const bubbleAt = (list, t) => (list || []).find((b) => t >= b.at && (b.out == null || t < b.out + 0.2));
  // scène plein cadre : le personnage debout au centre (pieds (540, 1420) : tout le corps dans la zone sûre à s 1), sol, regard caméra ; `poses`, `actions`, `bubble`,
  // `x`, `y`, `s`, `sit`, `seat`, `dir`. Sur `paper`, un rond nuit derrière lui (sinon la fourrure crème se perd dans le papier).
  function personnage(g, sh) {
    backdrop(g, sh);
    const x = sh.x ?? 540, y = sh.y ?? 1420, s = sh.s ?? 1;
    if (sh.paper) S("circle", { cx: x, cy: y - 560 * s, r: 640 * s, fill: C.night2 }, g);
    else S("rect", { x: -400, y, width: 1880, height: 1100, fill: sh.day ? DAY.walk : C.slate }, g);
    const who = persoDraw(g);
    who.root.setAttribute("transform", `translate(${x} ${y}) scale(${s})`);
    return (t) => who.set(t, stateAt(sh, t), bubbleAt(sh.bubble, t));
  }
  // `perso` sur n'importe quel plan : `{at, out, poses, actions, bubble, x, y, s, badge, in_scene, sit, seat, dir}` ;
  // médaillon (défaut en bas à gauche (200, 1150), rayon 170 : hors bande droite, au-dessus des sous-titres, sous
  // l'indicateur) ; `badge: false` = posé en coordonnées écran ; `in_scene: true` (1/11 soir) = dessiné DANS la scène,
  // en coordonnées de scène (pieds en (x, y) sur le sol du décor, `s` à l'échelle du décor) : la caméra le cadre et le zoome
  // comme le reste, `flip` le retourne avec le décor. Repères par scène : SCENES.md §4.
  function persoOverlay(g, sh, inScene) {
    const o = sh.perso, badge = !inScene && o.badge !== false, R = 170;
    const wide = HF.W > HF.H;   // 16:9 : médaillon en bas à gauche du cadre paysage (230, 820), hors zone sûre des titres
    const x = o.x ?? (inScene ? 540 : wide ? 230 : 200), y = o.y ?? (inScene ? 1420 : wide ? 820 : 1150), s = o.s ?? (inScene ? 0.5 : 0.34);
    const lay = S("g", {}, g);
    const pop = S("g", {}, lay);
    if (badge) {
      S("circle", { cx: x, cy: y + 10, r: R, fill: "#000", opacity: 0.25 }, pop);
      S("circle", { cx: x, cy: y, r: R, fill: C.night2 }, pop);
      const defs = S("defs", {}, pop), id = "f2clip" + (++gid), cp = S("clipPath", { id }, defs);
      S("circle", { cx: x, cy: y, r: R - 4 }, cp);
      const inner = S("g", { "clip-path": `url(#${id})` }, pop);
      const bubG = S("g", { transform: `translate(${x} ${y + 230}) scale(${s})` }, pop);   // la bulle dépasse du rond
      var who = persoDraw(inner, bubG);
      who.root.setAttribute("transform", `translate(${x} ${y + 230}) scale(${s})`);   // tête au centre du rond, genoux coupés
      S("circle", { cx: x, cy: y, r: R - 3, fill: "none", stroke: C.cream2, "stroke-width": 6, opacity: 0.45 }, pop);
    } else {
      var who = persoDraw(pop);
      who.root.setAttribute("transform", `translate(${x} ${y}) scale(${s})`);
    }
    const t0 = o.at ?? sh.at, cy = badge ? y : y - 400 * s;
    return (t) => {
      const k = prog(t, t0, 0.4, ease.back) * (o.out != null ? 1 - prog(t, o.out, 0.25, ease.in) : 1);
      lay.setAttribute("display", k > 0.01 ? "inline" : "none");
      pop.setAttribute("transform", `translate(${x} ${cy}) scale(${k}) translate(${-x} ${-cy})`);
      who.set(t, stateAt(o, t), bubbleAt(o.bubble, t));
    };
  }

  // écran partagé (1/11, ép. 23 v3) : deux personnages assis côte à côte, une seule variable change (`left`, `right` :
  // {coat, belt, poses, actions, label, ink}) ; dossier de siège derrière chacun, séparation crème, étiquettes en haut
  // (y 380, sous la bande haute) ; `crash_at` = secousse commune des deux moitiés
  function split(g, sh) {
    backdrop(g, sh);
    S("rect", { x: -400, y: 1360, width: 1880, height: 900, fill: sh.day ? DAY.walk : C.slate }, g);
    const halves = [["left", 270], ["right", 790]].map(([k, x]) => {
      const o = sh[k] || {}, hg = S("g", {}, g);
      S("rect", { x: x - 190, y: 640, width: 380, height: 560, rx: 70, fill: C.slate2 }, hg);           // dossier
      S("rect", { x: x - 160, y: 560, width: 320, height: 110, rx: 40, fill: C.slate2 }, hg);           // appui-tête
      S("rect", { x: x - 230, y: 1150, width: 460, height: 120, rx: 50, fill: C.slate }, hg);           // assise
      const who = persoDraw(hg);
      who.root.setAttribute("transform", `translate(${x} ${o.y ?? 1260}) scale(${o.s ?? 0.62})`);
      const lab = S("text", { x, y: 530, "text-anchor": "middle", fill: o.ink === "orange" ? C.orange : C.cream, ...font(64, 900) }, g);
      lab.textContent = o.label || "";
      return { o: Object.assign({ seat: true, dir: "right" }, o), who, hg, x };
    });
    S("path", { d: "M540 420 L540 1500", stroke: C.cream, "stroke-width": 10, opacity: 0.85 }, g);
    return (t) => {
      const j = sh.crash_at != null && t >= sh.crash_at && t < sh.crash_at + 0.5 ? Math.sin((t - sh.crash_at) * 60) * 14 * (1 - (t - sh.crash_at) / 0.5) : 0;
      for (const h of halves) { h.hg.setAttribute("transform", `translate(${j} 0)`); h.who.set(t, stateAt(h.o, t), bubbleAt(h.o.bubble, t)); }
    };
  }

  // ---------------------------------------------------------------- voiture en coupe dans le désert (3/11, ép. 28 « chauffage dans le désert »)
  // Une seule voiture de profil, grande, ouverte comme une maison de poupée : habitacle (siège libre pour `perso` in_scene
  // seat, x 425 y 1300 s 0.3), tableau de bord avec le radiateur de chauffage, compartiment moteur à droite. La chaleur se
  // VOIT passer : moteur (couleur `temp` 0-2) → durites (tirets orange, `flow_at`) → radiateur de chauffage (vire à
  // l'orange) → bouches (vagues orange vers le siège, `blow` keys 0-1, défaut = radiateur chaud). `dial` keys 0 (bleu) → 1
  // (rouge) : bouton de température ; `ac_on` + `ac_off_at` : voyant A/C allumé puis éteint ; `gauge` (défaut vrai) :
  // thermomètre au-dessus du moteur ; vapeur auto quand temp > 1,5 (ou `steam` keys). Mouvement : `speed` (px/s, 300),
  // `stop_at` + `dec` (freinage jusqu'à l'arrêt), `moving: false` = arrêtée ; `engine_off_at` : moteur coupé (pistons,
  // vibration et circulation s'arrêtent, la chaleur du moteur reste). Décor `decor` (défaut desert). Repères pour la
  // caméra : tableau de bord (690, 1250), radiateur de chauffage (715, 1225), moteur (895, 1270), tête du perso assis
  // ≈ (440, 1110), voiture entière (550, 1180) s 0.95. Sol devant la voiture (perso debout) : y 1560.
  function heater(g, sh) {
    const defs = S("defs", {}, g);
    const d0 = DECORS[sh.decor] || DECORS.desert;
    const dec = drawDecor(g, defs, d0, sh.seed || 5);
    // sol : bas-côté, route, sable
    const ground = S("g", {}, g);
    S("rect", { x: -900, y: 1236, width: 2880, height: 70, fill: d0.verge }, ground);
    S("rect", { x: -900, y: 1300, width: 2880, height: 300, fill: d0.road }, ground);
    const dashes = S("g", {}, ground);
    for (let i = -6; i < 30; i++) S("rect", { x: i * 180, y: 1540, width: 96, height: 12, rx: 6, fill: C.cream, opacity: 0.5 }, dashes);
    S("rect", { x: -900, y: 1600, width: 2880, height: 1400, fill: d0.hill || d0.verge }, ground);
    S("ellipse", { cx: 550, cy: 1462, rx: 500, ry: 22, fill: "#000", opacity: 0.3 }, ground);
    const carG = S("g", {}, g);
    const body = S("g", {}, carG);
    const OUT = "M60 1390 L60 1205 C60 1184 74 1172 96 1168 L300 966 C306 960 312 958 322 958 L628 958 C638 958 646 962 652 970 " +
      "L782 1158 L990 1186 C1022 1192 1040 1212 1040 1242 L1040 1362 C1040 1380 1030 1390 1010 1390 L930 1390 A80 80 0 0 0 770 1390 " +
      "L350 1390 A80 80 0 0 0 190 1390 Z";
    const CAB_UP = "M116 1172 L312 978 L624 978 L758 1170 Z", CAB_LOW = "M116 1172 L758 1170 L758 1350 L116 1350 Z";
    S("path", { d: `${OUT} ${CAB_UP}`, fill: C.cream, "fill-rule": "evenodd" }, body);   // carrosserie percée à la vitre : on voit le désert
    S("path", { d: "M60 1300 L1040 1310 L1040 1362 C1040 1380 1030 1390 1010 1390 L930 1390 A80 80 0 0 0 770 1390 L350 1390 A80 80 0 0 0 190 1390 L60 1390 Z", fill: C.cream2 }, body);
    // habitacle ouvert : vitres (verre clair) au-dessus de la ceinture, intérieur sombre en dessous
    S("path", { d: CAB_UP, fill: C.glass, opacity: 0.22 }, body);
    S("path", { d: CAB_LOW, fill: C.slate }, body);
    S("path", { d: `${CAB_UP} ${CAB_LOW}`, fill: "none", stroke: C.night, "stroke-width": 5, "stroke-dasharray": "16 10", opacity: 0.55 }, body);
    // siège (dossier incliné, assise, appui-tête)
    S("path", { d: "M330 1330 L300 1080 C298 1062 312 1050 330 1050 L352 1050 C368 1050 378 1062 380 1078 L398 1300 Z", fill: C.slate2 }, body);
    S("rect", { x: 300, y: 1000, width: 64, height: 56, rx: 22, fill: C.slate2 }, body);
    S("rect", { x: 330, y: 1296, width: 190, height: 44, rx: 18, fill: C.slate2 }, body);
    // volant + colonne
    S("path", { d: "M676 1196 L604 1132", stroke: C.night2, "stroke-width": 16, "stroke-linecap": "round" }, body);
    S("ellipse", { cx: 598, cy: 1126, rx: 14, ry: 62, fill: "none", stroke: C.night2, "stroke-width": 14, transform: "rotate(-24 598 1126)" }, body);
    // tableau de bord : bloc sombre contre la cloison, radiateur de chauffage visible en coupe, bouche d'air vers le siège
    S("path", { d: "M636 1150 L760 1150 L760 1350 L700 1350 C688 1280 660 1210 636 1150 Z", fill: C.night2 }, body);
    const core = S("g", {}, body);
    const coreBox = S("rect", { x: 680, y: 1196, width: 66, height: 58, rx: 8, fill: C.slate2 }, core);
    for (let k = 0; k < 6; k++) S("rect", { x: 688 + k * 9.5, y: 1202, width: 4, height: 46, rx: 2, fill: C.night, opacity: 0.45 }, core);
    const vent = S("rect", { x: 630, y: 1150, width: 30, height: 14, rx: 6, fill: C.night }, body);
    // console centrale devant le siège : molette de chauffage (565, 1212) à portée de patte (pose `reach`), arc bleu → rouge
    // avec un repère lumineux qui le parcourt, touche A/C et son voyant (590, 1262)
    S("path", { d: "M532 1180 L604 1180 L612 1350 L524 1350 Z", fill: C.night2 }, body);
    S("path", { d: "M541 1226 A28 28 0 1 1 589 1226", fill: "none", stroke: grad(defs, [[0, C.cold], [1, C.orange]], 1, 0), "stroke-width": 8, "stroke-linecap": "round" }, body);
    const dialG = S("g", {}, body);
    S("circle", { cx: 565, cy: 1212, r: 15, fill: C.cream }, dialG);
    S("rect", { x: 563, y: 1198, width: 4, height: 13, rx: 2, fill: C.night }, dialG);
    const dialDot = S("circle", { r: 7, fill: "#fff" }, body);
    S("rect", { x: 576, y: 1270, width: 28, height: 18, rx: 5, fill: C.mist }, body);
    const acLed = S("circle", { cx: 590, cy: 1258, r: 6, fill: C.mist }, body);
    const acTxt = S("text", { x: 590, y: 1284, "text-anchor": "middle", fill: C.night, ...font(11, 900) }, body); acTxt.textContent = "A/C";
    // flaque de sueur (`puddle_at`, `puddle_x`, `puddle_y`) : s'étale sous le personnage
    const puddle = S("ellipse", { cx: sh.puddle_x ?? 330, cy: sh.puddle_y ?? 1604, rx: 0, ry: 0, fill: C.cold, opacity: 0.75 }, g);
    // compartiment moteur en coupe, cloison, radiateur avant
    S("path", { d: "M778 1172 L990 1198 C1018 1204 1030 1218 1030 1242 L1030 1350 L778 1350 Z", fill: C.night2 }, body);
    S("path", { d: "M778 1172 L990 1198 C1018 1204 1030 1218 1030 1242 L1030 1350", fill: "none", stroke: C.night, "stroke-width": 5, "stroke-dasharray": "16 10", opacity: 0.55 }, body);
    S("rect", { x: 760, y: 1150, width: 18, height: 200, fill: C.slate2 }, body);   // cloison (tablier)
    S("rect", { x: 1006, y: 1224, width: 16, height: 112, rx: 4, fill: C.slate2 }, body);
    for (let k = 0; k < 7; k++) S("rect", { x: 1006, y: 1232 + k * 15, width: 16, height: 4, fill: C.night, opacity: 0.5 }, body);
    const engG = S("g", {}, body);
    const block = S("rect", { x: 822, y: 1222, width: 150, height: 108, rx: 14, fill: C.cream2 }, engG);
    S("rect", { x: 822, y: 1300, width: 150, height: 30, rx: 12, fill: "#000", opacity: 0.18 }, engG);
    const pistons = [0, 1, 2, 3].map((k) => S("rect", { x: 834 + k * 34, y: 1206, width: 24, height: 26, rx: 5, fill: C.slate2 }, engG));
    // durites moteur ↔ radiateur de chauffage (aller en haut, retour en bas) : fond sombre + tirets qui circulent
    const HOSES = ["M822 1244 C790 1244 786 1208 746 1208", "M746 1244 C786 1244 790 1300 822 1300"];
    for (const d of HOSES) S("path", { d, fill: "none", stroke: C.slate2, "stroke-width": 16, "stroke-linecap": "round" }, body);
    const flows = HOSES.map((d, k) => S("path", { d, fill: "none", stroke: k ? "#FFB27A" : C.orange, "stroke-width": 8, "stroke-linecap": "round", "stroke-dasharray": "14 16", opacity: 0 }, body));
    // vagues de chaleur : du moteur vers le haut, de la bouche vers le siège
    const engWaves = [0, 1, 2].map(() => S("path", { fill: "none", stroke: C.orange, "stroke-width": 7, "stroke-linecap": "round" }, body));
    const ventWaves = [0, 1, 2].map(() => S("path", { fill: "none", stroke: C.orange, "stroke-width": 9, "stroke-linecap": "round" }, carG));
    // vapeur : bouffées qui montent droit du compartiment moteur (sans recouvrir l'habitacle)
    const puffs = Array.from({ length: 9 }, (_, i) => S("circle", { r: 0, fill: C.cream }, carG));
    // roues
    const wheels = [270, 850].map((cx) => {
      const w = S("g", {}, carG);
      S("circle", { cx, cy: 1390, r: 70, fill: "#121A28" }, w);
      S("circle", { cx, cy: 1390, r: 42, fill: C.mist }, w);
      const spokes = S("g", {}, w);
      for (let k = 0; k < 5; k++) S("rect", { x: cx - 6, y: 1354, width: 12, height: 34, rx: 5, fill: C.slate, transform: `rotate(${k * 72} ${cx} 1390)` }, spokes);
      S("circle", { cx, cy: 1390, r: 11, fill: C.cream2 }, w);
      return { spokes, cx };
    });
    // thermomètre au-dessus du moteur
    const gauge = S("g", { opacity: sh.gauge === false ? 0 : 1 }, carG);
    S("rect", { x: 878, y: 1010, width: 36, height: 130, rx: 18, fill: C.cream, stroke: C.night, "stroke-width": 6 }, gauge);
    S("circle", { cx: 896, cy: 1150, r: 30, fill: C.cream, stroke: C.night, "stroke-width": 6 }, gauge);
    const gBulb = S("circle", { cx: 896, cy: 1150, r: 20, fill: C.cold }, gauge);
    const gFill = S("rect", { x: 888, y: 1030, width: 16, height: 110, rx: 8, fill: C.cold }, gauge);
    for (let k = 0; k < 4; k++) S("rect", { x: 914, y: 1036 + k * 26, width: 14, height: 5, rx: 2, fill: C.night }, gauge);
    const lab = S("text", { x: 540, y: 380, "text-anchor": "middle", fill: C.cream, ...font(64, 900), "letter-spacing": 3, opacity: 0 }, g); lab.textContent = sh.label || "";
    const t0 = sh.at;
    const tempCol = (T) => (T <= 1 ? mix(C.cold, C.cream2, T) : mix(C.cream2, C.orange, T - 1));
    return (t) => {
      const T = kf(sh.temp, t, "v", 1.6);
      const off = sh.engine_off_at != null ? prog(t, sh.engine_off_at, 0.5) : 0, run = 1 - off;
      const flow = (sh.flow_at != null ? prog(t, sh.flow_at, 0.5) : 0) * run;
      const coreHot = sh.flow_at != null ? prog(t, sh.flow_at + 0.1, 0.7) : 0;
      const blow = sh.blow ? kf(sh.blow, t, "v", 0) : coreHot * run;
      const dist = sh.moving === false ? 0 : travel(t - t0, { speed: sh.speed ?? 300, brake_at: sh.stop_at != null ? sh.stop_at - t0 : null, dec: sh.dec || 260 });
      dec.tick(t, dist);
      dashes.setAttribute("transform", `translate(${-(dist % 180)} 0)`);
      const moving = sh.moving === false ? 0 : sh.stop_at != null && t > sh.stop_at + (sh.speed ?? 300) / (sh.dec || 260) ? 0 : 1;
      const vib = run * (Math.sin(t * 90) * 1.5 + (moving ? Math.sin(t * 13) * 2 : 0));
      body.setAttribute("transform", `translate(0 ${vib})`);
      for (const w of wheels) w.spokes.setAttribute("transform", `rotate(${(dist / 70) * 57.3} ${w.cx} 1390)`);
      block.setAttribute("fill", tempCol(T));
      pistons.forEach((p, k) => p.setAttribute("y", 1202 + Math.sin(t * 28 + k * 1.6) * 7 * run));
      flows.forEach((f, k) => { f.setAttribute("opacity", flow); f.setAttribute("stroke-dashoffset", -t * 140); });
      coreBox.setAttribute("fill", mix(C.slate2, C.orange, coreHot * clamp(T - 0.8)));
      const dial = kf(sh.dial, t, "v", 1);
      dialG.setAttribute("transform", `rotate(${-120 + 240 * dial} 565 1212)`);
      const th = (210 - 240 * dial) * Math.PI / 180;   // repère sur l'arc : bleu (bas gauche) → rouge (bas droite) par le haut
      dialDot.setAttribute("cx", 565 + 28 * Math.cos(th)); dialDot.setAttribute("cy", 1212 - 28 * Math.sin(th));
      dialDot.setAttribute("fill", mix(C.cold, C.orange, dial));
      const pu = sh.puddle_at != null ? prog(t, sh.puddle_at, 2.5, ease.out) : 0;
      puddle.setAttribute("rx", 150 * pu); puddle.setAttribute("ry", 22 * pu);
      const ac = sh.ac_on ? 1 - (sh.ac_off_at != null ? prog(t, sh.ac_off_at, 0.15) : 0) : 0;
      acLed.setAttribute("fill", mix(C.mist, "#7CF2A0", ac));
      const heat = clamp((T - 1.3) / 0.7);
      engWaves.forEach((w, k) => {
        const x = 850 + k * 40, ph = (t * 1.5 + k * 0.33) % 1;
        let d = `M${x} ${1196 - ph * 60}`;
        for (let j = 1; j <= 5; j++) d += ` L${x + Math.sin(j * 1.4 + t * 6 + k) * 7} ${1196 - ph * 60 - j * 12}`;
        w.setAttribute("d", d); w.setAttribute("opacity", heat * (1 - ph) * 0.9 * (sh.gauge === false ? 1 : 0.6));
      });
      ventWaves.forEach((w, k) => {   // de la bouche (630, 1158) vers le visage du siège (≈ 470, 1110)
        const ph = (t * 1.3 + k * 0.33) % 1, x0 = 628 - ph * 150, y0 = 1150 - k * 22 - ph * 30;
        let d = `M${x0} ${y0}`;
        for (let j = 1; j <= 5; j++) d += ` L${x0 - j * 16} ${y0 + Math.sin(j * 1.5 + t * 7 + k) * 8}`;
        w.setAttribute("d", d); w.setAttribute("opacity", blow * Math.sin(ph * Math.PI) * 0.95);
      });
      const st = sh.steam ? kf(sh.steam, t, "v", 0) : clamp((T - 1.5) / 0.5);
      puffs.forEach((pf, i) => { const ph = (t * 0.7 + i / 9) % 1, x = 840 + ((i * 37) % 150) - ph * (moving ? 50 : 8);
        pf.setAttribute("cx", x + Math.sin(t * 2 + i) * 8); pf.setAttribute("cy", 1196 - ph * 190); pf.setAttribute("r", 12 + ph * 30);
        pf.setAttribute("opacity", st * 0.6 * Math.sin(ph * Math.PI)); });
      const gv = clamp(T / 2);
      gFill.setAttribute("y", 1140 - 110 * gv); gFill.setAttribute("height", 110 * gv);
      const gc = T <= 1 ? C.cold : mix(C.cold, C.orange, clamp(T - 1));
      gFill.setAttribute("fill", gc); gBulb.setAttribute("fill", gc);
      lab.setAttribute("opacity", sh.label_at != null ? prog(t, sh.label_at, 0.3) : 0);
    };
  }


  // ---------------------------------------------------------------- filet arraché : coupe du carter d'huile, bouchon, insert à ressort (3/11, ép. 29)
  // Coupe verticale du bas du moteur : bloc (ardoise) → carter en alu (crème) avec l'huile dedans → trou fileté du bouchon
  // de vidange (acier bleu) → sol du garage et bac. Tout se lit à la coupe : filets en dents de scie, ressort orange dont
  // les spires coupées sont des losanges dans les filets neufs, brins arrière sombres à l'intérieur du trou.
  // Déroulement par heures (toutes facultatives) : `tighten_at` la clé donne trois à-coups (0,8 s) ; `strip_at` (défaut
  // tighten_at + 0,8) crac : filet déchiré, le bouchon tourne dans le vide ; `drop_at` (défaut strip_at + 0,8) il tombe (1 s) et l'huile part par le trou vide (de drop_at + 0,3 pendant 3 s) ;
  // `drill_at` foret sombre à pointe, le trou devient rond et plus gros (1,5 s + 1 s de remontée) ; `tap_at` taraud doré à
  // goujures + tourne-à-gauche, filets neufs plus larges (1,5 s + 1 s) ; `coil_at` le ressort se montre à part sous le
  // carter (monte en 0,5 s, tourne sur place) ; `screw_at` (défaut coil_at + 1,3) il se visse par le bas (2 s) ; `tang_at`
  // (défaut screw_at + 2,2) la languette casse et tombe ; `plug_at` le même bouchon revient et se visse (2 s) ; `refill_at`
  // l'huile remonte (1,2 s) ; `retest_at` la même clé, les mêmes à-coups (1,2 s) : rien ne bouge, éclats blancs sur les
  // contacts. `start` = état au début du plan : intact | stripped | drilled | tapped | inserted | repaired. `oil` keys 0-1
  // force le niveau. L'huile de la panne tombe PAR TERRE (flaque qui reste jusqu'à la réparation) ; `bucket_at` fait entrer un
  // bac vide par la droite (0,6 s) qui reste sec sous le test (`bucket: true` = présent dès le début). `label` + `label_at` (orange, y 380). Jour (`day`) : mur clair.
  function thread(g, sh) {
    const P = 60, WT = 600, WB = 1050, CX = 540, XL = 140, XR = 940, FLOOR = 1750, PLUG_IN = 620;
    const day = !!sh.day, wall = day ? "#C9D3DF" : C.night2, floor = day ? "#8C96A6" : C.slate;
    const ALU = C.cream, ALU2 = "#A9A397", STEEL = "#8FA3B8", STEEL2 = "#5E7287", OIL = "#C8891F", INK = C.night;
    const DRILL = "#3F4A57", TAP = "#C9B06A", TAP2 = "#8A7538", WRENCH = day ? C.night : C.cream;
    const ST = ["intact", "stripped", "drilled", "tapped", "inserted", "repaired"].indexOf(sh.start || "intact");
    const seg = (t, a, b) => clamp((t - a) / (b - a));
    const tri = (y, ph) => { const u = (((y - WT - ph) % P) + P) % P / P; return 1 - Math.abs(2 * u - 1); };
    const hash = (n) => { const x = Math.sin(n * 127.1) * 43758.5453; return x - Math.floor(x); };
    const crank = (u) => { const k = Math.floor(u * 3), f = u * 3 - k; return (k + ease.io(clamp(f))) * 0.55; };
    S("rect", { x: -400, y: -600, width: 1880, height: 2600, fill: wall }, g);
    const peg = S("g", { opacity: day ? 0.3 : 0.4 }, g);
    for (let x = 90; x < 1010; x += 40) for (let y = 1200; y < 1660; y += 40) S("circle", { cx: x, cy: y, r: 4, fill: day ? "#8F9BAD" : C.night }, peg);
    // bloc moteur au-dessus du carter, puis le carter en alu (crème) ouvert en coupe : parois gauche/droite, fond, trou au centre
    S("rect", { x: XL - 60, y: 120, width: XR - XL + 120, height: 300, rx: 24, fill: C.slate2 }, g);
    for (let k = 0; k < 4; k++) { S("rect", { x: 230 + k * 170, y: 150, width: 100, height: 250, rx: 12, fill: C.slate }, g); S("rect", { x: 244 + k * 170, y: 170, width: 72, height: 60, rx: 8, fill: C.slate2 }, g); }
    S("rect", { x: XL - 40, y: 400, width: XR - XL + 80, height: 60, rx: 10, fill: ALU2 }, g);   // plan de joint
    S("rect", { x: XL - 20, y: 440, width: 20, height: WB - 440, fill: ALU }, g);
    S("rect", { x: XR, y: 440, width: 20, height: WB - 440, fill: ALU }, g);
    const oilPan = S("rect", { x: XL, y: WT, width: XR - XL, height: 0, fill: OIL, opacity: 0.9 }, g);
    const oilHole = S("rect", { x: CX - 150, y: WT, width: 300, height: 0, fill: OIL, opacity: 0.9 }, g);
    const pour = S("path", { d: "", fill: OIL, opacity: 0 }, g);
    const drops = Array.from({ length: 10 }, () => S("ellipse", { rx: 10, ry: 15, fill: OIL, opacity: 0 }, g));
    // sol du garage et bac sous le trou
    S("rect", { x: -400, y: FLOOR, width: 1880, height: 800, fill: floor }, g);
    S("rect", { x: -400, y: FLOOR, width: 1880, height: 8, fill: "#000", opacity: 0.18 }, g);
    // flaque au sol (la panne : l'huile tombe par terre) ; bac vide qui entre par la droite à `bucket_at` (ou présent dès le
    // début avec `bucket: true`) : il reste sec, c'est la preuve
    const puddle = S("ellipse", { cx: CX, cy: FLOOR + 6, rx: 0, ry: 0, fill: OIL, opacity: 0.9 }, g);
    const bkt = S("g", { opacity: 0 }, g);
    S("path", { d: `M400 ${FLOOR - 110} L680 ${FLOOR - 110} L660 ${FLOOR} L420 ${FLOOR} Z`, fill: C.slate2 }, bkt);
    S("path", { d: `M400 ${FLOOR - 110} L680 ${FLOOR - 110} L660 ${FLOOR} L420 ${FLOOR} Z`, fill: "none", stroke: C.cream2, "stroke-width": 6 }, bkt);
    S("path", { d: `M392 ${FLOOR - 110} L688 ${FLOOR - 110}`, stroke: C.cream2, "stroke-width": 10, "stroke-linecap": "round" }, bkt);
    // outils
    const drillG = S("g", {}, g);
    const drillBody = S("polygon", { fill: DRILL, stroke: INK, "stroke-width": 5 }, drillG);
    const flutes = Array.from({ length: 18 }, () => S("line", { stroke: "#222A33", "stroke-width": 12 }, drillG));
    const tapG = S("g", {}, g);
    const tapBody = S("polygon", { fill: TAP, stroke: TAP2, "stroke-width": 4 }, tapG);
    const grooves = [-70, 0, 70].map(() => S("line", { stroke: TAP2, "stroke-width": 12 }, tapG));
    const tapSq = S("rect", { width: 120, height: 70, fill: TAP2 }, tapG);
    const tapHandle = S("line", { stroke: WRENCH, "stroke-width": 22, "stroke-linecap": "round" }, tapG);
    // ressort : brins arrière (sombres), puis bouchon, puis parois, puis losanges + brins avant
    const coilBack = Array.from({ length: 20 }, () => S("line", { stroke: C.orange2, "stroke-width": 22, "stroke-linecap": "round", opacity: 0 }, g));
    const plugG = S("g", {}, g);
    const plugBody = S("polygon", { fill: STEEL, stroke: INK, "stroke-width": 4 }, plugG);
    const head = S("rect", { width: 360, height: 95, rx: 8, fill: STEEL, stroke: INK, "stroke-width": 5 }, plugG);
    const gasket = S("rect", { width: 330, height: 18, rx: 6, fill: C.orange }, plugG);   // joint sous la tête (étanchéité)
    const headLines = Array.from({ length: 6 }, () => S("line", { stroke: STEEL2, "stroke-width": 6 }, plugG));
    const wrenchG = S("g", { opacity: 0 }, plugG);
    const wrFrame = S("rect", { width: 388, height: 107, rx: 10, fill: "none", stroke: WRENCH, "stroke-width": 10 }, wrenchG);
    const wrArm = S("line", { stroke: WRENCH, "stroke-width": 26, "stroke-linecap": "round" }, wrenchG);
    const wrKnob = S("circle", { r: 22, fill: WRENCH }, wrenchG);
    const wallL = S("polygon", { fill: ALU, stroke: INK, "stroke-width": 4 }, g);
    const wallRt = S("polygon", { fill: ALU, stroke: INK, "stroke-width": 4 }, g);
    const dia = Array.from({ length: 20 }, () => S("polygon", { fill: C.orange, stroke: C.orange2, "stroke-width": 3, opacity: 0 }, g));
    const coilFront = Array.from({ length: 20 }, () => S("line", { stroke: C.orange, "stroke-width": 26, "stroke-linecap": "round", opacity: 0 }, g));
    const tang = S("line", { stroke: C.orange, "stroke-width": 22, "stroke-linecap": "round", opacity: 0 }, g);
    const bites = Array.from({ length: 16 }, () => S("circle", { fill: "#FFF6E0", opacity: 0 }, g));
    const chips = Array.from({ length: 60 }, () => S("polygon", { fill: ALU2, opacity: 0 }, g));
    const ribbons = [-1, 1].map(() => S("path", { fill: "none", stroke: ALU2, "stroke-width": 8, opacity: 0 }, g));
    const flash = S("circle", { cx: CX, cy: 820, fill: "none", stroke: "#FFF6E0", opacity: 0 }, g);
    const lab = S("text", { x: 540, y: 380, "text-anchor": "middle", fill: C.orange, ...font(64, 900), "letter-spacing": 3, opacity: 0 }, g); lab.textContent = sh.label || "";
    const strip_at = sh.strip_at ?? (sh.tighten_at != null ? sh.tighten_at + 0.8 : null);
    const drop_at = sh.drop_at ?? (strip_at != null ? strip_at + 0.8 : null);
    const P0 = drop_at != null ? drop_at + 0.3 : null, P1 = P0 != null ? P0 + 3.0 : null;   // fenêtre de l'huile qui coule
    const screw_at = sh.screw_at ?? (sh.coil_at != null ? sh.coil_at + 1.3 : null);
    const tang_at = sh.tang_at ?? (screw_at != null ? screw_at + 2.2 : null);
    const poly = (pts) => pts.map((p) => p.join(",")).join(" ");
    return (t) => {
      const stripped = ST >= 1 || (strip_at != null && t >= strip_at);
      const cleaned = ST >= 2 ? 610 : sh.drill_at != null ? lerp(1500, 610, ease.io(seg(t, sh.drill_at, sh.drill_at + 1.5))) : 2500;
      const tapped = ST >= 3 ? 610 : sh.tap_at != null ? lerp(1500, 610, ease.io(seg(t, sh.tap_at, sh.tap_at + 1.5))) : 2500;
      const wallR = (y, s) => {
        const ph = s < 0 ? 0 : P / 2;
        if (y >= tapped) return 200 - 35 * tri(y, ph);
        if (y >= cleaned) return 175;
        if (stripped) return 150 + 8 * hash(Math.floor(y / 9) + (s > 0 ? 50 : 0));
        return 110 + 40 * tri(y, ph);
      };
      for (const [el, s] of [[wallL, -1], [wallRt, 1]]) {
        const pts = [[s < 0 ? XL : XR, WT]];
        for (let y = WT; y <= WB; y += 3) pts.push([CX + s * wallR(y, s), y]);
        pts.push([s < 0 ? XL : XR, WB]);
        el.setAttribute("points", poly(pts));
      }
      // ---- bouchon
      let plugTop = 2500, slip = 0, plugX = 0, plugRot = 0, turn = 0;
      if (ST === 0 || ST === 5) plugTop = PLUG_IN;
      if (ST === 0 && strip_at != null && t >= strip_at) {
        // tourne dans le vide (descend de 40 px) jusqu'à drop_at, puis tombe en 1 s
        const u0 = seg(t, strip_at, drop_at), u = seg(t, drop_at, drop_at + 1.0);
        plugTop = PLUG_IN + 40 * u0 + 1600 * u * u;
        slip = (t - strip_at) * 240; plugX = 60 * seg(t, drop_at + 0.2, drop_at + 1.0); plugRot = 70 * seg(t, drop_at + 0.3, drop_at + 1.0);
        turn = 1.2 + (t - strip_at) * 7;
        if (u >= 1) plugTop = 2500;
      }
      if (ST >= 1 && ST <= 4 && sh.plug_at != null && t >= sh.plug_at) { const u = ease.io(seg(t, sh.plug_at, sh.plug_at + 2)); plugTop = lerp(1300, PLUG_IN, u); turn = (1 - u) * 4.8; }
      if (sh.tighten_at != null && t >= sh.tighten_at && (strip_at == null || t < strip_at)) turn = crank(seg(t, sh.tighten_at, sh.tighten_at + 0.8)) * 1.4;
      if (sh.retest_at != null && t >= sh.retest_at) turn = crank(seg(t, sh.retest_at, sh.retest_at + 1.2)) * 0.25;
      const plugIn = plugTop <= PLUG_IN + 30;
      plugG.setAttribute("display", plugTop > 2400 ? "none" : "inline");
      if (plugTop <= 2400) {
        const bot = plugTop + 400, L = [], R = [];
        for (let y = plugTop + 8; y <= bot; y += 3) { L.push([CX - (110 + 40 * tri(y + slip, 0) - 3), y]); R.push([CX + (110 + 40 * tri(y + slip, P / 2) - 3), y]); }
        plugBody.setAttribute("points", poly([[CX - 100, plugTop], [CX + 100, plugTop], ...R, ...L.reverse()]));
        head.setAttribute("x", CX - 180); head.setAttribute("y", bot);
        gasket.setAttribute("x", CX - 165); gasket.setAttribute("y", bot - 10); gasket.setAttribute("opacity", sh.gasket === false ? 0 : 1);
        headLines.forEach((l, k) => { const a = turn * 2 * Math.PI / 3 + k * Math.PI / 3, vis = Math.cos(a) > 0, x = CX + 180 * Math.sin(a);
          l.setAttribute("x1", x); l.setAttribute("x2", x); l.setAttribute("y1", bot + 6); l.setAttribute("y2", bot + 89); l.setAttribute("opacity", vis ? 1 : 0); });
        let wr = 0, wa = 0;
        if (sh.tighten_at != null && t >= sh.tighten_at - 0.3 && t < (strip_at ?? sh.tighten_at + 0.8) + 0.2) { wr = 1; wa = crank(seg(t, sh.tighten_at, sh.tighten_at + 0.8)); }
        if (sh.retest_at != null && t >= sh.retest_at - 0.3 && t < sh.retest_at + 1.8) { wr = 1; wa = crank(seg(t, sh.retest_at, sh.retest_at + 1.2)); }
        wrenchG.setAttribute("opacity", wr);
        const len = 330 * Math.cos(wa), yh = bot + 47;
        wrFrame.setAttribute("x", CX - 194); wrFrame.setAttribute("y", bot - 6);
        wrArm.setAttribute("x1", CX + 190); wrArm.setAttribute("y1", yh); wrArm.setAttribute("x2", CX + 190 + len); wrArm.setAttribute("y2", yh);
        wrKnob.setAttribute("cx", CX + 190 + len); wrKnob.setAttribute("cy", yh);
        const shake = (strip_at != null && t > strip_at - 0.25 && t < strip_at + 0.15) ? Math.sin(t * 90) * 5 : (sh.retest_at != null && t >= sh.retest_at + 0.2 && t < sh.retest_at + 1.2) ? Math.sin(t * 70) * 2 : 0;
        plugG.setAttribute("transform", `translate(${plugX + shake} 0) rotate(${plugRot} ${CX + plugX} ${bot})`);
      }
      // ---- huile
      let oil = ST === 0 || ST === 5 ? 1 : 0;
      if (ST === 0 && P0 != null && t >= P0) oil = 1 - ease.io(seg(t, P0, P1));
      if (sh.refill_at != null && t >= sh.refill_at) oil = ease.io(seg(t, sh.refill_at, sh.refill_at + 1.2));
      if (sh.oil) oil = clamp(kf(sh.oil, t, "v", oil));
      oilPan.setAttribute("y", WT - 240 * oil); oilPan.setAttribute("height", 240 * oil);
      const holeOpen = !plugIn;
      oilHole.setAttribute("height", oil > 0.01 ? (holeOpen ? WB - WT : Math.min(plugTop, WB) - WT) : 0);
      const pouring = ST === 0 && P0 != null && t >= P0 && t < P1 + 0.4;
      if (pouring) {
        const a = t < P1 ? 1 : 1 - seg(t, P1, P1 + 0.4), w = lerp(220, 60, seg(t, P0, P1));
        pour.setAttribute("d", `M${CX - w / 2} ${WB} L${CX + w / 2} ${WB} L${CX + w / 4} ${FLOOR} L${CX - w / 4} ${FLOOR} Z`); pour.setAttribute("opacity", 0.9 * a);
        drops.forEach((d, i) => { const ts = P0 + 0.1 + i * 0.22; if (t < ts) { d.setAttribute("opacity", 0); return; } const dt = (t - ts) % 1.1;
          const y = WB + 1300 * dt * dt; d.setAttribute("cx", CX + (hash(i) * 2 - 1) * (w / 2 + 80)); d.setAttribute("cy", y); d.setAttribute("opacity", y < FLOOR ? a : 0); });
      } else { pour.setAttribute("opacity", 0); drops.forEach((d) => d.setAttribute("opacity", 0)); }
      // flaque : grandit pendant que ça coule, reste ensuite (états stripped → inserted) ; absente une fois réparé
      const pud = ST >= 1 && ST <= 4 ? 1 : ST === 0 && P0 != null && t >= P0 + 0.6 ? ease.out(seg(t, P0 + 0.6, P1 + 0.6)) : 0;
      puddle.setAttribute("rx", 300 * pud); puddle.setAttribute("ry", 26 * pud);
      const bk = sh.bucket === true ? 1 : sh.bucket_at != null ? ease.out(seg(t, sh.bucket_at, sh.bucket_at + 0.6)) : 0;
      bkt.setAttribute("opacity", bk > 0 ? 1 : 0); bkt.setAttribute("transform", `translate(${(1 - bk) * 900} 0)`);
      // ---- foret et taraud
      const dTop = sh.drill_at == null ? 2500 : t < sh.drill_at + 1.5 ? lerp(1500, 610, ease.io(seg(t, sh.drill_at, sh.drill_at + 1.5))) : t < sh.drill_at + 2.5 ? lerp(610, 1500, ease.io(seg(t, sh.drill_at + 1.5, sh.drill_at + 2.5))) : 2500;
      drillG.setAttribute("display", dTop > 2400 ? "none" : "inline");
      if (dTop <= 2400) {
        drillBody.setAttribute("points", poly([[CX - 175, dTop + 60], [CX, dTop], [CX + 175, dTop + 60], [CX + 175, 2600], [CX - 175, 2600]]));
        flutes.forEach((f, i) => { const yy = dTop + 60 + ((i * 70 + t * 1100) % 1300); f.setAttribute("x1", CX - 175); f.setAttribute("y1", yy); f.setAttribute("x2", CX + 175); f.setAttribute("y2", yy - 70); });
      }
      const tTop = sh.tap_at == null ? 2500 : t < sh.tap_at + 1.5 ? lerp(1500, 610, ease.io(seg(t, sh.tap_at, sh.tap_at + 1.5))) : t < sh.tap_at + 2.5 ? lerp(610, 1500, ease.io(seg(t, sh.tap_at + 1.5, sh.tap_at + 2.5))) : 2500;
      tapG.setAttribute("display", tTop > 2400 ? "none" : "inline");
      if (tTop <= 2400) {
        const L = [], R = [];
        for (let yy = tTop + 40; yy <= 2600; yy += 4) { L.push([CX - (200 - 35 * tri(yy, 0)) + 2, yy]); R.push([CX + (200 - 35 * tri(yy, P / 2)) - 2, yy]); }
        tapBody.setAttribute("points", poly([[CX - 120, tTop], [CX + 120, tTop], ...R, ...L.reverse()]));
        grooves.forEach((l, k) => { const x = CX + (k - 1) * 70; l.setAttribute("x1", x); l.setAttribute("x2", x); l.setAttribute("y1", tTop + 60); l.setAttribute("y2", 2600); });
        tapSq.setAttribute("x", CX - 60); tapSq.setAttribute("y", tTop - 30);
        const len = 300 * Math.cos((t - sh.tap_at) * 3);
        tapHandle.setAttribute("x1", CX - len); tapHandle.setAttribute("x2", CX + len); tapHandle.setAttribute("y1", tTop); tapHandle.setAttribute("y2", tTop);
      }
      // ---- ressort
      let coilTop = 3000, coilRot = 0;
      if (ST >= 4) coilTop = WT + 15;
      else if (sh.coil_at != null && t >= sh.coil_at) {
        if (screw_at == null || t < screw_at) { coilTop = lerp(1700, 1250, ease.io(seg(t, sh.coil_at, sh.coil_at + 0.5))) + (t > sh.coil_at + 0.5 ? 8 * Math.sin(t * 6) : 0); coilRot = (t - sh.coil_at) * 2.5; }
        else { coilTop = lerp(1250, WT + 15, ease.io(seg(t, screw_at, screw_at + 2))); coilRot = 3.25 + (t - screw_at) * 7; }
      }
      const bot = coilTop + 7 * P, ph = (coilRot % 1) * P, R = 150;
      let bi = 0, fi = 0, di = 0;
      if (coilTop < 2900) {
        for (let k = -1; k < 9; k++) {
          const y0 = coilTop + k * P + ph, yb = y0 + P / 2, ye = y0 + P;
          if (y0 < coilTop - 1 || ye > bot + 1 || y0 < WB - 2) continue;
          const b = coilBack[bi++]; b.setAttribute("x1", CX - R); b.setAttribute("y1", y0); b.setAttribute("x2", CX + R); b.setAttribute("y2", yb); b.setAttribute("opacity", 1);
          const f = coilFront[fi++]; f.setAttribute("x1", CX + R); f.setAttribute("y1", yb); f.setAttribute("x2", CX - R); f.setAttribute("y2", ye); f.setAttribute("opacity", 1);
        }
        const yIn0 = Math.max(coilTop, WT), yIn1 = Math.min(bot, WB);
        for (const s of [-1, 1]) { const p2 = s < 0 ? 0 : P / 2;
          for (let k = -1; k < 10; k++) { const c = WT + p2 + k * P; if (c < yIn0 + 10 || c > yIn1 - 10) continue;
            const d = dia[di++]; d.setAttribute("points", poly([[150, c], [175, c - 30], [200, c], [175, c + 30]].map(([r, y]) => [CX + s * r, y]))); d.setAttribute("opacity", 1);
            if (s < 0 && c + P / 2 < yIn1 - 10 && c + P / 2 < plugTop - 5 && bi < coilBack.length) { const b = coilBack[bi++]; b.setAttribute("x1", CX - 150); b.setAttribute("y1", c); b.setAttribute("x2", CX + 150); b.setAttribute("y2", c + P / 2); b.setAttribute("opacity", 0.7); b.setAttribute("stroke-width", 18); } } }
      }
      for (let i = bi; i < coilBack.length; i++) coilBack[i].setAttribute("opacity", 0);
      for (let i = fi; i < coilFront.length; i++) coilFront[i].setAttribute("opacity", 0);
      for (let i = di; i < dia.length; i++) dia[i].setAttribute("opacity", 0);
      const tangOn = coilTop < 2900 && ST < 5 && (tang_at == null || t < tang_at);
      if (tangOn && bot > WT) { const y = bot - 10; tang.setAttribute("x1", CX - 130); tang.setAttribute("x2", CX + 130); tang.setAttribute("y1", y); tang.setAttribute("y2", y); tang.setAttribute("opacity", 1); tang.setAttribute("transform", ""); }
      else if (tang_at != null && t >= tang_at && t < tang_at + 1.2 && ST < 5) { const f = t - tang_at, y = WB - 20 + 1500 * f * f; tang.setAttribute("x1", CX - 130); tang.setAttribute("x2", CX + 130); tang.setAttribute("y1", y); tang.setAttribute("y2", y); tang.setAttribute("opacity", y < FLOOR ? 1 : 0); tang.setAttribute("transform", `rotate(${240 * f} ${CX} ${y})`); }
      else tang.setAttribute("opacity", 0);
      // ---- tenue retrouvée : éclats sur les contacts
      const bite = sh.retest_at != null && t >= sh.retest_at + 0.2 && t < sh.retest_at + 1.8 ? Math.min(1, (t - sh.retest_at - 0.2) * 4) * (t < sh.retest_at + 1.2 ? 1 : 1 - (t - sh.retest_at - 1.2) / 0.6) : 0;
      let bj = 0;
      if (bite > 0) for (const s of [-1, 1]) for (let k = 0; k < 8; k++) { const c = WT + (s < 0 ? 0 : P / 2) + k * P; if (c < WT + 20 || c > WB - 20) continue; const b = bites[bj++]; b.setAttribute("cx", CX + s * 150); b.setAttribute("cy", c); b.setAttribute("r", 10 + 6 * bite); b.setAttribute("opacity", 0.9 * bite); }
      for (let i = bj; i < bites.length; i++) bites[i].setAttribute("opacity", 0);
      // ---- copeaux (perçage, taraudage, arrachement) et rubans de filet
      let ci = 0;
      const emit = (a, b, topf, n, seed) => { for (let i = 0; i < n && ci < chips.length; i++) { const ts = a + (b - a) * hash(i + seed); if (t < ts || t > ts + 1.4) continue; const s = hash(i * 3 + seed) < 0.5 ? -1 : 1;
        const dt = t - ts, y = topf(ts) + 40 + 900 * dt * dt, x = CX + s * (185 + 30 * hash(i * 7 + seed)) + s * 60 * dt; if (y > FLOOR) continue;
        const c = chips[ci++]; c.setAttribute("points", `${x},${y} ${x + 12},${y + 8} ${x + 3},${y + 16}`); c.setAttribute("opacity", 1); } };
      if (sh.drill_at != null) emit(sh.drill_at + 0.1, sh.drill_at + 1.5, (ts) => lerp(1500, 610, ease.io(seg(ts, sh.drill_at, sh.drill_at + 1.5))), 30, 11);
      if (sh.tap_at != null) emit(sh.tap_at + 0.1, sh.tap_at + 1.5, (ts) => lerp(1500, 610, ease.io(seg(ts, sh.tap_at, sh.tap_at + 1.5))), 25, 23);
      if (strip_at != null && ST === 0) emit(strip_at, strip_at + 0.3, () => 760, 12, 37);
      for (let i = ci; i < chips.length; i++) chips[i].setAttribute("opacity", 0);
      ribbons.forEach((r, k) => { const s = k ? 1 : -1; if (strip_at == null || ST !== 0 || t < strip_at || t > strip_at + 1.9) { r.setAttribute("opacity", 0); return; }
        const dt = t - strip_at, y = 900 + 700 * dt * dt, x = CX + s * (165 + 40 * dt); r.setAttribute("opacity", 1);
        r.setAttribute("d", `M${x},${y} q${s * 25},20 0,40 q${-s * 25},20 0,40 q${s * 25},20 0,40`); });
      const fl = strip_at != null && ST === 0 && t >= strip_at && t < strip_at + 0.35 ? 1 - seg(t, strip_at, strip_at + 0.35) : 0;
      flash.setAttribute("r", 300 + 200 * (1 - fl)); flash.setAttribute("stroke-width", 30 * fl); flash.setAttribute("opacity", fl);
      lab.setAttribute("opacity", sh.label_at != null ? prog(t, sh.label_at, 0.3) : 0);
    };
  }

  // ---- `friction` : soudage par friction rotatif (4/11, ép. 30), d'après l'épreuve brute v2.1
  // (/mnt/project-files/videos/epreuves/friction/friction_v2_1.html). Barre du haut (acier bleu) dans un mandrin qui
  // tourne, barre du bas (acier crème) serrée ; joint à (540, 960). Heures ABSOLUES, identiques sur tous les plans du
  // procédé (l'état se recalcule depuis t) ; les plans ne changent que la caméra. Tout est redessiné à chaque image.
  function friction(g, sh) {
    const CX = 540, R = 150, YI = 960, BOT = 1560, id = "fr" + (++gid);
    const K = { top: "#8FA3B8", topD: "#5E7287", bot: "#D9D4C7", botD: "#A9A397", ox: "#2A2118", ink: C.night, jaw: "#3F4A57", jawD: "#2A323C", gray: "#6E6A63" };
    const seg = (t, a, b) => (a == null ? 0 : clamp((t - a) / (b - a)));
    const ez = (u) => ease.io(clamp(u));
    const hash = (n) => { const x = Math.sin(n * 127.1 + 3.7) * 43758.5453; return x - Math.floor(x); };
    const mix = (a, b, u) => { const pa = [1, 3, 5].map((i) => parseInt(a.slice(i, i + 2), 16)), pb = [1, 3, 5].map((i) => parseInt(b.slice(i, i + 2), 16));
      return "#" + pa.map((v, i) => Math.round(lerp(v, pb[i], clamp(u))).toString(16).padStart(2, "0")).join(""); };
    const hot = (T) => T < 0.33 ? mix("#5A1408", "#C0280E", T / 0.33) : T < 0.66 ? mix("#C0280E", "#FF6B1A", (T - 0.33) / 0.33) : mix("#FF6B1A", "#FFE08A", (T - 0.66) / 0.34);
    // heures (absolues) ; `start: "hot"` (défaut) = on entre dans l'action, joint déjà jaune, bourrelet naissant
    const hotStart = (sh.start || "hot") === "hot";
    const g0 = sh.grow_at, g1 = sh.grow_end_at ?? (g0 != null ? g0 + 2.4 : null);
    const d0 = sh.dirt_at, d1 = sh.dirt_end_at ?? (d0 != null ? d0 + 1.8 : null);
    const stop = sh.stop_at, forge = sh.forge_at, cool = sh.cool_at, cut = sh.cut_at, lathe = sh.lathe_at, valve = sh.valve_at, engine = sh.engine_at;
    const st = (t) => {
      const o = {};
      const fg = forge != null ? ez(seg(t, forge, forge + 0.35)) : 0, cl = cool != null ? ez(seg(t, cool, cool + 1.7)) : 0;
      const gr = g0 != null ? ez(seg(t, g0, g1)) : 0;
      // continuité entre plans : `flash_from` → `flash_to` (taille du bourrelet, 1 = fin de la friction, 1,5 = après la
      // forge) ; `clean` = oxydes déjà chassés ; `cold` = refroidi ; `still` = rotation arrêtée
      const f0 = sh.flash_from ?? (hotStart ? 0.25 : 0), f1 = sh.flash_to ?? 1;
      o.T = sh.cold ? 0 : (hotStart ? 0.95 : 0) * (1 - cl) + 0.05 * fg * (1 - cl);
      o.flash = lerp(f0, f1, gr) * (1 + 0.5 * fg);
      o.burn = 70 * clamp((o.flash - 0.25) / 0.75) + 110 * clamp(o.flash - 1);
      o.oxide = sh.clean ? 0 : 1 - (d0 != null ? ez(seg(t, d0, d0 + 1.6)) : 0);
      const stopU = stop != null ? seg(t, stop, stop + 0.4) : (sh.still ? 1 : 0), tStop = stop ?? (sh.still ? -1 : 1e9);
      o.ang = sh.still && stop == null ? 0.7 : (Math.min(t, tStop) * 11) + (t > tStop ? 11 * 0.4 * (stopU - stopU * stopU / 2) : 0);
      o.spinning = t < tStop + 0.4;
      o.flow = (g0 != null && t >= g0 && t < tStop + 0.2) ? 1 : 0;
      o.burst = forge != null && t >= forge && t < forge + 0.5 ? 1 - seg(t, forge, forge + 0.5) : 0;
      o.shake = o.spinning && t < tStop ? Math.sin(t * 61) * 2.2 : (forge != null && t > forge && t < forge + 0.4) ? Math.sin(t * 95) * 9 : 0;
      o.section = cut == null ? 0 : t < cut + 0.6 ? seg(t, cut, cut + 0.6) : (lathe != null && t >= lathe - 0.5) ? 1 - seg(t, lathe - 0.5, lathe) : 1;
      o.lathe = lathe != null ? seg(t, lathe + 0.1, lathe + 1.8) : 0;
      o.morph = valve != null ? ez(seg(t, valve, valve + 1.8)) : 0;
      o.engine = engine != null ? ez(seg(t, engine, engine + (sh.engine_fade ?? 1.0))) : 0;
      return o;
    };
    // décor : atelier sombre (mur à panneau perforé), bâti de la machine
    S("rect", { x: -400, y: -600, width: 1880, height: 2600, fill: sh.day ? "#C9D3DF" : C.night2 }, g);
    const peg = S("g", { opacity: 0.35 }, g);
    for (let x = -380; x < 1460; x += 48) for (let y = -560; y < 1900; y += 48) S("circle", { cx: x, cy: y, r: 4, fill: C.night }, peg);
    const dyn = S("g", {}, g);
    const bar = (x0, x1, y0, y1, f, d) => `<rect x="${x0}" y="${y0}" width="${x1 - x0}" height="${y1 - y0}" fill="${f}"/>` +
      `<rect x="${x0}" y="${y0}" width="${(x1 - x0) * 0.18}" height="${y1 - y0}" fill="${d}" opacity=".55"/>` +
      `<rect x="${x1 - (x1 - x0) * 0.22}" y="${y0}" width="${(x1 - x0) * 0.22}" height="${y1 - y0}" fill="${d}" opacity=".75"/>` +
      `<rect x="${x0 + (x1 - x0) * 0.3}" y="${y0}" width="${(x1 - x0) * 0.08}" height="${y1 - y0}" fill="#fff" opacity=".18"/>`;
    const stripes = (y0, y1, ang) => { let s = ""; for (let k = 0; k < 8; k++) { const ph = ang + k * Math.PI / 4, cz = Math.cos(ph); if (cz <= 0.05) continue;
      const x = CX + R * Math.sin(ph), w = 8 + 22 * cz; s += `<rect x="${x - w / 2}" y="${y0}" width="${w}" height="${y1 - y0}" fill="${k % 2 ? "#0B1119" : "#fff"}" opacity="${(k % 2 ? 0.3 : 0.24) * cz}"/>`; } return s; };
    const machine = (topY, ang) => {
      let s = `<rect x="${CX - 330}" y="-700" width="660" height="${topY - 170 + 700}" fill="${C.slate2}"/>`;
      s += `<rect x="${CX - 260}" y="${topY - 170}" width="520" height="150" rx="18" fill="${K.jaw}"/><rect x="${CX - 260}" y="${topY - 170}" width="520" height="30" rx="14" fill="${K.jawD}"/>`;
      for (let k = 0; k < 3; k++) { const ph = ang + k * 2 * Math.PI / 3, cz = Math.cos(ph); if (cz < 0) continue;
        s += `<rect x="${CX + 200 * Math.sin(ph) - 30}" y="${topY - 30}" width="60" height="80" rx="8" fill="${mix(K.jawD, "#6B7785", cz)}"/>`; }
      s += `<rect x="${CX - 250}" y="${BOT - 10}" width="500" height="150" rx="18" fill="${K.jaw}"/><rect x="${CX - 420}" y="${BOT + 130}" width="840" height="900" fill="${C.slate2}"/>`;
      s += `<rect x="${CX - R - 70}" y="${BOT - 160}" width="62" height="160" rx="8" fill="${K.jawD}"/><rect x="${CX + R + 8}" y="${BOT - 160}" width="62" height="160" rx="8" fill="${K.jawD}"/>`;
      return s; };
    const heat = (o) => { if (o.T <= 0.01) return ""; const c = hot(o.T);
      return `<defs><linearGradient id="${id}h" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c}" stop-opacity="0"/><stop offset=".5" stop-color="${c}" stop-opacity="${0.35 + 0.6 * o.T}"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></linearGradient>` +
        `<radialGradient id="${id}g"><stop offset="0" stop-color="${c}" stop-opacity="${0.5 * o.T}"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></radialGradient></defs>` +
        `<ellipse cx="${CX}" cy="${YI}" rx="${R + 220 * o.T}" ry="270" fill="url(#${id}g)"/><rect x="${CX - R}" y="${YI - 190}" width="${2 * R}" height="380" fill="url(#${id}h)"/>`; };
    const collar = (o) => { const f = o.flash * (1 - o.lathe); if (f <= 0.01) return "";
      const w = 62 * f, h = 58 * f + 3, c = o.T > 0.06 ? hot(Math.min(1, o.T * 1.05)) : mix("#5A1408", K.gray, (0.06 - o.T) / 0.06), cD = mix(c, "#000000", 0.12);
      let s = "";
      for (const sg of [-1, 1]) {
        let d = `M${CX - R},${YI + sg * (2 * h + 12 * f)} C${CX - R - w * 0.1},${YI + sg * 2.4 * h} ${CX - R - w * 1.35},${YI + sg * 2.0 * h} ${CX - R - w},${YI + sg * 0.9 * h} `;
        d += `C${CX - R - w * 0.95},${YI + sg * 0.3 * h} ${CX - R - w * 0.55},${YI} ${CX - R * 0.6},${YI} L${CX + R * 0.6},${YI} C${CX + R + w * 0.55},${YI} ${CX + R + w * 0.95},${YI + sg * 0.3 * h} ${CX + R + w},${YI + sg * 0.9 * h} `;
        d += `C${CX + R + w * 1.35},${YI + sg * 2.0 * h} ${CX + R + w * 0.1},${YI + sg * 2.4 * h} ${CX + R},${YI + sg * (2 * h + 12 * f)} Z`;
        s += `<path d="${d}" fill="${sg < 0 ? c : cD}"/>`;
        for (let k = 0; k < 7; k++) { const a = hash(k + sg * 31 + 700), b = hash(k + sg * 17 + 800), side = k % 2 ? -1 : 1;
          s += `<ellipse cx="${CX + side * (R + w * (0.55 + 0.5 * a))}" cy="${YI + sg * h * (0.4 + 1.5 * b)}" rx="${(10 + 16 * a) * f}" ry="${(7 + 10 * b) * f}" fill="${sg < 0 ? c : cD}"/>`; }
        for (const side of [-1, 1]) s += `<path d="M${CX + side * (R + w * 0.85)},${YI + sg * 1.3 * h} Q${CX + side * (R + w * 0.5)},${YI + sg * 1.9 * h} ${CX + side * (R + w * 0.1)},${YI + sg * 1.9 * h}" stroke="#fff" stroke-width="${7 * f}" fill="none" opacity=".5"/>`;
      }
      return s + `<line x1="${CX - R - w}" y1="${YI}" x2="${CX + R + w}" y2="${YI}" stroke="${K.ink}" stroke-width="3" opacity=".5"/>`; };
    const flowLines = (o, t) => { if (!o.flow || o.flash < 0.05) return ""; let s = ""; const w = 62 * o.flash, h = 58 * o.flash + 3;
      for (let i = 0; i < 10; i++) { const u = (t * 1.1 + i / 10) % 1, side = i % 2 ? -1 : 1, sg = i % 4 < 2 ? -1 : 1;
        const x0 = CX + side * R * (0.35 + 0.5 * hash(i)), x1 = CX + side * (R + w * 0.9), y1 = YI + sg * h * 1.2;
        s += `<circle cx="${lerp(x0, x1, u)}" cy="${lerp(YI, y1, u * u)}" r="${7 + 4 * (1 - u)}" fill="#C0280E" opacity="${0.85 - 0.5 * u}"/>`; }
      return s; };
    const oxides = (o, t) => { let s = "";
      if (o.oxide > 0.01) s += `<rect x="${CX - R}" y="${YI - 10 * o.oxide}" width="${2 * R}" height="${20 * o.oxide}" fill="${K.ox}" opacity="${0.5 + 0.5 * o.oxide}"/>`;
      if (sh.clean || o.lathe > 0.5 || o.section > 0.5) return s;
      const f = o.flash, w = 62 * f, h = 58 * f + 3;
      for (let i = 0; i < 30; i++) {
        const a = hash(i), b = hash(i + 40), c = hash(i + 80), x0 = (a * 2 - 1) * (R - 14), side = x0 < 0 ? -1 : 1, sg = i % 2 ? -1 : 1;
        if (d0 == null) { s += `<circle cx="${CX + x0}" cy="${YI + (b - 0.5) * 10}" r="${11 + 6 * c}" fill="${K.ox}"/>`; continue; }
        const span = Math.max(0.6, (d1 - d0) - 1.0), t0 = d0 + a * span, u = ez(seg(t, t0, t0 + 0.9));
        const xr = lerp(x0, side * (R + w * 0.95), u), yr = YI + (b - 0.5) * 10 * (1 - u) + sg * (h * 1.4 * u), t1 = t0 + 0.9 + 0.15 * b;
        if (t < t1) { s += `<circle cx="${CX + xr}" cy="${yr}" r="${11 + 6 * c}" fill="${K.ox}"/>`; continue; }
        const age = t - t1; if (age > 0.9) continue;
        const vx = side * (380 + 520 * c), vy = sg * (160 + 220 * b) - 320, x = CX + xr + vx * age, y = yr + vy * age + 900 * age * age;
        s += `<g transform="translate(${x},${y}) rotate(${age * 700 * side})"><rect x="-18" y="-7" width="${34 + 12 * c}" height="14" rx="3" fill="${K.ox}" opacity="${1 - age / 0.9}"/></g>`; }
      return s; };
    const burst = (o) => { if (o.burst <= 0) return ""; const f = o.flash, w = 62 * f, h = 58 * f + 3;
      let s = `<rect x="-1400" y="-800" width="3880" height="3600" fill="#FFF3C4" opacity="${0.45 * o.burst ** 3}"/><ellipse cx="${CX}" cy="${YI}" rx="${(R + w) * (1.2 + 1.2 * (1 - o.burst))}" ry="${h * (2 + 3 * (1 - o.burst))}" fill="#FFF3C4" opacity="${0.75 * o.burst * o.burst}"/>`;
      for (let i = 0; i < 14; i++) { const a = hash(i + 500), b = hash(i + 600), side = i % 2 ? -1 : 1, age = (1 - o.burst) * 0.5;
        const vx = side * (700 + 900 * a), vy = (b - 0.5) * 400;
        s += `<ellipse cx="${CX + side * (R + w) + vx * age}" cy="${YI + vy * age + 1400 * age * age}" rx="${24 + 16 * b}" ry="${12 + 6 * b}" fill="${hot(0.8)}" opacity="${o.burst}"/>`; }
      return s; };
    const sparks = (o, t) => { if (!o.spinning || stop != null && t > stop) return ""; let s = "";
      for (let i = 0; i < 110; i++) { const a = hash(i + 200), b = hash(i + 300), c = hash(i + 400); if (c < 0.55) continue;
        const t0 = Math.floor(t / 2.4) * 2.4 + a * 2.4, age = t - t0; if (age < 0 || age > 0.4) continue;
        const side = b < 0.5 ? -1 : 1, vx = side * (700 + 1100 * c), vy = -600 + 1100 * b, x = CX + side * R * 1.6 + vx * age, y = YI + vy * age + 900 * age * age;
        s += `<line x1="${x}" y1="${y}" x2="${x - vx * 0.06}" y2="${y - vy * 0.06}" stroke="${c < 0.7 ? "#fff" : "#FFD15A"}" stroke-width="${7 + 8 * c}" stroke-linecap="round" opacity="${1 - age / 0.4}"/>`; }
      return s; };
    const section = (o) => { const w = 62 * o.flash, h = 58 * o.flash + 3, topF = mix(K.top, "#ffffff", 0.25), botF = mix(K.bot, "#ffffff", 0.2);
      let s = `<rect x="${CX - R}" y="${400 - o.burn}" width="${2 * R}" height="${YI - 400 + o.burn}" fill="${topF}"/><rect x="${CX - R}" y="${YI}" width="${2 * R}" height="${BOT - YI}" fill="${botF}"/>`;
      s += `<rect x="${CX - R - w}" y="${YI - 2 * h}" width="${2 * R + 2 * w}" height="${2 * h}" rx="${h}" fill="${topF}"/><rect x="${CX - R - w}" y="${YI}" width="${2 * R + 2 * w}" height="${2 * h}" rx="${h}" fill="${botF}"/>`;
      for (let k = -5; k <= 5; k++) { const x0 = k * R / 5.6;
        for (const sg of [-1, 1]) { let d = "";
          for (let y = 0; y <= 360; y += 6) { const b = Math.sign(x0 || 0.001) * (Math.abs(x0) / R) * (w + R * 0.15) * Math.exp(-y / 38);
            const yv = y < 6 ? YI + sg * (6 + (Math.abs(x0) / R) * h * 0.9) : YI + sg * y; d += (y ? "L" : "M") + (CX + x0 + b).toFixed(1) + "," + yv.toFixed(1); }
          s += `<path d="${d}" fill="none" stroke="${sg < 0 ? K.topD : K.botD}" stroke-width="4" opacity=".8"/>`; } }
      return s; };
    const valveD = (m, burn) => { const rs = lerp(R, 44, m), topY = lerp(400 - burn, 330, m), faceY = lerp(BOT, YI + 250, m), rh = lerp(R, 230, m);
      let d = `M${CX - rs},${topY} L${CX + rs},${topY} L${CX + rs},${YI} C${CX + rs},${lerp(YI, YI + 150, m)} ${CX + lerp(R, rh * 0.95, m)},${lerp(YI, faceY - 50, m)} ${CX + rh},${faceY - lerp(0, 30, m)}`;
      d += ` L${CX + rh},${faceY} L${CX - rh},${faceY} L${CX - rh},${faceY - lerp(0, 30, m)} C${CX - lerp(R, rh * 0.95, m)},${lerp(YI, faceY - 50, m)} ${CX - rs},${lerp(YI, YI + 150, m)} ${CX - rs},${YI} Z`;
      const off = ((YI - topY) / (faceY - topY));
      return `<defs><linearGradient id="${id}v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${K.top}"/><stop offset="${off.toFixed(3)}" stop-color="${K.top}"/><stop offset="${(off + 0.001).toFixed(3)}" stop-color="${K.bot}"/><stop offset="1" stop-color="${K.bot}"/></linearGradient></defs>` +
        `<path d="${d}" fill="url(#${id}v)" stroke="${K.ink}" stroke-width="4"/><line x1="${CX - rs}" y1="${YI}" x2="${CX + rs}" y2="${YI}" stroke="${K.ink}" stroke-width="2" opacity=".45"/>`; };
    const engineView = (o, t) => { const e = o.engine; let s = `<g opacity="${e}"><rect x="-1400" y="420" width="3880" height="680" fill="${C.slate}"/><rect x="-1400" y="1100" width="3880" height="1200" fill="${C.night}"/>`, valves = "";
      for (const [dx, ph0] of [[-900, 0.5], [0, 0], [900, 0.25], [-1800, 0.75], [1800, 0.75]]) {
        const cyc = (t - engine - 1.1) / 0.9 + ph0, ph = cyc * Math.PI * 2, lift = t < engine + 1.1 && dx === 0 ? 0 : Math.max(0, Math.sin(ph)) * 70;
        s += `<path d="M${368 + dx},1100 L${368 + dx},960 Q${368 + dx},780 ${560 + dx},730 L${960 + dx},700 L${960 + dx},860 L${760 + dx},900 Q${712 + dx},915 ${712 + dx},990 L${712 + dx},1100 Z" fill="#141C26"/>`;
        s += `<rect x="${510 + dx}" y="420" width="60" height="330" fill="${C.slate2}"/><rect x="${140 + dx}" y="1100" width="800" height="900" fill="#1A2330"/>`;
        const py = 1380 + Math.cos(ph) * 60;
        if (Math.cos(ph) < -0.55 && lift < 5) s += `<rect x="${150 + dx}" y="1105" width="780" height="${py - 1105}" fill="#FFD15A" opacity="${0.85 * clamp((-Math.cos(ph) - 0.55) / 0.3)}"/>`;   // combustion
        s += `<rect x="${160 + dx}" y="${py}" width="760" height="240" rx="10" fill="${K.jaw}"/><rect x="${470 + dx}" y="${py + 240}" width="140" height="500" fill="${K.jawD}"/>`;
        if (lift > 8) for (let k = 0; k < 9; k++) { const u = (t * 1.4 + k / 9) % 1;
          const x = u < 0.35 ? lerp(540 + (hash(k) - 0.5) * 300, 560, u / 0.35) : lerp(560, 960, (u - 0.35) / 0.65), y = u < 0.35 ? lerp(1250, 1060, u / 0.35) : lerp(1060, 780, (u - 0.35) / 0.65);
          s += `<circle cx="${x + dx}" cy="${y}" r="${30 - 12 * u}" fill="${C.orange}" opacity="${0.8 * (lift / 70)}"/>`; }
        if (dx !== 0) valves += `<g transform="translate(${135 + dx},${1100 - 1210 * 0.75 + lift}) scale(0.75)">${valveD(1, 0)}</g>`;
        else o.lift0 = lift;
      }
      const sc = lerp(1, 0.75, e);
      return s + valves + `</g><g transform="translate(${lerp(0, 135, e)},${lerp(0, 1100 - 1210 * 0.75, e) + (o.lift0 || 0) * e}) scale(${sc})">${valveD(1, 0)}</g>`; };
    // anneaux de repère sur les barres : ceux du haut descendent avec le mandrin (on voit la barre poussée dans le joint)
    const rings = (topY, o) => { let s = "";
      for (let y = topY + 60; y < YI - 40; y += 90) s += `<rect x="${CX - R}" y="${y}" width="${2 * R}" height="8" fill="#0B1119" opacity=".13"/>`;
      for (let y = YI + 70; y < BOT - 20; y += 90) s += `<rect x="${CX - R}" y="${y}" width="${2 * R}" height="8" fill="#0B1119" opacity=".09"/>`;
      return s; };
    // jets : quand le bourrelet grossit vite, du métal incandescent gicle des deux côtés du joint
    const jets = (o, t, rate) => { if (rate < 0.25) return ""; const k = clamp(rate / 1.2), f = o.flash, w = 62 * f; let s = "";
      for (let i = 0; i < 12; i++) { const side = i % 2 ? -1 : 1, sg = i % 4 < 2 ? -1 : 1, u = (t * 2.6 + hash(i + 900)) % 1;
        const x = CX + side * (R + w * 0.6 + 260 * k * u), y = YI + sg * (20 + 50 * hash(i + 950)) * (1 + u);
        s += `<ellipse cx="${x}" cy="${y}" rx="${(34 + 30 * k) * (1 - 0.6 * u)}" ry="${(12 + 8 * k) * (1 - 0.5 * u)}" fill="${u < 0.5 ? "#FFE08A" : C.orange}" opacity="${k * (1 - u)}"/>`; }
      return s; };
    return (t) => {
      const o = st(t); let s = "";
      const rate = (o.flash - st(Math.max(0, t - 0.06)).flash) / 0.06;
      if (o.engine > 0) { s += engineView(o, t); dyn.innerHTML = s; return; }
      s += `<g transform="translate(${o.shake},0)">`;
      if (o.morph > 0) {
        s += `<g opacity="${1 - o.morph}">${machine(400 - o.burn, o.ang)}</g>` + valveD(o.morph, o.burn);
        if (o.morph < 0.98) { // outil du tour qui descend le long du profil : la soupape est USINÉE, pas transformée
          const m = o.morph, faceY = lerp(BOT, YI + 250, m), ty = lerp(400 - o.burn, faceY - 20, m), u = clamp((ty - YI) / (faceY - YI));
          const rx = ty < YI ? lerp(R, 44, m) : lerp(lerp(R, 44, m), lerp(R, 230, m), u * u), x = CX + rx + 6;
          s += `<path d="M${x},${ty} L${x + 170},${ty - 60} L${x + 170},${ty + 60} Z" fill="${C.orange}"/>`;
          for (let i = 0; i < 6; i++) { const a = (t * 3.2 + i / 6) % 1;
            s += `<path d="M${x + 4},${ty} q${40 + 70 * a},${-60 * a} ${110 * a},${-170 * a}" stroke="${K.gray}" stroke-width="8" fill="none" opacity="${1 - a}"/>`; } }
      } else {
        const topY = 400 - o.burn;
        s += machine(topY, o.ang);
        if (o.section < 1) {
          s += `<g opacity="${1 - o.section}">` + bar(CX - R, CX + R, topY, YI, K.top, K.topD) + stripes(topY, YI, o.ang);
          s += bar(CX - R, CX + R, YI, BOT, K.bot, K.botD) + rings(topY, o) + heat(o) + collar(o) + flowLines(o, t) + jets(o, t, rate) + oxides(o, t) + burst(o);
          if (o.lathe > 0 && o.lathe < 1) { const x = CX + R + 80 + 40 * Math.sin(t * 20);
            s += `<path d="M${x},${YI - 40} L${x + 160},${YI - 90} L${x + 160},${YI + 90} L${x},${YI + 40} Z" fill="${C.orange}"/>`;
            for (let i = 0; i < 5; i++) { const a = (t * 3 + i / 5) % 1; s += `<path d="M${x - 10},${YI} q${30 + 60 * a},${-80 * a} ${90 * a},${-200 * a}" stroke="${K.gray}" stroke-width="7" fill="none" opacity="${1 - a}"/>`; } }
          s += `</g>`;
        }
        if (o.section > 0) s += `<g opacity="${o.section}">${section(o)}</g>`;
      }
      s += `</g>` + sparks(o, t);
      dyn.innerHTML = s;
    };
  }

  // ---- `hydrolock` : la voiture calée dans l'eau et le 2e démarrage (4/11, ép. 31), d'après l'épreuve muette v1.1
  // (/mnt/project-files/videos/epreuves/hydrolock/hydrolock_v1_1.html). Trois vues d'un même monde, heures ABSOLUES :
  // `view: "cabin"` habitacle de profil côté conducteur (siège libre pour `perso` in_scene seat, bouton START sur la
  // console, crue dehors, `hazard_at` feux de détresse) ; `view: "car"` la voiture arrêtée dans la rue inondée (`water`
  // keys = niveau de l'eau, `stall_at` les bulles du pot s'arrêtent, `cut_at` capot en coupe, `intake_at` l'eau entre par
  // la prise d'air et suit le conduit, `damage_at` moteur qui vire à l'orange) ; `view: "engine"` un cylindre en coupe
  // (`duct_at` l'eau avance dans le conduit, `crank_at` → `close_at` admission, `squeeze_at` compression, `touch_at`
  // l'eau touche la culasse et le piston s'arrête, `bend_at` la bielle plie ; `mirror` = conduit qui vient de la droite).
  function hydrolock(g, sh) {
    const view = sh.view || "engine", id = "hy" + (++gid);
    const K = { bg2: "#132033", slateD: "#1A2638", steel: "#A9B4C2", steelD: "#6E7B8C", win: "#F2D9A6" };
    const seg = (t, a, b) => (a == null ? 0 : clamp((t - a) / (b - a)));
    const ez = (u) => ease.io(clamp(u));
    const hash = (n) => { const x = Math.sin(n * 127.1 + 3.7) * 43758.5453; return x - Math.floor(x); };
    const wave = (x0, x1, y, amp, t, k = 28, sp = 3) => { let d = `M${x0},${y + 2000} L${x0},${y}`;
      for (let x = x0; x <= x1; x += 12) d += ` L${x},${y + amp * Math.sin(x / k + t * sp) + amp * 0.5 * Math.sin(x / (k * 0.43) - t * sp * 1.7)}`;
      return d + ` L${x1},${y + 2000} Z`; };
    S("rect", { x: -400, y: -600, width: 1880, height: 2600, fill: C.night }, g);
    const dyn = S("g", {}, g);
    // ------------------------------------------------ habitacle (conducteur de profil, regarde à droite)
    if (view === "cabin") {
      const BX = sh.button_x ?? 712, BY = sh.button_y ?? 940;
      return (t) => {
        const fl = sh.flood ?? 850;
        let s = "";
        // dehors (vitre de portière + pare-brise) : nuit, maisons lointaines, crue qui ondule
        s += `<rect x="-400" y="300" width="1880" height="900" fill="${C.night2}"/>`;
        for (let i = 0; i < 6; i++) { const x = -300 + i * 260; s += `<rect x="${x}" y="${600 - 60 * hash(i)}" width="180" height="${300}" fill="${C.slate}"/>`;
          s += `<rect x="${x + 40}" y="${650 - 60 * hash(i)}" width="34" height="40" fill="${K.win}" opacity=".55"/>`; }
        s += `<path d="${wave(-400, 1480, fl, 9, t)}" fill="${C.cold2}" opacity=".9"/>`;
        s += `<path d="${wave(-400, 1480, fl + 14, 6, t + 1.3, 20, 4)}" fill="${C.cold}" opacity=".35"/>`;
        for (let k = 0; k < 8; k++) { const x = ((hash(k) * 1500 + t * 60 * (0.5 + hash(k + 3))) % 1500) - 300; s += `<rect x="${x}" y="${fl + 18 + 40 * hash(k + 9)}" width="${50 + 60 * hash(k + 5)}" height="5" rx="2" fill="${C.cream}" opacity=".35"/>`; }
        // pluie dehors seulement (jamais dans l'habitacle)
        for (let k = 0; k < 40; k++) { const v = 1500 + 600 * hash(k + 20), y = ((hash(k + 30) * 1300 + t * v) % 1300) + 260, x = hash(k + 40) * 1600 - 300 - (y - 260) * 0.25;
          s += `<rect x="${x}" y="${y}" width="4" height="${50 + 30 * hash(k)}" rx="2" fill="${C.cold}" opacity="${0.25 + 0.25 * hash(k + 50)}" transform="rotate(14 ${x} ${y})"/>`; }
        // feux de détresse : reflets orange sur l'eau
        const hz = sh.hazard_at != null && t >= sh.hazard_at ? (Math.floor((t - sh.hazard_at) * 2.6) % 2 === 0 ? 1 : 0) : 0;
        if (hz) s += `<rect x="-400" y="${fl - 6}" width="1880" height="60" fill="${C.orange}" opacity=".22"/>`;
        // caisse : toit, montant, portière, tableau de bord, console, plancher
        s += `<rect x="-400" y="380" width="1300" height="92" rx="12" fill="${C.slate}"/>`;
        s += `<path d="M-400 300 L1480 300 L1480 380 L-400 380 Z" fill="${C.night}"/>`;
        s += `<path d="M560 470 L840 900 L900 900 L620 470 Z" fill="${C.slate}"/>`;                     // montant A
        s += `<rect x="-400" y="900" width="1200" height="1200" fill="${C.slate}"/>`;                       // portière
        s += `<rect x="-400" y="900" width="1000" height="22" fill="${C.slate2}"/>`;
        s += `<rect x="-400" y="1080" width="980" height="70" rx="20" fill="${C.slate2}"/>`;
        s += `<path d="M600 700 L1480 640 L1480 1600 L700 1600 C640 1400 600 1150 600 700 Z" fill="${C.slate}"/>`; // planche de bord
        s += `<path d="M600 700 L1480 640 L1480 690 L610 748 Z" fill="${C.slate2}"/>`;
        // console : bouton START (crème, anneau qui pulse = il appelle le doigt), bouton détresse
        const pulse = sh.glow === false ? 0 : 0.5 + 0.5 * Math.sin(t * 6);
        s += `<rect x="${BX - 72}" y="${BY - 82}" width="144" height="330" rx="26" fill="${C.slate2}"/>`;
        s += `<circle cx="${BX}" cy="${BY}" r="${62 + 10 * pulse}" fill="${C.cream}" opacity="${0.12 + 0.2 * pulse}"/>`;
        s += `<circle cx="${BX}" cy="${BY}" r="50" fill="${C.night}"/><circle cx="${BX}" cy="${BY}" r="50" fill="none" stroke="${C.cream}" stroke-width="6"/>`;
        s += `<text x="${BX}" y="${BY - 6}" text-anchor="middle" fill="${C.cream}" font-family="Inter Display" font-weight="900" font-size="20" letter-spacing="1">ENGINE</text>`;
        s += `<text x="${BX}" y="${BY + 20}" text-anchor="middle" fill="${C.cream}" font-family="Inter Display" font-weight="900" font-size="22" letter-spacing="1">START</text>`;
        const HX = BX, HY = BY + 150;
        s += `<path d="M${HX},${HY - 30} L${HX + 32},${HY + 24} L${HX - 32},${HY + 24} Z" fill="${hz ? C.orange : "none"}" stroke="${hz ? C.orange : C.cream2}" stroke-width="7" stroke-linejoin="round"/>`;
        if (hz) s += `<circle cx="${HX}" cy="${HY}" r="64" fill="${C.orange}" opacity=".25"/>`;
        // volant de profil (ellipse fine) et colonne
        s += `<path d="M640 760 L520 720" stroke="${C.slate2}" stroke-width="34" stroke-linecap="round"/>`;
        s += `<ellipse cx="505" cy="715" rx="26" ry="150" fill="none" stroke="${C.mist}" stroke-width="22" transform="rotate(-24 505 715)"/>`;
        // siège
        s += `<path d="M60 1140 L420 1140 C470 1140 480 1170 470 1200 L450 1260 L50 1260 C10 1260 0 1230 10 1200 Z" fill="${C.slate2}"/>`;
        s += `<path d="M120 640 L220 640 L250 1150 L120 1150 C80 1050 80 850 120 640 Z" fill="${C.slate2}"/>`;
        s += `<rect x="110" y="540" width="120" height="110" rx="40" fill="${C.slate2}"/>`;
        s += `<rect x="-400" y="1440" width="1880" height="1000" fill="#121C2E"/>`;
        dyn.innerHTML = s;
      };
    }
    // ------------------------------------------------ voiture arrêtée dans la rue inondée
    if (view === "car") {
      const back = S("g", {}, g); g.appendChild(dyn);
      const CXo = sh.car_x ?? 140, CYo = 1000;
      // décor fixe : maisons, lampadaire, route sous l'eau
      for (let i = 0; i < 6; i++) { const x = -360 + i * 330; S("rect", { x, y: 760 - 90 * hash(i + 2), width: 260, height: 560, fill: C.slate }, back);
        S("path", { d: `M${x - 20} ${760 - 90 * hash(i + 2)} L${x + 130} ${640 - 90 * hash(i + 2)} L${x + 280} ${760 - 90 * hash(i + 2)} Z`, fill: C.slate }, back);
        S("rect", { x: x + 50, y: 830 - 90 * hash(i + 2), width: 50, height: 60, fill: K.win, opacity: 0.6 }, back);
        S("rect", { x: x + 150, y: 830 - 90 * hash(i + 2), width: 50, height: 60, fill: K.win, opacity: hash(i) > 0.5 ? 0.6 : 0.15 }, back); }
      S("rect", { x: 1010, y: 620, width: 14, height: 700, fill: C.mist }, back);
      S("circle", { cx: 1017, cy: 620, r: 90, fill: K.win, opacity: 0.12 }, back);
      S("rect", { x: -400, y: 1300, width: 1880, height: 700, fill: C.road }, back);
      const carG = S("g", { transform: `translate(${CXo} ${CYo})` }, back);
      const vc = car(carG);
      const cutG = S("g", { transform: `translate(${CXo} ${CYo})` }, back);
      const over = S("g", {}, g);   // eau par-dessus la voiture
      return (t) => {
        const wy = kf(sh.water, t, "v", 1235);
        vc.set(t, { lights: 0.45, roll: 0 });
        // capot en coupe : moteur (bloc + un cylindre), boîte à air, prise d'air basse derrière le pare-chocs, conduit
        const cu = sh.cut_at != null ? prog(t, sh.cut_at, 0.6) : (sh.cut ? 1 : 0);
        const dmg = sh.damage_at != null ? prog(t, sh.damage_at, 0.5) : 0;
        let c = "";
        if (cu > 0) {
          c += `<g opacity="${cu}"><path d="M600 128 L632 124 C664 134 718 140 752 150 C778 158 790 174 792 200 L794 246 L600 246 Z" fill="${C.night2}"/>`;
          c += `<path d="M632 124 C664 134 718 140 752 150 C778 158 790 174 792 200" fill="none" stroke="${C.cream}" stroke-width="4" stroke-dasharray="14 10" opacity=".7"/>`;
          const blk = dmg > 0 ? mix(C.mist, C.orange, dmg * (0.75 + 0.25 * Math.sin(t * 10))) : C.mist;
          c += `<rect x="606" y="148" width="92" height="94" rx="10" fill="${blk}"/><rect x="630" y="156" width="44" height="60" rx="6" fill="${C.night2}"/>`;
          c += `<rect x="634" y="${190 + 14 * Math.sin(t * (sh.crank_at != null && t > sh.crank_at ? 30 : 0))}" width="36" height="22" rx="4" fill="${C.cream2}"/>`;
          c += `<rect x="714" y="150" width="60" height="44" rx="8" fill="${C.cream2}"/>`;                                   // boîte à air
          c += `<path d="M762 194 L762 226 C762 236 770 240 782 240" stroke="${C.cream2}" stroke-width="20" fill="none"/>`;    // prise d'air basse
          c += `<path d="M714 170 C700 170 690 160 676 156" stroke="${C.cream2}" stroke-width="18" fill="none"/>`;              // conduit vers le moteur
          // eau dans la prise d'air puis le conduit
          const ia = sh.intake_at != null ? ez(seg(t, sh.intake_at, sh.intake_at + 1.4)) : 0;
          if (ia > 0) { const P = "M786 240 C770 240 762 236 762 226 L762 194 L744 194 L744 172 L714 170 C700 170 690 160 676 156";
            c += `<path d="${P}" stroke="${C.cold}" stroke-width="12" fill="none" stroke-dasharray="${ia * 190} 400" stroke-linecap="round"/>`;
            c += `<rect x="716" y="${194 - 40 * clamp(ia * 2 - 0.6)}" width="56" height="${40 * clamp(ia * 2 - 0.6)}" fill="${C.cold}" opacity=".85"/>`; }
          c += `</g>`;
        }
        cutG.innerHTML = c;
        // eau : surface ondulée, voiture « dans » l'eau (voile cyan), bulles du pot jusqu'au calage
        let s = `<path d="${wave(-400, 1480, wy, 7, t)}" fill="${C.cold2}" opacity=".62"/>`;
        s += `<path d="${wave(-400, 1480, wy, 7, t).replace(/ Z$/, "")}" fill="none" stroke="${C.cold}" stroke-width="5" opacity=".9"/>`;
        for (let k = 0; k < 10; k++) { const x = ((hash(k) * 1500 + t * 50 * (0.5 + hash(k + 3))) % 1500) - 300; s += `<rect x="${x}" y="${wy + 26 + 70 * hash(k + 9)}" width="${50 + 70 * hash(k + 5)}" height="5" rx="2" fill="${C.cream}" opacity=".3"/>`; }
        const bub = sh.stall_at != null ? 1 - seg(t, sh.stall_at, sh.stall_at + 0.4) : 0;
        if (bub > 0) for (let k = 0; k < 7; k++) { const u = (t * 1.6 + k / 7) % 1; const bx = CXo + 30 - 30 * u + 8 * Math.sin(t * 9 + k), by = lerp(CYo + 262, wy, u);
          s += `<circle cx="${bx}" cy="${by}" r="${8 + 8 * u}" fill="none" stroke="${C.cream}" stroke-width="4" opacity="${bub * (1 - u * 0.6)}"/>`; }
        // vaguelettes contre la carrosserie
        for (const x of [CXo + 20, CXo + 790]) s += `<path d="M${x - 40} ${wy} q20 ${-14 - 6 * Math.sin(t * 5)} 40 0 q20 ${-14 - 6 * Math.sin(t * 5 + 1)} 40 0" stroke="${C.cream}" stroke-width="5" fill="none" opacity=".5"/>`;
        over.innerHTML = s;
      };
    }
    // ------------------------------------------------ un cylindre en coupe (épreuve v1.1)
    const CX = 540, BORE = 300, X0 = CX - BORE / 2, X1 = CX + BORE / 2, DECK = 560, ROOF = 500, CY = 1180, R = 120, L = 420, PIN = 95, PH = 160, HW = 92, XV = CX - 70, XE = CX + 70;
    const crownAt = (th) => CY - (R * Math.cos(th) + Math.sqrt(L * L - R * R * Math.sin(th) ** 2)) - PIN;
    let thLock = Math.PI; for (let a = Math.PI; a < 2 * Math.PI; a += 0.001) if (crownAt(a) - HW <= DECK - 8) { thLock = a; break; }
    const DELTA = 0.55, mir = !!sh.mirror;
    const T = { duct: sh.duct_at ?? -10, crank: sh.crank_at ?? -10, close: sh.close_at, squeeze: sh.squeeze_at, touch: sh.touch_at, bend: sh.bend_at };
    if (T.close == null) T.close = T.crank + 1.8;
    if (T.squeeze == null) T.squeeze = T.close + 0.2;
    if (T.touch == null) T.touch = T.squeeze + 1.0;
    const DUCT = `M -60 420 L 250 420 C 330 420 380 430 410 470 C 430 495 440 515 ${XV} 535`, DL = 560;
    const X = (x) => (mir ? 1080 - x : x);
    const st = (t) => {
      const o = {};
      if (t < T.close) o.th = lerp(0.05, Math.PI, seg(t, T.crank, T.close - 0.1));
      else o.th = Math.PI + Math.pow(seg(t, T.squeeze, T.touch), 1.15) * (thLock - Math.PI);
      o.crown = crownAt(Math.min(o.th, thLock));
      o.bend = T.bend != null ? ez(seg(t, T.bend, T.bend + 0.18)) : 0;
      if (o.bend > 0) o.th = thLock + DELTA * o.bend;
      o.valve = t < T.close ? ez(seg(t, T.crank, T.crank + 0.3)) : 1 - ez(seg(t, T.close, T.close + 0.2));
      o.duct = ez(seg(t, T.duct, T.duct + 0.9));
      o.pour = t > T.crank + 0.5 && t < T.close + 0.1 ? Math.min(1, seg(t, T.crank + 0.5, T.crank + 0.7)) * (1 - seg(t, T.close - 0.1, T.close + 0.1)) : 0;
      o.water = (sh.full ? 1 : ez(seg(t, T.crank + 0.6, T.close))) * HW;
      o.press = t > T.squeeze ? ez(seg(t, T.squeeze, T.touch)) : 0;
      o.strain = t >= T.touch && (T.bend == null || t < T.bend + 0.2) ? 1 : 0;   // le vilebrequin force, rien ne bouge
      o.shake = o.bend > 0 && t < T.bend + 0.6 ? Math.sin((t - T.bend) * 90) * 14 * (1 - seg(t, T.bend, T.bend + 0.6)) : o.strain ? Math.sin(t * 70) * 2.5 : 0;
      o.flash = T.bend != null && t >= T.bend && t < T.bend + 0.35 ? 1 - seg(t, T.bend, T.bend + 0.35) : 0;
      return o;
    };
    const rodPath = (px, py, qx, qy) => { const dx = qx - px, dy = qy - py, c = Math.hypot(dx, dy), sag = Math.sqrt(Math.max(0, 3 * c * (L - c) / 8)),
      mx = (px + qx) / 2, my = (py + qy) / 2, nx = -dy / c, ny = dx / c, k = sag * 2; return `M${px},${py} Q${mx + nx * k},${my + ny * k} ${qx},${qy}`; };
    return (t) => {
      const o = st(t); let s = "", txt = "";
      s += `<rect x="${X0 - 110}" y="${DECK}" width="${BORE + 220}" height="${1000 - DECK}" rx="10" fill="${C.slate}"/>`;
      s += `<path d="M${X0 - 110},1000 L${X0 - 170},1260 Q${CX},1440 ${X1 + 170},1260 L${X1 + 110},1000 Z" fill="${C.slate}"/>`;
      s += `<rect x="${X0}" y="${DECK}" width="${BORE}" height="${1010 - DECK}" fill="${K.bg2}"/>`;
      s += `<path d="M${X0 - 60},1010 L${X0 - 110},1240 Q${CX},1380 ${X1 + 110},1240 L${X1 + 60},1010 Z" fill="${K.bg2}"/>`;
      for (let y = DECK + 20; y < 1000; y += 34) s += `<line x1="${X0 - 100}" y1="${y}" x2="${X0 - 20}" y2="${y - 40}" stroke="${K.slateD}" stroke-width="8"/><line x1="${X1 + 20}" y1="${y}" x2="${X1 + 100}" y2="${y - 40}" stroke="${K.slateD}" stroke-width="8"/>`;
      s += `<path d="M${X0 - 130},${DECK} L${X0 - 130},330 L${X1 + 150},330 L${X1 + 150},${DECK} L${X1},${DECK} L${X1 - 40},${ROOF} L${X0 + 40},${ROOF} L${X0},${DECK} Z" fill="${C.mist}"/>`;
      s += `<path d="M${XE} 535 C ${XE + 40} 480 ${XE + 80} 430 1140 420" stroke="${K.bg2}" stroke-width="64" fill="none"/>`;
      s += `<path d="${DUCT}" stroke="${K.bg2}" stroke-width="78" fill="none"/>`;
      const front = o.duct * DL;
      if (front > 1) {
        s += `<path d="${DUCT}" stroke="${C.cold2}" stroke-width="58" fill="none" stroke-dasharray="${front} ${DL + 400}"/>`;
        s += `<path d="${DUCT}" stroke="${C.cold}" stroke-width="40" fill="none" stroke-dasharray="${front} ${DL + 400}"/>`;
        const flowing = t < T.close + 0.2 ? 1 : 0.25;
        for (let k = 0; k < 7; k++) { const u = ((t * 0.9 + k / 7) % 1) * front; s += `<path d="${DUCT}" stroke="#fff" stroke-width="6" stroke-linecap="round" fill="none" opacity="${0.55 * flowing}" stroke-dasharray="1 ${u} 34 ${DL + 400}"/>`; }
      }
      const lift = 34 * o.valve;
      s += `<rect x="${XV - 9}" y="300" width="18" height="${235 + lift}" fill="${K.steel}"/>`;
      s += `<path d="M${XV - 46},${DECK - 10 + lift} L${XV + 46},${DECK - 10 + lift} L${XV + 14},${DECK - 34 + lift} L${XV - 14},${DECK - 34 + lift} Z" fill="${K.steel}"/>`;
      s += `<rect x="${XE - 9}" y="300" width="18" height="235" fill="${K.steelD}"/>`;
      s += `<path d="M${XE - 46},${DECK - 10} L${XE + 46},${DECK - 10} L${XE + 14},${DECK - 34} L${XE - 14},${DECK - 34} Z" fill="${K.steelD}"/>`;
      const cpx = CX + R * Math.sin(o.th), cpy = CY - R * Math.cos(o.th);
      s += `<circle cx="${CX}" cy="${CY}" r="${R + 60}" fill="${C.mist}" opacity=".9"/>`;
      s += `<path d="M${CX},${CY} m-150,0 a150,150 0 0,0 300,0 Z" fill="${K.slateD}" transform="rotate(${o.th * 180 / Math.PI} ${CX} ${CY})"/>`;
      s += `<circle cx="${CX}" cy="${CY}" r="34" fill="${K.steelD}"/>`;
      const cw = o.crown, py = cw + PIN, rp = rodPath(CX, py, cpx, cpy);
      if (o.bend > 0) s += `<path d="${rp}" stroke="${C.orange}" stroke-width="70" fill="none" opacity="${0.25 * o.bend + 0.25 * o.flash}" stroke-linecap="round"/>`;
      s += `<path d="${rp}" stroke="${o.bend > 0 ? C.orange : K.steel}" stroke-width="44" fill="none" stroke-linecap="round"/>`;
      s += `<path d="${rp}" stroke="#fff" stroke-width="8" fill="none" opacity=".25" stroke-linecap="round" transform="translate(-10 0)"/>`;
      s += `<circle cx="${cpx}" cy="${cpy}" r="44" fill="${K.steel}"/><circle cx="${cpx}" cy="${cpy}" r="16" fill="${K.steelD}"/>`;
      s += `<rect x="${X0 + 6}" y="${cw}" width="${BORE - 12}" height="${PH}" rx="8" fill="${C.cream2}"/><rect x="${X0 + 6}" y="${cw}" width="${BORE - 12}" height="22" rx="6" fill="${C.cream}"/>`;
      for (let k = 0; k < 3; k++) s += `<rect x="${X0 + 6}" y="${cw + 30 + k * 16}" width="${BORE - 12}" height="6" fill="${K.steelD}"/>`;
      s += `<circle cx="${CX}" cy="${py}" r="26" fill="${K.steelD}"/>`;
      if (o.water > 1) { const top = cw - o.water, amp = o.strain || o.bend > 0 ? 1.5 : 7 * (1 - o.press * 0.7);
        let d = `M${X0},${cw} L${X0},${top} `; for (let x = X0; x <= X1; x += 10) d += `L${x},${top + amp * Math.sin(x / 28 + t * 9)} `;
        s += `<path d="${d}L${X1},${cw} Z" fill="${C.cold}"/><rect x="${X0}" y="${cw - o.water * 0.45}" width="${BORE}" height="${o.water * 0.45}" fill="${C.cold2}" opacity=".45"/>`;
        if (o.press > 0.3) { const a = (o.press - 0.3) / 0.7; for (let k = 1; k < 4; k++) { const y = top + o.water * k / 4 + Math.sin(t * 70 + k) * (o.strain ? 2 : 0.6);
          s += `<line x1="${X0 + 14}" y1="${y}" x2="${X1 - 14}" y2="${y}" stroke="#fff" stroke-width="4" opacity="${0.5 * a}"/>`; } }
        for (let k = 0; k < 6; k++) { const bx = X0 + 20 + hash(k) * (BORE - 40), by = cw - ((t * 60 + hash(k + 9) * 80) % Math.max(8, o.water - 6)); s += `<circle cx="${bx}" cy="${by}" r="${4 + hash(k + 3) * 5}" fill="#fff" opacity=".5"/>`; }
        if (sh.labels !== false && o.water > HW * 0.7) txt += `<text x="${X(CX)}" y="${top + o.water / 2 + 14}" text-anchor="middle" fill="${C.night}" font-family="Inter Display" font-weight="900" font-size="40" letter-spacing="4">WATER</text>`; }
      if (o.pour > 0) { const top = DECK - 10 + lift, bot = cw - o.water;
        for (let k = 0; k < 9; k++) { const u = (t * 2.2 + k / 9) % 1, y = lerp(top, bot, u), x = XV + lerp(-30, 30, hash(k)) + u * 30; s += `<ellipse cx="${x}" cy="${y}" rx="${10 * o.pour}" ry="${18 * o.pour}" fill="${C.cold}"/>`; }
        s += `<path d="M${XV - 40},${top} Q${XV - 10},${(top + bot) / 2} ${XV - 20},${bot} L${XV + 40},${bot} Q${XV + 30},${(top + bot) / 2} ${XV + 40},${top} Z" fill="${C.cold}" opacity="${0.55 * o.pour}"/>`; }
      { const wt = cw - o.water, gap = Math.max(0, wt - ROOF);
        if (gap > 4 && t >= T.close) { for (let k = 0; k < 26; k++) { const x = X0 + 16 + hash(k + 40) * (BORE - 32), y = ROOF + 8 + hash(k + 70) * (gap - 14);
          s += `<circle cx="${x + Math.sin(t * 5 + k) * 3}" cy="${y}" r="${4 + 3 * o.press}" fill="${C.cream}" opacity="${0.35 + 0.4 * o.press}"/>`; }
          if (sh.labels !== false && gap > 46) txt += `<text x="${X(CX)}" y="${ROOF + gap / 2 + 13}" text-anchor="middle" fill="${C.cream}" font-family="Inter Display" font-weight="900" font-size="${Math.min(40, gap * 0.55)}" letter-spacing="4" opacity="${0.9}">AIR</text>`; } }
      if (o.press > 0.05 && (T.bend == null || t < T.bend + 0.6)) { const a = Math.min(1, o.press * 1.4) * (T.bend != null && t > T.bend ? 1 - seg(t, T.bend + 0.2, T.bend + 0.6) : 1);
        for (const dx of [-90, 90]) { const x = CX + dx, y1 = cw + PH - 10 + (o.strain ? 6 * Math.sin(t * 40) : 0);
          s += `<path d="M${x},${y1 + 100} L${x},${y1 + 10} M${x - 22},${y1 + 34} L${x},${y1 + 6} L${x + 22},${y1 + 34}" stroke="${C.cream}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="${a}"/>`; } }
      if (o.flash > 0) { const mx = (CX + cpx) / 2, my = (py + cpy) / 2;
        for (let k = 0; k < 10; k++) { const a = k / 10 * 2 * Math.PI, r0 = 70 + 40 * (1 - o.flash), r1 = r0 + 60 * o.flash;
          s += `<line x1="${mx + r0 * Math.cos(a)}" y1="${my + r0 * Math.sin(a)}" x2="${mx + r1 * Math.cos(a)}" y2="${my + r1 * Math.sin(a)}" stroke="${C.cream}" stroke-width="10" stroke-linecap="round" opacity="${o.flash}"/>`; } }
      let out = `<g transform="translate(${o.shake},0)"><g transform="${mir ? "translate(1080 0) scale(-1 1)" : ""}">${s}</g>${txt}</g>`;
      if (o.flash > 0) out += `<rect x="-400" y="-600" width="1880" height="2600" fill="#fff" opacity="${0.12 * o.flash}"/>`;
      dyn.innerHTML = out;
    };
  }

  // ---- `parkpawl` : le verrou de stationnement (parking pawl) et le « torque lock » en pente (5/11, ép. 32). Heures
  // ABSOLUES, identiques sur tous les plans : l'état du monde se recalcule depuis t. Deux prises du même stationnement :
  // prise 1 (`release_at` le pied quitte le frein → la voiture recule de `roll` px → `clunk_at` le cliquet la retient,
  // à-coup, CLUNK), `rewind_at` (rembobinage `rewind_dur` s : la voiture remonte, stries, ◀◀), prise 2 (`hold_at` frein
  // de stationnement serré, `release2_at` le pied quitte le frein : la voiture ne bouge pas, le frein arrière prend la
  // charge). Vues : `hill` (la voiture de profil dans une rue en pente, `xray_at` cercle de radiographie sur la boîte,
  // `arrow_at` flèche du poids, `brakering` frein arrière qui tient), `console` (sélecteur P R N D, levier de frein de
  // stationnement, voyant (P), patte de UH, fenêtre sur la pente ; `shift` keys 0 = P … 3 = D, `hand` keys, `stuck_at`
  // le levier résiste), `pawl` (roue de stationnement dentée et cliquet en gros plan, point d'effort orange), `compare`
  // (les deux prises l'une au-dessus de l'autre, même cadrage).
  function parkpawl(g, sh) {
    const view = sh.view || "hill";
    const A = sh.slope ?? 8, RAD = (A * Math.PI) / 180, TAN = Math.tan(RAD);
    const ROLL = sh.roll ?? 34;
    const hash = (n) => { const x = Math.sin(n * 127.1 + 3.7) * 43758.5453; return x - Math.floor(x); };
    const seg = (t, a, b) => (a == null ? 0 : clamp((t - a) / (b - a)));
    const W = { rel: sh.release_at, clk: sh.clunk_at, rw: sh.rewind_at, rwd: sh.rewind_dur ?? 1.0, hold: sh.hold_at, rel2: sh.release2_at };
    if (W.clk == null && W.rel != null) W.clk = W.rel + 0.35;
    // état commun : roll = recul (px) ; load = charge sur le cliquet 0-1 ; brake = charge sur le frein arrière 0-1 ;
    // jolt = à-coup (décroissant) ; rw = 0-1 pendant le rembobinage ; take = 1 ou 2
    const state = (t) => {
      const o = { roll: 0, load: 0, brake: 0, jolt: 0, rw: 0, take: 1, flash: 0 };
      if (W.rel != null && t >= W.rel) {
        o.roll = ROLL * ease.in(seg(t, W.rel, W.clk));
        if (t >= W.clk) { o.roll = ROLL; o.load = 1; const u = t - W.clk; o.jolt = Math.exp(-u * 7) * Math.sin(u * 46); o.flash = u < 0.3 ? 1 - u / 0.3 : 0; }
      }
      if (sh.take2 || (W.rw != null && t >= W.rw)) {
        const u = W.rw != null ? seg(t, W.rw, W.rw + W.rwd) : 1;
        o.rw = W.rw != null && t < W.rw + W.rwd ? 1 : 0;
        o.roll = ROLL * (1 - ease.io(u)); o.load = (1 - u) * (o.rw ? 1 : 0); o.jolt = 0; o.flash = 0;
        if (u >= 1 || sh.take2) { o.take = 2; o.roll = 0; o.load = 0;
          if (W.rel2 != null && t >= W.rel2) { o.roll = 3 * ease.out(seg(t, W.rel2, W.rel2 + 0.5)); o.brake = ease.out(seg(t, W.rel2, W.rel2 + 0.3)); } }
      }
      // `hit_at` (vue pawl) : rappel visuel de l'à-coup sur le mot « clunk » (même secousse, même éclat)
      if (sh.hit_at != null && t >= sh.hit_at && o.load > 0.5) { const u = t - sh.hit_at; o.jolt += Math.exp(-u * 7) * Math.sin(u * 46); if (u < 0.3) o.flash = Math.max(o.flash, 1 - u / 0.3); }
      return o;
    };
    // ------------------------------------------------ roue de stationnement + cliquet (origine = centre de la roue)
    // rot = rotation de la roue en degrés (le jeu fait ~4° avant que la dent touche le cliquet), load 0-1, jolt
    const N = 12, RO = 300, RR = 238, PITCH = 360 / N;
    const pawlSvg = (rot, load, jolt, flash, t, lw = 1) => {
      let s = "";
      // carter de boîte (fond) et arbre
      s += `<circle r="${RO + 70}" fill="${C.slate}"/><circle r="${RO + 70}" fill="none" stroke="${C.slate2}" stroke-width="${10 * lw}"/>`;
      // dents : une dent centrée tous les 30°, creux centré en haut (−90°) quand rot = 0
      let d = "";
      const P = (r, a) => [r * Math.cos((a * Math.PI) / 180), r * Math.sin((a * Math.PI) / 180)];
      for (let k = 0; k < N; k++) {
        const c = -90 + PITCH / 2 + k * PITCH + rot, h1 = 6.5, h0 = 9.5;   // dent : flancs inclinés
        const pts = [P(RR, c - h0), P(RO, c - h1), P(RO, c + h1), P(RR, c + h0), P(RR, c + PITCH - h0)];
        d += (k ? " L" : "M") + pts.map((p) => p.map((v) => v.toFixed(1)).join(",")).join(" L");
      }
      s += `<path d="${d} Z" fill="${C.cream2}" stroke="${C.night}" stroke-width="${6 * lw}" stroke-linejoin="round"/>`;
      s += `<circle r="${RR - 40}" fill="${C.mist}"/><circle r="${RR - 40}" fill="none" stroke="${C.cream2}" stroke-width="${6 * lw}" opacity=".5"/>`;
      for (let k = 0; k < 6; k++) { const [x, y] = P(RR - 110, k * 60 + rot); s += `<circle cx="${x}" cy="${y}" r="26" fill="${C.slate}"/>`; }
      s += `<circle r="70" fill="${C.slate2}"/><circle r="70" fill="none" stroke="${C.cream2}" stroke-width="${6 * lw}"/>`;
      for (let k = 0; k < 8; k++) { const [x, y] = P(70, k * 45 + rot); const [x2, y2] = P(50, k * 45 + rot); s += `<line x1="${x}" y1="${y}" x2="${x2}" y2="${y2}" stroke="${C.cream2}" stroke-width="${8 * lw}"/>`; }
      // cliquet : bras qui pivote à gauche, dent qui descend dans le creux du haut
      const jy = jolt * 6;
      const tipY = -RR - 6;
      const pw = `M-330,${-RO - 98} L-60,${-RO - 70} C-40,${-RO - 68} -30,${-RO - 60} -28,${-RO - 46} L-26,${tipY} L26,${tipY} L30,${-RO - 70} C34,${-RO - 96} 40,${-RO - 110} 80,${-RO - 116} L-330,${-RO - 150} Z`;
      s += `<g transform="translate(0 ${jy})">`;
      s += `<path d="${pw}" fill="${load > 0.05 ? mix(C.steelL || "#A9B4C2", C.orange, 0) : "#A9B4C2"}" stroke="${C.night}" stroke-width="${6 * lw}" stroke-linejoin="round"/>`;
      s += `<circle cx="-330" cy="${-RO - 124}" r="34" fill="${C.slate2}" stroke="${C.night}" stroke-width="${6 * lw}"/><circle cx="-330" cy="${-RO - 124}" r="12" fill="${C.cream2}"/>`;
      // came d'actionnement (tige qui pousse le cliquet vers le bas)
      s += `<rect x="60" y="${-RO - 190}" width="300" height="34" rx="12" fill="${C.slate2}" stroke="${C.night}" stroke-width="${5 * lw}"/>`;
      s += `<path d="M60,${-RO - 196} L120,${-RO - 196} L80,${-RO - 116} L40,${-RO - 116} Z" fill="${C.mist}" stroke="${C.night}" stroke-width="${5 * lw}"/>`;
      s += `</g>`;
      // point d'effort : la dent de la roue appuie sur le flanc droit du cliquet (orange) ; lignes de tension
      if (load > 0.02) {
        const cx = 30, cy = -RR - 30;
        s += `<circle cx="${cx}" cy="${cy}" r="${44 + 10 * Math.sin(t * 9)}" fill="${C.orange}" opacity="${0.35 * load}"/>`;
        s += `<path d="M${cx - 4},${cy - 46} L${cx - 4},${cy + 40}" stroke="${C.orange}" stroke-width="${16 * lw}" stroke-linecap="round" opacity="${load}"/>`;
        for (let k = 0; k < 3; k++) { const a = -20 + k * 20; const r0 = 58, r1 = 82 + 10 * flash;
          s += `<line x1="${cx + r0 * Math.cos(a * Math.PI / 180)}" y1="${cy + r0 * Math.sin(a * Math.PI / 180)}" x2="${cx + r1 * Math.cos(a * Math.PI / 180)}" y2="${cy + r1 * Math.sin(a * Math.PI / 180)}" stroke="${C.orange}" stroke-width="${9 * lw}" stroke-linecap="round" opacity="${load}"/>`; }
        // flèche courbe : le poids de la voiture qui fait tourner la roue contre le cliquet
        const r = RO + 40, a0 = -20, a1 = -78;
        const [x0, y0] = P(r, a0), [x1, y1] = P(r, a1);
        s += `<path d="M${x0},${y0} A${r},${r} 0 0 0 ${x1},${y1}" fill="none" stroke="${C.orange}" stroke-width="${22 * lw}" stroke-linecap="round" opacity="${load}"/>`;
        const [hx, hy] = P(r, a1 - 6), [bx, by] = P(r - 34, a1 + 4), [cx2, cy2] = P(r + 34, a1 + 4);
        s += `<path d="M${hx},${hy} L${bx},${by} L${cx2},${cy2} Z" fill="${C.orange}" opacity="${load}"/>`;
      }
      return s;
    };
    const gearRot = (o) => -((o.roll / ROLL) * 4.6 + o.jolt * 0.8);   // le jeu entre dent et cliquet
    // ------------------------------------------------ décor de la rue en pente (jour)
    const G0 = sh.ground_y ?? 1320;                         // sol de la route au centre (x 540)
    const gy = (x) => G0 - (x - 540) * TAN;
    const hillBg = (seed = 3, yoff = 0, x0 = -400, x1 = 1480) => {
      let s = "";
      const id = "pk" + (++gid);
      s += `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${DAY.sky0}"/><stop offset="1" stop-color="${DAY.sky1}"/></linearGradient></defs>`;
      s += `<rect x="${x0}" y="${-600 + yoff}" width="${x1 - x0}" height="2600" fill="url(#${id})"/>`;
      s += `<circle cx="860" cy="${360 + yoff}" r="70" fill="#FFF3C9" opacity=".9"/>`;
      // maisons en escalier qui suivent la pente
      const cols = ["#C9B79C", "#9DB0C4", "#D8C8AE", "#B7A58E", "#A9BBA0", "#CDBBA3"];
      for (let i = 0; i < 9; i++) {
        const x = -420 + i * 230, base = gy(x + 100) - 150 + yoff, h = 360 + 120 * hash(i + seed);
        s += `<rect x="${x}" y="${base - h}" width="210" height="${h + 40}" fill="${cols[i % 6]}"/>`;
        s += `<path d="M${x - 14},${base - h} L${x + 105},${base - h - 80} L${x + 224},${base - h} Z" fill="#7D6A5B"/>`;
        for (let r = 0; r < 2; r++) for (let c = 0; c < 2; c++) s += `<rect x="${x + 36 + c * 92}" y="${base - h + 60 + r * 130}" width="48" height="66" rx="4" fill="#5A7898" opacity=".85"/>`;
      }
      // trottoir (bande claire), bordure, route, marquage
      const pl = (dy) => `${x0},${gy(x0) + dy + yoff} ${x1},${gy(x1) + dy + yoff}`;
      s += `<polygon points="${x0},${gy(x0) - 150 + yoff} ${x1},${gy(x1) - 150 + yoff} ${x1},${gy(x1) + 2000} ${x0},${gy(x0) + 2000}" fill="${DAY.walk}"/>`;
      s += `<polygon points="${pl(-18)} ${x1},${gy(x1) + 2000} ${x0},${gy(x0) + 2000}" fill="#8A93A2"/>`;
      s += `<polygon points="${pl(0)} ${x1},${gy(x1) + 2000} ${x0},${gy(x0) + 2000}" fill="${DAY.road}"/>`;
      for (let k = -2; k < 9; k++) { const x = -300 + k * 220; s += `<line x1="${x}" y1="${gy(x) + 150 + yoff}" x2="${x + 110}" y2="${gy(x + 110) + 150 + yoff}" stroke="${C.cream}" stroke-width="10" opacity=".55"/>`; }
      return s;
    };
    // voiture sur la pente : renvoie la matrice SVG (repère local 800 × 300, sol y 300)
    const carT = (o, cx, sc, yoff = 0, pitch = 0) => {
      const d = -o.roll, x = cx + d * Math.cos(RAD), y = gy(cx) + yoff - d * Math.sin(RAD);
      return `translate(${x} ${y}) rotate(${-A + pitch}) scale(${sc}) translate(-400 -300)`;
    };
    // carrosserie : dessinée une fois par plan avec car(), on ne change que le transform
    const mkCar = (parent) => { const holder = S("g", {}, parent); const vc = car(holder); return { holder, vc }; };

    S("rect", { x: -400, y: -600, width: 1880, height: 2600, fill: C.night }, g);
    // ------------------------------------------------ vue `hill`
    if (view === "hill") {
      const back = S("g", {}, g), front = S("g", {}, g); back.innerHTML = hillBg(sh.seed ?? 3);
      const cw = mkCar(front); const fx = S("g", {}, g);
      const CX = sh.car_cx ?? 540, SC = sh.car_scale ?? 0.92;
      return (t) => {
        const o = state(t);
        const pitch = o.jolt * 1.6, shake = o.jolt * 7;
        const T = carT(o, CX, SC, 0, pitch);
        cw.holder.setAttribute("transform", `translate(${shake} 0) ${T}`);
        cw.vc.set(t, { lights: 0, roll: -o.roll * 1.0, brake: o.take === 1 ? !(W.rel != null && t >= W.rel) : !(W.rel2 != null && t >= W.rel2) });
        let s = `<g transform="translate(${shake} 0) ${T}">`;
        // recul (prise 1) : traînées derrière la roue arrière tant que la voiture roule vers le bas
        if (o.take === 1 && W.rel != null && t > W.rel + 0.05 && t < W.clk + 0.15) { const k = t < W.clk ? seg(t, W.rel, W.clk) : 1 - seg(t, W.clk, W.clk + 0.15);
          for (let j = 0; j < 3; j++) s += `<line x1="${-20 - j * 6}" y1="${200 + j * 34}" x2="${-20 - j * 6 - 110 * k}" y2="${200 + j * 34}" stroke="${C.cream}" stroke-width="12" stroke-linecap="round" opacity="${0.9 * k}"/>`;
          s += `<path d="M110,300 q-30,-30 -70,-10 M130,300 q-50,-50 -110,-30" stroke="${C.cream2}" stroke-width="10" fill="none" stroke-linecap="round" opacity="${0.6 * k}"/>`; }
        // frein arrière qui tient (prise 2) : anneau crème autour de la roue arrière + mâchoires
        const br = sh.brakering === false ? 0 : o.brake;
        if (br > 0) {
          s += `<circle cx="170" cy="250" r="${74 + 6 * Math.sin(t * 5)}" fill="none" stroke="${C.cold}" stroke-width="16" opacity="${br}"/>`;
          s += `<path d="M118,212 A64,64 0 0 1 222,212" fill="none" stroke="${C.cold}" stroke-width="22" stroke-linecap="round" opacity="${br}"/>`;
        }
        // radiographie de la boîte : cercle qui s'ouvre sur la roue de stationnement et le cliquet
        const xr = sh.xray_at != null ? prog(t, sh.xray_at, 0.45) : (sh.xray ? 1 : 0);
        if (xr > 0) {
          const R0 = 128 * xr;
          s += `<circle cx="600" cy="214" r="${R0 + 10}" fill="${C.night}" opacity=".85"/><circle cx="600" cy="214" r="${R0}" fill="${C.night2}"/>`;
          s += `<clipPath id="pkc${gid}"><circle cx="600" cy="214" r="${R0}"/></clipPath>`;
          s += `<g clip-path="url(#pkc${gid})"><g transform="translate(600 300) rotate(${A}) scale(0.27)">${pawlSvg(gearRot(o), o.load, o.jolt, o.flash, t, 2.2)}</g></g>`;
          s += `<circle cx="600" cy="214" r="${R0}" fill="none" stroke="${o.load > 0.05 ? C.orange : C.cream}" stroke-width="10"/>`;
        }
        s += `</g>`;
        // flèche du poids, le long de la pente vers le bas
        const ar = sh.arrow_at != null ? prog(t, sh.arrow_at, 0.4) * (sh.arrow_out != null ? 1 - prog(t, sh.arrow_out, 0.3) : 1) : 0;
        if (ar > 0) {
          const x0 = CX + 120, y0 = gy(CX + 120) - 200 * SC, L = 300 * ar;
          const x1 = x0 - L * Math.cos(RAD), y1 = y0 + L * Math.sin(RAD);
          s += `<line x1="${x0}" y1="${y0}" x2="${x1}" y2="${y1}" stroke="${C.night}" stroke-width="44" stroke-linecap="round" opacity=".5"/>`;
          s += `<line x1="${x0}" y1="${y0}" x2="${x1}" y2="${y1}" stroke="${C.orange}" stroke-width="30" stroke-linecap="round"/>`;
          s += `<path d="M${x1 - 30 * Math.cos(RAD)},${y1 + 30 * Math.sin(RAD)} L${x1 + 20 * Math.sin(RAD) * 2.4 + 10},${y1 - 48} L${x1 + 10},${y1 + 52} Z" fill="${C.orange}" transform="rotate(${-A} ${x1} ${y1})"/>`;
        }
        // CLUNK : étoile crème et mot, sur l'à-coup (0,9 s)
        if (W.clk != null && t >= W.clk && t < W.clk + 0.9 && sh.clunk_text !== false && o.take === 1) {
          const u = (t - W.clk) / 0.9, sc = 0.6 + 0.5 * ease.back(clamp(u * 3)), op = u < 0.75 ? 1 : 1 - (u - 0.75) / 0.25;
          const bx = sh.clunk_x ?? 600, by = sh.clunk_y ?? 820;
          let star = ""; for (let k = 0; k < 18; k++) { const a = (k / 18) * 2 * Math.PI, r = k % 2 ? 160 : 240 + 24 * hash(k); star += (k ? " L" : "M") + `${(r * Math.cos(a)).toFixed(0)},${(r * 0.62 * Math.sin(a)).toFixed(0)}`; }
          s += `<g transform="translate(${bx} ${by}) rotate(-6) scale(${sc})" opacity="${op}"><path d="${star} Z" fill="${C.cream}" stroke="${C.night}" stroke-width="10" stroke-linejoin="round"/>`;
          s += `<text x="0" y="28" text-anchor="middle" fill="${C.night}" font-family="Inter Display" font-weight="900" font-size="84" letter-spacing="2">CLUNK!</text></g>`;
        }
        // rembobinage : stries horizontales et ◀◀
        if (o.rw) {
          const u = seg(t, W.rw, W.rw + W.rwd);
          for (let k = 0; k < 9; k++) { const y = ((hash(k) * 2200 + t * 2600 * (0.6 + hash(k + 4))) % 2200) - 300;
            s += `<rect x="-400" y="${y}" width="1880" height="${10 + 26 * hash(k + 7)}" fill="${C.cream}" opacity="${0.18 + 0.15 * hash(k + 2)}"/>`; }
          s += `<rect x="-400" y="-600" width="1880" height="2600" fill="${C.cold2}" opacity="${0.18 * Math.sin(Math.PI * u)}"/>`;
          const ix = sh.rw_x ?? 300, iy = sh.rw_y ?? 560;
          s += `<g transform="translate(${ix} ${iy})" opacity="${0.6 + 0.4 * Math.abs(Math.sin(t * 10))}"><path d="M0,-60 L-90,0 L0,60 Z M90,-60 L0,0 L90,60 Z" fill="${C.cream}" stroke="${C.night}" stroke-width="8" stroke-linejoin="round"/></g>`;
        }
        fx.innerHTML = s;
      };
    }
    // ------------------------------------------------ vue `pawl` : gros plan sur la roue de stationnement
    if (view === "pawl") {
      const dyn = S("g", {}, g);
      return (t) => {
        const o = state(t);
        let s = `<rect x="-400" y="-600" width="1880" height="2600" fill="${C.night2}"/>`;
        for (let k = 0; k < 14; k++) s += `<line x1="-400" y1="${k * 160 - 200}" x2="1480" y2="${k * 160 - 520}" stroke="${C.night}" stroke-width="40" opacity=".35"/>`;
        s += `<g transform="translate(${540 + o.jolt * 9} ${sh.gear_y ?? 1120})">${pawlSvg(gearRot(o), o.load, o.jolt, o.flash, t)}</g>`;
        if (o.flash > 0) s += `<rect x="-400" y="-600" width="1880" height="2600" fill="#fff" opacity="${0.14 * o.flash}"/>`;
        // médaillon de contexte : la voiture sur la pente, flèche du poids, sens du cercle de radio
        if (sh.inset !== false) {
          const ix = sh.inset_x ?? 230, iy = sh.inset_y ?? 470;
          s += `<g transform="translate(${ix} ${iy})"><circle r="150" fill="${DAY.sky1}" stroke="${C.cream}" stroke-width="8"/>`;
          s += `<clipPath id="pki${gid}"><circle r="146"/></clipPath><g clip-path="url(#pki${gid})">`;
          s += `<polygon points="-200,${40 + 200 * TAN} 200,${40 - 200 * TAN} 200,300 -200,300" fill="${DAY.road}"/>`;
          s += `<g transform="translate(${-o.roll * 0.3 * Math.cos(RAD)} ${40 + o.roll * 0.3 * Math.sin(RAD)}) rotate(${-A}) scale(0.3) translate(-400 -300)"><path d="${BODY}" fill="${C.cream}"/><circle cx="170" cy="250" r="54" fill="#121A28"/><circle cx="630" cy="250" r="54" fill="#121A28"/>`;
          s += `<circle cx="600" cy="214" r="60" fill="none" stroke="${o.load > 0.05 ? C.orange : C.cream}" stroke-width="16"/></g>`;
          if (o.load > 0.05) s += `<path d="M60,-40 L-70,${-40 + 130 * TAN}" stroke="${C.orange}" stroke-width="16" stroke-linecap="round"/><path d="M-92,${-36 + 130 * TAN} L-56,${-62 + 130 * TAN} L-50,${-14 + 130 * TAN} Z" fill="${C.orange}"/>`;
          s += `</g></g>`;
        }
        dyn.innerHTML = s;
      };
    }
    // ------------------------------------------------ vue `console` : sélecteur, frein de stationnement, voyant (P)
    if (view === "console") {
      const dyn = S("g", {}, g);
      const GX = 650, GY0 = 930, GSTEP = 118;                    // sélecteur : P en haut (avant), D en bas
      const LX = 330, LY = 1640, LLEN = 560;                     // levier : pivot en bas, poignée vers le haut
      return (t) => {
        const o = state(t);
        let s = "";
        // pare-brise : la rue en pente dehors (horizon penché)
        s += `<g><clipPath id="pkw${gid}"><path d="M-100,180 L1180,180 L1120,640 L-40,640 Z"/></clipPath><g clip-path="url(#pkw${gid})"><g transform="translate(0 -720) scale(1)">${hillBg(5, 0)}</g></g></g>`;
        s += `<path d="M-400,-600 L1480,-600 L1480,180 L-400,180 Z" fill="${C.slate}"/><path d="M-100,180 L1180,180 L1120,640 L-40,640 Z" fill="none" stroke="${C.slate}" stroke-width="24"/>`;
        // planche de bord, combiné et voyant (P) du frein de stationnement
        s += `<path d="M-400,620 L1480,620 L1480,860 C1100,800 -20,800 -400,860 Z" fill="${C.slate2}"/>`;
        s += `<rect x="150" y="660" width="520" height="130" rx="60" fill="${C.night}"/>`;
        const pb = o.take === 2 && sh.hold_at != null ? prog(t, sh.hold_at, 0.15) : (sh.pb_on ? 1 : 0);
        const lc = pb > 0.5 ? "#FF4D63" : C.slate2;
        s += `<g transform="translate(560 725)"><circle r="42" fill="none" stroke="${lc}" stroke-width="8"/><path d="M-56,-30 A64,64 0 0 0 -56,30 M56,-30 A64,64 0 0 1 56,30" fill="none" stroke="${lc}" stroke-width="8" stroke-linecap="round"/><text y="20" text-anchor="middle" fill="${lc}" font-family="Inter Display" font-weight="900" font-size="54">P</text></g>`;
        if (pb > 0.5) s += `<circle cx="560" cy="725" r="90" fill="#FF4D63" opacity=".18"/>`;
        // aiguilles du combiné (décor)
        s += `<circle cx="300" cy="725" r="50" fill="none" stroke="${C.mist}" stroke-width="6"/><line x1="300" y1="725" x2="270" y2="700" stroke="${C.cream2}" stroke-width="6"/>`;
        // console centrale
        s += `<path d="M120,900 L960,900 L1040,1920 L40,1920 Z" fill="${C.slate}"/><path d="M120,900 L960,900 L966,940 L114,940 Z" fill="${C.slate2}"/>`;
        // grille du sélecteur
        const letters = ["P", "R", "N", "D"];
        const sv = kf(sh.shift, t, "v", 3);
        let jit = 0;
        if (sh.stuck_at != null && t >= sh.stuck_at && t < sh.stuck_at + (sh.stuck_dur ?? 1.6)) { const u = t - sh.stuck_at; jit = 10 * Math.abs(Math.sin(u * 22)) * (0.6 + 0.4 * Math.sin(u * 3)); }
        s += `<rect x="${GX - 150}" y="${GY0 - 80}" width="300" height="${GSTEP * 3 + 160}" rx="30" fill="${C.night}"/>`;
        s += `<rect x="${GX - 14}" y="${GY0 - 20}" width="28" height="${GSTEP * 3 + 40}" rx="14" fill="#05090F"/>`;
        letters.forEach((L, k) => { const on = Math.abs(sv - k) < 0.5; s += `<text x="${GX + 100}" y="${GY0 + k * GSTEP + 24}" text-anchor="middle" fill="${on ? C.cream : C.mist}" font-family="Inter Display" font-weight="900" font-size="${on ? 76 : 62}">${L}</text>`; });
        const ky = GY0 + sv * GSTEP + jit;
        // levier de frein de stationnement : 0 baissé, 1 tiré (il pivote vers la gauche et grandit)
        const lv = o.take === 2 && sh.hold_at != null ? ease.back(clamp((t - sh.hold_at + 0.25) / 0.35)) : (sh.pb_on ? 1 : 0);
        const ang = -lv * 16, ls = 1 + 0.12 * lv;
        s += `<g transform="translate(${LX} ${LY}) rotate(${ang}) scale(${ls})"><rect x="-58" y="${-LLEN}" width="116" height="${LLEN}" rx="54" fill="${C.night}"/><rect x="-46" y="${-LLEN + 12}" width="92" height="${LLEN - 30}" rx="44" fill="#1E2A40"/><rect x="-34" y="${-LLEN - 40}" width="68" height="70" rx="30" fill="${C.mist}"/>`;
        for (let k = 0; k < 6; k++) s += `<rect x="-34" y="${-120 - k * 26}" width="68" height="8" rx="4" fill="${C.slate2}" opacity="${0.5 + 0.5 * lv}"/>`;
        s += `<text x="0" y="-420" text-anchor="middle" fill="${pb > 0.5 ? "#FF4D63" : C.mist}" font-family="Inter Display" font-weight="900" font-size="52" transform="rotate(-90 0 -420)">(P)</text></g>`;
        if (lv > 0.05 && lv < 1.2 && t - sh.hold_at < 0.6) for (let k = 0; k < 3; k++) s += `<path d="M${LX + 70 + k * 18},${LY - 520 + k * 30} l26,-10" stroke="${C.cream}" stroke-width="7" stroke-linecap="round" opacity="${1 - clamp((t - sh.hold_at) / 0.6)}"/>`;
        // pommeau
        s += `<rect x="${GX - 22}" y="${ky - 10}" width="44" height="120" rx="20" fill="#05090F" opacity=".6"/>`;
        s += `<ellipse cx="${GX}" cy="${ky}" rx="78" ry="70" fill="${jit > 0 ? mix(C.slate2, C.orange, 0.35 + 0.25 * Math.sin(t * 20)) : C.slate2}" stroke="${C.night}" stroke-width="8"/><ellipse cx="${GX - 18}" cy="${ky - 20}" rx="30" ry="18" fill="${C.cream}" opacity=".18"/>`;
        if (jit > 0) for (const dx of [-1, 1]) for (let k = 0; k < 2; k++) s += `<path d="M${GX + dx * (110 + k * 26)},${ky - 30} l${dx * 22},-14 M${GX + dx * (110 + k * 26)},${ky + 10} l${dx * 26},0" stroke="${C.cream}" stroke-width="7" stroke-linecap="round" opacity=".85"/>`;
        // patte de UH (bras crème depuis le bas à gauche, main ardoise) : sur le pommeau ou sur le levier
        const hk = sh.hand || [{ at: 0, on: "shift" }];
        let on = "shift", ht = 0; for (const k of hk) if (t >= k.at) { on = k.on; ht = k.at; }
        let prev = "shift"; for (const k of hk) { if (k.at >= ht) break; prev = k.on; }
        const tgt = (w) => w === "brake" ? [LX + Math.sin((ang * Math.PI) / 180) * (LLEN - 10) * ls, LY - Math.cos((ang * Math.PI) / 180) * (LLEN - 10) * ls] : w === "none" ? [-200, 2100] : [GX, ky];
        const u = ease.io(clamp((t - ht) / 0.4)), [ax, ay] = tgt(prev), [bx, by] = tgt(on);
        const hx = lerp(ax, bx, u), hy = lerp(ay, by, u);
        s += `<path d="M${hx - 380},2050 C${hx - 300},${hy + 500} ${hx - 120},${hy + 160} ${hx - 10},${hy + 30}" stroke="${C.night}" stroke-width="134" fill="none" stroke-linecap="round"/>`;
        s += `<path d="M${hx - 380},2050 C${hx - 300},${hy + 500} ${hx - 120},${hy + 160} ${hx - 10},${hy + 30}" stroke="${C.cream2}" stroke-width="118" fill="none" stroke-linecap="round"/>`;
        s += `<g transform="translate(${hx} ${hy})"><ellipse rx="74" ry="58" fill="${C.slate}" stroke="${C.night}" stroke-width="7"/>`;
        for (let k = 0; k < 4; k++) s += `<ellipse cx="${-48 + k * 32}" cy="-46" rx="17" ry="22" fill="${C.slate}" stroke="${C.night}" stroke-width="6"/>`;
        s += `</g>`;
        // médaillon : le cliquet sous charge (cause → effet), en haut à gauche
        if (sh.inset_pawl) { const ia = prog(t, sh.inset_pawl_at ?? sh.at, 0.35);
          s += `<g transform="translate(${sh.inset_pawl_x ?? 220} ${sh.inset_pawl_y ?? 1130}) scale(${ia})"><circle r="150" fill="${C.night2}" stroke="${C.orange}" stroke-width="10"/><clipPath id="pkp${gid}"><circle r="146"/></clipPath><g clip-path="url(#pkp${gid})"><g transform="translate(0 130) scale(0.42)">${pawlSvg(-4.6, 1, 0, 0, t, 2)}</g></g></g>`; }
        dyn.innerHTML = s;
      };
    }
    // ------------------------------------------------ vue `compare` : les deux prises, même cadrage
    {
      const dyn = S("g", {}, g);
      const top = S("g", {}, g), bot = S("g", {}, g);
      const c1 = mkCar(top), c2 = mkCar(bot);
      const fx = S("g", {}, g);
      const SC = 0.62, CX = 520, Y1 = -560, Y2 = sh.y2 ?? -80;
      return (t) => {
        const ap = sh.compare_at != null ? prog(t, sh.compare_at, 0.4) : 1;
        let s = `<g><clipPath id="pkt${gid}"><rect x="-400" y="-600" width="1880" height="1430"/></clipPath><g clip-path="url(#pkt${gid})"><g transform="translate(0 ${Y1})">${hillBg(3)}</g></g></g>`;
        s += `<g><clipPath id="pkb${gid}"><rect x="-400" y="850" width="1880" height="1700"/></clipPath><g clip-path="url(#pkb${gid})"><g transform="translate(0 ${Y2})">${hillBg(7)}</g></g></g>`;
        s += `<rect x="-400" y="826" width="1880" height="28" fill="${C.night}"/>`;
        dyn.innerHTML = s;
        const o1 = { roll: ROLL, load: 1, jolt: 0 }, o2 = { roll: 0, load: 0, brake: 1, jolt: 0 };
        const T1 = carT(o1, CX, SC, Y1), T2 = carT(o2, CX, SC, Y2);
        c1.holder.setAttribute("transform", T1); c2.holder.setAttribute("transform", T2);
        c1.vc.set(t, { lights: 0 }); c2.vc.set(t, { lights: 0 });
        let f = "";
        const xr = (T, load) => `<g transform="${T}"><circle cx="600" cy="214" r="138" fill="${C.night}" opacity=".85"/><circle cx="600" cy="214" r="128" fill="${C.night2}"/><clipPath id="pkx${gid}${load}"><circle cx="600" cy="214" r="128"/></clipPath><g clip-path="url(#pkx${gid}${load})"><g transform="translate(600 300) rotate(${A}) scale(0.27)">${pawlSvg(load ? 4.6 : 0, load, 0, 0, t, 2.2)}</g></g><circle cx="600" cy="214" r="128" fill="none" stroke="${load ? C.orange : C.cream}" stroke-width="12"/></g>`;
        f += xr(T1, 1) + xr(T2, 0);
        f += `<g transform="${T2}"><circle cx="170" cy="250" r="${76 + 6 * Math.sin(t * 5)}" fill="none" stroke="${C.cold}" stroke-width="18" opacity="${ap}"/><path d="M118,212 A64,64 0 0 1 222,212" fill="none" stroke="${C.cold}" stroke-width="24" stroke-linecap="round" opacity="${ap}"/></g>`;
        const lab = (y, txt, ink, sub) => `<g transform="translate(70 ${y})"><rect x="0" y="-62" width="${txt.length * 40 + 60}" height="84" rx="14" fill="${C.night}" opacity=".88"/><text x="30" y="2" fill="${ink}" font-family="Inter Display" font-weight="900" font-size="60" letter-spacing="1">${txt}</text></g>`;
        f += lab(sh.label1_y ?? 330, sh.label1 ?? "PARK FIRST", C.orange);
        f += lab(sh.label2_y ?? 940, sh.label2 ?? "BRAKE FIRST", C.cold);
        fx.innerHTML = f;
      };
    }
  }

  const KINDS = { parkpawl, hydrolock, friction, thread, heater, split, street, cutaway, graph, flow, phone, road, pedal, wheel, top, endcard, steering, cabin, station, rain, rear, brakefluid, oilchange, personnage };
  HF.el.flat2d = {
    mount(layer, p) {
      layer.style.background = C.night;
      // 16:9 (vidéo longue, 1/11) : les scènes restent dessinées dans leur repère 1080 × 1920 ; la caméra centre le
      // point visé dans le cadre paysage et `s` = 1 veut dire « la largeur de la scène remplit la largeur du cadre »
      // (zoom réel × 1920/1080), comme en 9:16. Les calques écran (teinte, météo, indicateurs) sont mis à l'échelle de
      // la largeur et centrés ; le médaillon du personnage a ses propres coordonnées paysage.
      const wide = HF.W > HF.H, BASE = wide ? HF.W / 1080 : 1;
      const svg = S("svg", { width: HF.W, height: HF.H, viewBox: `0 0 ${HF.W} ${HF.H}` }, layer);
      const screen = (parent) => wide ? S("g", { transform: `translate(0 ${HF.H / 2 - 960 * BASE}) scale(${BASE})` }, parent) : parent;
      const shots = p.shots.map((sh, i) => {
        const end = i + 1 < p.shots.length ? p.shots[i + 1].at : HF.ep.total + 1;
        const g = S("g", { display: "none" }, svg);
        const cam = S("g", {}, g);
        // `flip: true` (31/10, variété des plans) : la scène est dessinée en miroir ; les textes sont remis à l'endroit
        // (chacun retourné autour de son propre centre) ; la caméra garde les coordonnées de la scène non retournée
        const inner = sh.flip ? S("g", { transform: "translate(1080 0) scale(-1 1)" }, cam) : cam;
        // scènes de la chaîne FR (studio/runtime/elements/flat2d_fr.js, 4/11) : dessinées en 1920 × 1080 natifs, posées
        // dans la bande paysage du repère 1080 × 1920 ; leur caméra s'écrit aussi en coordonnées natives (convertie ici)
        const FR = (HF.flat2dKinds || {})[sh.kind];
        if (FR && !sh._camfr) {
          sh._camfr = true;
          sh.cam = (sh.cam && sh.cam.length ? sh.cam : [{ at: sh.at }]).map((k, i) => ({ ...k,
            ...(k.x != null || !i ? { x: (k.x ?? 960) * 0.5625 } : {}),
            ...(k.y != null || !i ? { y: 656.25 + (k.y ?? 540) * 0.5625 } : {}) }));
        }
        const draw = FR ? FR(S("g", { transform: "translate(0 656.25) scale(0.5625)" }, inner), sh.from_at != null ? { ...sh, at: sh.from_at } : sh) : KINDS[sh.kind](inner, sh);
        // personnage DANS la scène (1/11 soir) : dessiné dans le repère de la caméra, avant le retournement des textes
        const whoIn = sh.perso && sh.perso.in_scene ? persoOverlay(inner, sh, true) : null;
        if (sh.flip) for (const tx of [...inner.querySelectorAll("text")]) {
          const w = document.createElementNS("http://www.w3.org/2000/svg", "g");
          tx.parentNode.insertBefore(w, tx); w.appendChild(tx);
          w.style.transformBox = "fill-box"; w.style.transformOrigin = "center"; w.style.transform = "scaleX(-1)";
        }
        const look = ambiance(screen(g), sh);   // `tint` et `weather` : en coordonnées écran, au-dessus de la scène
        const who = whoIn || (sh.perso ? persoOverlay(g, sh, false) : null);   // médaillon du personnage (1/11), au-dessus de tout le plan
        return { sh, g, cam, draw, look, who, end };
      });
      const over = screen(S("g", {}, svg));
      if (p.watch) watch(over, p.watch);
      if (p.brake) brakeMeter(over, p.brake);
      if (p.notes) notes(over, p.notes);
      if (p.abonne && HF.flat2dAbonne) HF.flat2dAbonne(svg, p.abonne);   // rappel « abonne-toi » (chaîne FR, 4/11)
      HF.onTick((t) => {
        for (const s of shots) {
          const on = t >= s.sh.at && t < s.end;
          s.g.setAttribute("display", on ? "inline" : "none");
          if (!on) continue;
          // caméra : point visé (fx, fy) au centre, zoom s ; petit coup de zoom à l'entrée du plan (énergie de coupe)
          // `r` = roulis en degrés (plan penché, ±6° au plus : au-delà les bords du décor se voient)
          const fx0 = kf(s.sh.cam, t, "x", 540), fy = kf(s.sh.cam, t, "y", 960), z = kf(s.sh.cam, t, "s", 1);
          const r = kf(s.sh.cam, t, "r", 0), fx = s.sh.flip ? 1080 - fx0 : fx0;
          const punch = 1 + 0.035 * (1 - ease.out(clamp((t - s.sh.at) / 0.35)));
          s.cam.setAttribute("transform", wide ? `translate(${HF.W / 2} ${HF.H / 2}) rotate(${r}) scale(${z * punch * BASE}) translate(${-fx} ${-fy})`
            : `translate(540 960) rotate(${r}) scale(${z * punch}) translate(${-fx} ${-fy})`);
          s.draw(t);
          if (s.look) s.look(t);
          if (s.who) s.who(t);
        }
      });
      return null;
    },
  };
})();
