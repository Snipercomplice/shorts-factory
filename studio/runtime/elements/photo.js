// Image plein cadre (storyboard FLUX) animée façon caméra : zoom lent, glissement, à-coup sur un repère,
// tremblement de chaleur. Les images sont dans episodes/<id>/images/ (copiées par build.mjs).
// { src, from: {scale, x, y}, to: {scale, x, y}, punch: [t…], heat: 0-1, dim: 0-1 }
HF.el.photo = {
  mount(sec, p, ctx) {
    const box = HF.h("div", { class: "photo", style: { position: "absolute", inset: "0", overflow: "hidden" } }, sec);
    const img = HF.h("img", { src: "assets/images/" + p.src, style: {
      position: "absolute", left: "0", top: "0", width: "100%", height: "100%", objectFit: "cover", transformOrigin: "50% 50%",
      filter: p.heat ? "url(#photo-heat-" + ctx.index + ")" : "none",
    } }, box);
    if (p.heat) {
      const svg = HF.svg("svg", { width: 0, height: 0, style: "position:absolute" }, box);
      const f = HF.svg("filter", { id: "photo-heat-" + ctx.index }, svg);
      const turb = HF.svg("feTurbulence", { type: "fractalNoise", baseFrequency: "0.012 0.04", numOctaves: 2, seed: 4 }, f);
      HF.svg("feDisplacementMap", { in: "SourceGraphic", scale: 14 * p.heat }, f);
      HF.onTick((t) => turb.setAttribute("seed", Math.floor(t * 12) % 50));
    }
    // assombrit le bas de l'image pour garder les sous-titres lisibles
    HF.h("div", { style: { position: "absolute", inset: "0", background:
      `linear-gradient(180deg, rgba(0,0,0,${0.25 * (p.dim ?? 1)}) 0%, rgba(0,0,0,0) 30%, rgba(0,0,0,0) 55%, rgba(0,0,0,${0.6 * (p.dim ?? 1)}) 100%)` } }, box);
    const a = { scale: 1.08, x: 0, y: 0, ...(p.from || {}) }, b = { scale: 1.2, x: 0, y: 0, ...(p.to || {}) };
    const dur = Math.max(0.1, ctx.end - ctx.start + 0.4);
    return (tl) => {
      tl.fromTo(img, { scale: a.scale, x: a.x, y: a.y }, { scale: b.scale, x: b.x, y: b.y, duration: dur, ease: "none" }, Math.max(0, ctx.start - 0.2));
      for (const t of p.punch || []) tl.fromTo(box, { scale: 1.07 }, { scale: 1, duration: 0.35, ease: "expo.out" }, t);
    };
  },
};
