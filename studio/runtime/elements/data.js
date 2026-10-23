// Données chiffrées : barres comparées, compteur (avec cadran facultatif), courbe.

// { title, y, at, vmax, track, labelw, rows: [{ label, value, text, color, at }] }
// labelw : largeur réservée aux étiquettes (250 px par défaut, dans base.css) quand elles sont longues (« 30 mph · 50 km/h »)
HF.el.bars = {
  mount(sec, p) {
    const y0 = p.y ?? 770, track = p.track ?? 610;
    const title = p.title ? HF.h("div", { class: "group-title", text: p.title, style: { top: y0 + "px" } }, sec) : null;
    const bars = p.rows.map((r, i) => {
      const color = HF.col(r.color, "cyan");
      const row = HF.h("div", { class: "row", style: { top: y0 + 60 + i * 110 + "px" } }, sec);
      HF.h("div", { class: "label", text: r.label }, row);
      const tr = HF.h("div", { class: "track", style: { width: track + "px", ...(p.labelw ? { left: p.labelw + "px" } : {}) } }, row);
      const bar = HF.h("div", { class: "bar", style: { background: color, boxShadow: `0 0 34px ${color}88` } }, tr);
      const txt = HF.h("span", { text: r.text ?? "" }, bar);
      return { row, bar, txt, w: Math.max(32, (track * r.value) / p.vmax), at: r.at ?? p.at + 0.3 + i * 0.6 };
    });
    return (tl) => {
      if (title) tl.fromTo(title, { y: 24, opacity: 0 }, { y: 0, opacity: 1, duration: 0.45, ease: "power3.out" }, p.at);
      for (const b of bars) {
        tl.fromTo(b.row, { opacity: 0 }, { opacity: 1, duration: 0.3 }, Math.min(b.at, p.at + 0.1));
        tl.fromTo(b.bar, { width: 32 }, { width: b.w, duration: 0.8, ease: "back.out(1.2)" }, b.at);
        tl.fromTo(b.txt, { opacity: 0 }, { opacity: 1, duration: 0.25 }, b.at + 0.45);
      }
    };
  },
};

// { from, to, decimals, unit, label, color, at, duration, y, size, gauge: { max, ticks } }
// Sans cadran : un grand nombre qui défile. Avec cadran : un compteur de vitesse dont l'aiguille suit.
HF.el.counter = {
  mount(sec, p) {
    const color = HF.col(p.color, "cyan"), y = p.y ?? 820, size = p.size ?? 170;
    const box = HF.h("div", { class: "counter", style: { top: y + "px" } }, sec);
    let needle = null, arc = null, L = 0;
    if (p.gauge) {
      const R = 300, cx = 540, cy = 340;
      const s = HF.svg("svg", { width: 1080, height: 420, viewBox: "0 0 1080 420", class: "gauge" }, box);
      const a0 = Math.PI * 0.85, a1 = Math.PI * 2.15;
      const pt = (a, r) => [cx + r * Math.cos(a), cy + r * Math.sin(a)];
      const d = `M ${pt(a0, R)} A ${R} ${R} 0 1 1 ${pt(a1, R)}`;
      HF.svg("path", { d, fill: "none", stroke: "#1b2232", "stroke-width": 22, "stroke-linecap": "round" }, s);
      arc = HF.svg("path", { d, fill: "none", stroke: color, "stroke-width": 22, "stroke-linecap": "round", style: `filter: drop-shadow(0 0 14px ${color})` }, s);
      L = R * (a1 - a0);
      arc.setAttribute("stroke-dasharray", `${L} ${L}`);
      const n = p.gauge.ticks ?? 7;
      for (let k = 0; k <= n; k++) {
        const a = a0 + ((a1 - a0) * k) / n, [x1, y1] = pt(a, R - 34), [x2, y2] = pt(a, R - 58);
        HF.svg("line", { x1, y1, x2, y2, stroke: "#5b6678", "stroke-width": 5, "stroke-linecap": "round" }, s);
        const [tx, ty] = pt(a, R - 92);
        const lab = HF.svg("text", { x: tx, y: ty + 12, "text-anchor": "middle", fill: "#8a94a6", "font-size": 30, "font-weight": 800 }, s);
        lab.textContent = Math.round((p.gauge.max * k) / n);
      }
      needle = HF.svg("line", { x1: cx, y1: cy, x2: cx + R - 70, y2: cy, stroke: HF.theme.white, "stroke-width": 9, "stroke-linecap": "round" }, s);
      HF.svg("circle", { cx, cy, r: 18, fill: HF.theme.white }, s);
      box.dataset.a0 = a0; box.dataset.a1 = a1;
    }
    const val = HF.h("div", { class: "counter-value", style: { fontSize: size + "px", color: HF.theme.white, marginTop: p.gauge ? "-40px" : "0" } }, box);
    const lab = p.label ? HF.h("div", { class: "counter-label", text: p.label, style: { color } }, box) : null;
    const o = { v: p.from ?? 0 };
    const draw = () => {
      val.textContent = HF.num(o.v, p.decimals ?? 0) + (p.unit ? ` ${p.unit}` : "");
      if (needle) {
        const u = HF.clamp(o.v / p.gauge.max), a0 = +box.dataset.a0, a1 = +box.dataset.a1;
        needle.setAttribute("transform", `rotate(${((a0 + (a1 - a0) * u) * 180) / Math.PI} 540 340)`);
        arc.setAttribute("stroke-dashoffset", L * (1 - u));
      }
    };
    draw();
    return (tl) => {
      if (!p.instant) tl.fromTo(box, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, p.at);  // instant : cadran visible dès l'image 0
      tl.fromTo(o, { v: p.from ?? 0 }, { v: p.to, duration: p.duration ?? 1.2, ease: "power2.out", onUpdate: draw }, p.at + 0.15);
      for (const s of p.steps || []) tl.to(o, { v: s.to, duration: s.duration ?? 0.8, ease: "power2.inOut", onUpdate: draw }, s.at);
      // l'équivalence (« ≈ 100 KM/H ») n'apparaît qu'une fois le nombre arrivé : sinon « 24 mph ≈ 100 KM/H » pendant le défilement
      if (lab) tl.fromTo(lab, { opacity: 0 }, { opacity: 1, duration: 0.3 }, p.at + 0.15 + (p.duration ?? 1.2) * 0.85);
    };
  },
};

