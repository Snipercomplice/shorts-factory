// Style dirigé Under the Hood : la direction de lumière et de matière décidée UNE fois, appliquée par-dessus chaque plan.
// Pourquoi (h 23/11 17:52 « c'est la direction artistique qui rend vivante l'animation pendant la création ») : sans direction
// écrite, chaque film redécide la lumière en codant et prend le choix sûr (tout éclairé pareil). Ici, le plan se dessine comme
// avant, puis DIR.finir() pose la direction : le noir d'abord, des sources de lumière nommées, le halo sur ce qui brille,
// de la poussière dans la lumière, vignette et grain. Analyse : recherche/reel_DeTlbu_tH5Y/analyse.md (section 7).
// Usage, après univers_canvas.js, à la fin de window.draw(t) :
//   DIR.finir(t, { ambiant: 0.22,                       // niveau du noir (0 = noir, 1 = rien ne s'assombrit)
//     lumieres: [ [x, y, rayon, intensité, '#ffb070'] ],  // sources : l'œil va à la plus forte
//     halo: 0.55, poussiere: 40, vignette: 0.55, grain: 0.05 });
// Rien ne change dans le dessin des objets : on peut comparer un plan avec et sans direction (essais/style_dirige/).
(function () {
  const off = () => { const c = document.createElement('canvas'); c.width = g.canvas.width; c.height = g.canvas.height; return c; };
  let L, B;
  const rnd2 = i => { const x = Math.sin(i * 91.7 + 17.3) * 43758.5453; return x - Math.floor(x); };
  function finir(t, o = {}) {
    const W = g.canvas.width, H = g.canvas.height;
    const amb = o.ambiant ?? 0.22, lights = o.lumieres || [];
    g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
    // 1. Carte de lumière : noir ambiant + sources additives, puis multipliée sur l'image (le reste tombe dans le noir).
    L = L || off(); const l = L.getContext('2d');
    l.globalCompositeOperation = 'source-over';
    const a = Math.round(255 * amb); l.fillStyle = `rgb(${a},${Math.round(a * 1.02)},${Math.round(a * 1.12)})`; l.fillRect(0, 0, W, H);
    l.globalCompositeOperation = 'lighter';
    for (const [x, y, r, k, col] of lights) {
      const gr = l.createRadialGradient(x, y, 0, x, y, r);
      gr.addColorStop(0, hexA(col || '#ffffff', k)); gr.addColorStop(0.45, hexA(col || '#ffffff', k * 0.45)); gr.addColorStop(1, hexA(col || '#ffffff', 0));
      l.fillStyle = gr; l.fillRect(x - r, y - r, 2 * r, 2 * r);
    }
    g.globalCompositeOperation = 'multiply'; g.drawImage(L, 0, 0);
    // 2. Halo : ce qui est clair déborde doucement (bloom), seulement là où la lumière tombe.
    if ((o.halo ?? 0.55) > 0) {
      B = B || off(); const b = B.getContext('2d');
      b.globalCompositeOperation = 'source-over'; b.filter = 'brightness(1.5) contrast(3) blur(26px)';
      b.clearRect(0, 0, W, H); b.drawImage(g.canvas, 0, 0); b.filter = 'none';
      g.globalCompositeOperation = 'screen'; g.globalAlpha = o.halo ?? 0.55; g.drawImage(B, 0, 0); g.globalAlpha = 1;
    }
    // 3. Poussière dans la lumière : points doux qui dérivent, visibles seulement près des sources.
    g.globalCompositeOperation = 'lighter';
    const n = o.poussiere ?? 40;
    for (const [x, y, r, k, col] of lights) for (let i = 0; i < n; i++) {
      const ang = rnd2(i + x) * 6.283, d = Math.sqrt(rnd2(i * 3 + y)) * r * 0.8;
      const px = x + Math.cos(ang) * d + Math.sin(t * 0.6 + i) * 14, py = y + Math.sin(ang) * d - ((t * 18 + i * 37) % 60);
      const s = 1.5 + rnd2(i * 7) * 3, al = k * 0.35 * (1 - d / r) * (0.5 + 0.5 * Math.sin(t * 2 + i));
      if (al <= 0) continue; g.fillStyle = hexA(col || '#ffffff', al); g.beginPath(); g.arc(px, py, s, 0, 6.283); g.fill();
    }
    // 4. Vignette et grain : le cadre se referme sur le sujet, la matière n'est jamais un aplat parfait.
    g.globalCompositeOperation = 'multiply';
    const v = g.createRadialGradient(W / 2, H * 0.47, H * 0.25, W / 2, H * 0.47, H * 0.75);
    v.addColorStop(0, '#ffffff'); v.addColorStop(1, `rgb(${Math.round(255 * (1 - (o.vignette ?? 0.55)))},${Math.round(255 * (1 - (o.vignette ?? 0.55)))},${Math.round(255 * (1 - (o.vignette ?? 0.55)))})`);
    g.fillStyle = v; g.fillRect(0, 0, W, H);
    const gn = o.grain ?? 0.05;
    if (gn > 0) { g.globalCompositeOperation = 'overlay'; for (let i = 0; i < 2600; i++) { const s = rnd2(i + Math.floor(t * 24) * 13.1); g.fillStyle = s > 0.5 ? `rgba(255,255,255,${gn})` : `rgba(0,0,0,${gn})`; g.fillRect(rnd2(i * 1.7 + t) * W, rnd2(i * 2.3 + t) * H, 3, 3); } }
    g.restore(); g.globalCompositeOperation = 'source-over';
  }
  function hexA(h, a) { const n = parseInt(h.slice(1), 16); return `rgba(${n >> 16},${(n >> 8) & 255},${n & 255},${Math.max(0, Math.min(1, a))})`; }
  window.DIR = { finir };
})();
