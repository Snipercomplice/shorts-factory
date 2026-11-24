// Aides de dessin communes aux éléments de la bibliothèque (elements/*.js), liées au contexte passé : const A = EL.aides(g).
// Extraites de essais/main_midi/ab/_lib.js (Reel main à midi v4, PR #604). EL.place pose un élément à (x, y), angle, échelle.
(function () {
  const EL = window.EL = window.EL || {};
  const TAU = Math.PI * 2;
  EL.aides = function (g) {
    const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, t) => a + (b - a) * t;
    const rnd = i => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
    function lin(x0, y0, x1, y1, st) { const q = g.createLinearGradient(x0, y0, x1, y1); st.forEach(([o, c]) => q.addColorStop(o, c)); return q; }
    function rad(x, y, r0, r1, st, x1 = x, y1 = y) { const q = g.createRadialGradient(x, y, r0, x1, y1, r1); st.forEach(([o, c]) => q.addColorStop(o, c)); return q; }
    function glow(x, y, r, col, op = 'lighter') { g.save(); g.globalCompositeOperation = op; g.fillStyle = rad(x, y, 0, r, [[0, col], [1, 'rgba(0,0,0,0)']]); g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore(); }
    function poly(pts) { g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); }
    // courbe lisse par les points (Catmull-Rom fermée)
    function smooth(pts, closed = true) {
      const n = pts.length, P = i => pts[(i + n) % n]; g.beginPath(); g.moveTo(pts[0][0], pts[0][1]);
      for (let i = 0; i < (closed ? n : n - 1); i++) { const p0 = closed ? P(i - 1) : pts[Math.max(0, i - 1)], p1 = P(i), p2 = P(i + 1), p3 = closed ? P(i + 2) : pts[Math.min(n - 1, i + 2)];
        g.bezierCurveTo(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1]); }
      if (closed) g.closePath();
    }
    return { TAU, cl, lerp, rnd, lin, rad, glow, poly, smooth };
  };
  EL.place = function (g, o, cx, cy) { g.translate(o.x ?? cx, o.y ?? cy); g.rotate(o.angle || 0); g.scale(o.echelle || 1, o.echelle || 1); g.translate(-cx, -cy); };
})();
