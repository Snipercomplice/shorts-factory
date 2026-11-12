// nuit.js : couches de « nuit lumineuse » réutilisables pour une scène Canvas 2D (essai du 12/11, d'après essais/style_nuit/plage.html).
// Aucune image ni service : bruit fbm calculé une fois en JS, puis dessiné comme une image (donc coût par image faible).
// Usage dans une scène :
//   <script src="../style_nuit/nuit.js"></script>          (avant le script de la scène)
//   NUIT.ciel(g, { rect: [x0, y0, w, h], n, t, light: [x, y], seed })   // dans le repère courant (monde ou écran)
//       n = nuit (0 rien, 1 pleine nuit) : les étoiles s'allument une à une, puis la Voie lactée, puis les liserés des nuages
//       light = d'où vient la lumière des nuages (lune, ou lueur du couchant) dans le même repère que rect
//   NUIT.bloom(g, canvas, force)   // à la fin de l'image : les zones claires (fleurs, lune, lucioles) rayonnent
//   NUIT.halo(g, x, y, r, rgb, a)  // lueur radiale
// Les textures sont mises en cache par (rect, light, seed) : un rect fixe par lieu garde les raccords identiques des deux côtés d'une coupe.
(function () {
  const TAU = Math.PI * 2, cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, t) => a + (b - a) * t;
  const ss = (a, b, x) => { const t = cl((x - a) / (b - a)); return t * t * (3 - 2 * t); };
  const mk = (w, h) => { const c = document.createElement('canvas'); c.width = Math.max(1, w | 0); c.height = Math.max(1, h | 0); return c; };
  function hash(i, j) { let h = Math.imul(i, 374761393) + Math.imul(j, 668265263) | 0; h = Math.imul(h ^ (h >>> 13), 1274126177); h ^= h >>> 16; return (h >>> 0) / 4294967296; }
  function vnoise(x, y) { const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi, u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf);
    const a = hash(xi, yi), b = hash(xi + 1, yi), c = hash(xi, yi + 1), d = hash(xi + 1, yi + 1); return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v; }
  function fbm(x, y, o = 5) { let s = 0, a = 0.5, f = 1, n = 0; for (let i = 0; i < o; i++) { s += a * vnoise(x * f + i * 17.3, y * f - i * 9.1); n += a; a *= 0.5; f *= 2.03; } return s / n; }
  const cache = {};

  // Voie lactée : bande diagonale (du haut à gauche vers la droite), nuées, couloirs de poussière sombres
  function milky(rect, seed) {
    const [x0, y0, w, h] = rect, s = 3, cw = w / s | 0, ch = h / s | 0, c = mk(cw, ch), x = c.getContext('2d'), im = x.createImageData(cw, ch);
    const A = [x0 + w * 0.15, y0], B = [x0 + w * 0.95, y0 + h * 0.75], dx = B[0] - A[0], dy = B[1] - A[1], L = Math.hypot(dx, dy), o = seed * 31;
    for (let j = 0; j < ch; j++) for (let i = 0; i < cw; i++) {
      const X = x0 + i * s, Y = y0 + j * s, md = ((X - A[0]) * dy - (Y - A[1]) * dx) / L, ms = ((X - A[0]) * dx + (Y - A[1]) * dy) / L, wid = (0.09 + 0.03 * Math.sin(ms * 0.004)) * w;
      const band = Math.exp(-Math.pow((md + 0.03 * w * fbm(ms * 0.002 + o, 3)) / wid, 2));
      const cloud = fbm(X * 0.006 + o, Y * 0.006, 6), fine = fbm(X * 0.03, Y * 0.03 + o, 3);
      const dust = ss(0.5, 0.7, fbm(ms * 0.005 + 40 + o, md * 0.011, 5)) * Math.exp(-Math.pow((md - 0.01 * w) / (0.05 * w), 2));
      const v = band * (0.35 + 0.9 * cloud) * (0.8 + 0.4 * fine) * (1 - 0.6 * dust), warm = ss(0.55, 0.8, cloud) * band, k = (j * cw + i) * 4;
      im.data[k] = 120 * v + 70 * warm; im.data[k + 1] = 140 * v + 40 * warm; im.data[k + 2] = 230 * v + 30 * warm; im.data[k + 3] = 255;
    }
    x.putImageData(im, 0, 0); return c;
  }
  // nuages : densité fbm ; liseré = la densité chute du côté de la lumière
  function clouds(rect, light, seed) {
    const [x0, y0, w, h] = rect, s = 2, cw = w / s | 0, ch = h / s | 0, c = mk(cw, ch), x = c.getContext('2d'), im = x.createImageData(cw, ch), o = seed * 13;
    const yb = y0 + h * 0.42, ye = y0 + h;                                 // les nuages restent dans le bas du ciel
    const D = (X, Y) => { const band = ss(yb, yb + h * 0.2, Y) * (1 - 0.6 * ss(ye - h * 0.06, ye, Y)); return (fbm(X * 0.0062 + o, Y * 0.0135, 4) * 1.45 - 0.2) * band; };
    for (let j = 0; j < ch; j++) for (let i = 0; i < cw; i++) {
      const X = x0 + i * s, Y = y0 + j * s, k = (j * cw + i) * 4;
      if (Y < yb) { im.data[k + 3] = 0; continue; }
      const d = D(X, Y), a = ss(0.4, 0.5, d); if (a <= 0) { im.data[k + 3] = 0; continue; }
      const lx = light[0] - X, ly = light[1] - Y, l = Math.hypot(lx, ly) || 1, ux = lx / l, uy = ly / l;
      const rim = cl((d - D(X + ux * 9, Y + uy * 9)) * 4.5), inner = cl((d - D(X + ux * 40, Y + uy * 40)) * 1.4), far = ss(yb, ye, Y);
      const lit = cl(0.1 + 1.1 * rim + 0.45 * inner) * (1 - 0.45 * far);
      im.data[k] = lerp(8 + 14 * far, 150, lit); im.data[k + 1] = lerp(16, 178, lit); im.data[k + 2] = lerp(48, 245, lit); im.data[k + 3] = 255 * a * (0.92 - 0.25 * far);
    }
    x.putImageData(im, 0, 0); return c;
  }
  function stars(rect, seed) {
    const [x0, y0, w, h] = rect, out = []; let sd = 7 + seed; const R = () => { sd = (sd * 16807) % 2147483647; return sd / 2147483647; };
    const A = [x0 + w * 0.15, y0], B = [x0 + w * 0.95, y0 + h * 0.75], dx = B[0] - A[0], dy = B[1] - A[1], L = Math.hypot(dx, dy), N = Math.round(w * h / 300);
    for (let n = 0; out.length < N && n < N * 12; n++) {
      const x = x0 + R() * w, y = y0 + R() * h, md = ((x - A[0]) * dy - (y - A[1]) * dx) / L;
      if (R() > 0.18 + 0.82 * Math.exp(-Math.pow(md / (0.12 * w), 2))) continue;
      const r = R(), sz = r < 0.9 ? 0.6 + R() * 0.8 : r < 0.985 ? 1.3 + R() * 1.0 : 2.2 + R() * 1.6;
      out.push([x, y, sz, R(), R() * TAU, 0.4 + R() * 0.6, R()]);   // dernier champ : ordre d'apparition au crépuscule (les brillantes d'abord)
    }
    out.forEach(s => { s[6] = s[2] > 2 ? s[6] * 0.25 : s[2] > 1.3 ? 0.2 + s[6] * 0.4 : 0.35 + s[6] * 0.65; });
    return out;
  }
  function get(rect, light, seed) {
    const key = rect.join(',') + '|' + (light || []).map(v => v | 0).join(',') + '|' + seed;
    if (!cache[key]) cache[key] = { mw: milky(rect, seed), cl: light ? clouds(rect, light, seed) : null, st: stars(rect, seed) };
    return cache[key];
  }
  function halo(g, x, y, r, col, al) { if (al <= 0.003) return; const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, `rgba(${col},${al})`); gr.addColorStop(1, `rgba(${col},0)`); g.fillStyle = gr; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); }
  function ciel(g, o) {
    const n = cl(o.n), t = o.t || 0, rect = o.rect, T = get(rect, o.light, o.seed || 0); if (n <= 0.01) return;
    const [x0, y0, w, h] = rect, fadeY = y => ss(y0 + h, y0 + h - h * 0.14, y);
    g.save(); g.globalCompositeOperation = 'lighter'; g.imageSmoothingEnabled = true;
    { const m = o.mw == null ? 1 : o.mw; g.filter = 'blur(2px)'; for (let r = m; r > 0.01; r -= 1) { g.globalAlpha = ss(0.35, 1, n) * Math.min(1, r); g.drawImage(T.mw, x0, y0, w, h); } g.filter = 'none'; g.globalAlpha = 1; }   // mw > 1 : Voie lactée renforcée (posée plusieurs fois)
    for (const [x, y, sz, tint, ph, b, on] of T.st) {
      const a0 = ss(on, on + 0.15, n); if (a0 <= 0) continue;
      const a = a0 * b * (0.75 + 0.25 * Math.sin(t * (2 + b * 3) + ph)) * fadeY(y);
      g.fillStyle = tint < 0.15 ? `rgba(255,214,170,${a})` : tint < 0.4 ? `rgba(190,215,255,${a})` : `rgba(240,245,255,${a})`;
      if (sz < 1.3) g.fillRect(x, y, sz, sz); else { g.beginPath(); g.arc(x, y, sz * 0.6, 0, TAU); g.fill(); if (sz > 2) halo(g, x, y, sz * 5, '200,220,255', 0.25 * a); }
    }
    g.restore();
    if (T.cl) { g.save(); g.globalAlpha = ss(0.1, 0.8, n) * (o.clouds == null ? 1 : o.clouds); g.imageSmoothingEnabled = true; g.filter = 'blur(3px)'; g.drawImage(T.cl, x0, y0, w, h); g.filter = 'none'; g.restore(); }
  }
  // bloom : copie de l'image, seuil approché (luminosité basse + contraste fort), flou, ajout
  let BL = null;
  function bloom(g, cv, force = 1) {
    if (force <= 0.01) return;
    const W = cv.width, H = cv.height; if (!BL || BL.width !== W / 4) BL = mk(W / 4, H / 4); const b = BL.getContext('2d');
    b.setTransform(1, 0, 0, 1, 0, 0); b.globalCompositeOperation = 'source-over'; b.filter = 'brightness(0.45) contrast(5)'; b.drawImage(cv, 0, 0, W / 4, H / 4); b.filter = 'none';
    g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'lighter'; g.imageSmoothingEnabled = true;
    g.filter = 'blur(6px)'; g.globalAlpha = 0.35 * force; g.drawImage(BL, 0, 0, W, H);
    g.filter = 'blur(22px)'; g.globalAlpha = 0.4 * force; g.drawImage(BL, 0, 0, W, H);
    g.restore(); g.filter = 'none';
  }
  window.NUIT = { ciel, bloom, halo, fbm };
})();
