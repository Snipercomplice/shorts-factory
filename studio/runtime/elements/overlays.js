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

// Zone sûre, seulement pour contrôler un rendu brouillon (SAFE_ZONE=1, voir studio/README.md).
// Rouge : bandes que l'interface couvre sur au moins une plateforme (gabarit le plus strict de
// Melvynx/video-agent-skills et instagram-agent-skill). Cadre jaune : texte visible qui y déborde.
HF.SAFE = { top: 230, bottom: 1440, right: 850, rightFrom: 900 };
HF.el.safezone = {
  mount(layer) {
    const S = HF.SAFE, band = (style) => HF.h("div", { style: { position: "absolute", background: "rgba(255,40,40,0.28)", ...style } }, layer);
    // 16:9 (vidéo longue, checkpoint 5.4) : zone sûre des titres EBU R95 = 5 % du bord (96 × 54 px), et bas 15 %
    // (y > 918) réservé aux sous-titres que YouTube affiche par-dessus
    const W = HF.SAFE16 = HF.W > HF.H ? { left: 96, right: 1824, top: 54, bottom: 918 } : null;
    if (W) {
      band({ left: "0", top: "0", width: "1920px", height: W.top + "px" });
      band({ left: "0", top: W.bottom + "px", width: "1920px", height: 1080 - W.bottom + "px" });
      band({ left: "0", top: W.top + "px", width: W.left + "px", height: W.bottom - W.top + "px" });
      band({ left: W.right + "px", top: W.top + "px", width: 1920 - W.right + "px", height: W.bottom - W.top + "px" });
    } else {
    band({ left: "0", top: "0", width: "1080px", height: S.top + "px" });
    band({ left: "0", top: S.bottom + "px", width: "1080px", height: 1920 - S.bottom + "px" });
    band({ left: S.right + "px", top: S.rightFrom + "px", width: 1080 - S.right + "px", height: S.bottom - S.rightFrom + "px" });
    }
    const boxes = [];
    // feuilles qui portent du texte ou un dessin ; pour le texte, on mesure les lettres (Range),
    // pas le bloc, qui fait souvent toute la largeur de l'image
    // #background svg text : étiquettes des scènes flat2d (chaîne fixe, 30/10) ; mesurées par getBoundingClientRect (tient compte de la caméra)
    const TEXT = ".pop, .textblock > *, .chapter, .endbtn, .endnext, .counter-value, .counter-label, .counter .gauge, .row .label, .row .bar, .group-title, .curve, .captions .pill, #background svg text:not([data-deco]), .chcard .chnum, .chcard .chtitle, .label16";
    const rect = (e) => {
      if (e instanceof SVGElement) { if (!(e.textContent || "").trim()) return { width: 0, height: 0 }; return e.getBoundingClientRect(); }
      if (e.matches(".curve")) {  // le <svg> fait toute la largeur : on prend l'union de ce qui est dessiné
        const rs = [...e.querySelectorAll("path, line, text, circle")].map((c) => c.getBoundingClientRect()).filter((r) => r.width || r.height);
        if (!rs.length) return e.getBoundingClientRect();
        const l = Math.min(...rs.map((r) => r.left)), t = Math.min(...rs.map((r) => r.top));
        const r = Math.max(...rs.map((r) => r.right)), b = Math.max(...rs.map((r) => r.bottom));
        return { left: l, top: t, right: r, bottom: b, width: r - l, height: b - t };
      }
      if (e.matches(".row .bar, .counter .gauge, .endbtn, .captions .pill")) return e.getBoundingClientRect();
      const r = document.createRange(); r.selectNodeContents(e); return r.getBoundingClientRect();
    };
    const visible = (e) => { for (let x = e; x && x !== document.body; x = x.parentElement) if (+getComputedStyle(x).opacity < 0.3 || getComputedStyle(x).display === "none") return false; return true; };
    HF.onTick(() => {
      let k = 0;
      for (const e of document.querySelectorAll(TEXT)) {
        const r = rect(e);
        if (!r.width || !r.height) continue;
        const out = W ? (r.left < W.left || r.right > W.right || r.top < W.top || r.bottom > W.bottom)
          : r.top < S.top || r.bottom > S.bottom || (r.right > S.right && r.bottom > S.rightFrom && r.top < S.bottom);
        if (!out || !visible(e)) continue;
        const b = boxes[k] || (boxes[k] = HF.h("div", { style: { position: "absolute", border: "6px solid #ffd23f", boxSizing: "border-box" } }, layer));
        Object.assign(b.style, { display: "block", left: r.left + "px", top: r.top + "px", width: r.width + "px", height: r.height + "px" });
        k++;
      }
      for (; k < boxes.length; k++) boxes[k].style.display = "none";
    });
  },
};
