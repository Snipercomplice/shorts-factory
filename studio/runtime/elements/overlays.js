// Calques communs posés au-dessus des plans : grille, poussières, vignette, grain.
// Mêmes réglages que le décor des engine.py (grille de 60 px qui défile, 70 poussières).
HF.el.grid = {
  mount(layer) {
    Object.assign(layer.style, {
      inset: "-60px 0 0 0",
      backgroundImage:
        "repeating-linear-gradient(90deg, rgba(128,179,255,0.05) 0 1.2px, rgba(128,179,255,0) 1.2px 60px)," +
        "repeating-linear-gradient(0deg, rgba(128,179,255,0.05) 0 1.2px, rgba(128,179,255,0) 1.2px 60px)",
    });
    HF.onTick((t) => { const o = (t * 12) % 60; layer.style.transform = `translate(${o * 0.2}px, ${o}px)`; });
  },
};

HF.el.dust = {
  mount(layer, p) {
    const rnd = HF.rng(p.seed || 5), dots = [];
    for (let i = 0; i < (p.count || 70); i++) {
      const r = rnd() * 2 + 0.6, pp = rnd();
      const d = HF.h("div", { class: "dot", style: { width: 2 * r + "px", height: 2 * r + "px", opacity: 0.1 + 0.12 * pp } }, layer);
      dots.push({ d, x: rnd() * HF.W, y: rnd() * HF.H, p: pp });
    }
    HF.onTick((t) => {
      for (const { d, x, y, p } of dots) {
        const yy = (((y - t * 18 * (0.5 + p)) % HF.H) + HF.H) % HF.H;
        d.style.transform = `translate(${x + 8 * Math.sin(t * 0.6 + p * 9)}px, ${yy}px)`;
      }
    });
  },
};

HF.el.vignette = {
  mount(layer) {
    layer.style.background = "radial-gradient(ellipse 75% 62% at 50% 50%, rgba(0,0,0,0) 40%, rgba(0,0,0,0.55) 100%)";
  },
};

HF.el.grain = {
  mount(layer) {
    Object.assign(layer.style, { inset: "-40px", opacity: 0.06, mixBlendMode: "overlay" });
    layer.innerHTML = `<svg width="1160" height="2000"><filter id="grain-n"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3"/></filter><rect width="100%" height="100%" filter="url(#grain-n)"/></svg>`;
    HF.onTick((t) => { const k = Math.floor(t * 30) % 6; layer.style.transform = `translate(${-(k * 7) % 40}px, ${-(k * 13) % 40}px)`; });
  },
};
