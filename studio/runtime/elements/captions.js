// Sous-titres mot à mot, comme captions() des engine.py : groupes de 3 mots au plus, coupés à la
// ponctuation, le mot prononcé en jaune, taille 62, ligne de base à y=1270.
HF.el.captions = {
  mount(layer, p) {
    // max_width : largeur maximale en px (mise à l'échelle au-delà) ; max_chars : coupe un groupe
    // avant qu'il dépasse ce nombre de caractères, pour garder les sous-titres hors de la zone des boutons
    const words = HF.ep.words, y = p.y ?? 1270, size = p.size ?? 62, maxW = p.max_width ?? 980, maxC = p.max_chars ?? Infinity;
    const groups = [];
    let cur = [];
    for (const w of words) {
      if (cur.length && [...cur, w].map((x) => x.w).join(" ").length > maxC) { groups.push(cur); cur = []; }
      cur.push(w);
      const last = w.w.slice(-1);
      if (cur.length >= (p.group ?? 3) || ".?!".includes(last) || (",:".includes(last) && cur.length >= 2)) { groups.push(cur); cur = []; }
    }
    if (cur.length) groups.push(cur);
    const spans = groups.map((g, i) => {
      const t0 = g[0].start - 0.05;
      let t1 = i + 1 < groups.length ? groups[i + 1][0].start - 0.05 : g[g.length - 1].end + 0.6;
      t1 = Math.min(t1, g[g.length - 1].end + 0.7);
      return { t0, t1, g };
    });
    const box = HF.h("div", { class: "captions", style: { top: y - size * 0.92 + "px", fontSize: size + "px" } }, layer);
    let shown = -1, fit = 1;
    HF.onTick((t) => {
      const i = spans.findIndex((s) => s.t0 <= t && t < s.t1);
      if (i !== shown) {
        shown = i;
        box.innerHTML = i < 0 ? "" : `<span class="pill">${spans[i].g.map((w, k) => `<span data-k="${k}">${w.w.toUpperCase()}</span>`).join(" ")}</span>`;
        fit = i < 0 ? 1 : Math.min(1, maxW / box.firstChild.offsetWidth);
      }
      if (i < 0) return;
      const s = spans[i], u = HF.clamp((t - s.t0) / 0.18);
      const back = 1 + 3.2 * (u - 1) ** 3 + 2.2 * (u - 1) ** 2;     // ease_back(u, 2.2)
      box.style.transform = `scale(${fit * (0.82 + 0.18 * back)})`;
      box.querySelectorAll("[data-k]").forEach((el) => {
        const w = s.g[+el.dataset.k];
        el.style.color = w.start - 0.03 <= t && t < Math.max(w.end, w.start + 0.12) ? HF.col(p.active, "yellow") : HF.col(p.base, "white");   // active/base : couleurs du mot dit / des autres (ép. 7 : blanc / gris, l'orange reste au sujet)
      });
    });
  },
};
