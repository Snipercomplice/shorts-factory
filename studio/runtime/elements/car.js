// Voiture de profil sur l'autoroute, avec l'air qui s'écrase sur l'avant et glisse sur le toit.
// Profil repris de draw_car() des engine.py (mêmes points, mêmes courbes).
// { at, x, y, scale, speed, air, changes: [{ at, air, speed, duration }] }
//   speed : vitesse apparente de la route (px/s) ; air : 0 à 1, force visible du flux d'air
const CAR = [[-430, 40], [-420, -20], [-380, -55], [-250, -70], [-150, -150], [40, -160], [150, -95],
  [360, -75], [420, -45], [440, 10], [430, 45]];

function carPath() {
  let d = `M ${CAR[0][0]} ${CAR[0][1]}`;
  for (let i = 1; i < CAR.length; i++) {
    const [x0, y0] = CAR[i - 1], [x1, y1] = CAR[i];
    d += ` C ${x0 + (x1 - x0) * 0.5} ${y0} ${x1 - (x1 - x0) * 0.5} ${y1} ${x1} ${y1}`;
  }
  return d + " Z";
}
// hauteur du haut de la carrosserie à l'abscisse x (interpolation linéaire des points)
function roof(x) {
  if (x < CAR[0][0] || x > CAR[CAR.length - 1][0]) return Infinity;
  let best = Infinity;
  for (let i = 1; i < CAR.length; i++) {
    const [x0, y0] = CAR[i - 1], [x1, y1] = CAR[i];
    if (x >= Math.min(x0, x1) && x <= Math.max(x0, x1) && x1 !== x0) best = Math.min(best, y0 + ((y1 - y0) * (x - x0)) / (x1 - x0));
  }
  return best;
}
// une ligne de courant : droite au loin, elle contourne l'avant et suit le toit
function streamline(yk, gap) {
  const raw = [];
  for (let x = 760; x >= -760; x -= 10) raw.push([x, Math.min(yk, roof(x) - gap)]);
  const out = raw.map(([x], i) => {
    let s = 0, n = 0;
    for (let j = Math.max(0, i - 7); j <= Math.min(raw.length - 1, i + 7); j++) { s += raw[j][1]; n++; }
    return [x, s / n];
  });
  return "M " + out.map(([x, y]) => `${x} ${y.toFixed(1)}`).join(" L ");
}