// { expr: "x*x", x: [min, max], yrange: [min, max], y, height, x_label, y_label, color, at, duration,
//   markers: [{ x, label, color, at }] } — la courbe se trace, puis des repères se posent dessus
HF.el.curve = {
  mount(sec, p) {
    const color = HF.col(p.color, "cyan");
    const top = p.y ?? 700, Hh = p.height ?? 460, left = 150, Wd = p.width ?? 820;
    const f = new Function("x", `return ${p.expr};`);
    const [x0, x1] = p.x, [y0, y1] = p.yrange;
    const X = (x) => left + ((x - x0) / (x1 - x0)) * Wd, Y = (y) => Hh - ((y - y0) / (y1 - y0)) * Hh + 20;
    const s = HF.svg("svg", { width: 1080, height: Hh + 120, class: "curve", style: `top:${top}px` }, sec);
    HF.svg("line", { x1: left, y1: Y(y0), x2: left + Wd, y2: Y(y0), stroke: "#5b6678", "stroke-width": 4 }, s);
    HF.svg("line", { x1: left, y1: Y(y0), x2: left, y2: 10, stroke: "#5b6678", "stroke-width": 4 }, s);
    const t1 = HF.svg("text", { x: left + Wd, y: Y(y0) + 60, "text-anchor": "end", fill: "#b3bdcc", "font-size": 36, "font-weight": 800 }, s); t1.textContent = p.x_label || "";
    const t2 = HF.svg("text", { x: left + 20, y: 40, fill: "#b3bdcc", "font-size": 36, "font-weight": 800 }, s); t2.textContent = p.y_label || "";
    let d = "";
    for (let k = 0; k <= 80; k++) { const x = x0 + ((x1 - x0) * k) / 80; d += `${k ? "L" : "M"} ${X(x).toFixed(1)} ${Y(f(x)).toFixed(1)} `; }
    const path = HF.svg("path", { d, fill: "none", stroke: color, "stroke-width": 10, "stroke-linecap": "round", style: `filter: drop-shadow(0 0 12px ${color})` }, s);
    const L = path.getTotalLength();
    path.setAttribute("stroke-dasharray", `${L} ${L}`);
    path.setAttribute("stroke-dashoffset", L);
    const marks = (p.markers || []).map((m) => {
      const mc = HF.col(m.color, "yellow"), g = HF.svg("g", { opacity: 0 }, s);
      HF.svg("line", { x1: X(m.x), y1: Y(y0), x2: X(m.x), y2: Y(f(m.x)), stroke: mc, "stroke-width": 4, "stroke-dasharray": "10 10" }, g);
      HF.svg("circle", { cx: X(m.x), cy: Y(f(m.x)), r: 16, fill: mc }, g);
      const tx = HF.svg("text", { x: X(m.x), y: Y(f(m.x)) - 34, "text-anchor": "middle", fill: mc, "font-size": 40, "font-weight": 900 }, g);
      tx.textContent = m.label;
      return { g, m };
    });
    return (tl) => {
      tl.fromTo(s, { opacity: 0 }, { opacity: 1, duration: 0.3 }, p.at);
      tl.fromTo(path, { attr: { "stroke-dashoffset": L } }, { attr: { "stroke-dashoffset": 0 }, duration: p.duration ?? 1.4, ease: "power2.inOut" }, p.at + 0.1);
      for (const { g, m } of marks) tl.fromTo(g, { opacity: 0 }, { opacity: 1, duration: 0.3 }, m.at);
    };
  },
};
