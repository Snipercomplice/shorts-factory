// HUD hologramme : compteur « qui arrive » sur le chiffre avec ralenti, étiquette accrochée à une pièce 3D.
// Pensés pour la scène holo3d (fond 3D) mais utilisables partout.

// { from, to, prefix, unit, decimals, label, at, hit_at, out, y, size, color }
// Le nombre part vite et freine très fort pour tomber sur « to » exactement à hit_at (impact + pulsation).
HF.el.hud = {
  mount(sec, p) {
    const color = HF.col(p.color, "yellow"), size = p.size ?? 230, y = p.y ?? 400;
    const box = HF.h("div", { class: "hud", style: { top: y + "px" } }, sec);
    const val = HF.h("div", { class: "hud-value", style: { fontSize: size + "px", color } }, box);
    const lab = p.label ? HF.h("div", { class: "hud-label", text: p.label }, box) : null;
    const ring = HF.svg("svg", { width: 1080, height: 70, viewBox: "0 0 1080 70", class: "hud-bar" }, box);
    HF.svg("rect", { x: 240, y: 28, width: 600, height: 12, rx: 6, fill: "#1b2232" }, ring);
    const fill = HF.svg("rect", { x: 240, y: 28, width: 0, height: 12, rx: 6, fill: color, filter: HF.glow(ring, 16, color) }, ring);
    const from = p.from ?? 0, to = p.to, hit = p.hit_at ?? p.at + 2, dec = p.decimals ?? 0;
    const text = (v) => `${p.prefix ?? ""}${HF.num(v, dec)}${p.unit ? p.unit : ""}`;
    val.textContent = text(from);
    HF.onTick((t) => {
      if (t < p.at) return;
      const u = HF.clamp((t - p.at) / Math.max(0.05, hit - p.at));
      const k = 1 - Math.pow(1 - u, 5);
      const v = from + (to - from) * k;
      val.textContent = text(v);
      fill.setAttribute("width", 600 * HF.clamp(Math.abs(v - from) / Math.max(1e-6, Math.abs(to - from))));
    });
    return (tl) => {
      tl.fromTo(box, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, p.at);
      tl.fromTo(val, { scale: 1 }, { scale: 1.18, duration: 0.12, ease: "power2.out" }, hit);
      tl.to(val, { scale: 1, duration: 0.5, ease: "elastic.out(1, 0.45)" }, hit + 0.12);
      if (p.out != null) tl.to(box, { opacity: 0, duration: 0.25 }, p.out);
    };
  },
};

// { anchor, text, at, out, dx, dy, color } : étiquette reliée par un trait à une pièce de la voiture 3D
// (ancres publiées par holo3d : engine, window_r, window_l, dash, seats, wheels, hood, ac). dx/dy : décalage (px)
HF.el.callout = {
  mount(sec, p) {
    const color = HF.col(p.color, "yellow");
    const svg = HF.svg("svg", { width: 1080, height: 1920, viewBox: "0 0 1080 1920", style: "position:absolute;left:0;top:0;overflow:visible" }, sec);
    const line = HF.svg("polyline", { fill: "none", stroke: color, "stroke-width": 4, "stroke-linecap": "round", filter: HF.glow(svg, 10, color) }, svg);
    const dot = HF.svg("circle", { r: 10, fill: color, filter: HF.glow(svg, 14, color) }, svg);
    const ringEl = HF.svg("circle", { r: 22, fill: "none", stroke: color, "stroke-width": 3, opacity: 0.8 }, svg);
    const tag = HF.h("div", { class: "callout", text: p.text, style: { color, borderColor: color } }, sec);
    const dx = p.dx ?? 220, dy = p.dy ?? -160;
    // côté de l'étiquette : celui demandé (signe de dx) s'il tient dans l'image, sinon l'autre
    const x1side = (x, d, w) => { const want = dx >= 0 ? 1 : -1; const fits = (s) => (s > 0 ? x + d + w <= 1040 : x - d - w >= 40); return fits(want) ? want : fits(-want) ? -want : want; };
    const place = (t, anchors) => {
      const a = anchors[p.anchor]; if (!a) return;
      const tw = tag.offsetWidth;
      const side = x1side(a.x, Math.abs(dx), tw + 140);
      const x1 = HF.clamp(a.x, 60, 1020), y1 = HF.clamp(a.y, 260, 1400);
      // l'étiquette et son trait restent dans l'image (marge 40 px, au-dessus des sous-titres)
      const y2 = HF.clamp(y1 + dy, 320, 1180);
      let left = side > 0 ? x1 + Math.abs(dx) : x1 - Math.abs(dx) - tw;
      left = HF.clamp(left, 40, 1040 - tw);
      const x2 = side > 0 ? left : left + tw, x3 = HF.clamp(x2 + side * 120, 40, 1040);
      line.setAttribute("points", `${x1},${y1} ${x2},${y2} ${x3},${y2}`);
      dot.setAttribute("cx", x1); dot.setAttribute("cy", y1); ringEl.setAttribute("cx", x1); ringEl.setAttribute("cy", y1);
      const r = 18 + 10 * Math.sin(t * 6); ringEl.setAttribute("r", r);
      tag.style.left = left + "px"; tag.style.top = y2 - 70 + "px";
    };
    if (HF.holo3d) HF.holo3d.after.push(place); else HF.onTick((t) => place(t, {}));
    return (tl) => {
      tl.fromTo([svg, tag], { opacity: 0 }, { opacity: 1, duration: 0.3 }, p.at);
      if (p.out != null) tl.to([svg, tag], { opacity: 0, duration: 0.25 }, p.out);
    };
  },
};