HF.el.car = {
  mount(sec, p) {
    const cx = p.x ?? 500, cy = p.y ?? 1010, sc = p.scale ?? 1;
    const C = HF.theme;
    const s = HF.svg("svg", { width: 1080, height: 1920, class: "full" }, sec);
    const defs = HF.svg("defs", {}, s);
    defs.innerHTML = `
      <linearGradient id="car-body" x1="0" y1="-160" x2="0" y2="50" gradientUnits="userSpaceOnUse">
        <stop offset="0" stop-color="#3b4658"/><stop offset="0.45" stop-color="#1b2230"/><stop offset="1" stop-color="#0b0f17"/></linearGradient>
      <linearGradient id="car-glass" x1="-200" y1="-150" x2="120" y2="-80" gradientUnits="userSpaceOnUse">
        <stop offset="0" stop-color="#7fb6ff" stop-opacity="0.35"/><stop offset="1" stop-color="#14243d" stop-opacity="0.8"/></linearGradient>
      <radialGradient id="car-press"><stop offset="0" stop-color="${C.hot}" stop-opacity="0.85"/><stop offset="1" stop-color="${C.hot}" stop-opacity="0"/></radialGradient>
      <linearGradient id="road" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d121c"/><stop offset="1" stop-color="${C.bg}"/></linearGradient>`;

    // route (coordonnées écran)
    const roadY = cy + 118 * sc;
    HF.svg("rect", { x: 0, y: roadY, width: 1080, height: 1920 - roadY, fill: "url(#road)" }, s);
    const dashes = [];
    for (let k = 0; k < 9; k++) dashes.push(HF.svg("rect", { y: roadY + 34 * sc, width: 150, height: 10, rx: 5, fill: "rgba(255,255,255,0.55)" }, s));
    const streaks = [];
    for (let k = 0; k < 18; k++) streaks.push(HF.svg("rect", { y: cy - 300 + ((k * 97) % 240), width: 220 + 40 * (k % 4), height: 3, rx: 1.5, fill: "rgba(153,217,255,0.10)" }, s));

    // voiture et air (coordonnées locales, centrées sur la voiture)
    const g = HF.svg("g", { transform: `translate(${cx} ${cy}) scale(${sc})` }, s);
    HF.svg("ellipse", { cx: 0, cy: 72, rx: 470, ry: 40, fill: "rgba(0,0,0,0.55)" }, g);
    const press = HF.svg("ellipse", { cx: 520, cy: -40, rx: 190, ry: 230, fill: "url(#car-press)", opacity: 0 }, g);
    const flows = [];
    for (let k = 0; k < 7; k++) {
      const yk = -40 - k * 55, gap = 22 + k * 30;   // la ligne du bas part à mi-hauteur de la caisse et passe sur le toit
      flows.push(HF.svg("path", { d: streamline(yk, gap), fill: "none", stroke: C.cyan, "stroke-width": 7 - k * 0.5, "stroke-linecap": "round",
        "stroke-dasharray": `${90 + k * 10} ${150 + k * 20}`, opacity: 0, style: `filter: drop-shadow(0 0 8px ${C.cyan})` }, g));
    }
    // filets d'air qui butent sur l'avant
    const hits = [];
    for (let k = 0; k < 5; k++) hits.push(HF.svg("path", { d: `M 760 ${-30 + k * 22 - 40} L 470 ${-30 + k * 22 - 40}`, fill: "none", stroke: C.cyan, "stroke-width": 4, "stroke-linecap": "round", "stroke-dasharray": "70 130", opacity: 0 }, g));
    HF.svg("path", { d: carPath(), fill: "url(#car-body)", stroke: C.cyan, "stroke-opacity": 0.85, "stroke-width": 4, style: `filter: drop-shadow(0 0 10px ${C.cyan}66)` }, g);
    HF.svg("path", { d: "M -130 -140 L 30 -148 L 125 -92 L -200 -80 Z", fill: "url(#car-glass)" }, g);
    HF.svg("circle", { cx: 420, cy: -30, r: 22, fill: "#bfe6ff", style: "filter: drop-shadow(0 0 18px #bfe6ff)" }, g);
    const wheels = [-270, 270].map((wx) => {
      HF.svg("circle", { cx: wx, cy: 40, r: 78, fill: "#080a0d" }, g);
      HF.svg("circle", { cx: wx, cy: 40, r: 50, fill: "#566173" }, g);
      const w = HF.svg("g", {}, g);
      for (let k = 0; k < 5; k++) {
        const a = (k * 2 * Math.PI) / 5;
        HF.svg("line", { x1: wx + 12 * Math.cos(a), y1: 40 + 12 * Math.sin(a), x2: wx + 46 * Math.cos(a), y2: 40 + 46 * Math.sin(a), stroke: "#0d0f14", "stroke-width": 9 }, w);
      }
      return { w, wx };
    });

    // vitesse de la route : points (t, v) reliés en ligne droite ; la distance parcourue en est
    // l'intégrale, recalculée depuis t=0 à chaque image pour que chaque image soit déterministe
    const changes = (p.changes || []).slice().sort((a, b) => a.at - b.at);
    const pts = [[0, p.speed ?? 2600]];
    for (const c of changes) {
      if (c.speed == null) continue;
      pts.push([c.at, pts[pts.length - 1][1]], [c.at + (c.duration ?? 1.0), c.speed]);
    }
    const distance = (t) => {
      let d = 0;
      for (let i = 1; i < pts.length; i++) {
        const [t0, v0] = pts[i - 1], [t1, v1] = pts[i];
        if (t <= t0) return d;
        const te = Math.min(t, t1), ve = t1 > t0 ? v0 + ((v1 - v0) * (te - t0)) / (t1 - t0) : v1;
        d += ((v0 + ve) / 2) * (te - t0);
      }
      const [tl, vl] = pts[pts.length - 1];
      return d + (t > tl ? vl * (t - tl) : 0);
    };
    const st = { air: p.air ?? 0.5 };
    HF.onTick((t) => {
      const travelled = distance(t);
      dashes.forEach((d, k) => d.setAttribute("x", ((((k * 260 - travelled) % 2340) + 2340) % 2340) - 260));
      streaks.forEach((r, k) => r.setAttribute("x", ((((k * 331 - travelled * (0.7 + 0.03 * (k % 5))) % 1680) + 1680) % 1680) - 300));
      const ang = ((travelled * 0.66) / 78) * (180 / Math.PI);   // ~22 rad/s à 2600 px/s, comme engine.py
      for (const { w, wx } of wheels) w.setAttribute("transform", `rotate(${ang} ${wx} 40)`);
      const a = st.air;
      flows.forEach((f, k) => { f.setAttribute("stroke-dashoffset", -travelled * 0.9 - k * 37); f.setAttribute("opacity", HF.clamp(a * 1.4 - k * 0.1)); });
      hits.forEach((f, k) => { f.setAttribute("stroke-dashoffset", -travelled * 0.9 - k * 51); f.setAttribute("opacity", HF.clamp(a * 1.2) * 0.8); });
      press.setAttribute("opacity", HF.clamp(a * a * 1.1));
    });

    return (tl) => {
      tl.fromTo(g, { opacity: 0 }, { opacity: 1, duration: 0.4, ease: "power2.out" }, p.at);
      for (const c of changes) if (c.air != null) tl.to(st, { air: c.air, duration: c.duration ?? 1.0, ease: "power2.inOut" }, c.at);
    };
  },
};
