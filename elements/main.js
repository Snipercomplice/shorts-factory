// ÉLÉMENT « main » : main et avant-bras STYLISÉS, articulés, pour tous les films (bibliothèque d'éléments, h 24/11).
// Pourquoi stylisée : recherche/fluidite_mains_2026-11-24 (70 Reels relevés) : aucun Reel qui a marché ne dessine une main
// réaliste ; une main semi-réaliste promet le réel puis bouge en pantin (« amateur », h 24/11). Ici : formes pleines et rondes,
// deux tons + une lumière de bord, aucune ligne de contour, aucun ongle ; elle ne promet que ce qu'elle tient.
// Deux grammaires : o.style = 'pleine' (défaut, main dessinée) ou 'schema' (barre + point, comme les Reels d'auto-école à 64-69 k).
//
// Usage (après tools/mouvement.js si on l'anime) :
//   <script src="../../elements/main.js"></script>
//   EL.main(g, { x, y, angle, echelle, pose: 'prise' | 'ouverte' | 'pointe' | 'appuie' | 'poing', cote: 'gauche' | 'droite',
//                coude: [x, y], peau: 'claire' | 'mate' | 'foncee', manche: '#1d2a40', lumiere: -0.6, doigts: [c0..c3], pouce: c,
//                ecart: 1, style: 'pleine' | 'schema', alpha: 1 })
//   (x, y) = poignet ; angle = direction des doigts (0 = vers le haut, rad, sens horaire) ; coude = où part l'avant-bras (hors
//   champ possible) ; doigts = flexion 0-1 de l'index à l'auriculaire (remplace la pose), pouce idem ; lumiere = direction de la
//   lumière en rad (−0,6 = haut gauche). Animer : flexions et angle par Mouvement.retard / Mouvement.poignet (articulations qui suivent).
// Statut : voir elements/registre.json (un film ne prend comme héros qu'un élément validé par h : tools/elements.py verifier).
(function () {
  const EL = window.EL = window.EL || {};
  const TAU = Math.PI * 2, cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, t) => a + (b - a) * t;
  const PEAUX = { claire: ['#f2c9a8', '#d9a07c', '#b77a58', '#ffe6d2'], mate: ['#d49a6e', '#b37850', '#8a5636', '#f3c8a2'],
                  foncee: ['#9a6646', '#7a4c31', '#563220', '#c99272'] };   // [base, ombre, ombre profonde, lumière]
  const POSES = {   // flexion de [index, majeur, annulaire, auriculaire], pouce, écart
    ouverte: [[0.05, 0.03, 0.06, 0.1], 0.05, 1], prise: [[0.78, 0.82, 0.85, 0.88], 0.55, 0.35], poing: [[1, 1, 1, 1], 0.8, 0.2],
    pointe: [[0.0, 0.92, 0.95, 0.97], 0.6, 0.3], appuie: [[0.22, 0.8, 0.85, 0.9], 0.55, 0.35] };
  // proportions (unités à l'échelle 1, poignet en (0,0), doigts vers −y) : paume 118 de large, 128 de long
  const BASES = [[-42, -128], [-14, -136], [14, -133], [40, -122]];
  const LONG = [[46, 28, 22], [52, 32, 24], [48, 30, 23], [38, 24, 19]];
  const LARG = [27, 28, 26, 22];
  const DIR = [-0.1, -0.02, 0.06, 0.16];

  // doigt : vu de dos, une flexion le RACCOURCIT (il plonge sous les jointures) et le courbe à peine ; jamais une griffe
  function chaineDoigt(k, flex, ecart) {
    let a = DIR[k] * ecart * (1 - 0.6 * flex), x = BASES[k][0], y = BASES[k][1]; const pts = [[x, y]];
    LONG[k].forEach((L, n) => { const vis = 1 - flex * [0.82, 1, 1][n]; if (vis <= 0.04) return; a += flex * 0.12; x += Math.sin(a) * L * vis; y -= Math.cos(a) * L * vis; pts.push([x, y]); });
    if (pts.length === 1) pts.push([x, y - 6]);
    return pts;
  }
  // pouce : part du bas de la paume côté intérieur ; replié = il passe devant la paume, raccourci
  function chainePouce(c) {
    const a0 = lerp(0.95, 0.15, c); let a = a0, x = 44, y = -34; const pts = [[x, y]];
    [[44, 0], [32, 0.25]].forEach(([L, f]) => { a -= f * (0.4 + c); const vis = 1 - 0.45 * c; x += Math.sin(a) * L * vis; y -= Math.cos(a) * L * vis; pts.push([x, y]); });
    return pts;
  }
  function ligne(L, pts, w) { L.lineWidth = w; L.beginPath(); L.moveTo(pts[0][0], pts[0][1]); for (let i = 1; i < pts.length; i++) L.lineTo(pts[i][0], pts[i][1]); L.stroke(); }
  const CALQUES = [];
  function calque(g, i = 0) { const W = g.canvas.width, H = g.canvas.height; if (!CALQUES[i] || CALQUES[i].width !== W) { CALQUES[i] = document.createElement('canvas'); CALQUES[i].width = W; CALQUES[i].height = H; } return CALQUES[i]; }

  EL.main = function (g, o = {}) {
    const P = PEAUX[o.peau || 'mate'], s = o.echelle || 1, cote = o.cote === 'droite' ? -1 : 1;
    const pose = POSES[o.pose || 'ouverte'], flex = o.doigts || pose[0], pouce = o.pouce ?? pose[1], ecart = o.ecart ?? pose[2];
    const ang = o.angle || 0, la = (o.lumiere ?? -0.6) - ang, lx = Math.sin(la), ly = -Math.cos(la);
    g.save(); g.globalAlpha = o.alpha ?? 1;
    // ---- avant-bras et manche (dans le repère de l'écran) ----
    if (o.coude) {
      const [ex, ey] = o.coude, dx = ex - o.x, dy = ey - o.y, L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L, ww = 92 * s, ew = 150 * s;
      if (o.style === 'schema') { g.strokeStyle = o.manche || '#3b82c4'; g.lineCap = 'round'; g.lineWidth = 46 * s; g.beginPath(); g.moveTo(o.x, o.y); g.lineTo(ex, ey); g.stroke(); }
      else {
        const P2 = (u, sd, k = 1) => [o.x + dx * u + nx * lerp(ww, ew, u) / 2 * sd * k, o.y + dy * u + ny * lerp(ww, ew, u) / 2 * sd * k];
        g.fillStyle = P[1]; g.beginPath(); [P2(0, 1), P2(0.22, 1), P2(0.22, -1), P2(0, -1)].forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.fill();
        g.fillStyle = P[0]; g.beginPath(); [P2(0, 0.7), P2(0.22, 0.7), P2(0.22, -0.55), P2(0, -0.55)].forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.fill();
        const man = o.manche || '#1d2a40';
        g.fillStyle = man; g.beginPath(); [P2(0.18, 1.14), P2(1.05, 1.14), P2(1.05, -1.14), P2(0.18, -1.14)].forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.fill();
        g.fillStyle = 'rgba(255,255,255,0.10)'; g.beginPath(); [P2(0.18, 1.14), P2(1.05, 1.14), P2(1.05, 0.55), P2(0.18, 0.62)].forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.fill();
        g.fillStyle = 'rgba(0,0,0,0.22)'; g.beginPath(); [P2(0.18, 1.16), P2(0.25, 1.16), P2(0.25, -1.16), P2(0.18, -1.16)].forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.fill();   // revers
      }
    }
    g.translate(o.x, o.y); g.rotate(ang); g.scale(s * cote, s);
    if (o.style === 'schema') {   // barre + point : la main est un disque, le doigt qui agit un petit trait
      g.fillStyle = o.couleur || '#FF6B1A'; g.beginPath(); g.arc(0, -60, 58, 0, TAU); g.fill();
      if ((o.pose || '') === 'pointe' || (o.pose || '') === 'appuie') { g.strokeStyle = o.couleur || '#FF6B1A'; g.lineCap = 'round'; g.lineWidth = 26; g.beginPath(); g.moveTo(-10, -100); g.lineTo(-18, -178); g.stroke(); }
      g.restore(); return;
    }
    const lxL = lx * cote, lyL = ly;
    // la main est UNE forme pleine (calque), ombrée d'un seul aplat du côté opposé à la lumière, comme en motion design
    const C = calque(g), L = C.getContext('2d'), M = g.getTransform();
    L.setTransform(1, 0, 0, 1, 0, 0); L.clearRect(0, 0, C.width, C.height); L.setTransform(M); L.lineCap = 'round'; L.lineJoin = 'round';
    const doigtsPts = [0, 1, 2, 3].map(k => chaineDoigt(k, flex[k], ecart));
    const pp = chainePouce(pouce);
    // séparation des doigts : chaque doigt pose d'abord un liseré d'ombre, puis sa couleur (l'index passe devant)
    L.strokeStyle = P[2]; ligne(L, pp, 34);
    L.fillStyle = P[0]; L.strokeStyle = P[0]; ligne(L, pp, 30);
    L.beginPath(); L.moveTo(-46, 4); L.bezierCurveTo(-60, -40, -62, -100, -54, -126); L.quadraticCurveTo(-4, -146, 52, -122);
    L.bezierCurveTo(60, -92, 56, -40, 44, 4); L.quadraticCurveTo(0, 14, -46, 4); L.closePath(); L.fill();
    for (let k = 3; k >= 0; k--) { L.strokeStyle = P[2]; ligne(L, doigtsPts[k], LARG[k] + 4); L.strokeStyle = P[0]; ligne(L, doigtsPts[k], LARG[k]); }
    L.globalCompositeOperation = 'source-atop';
    // ombre : ce qui n'est pas éclairé = la forme moins sa copie décalée vers la lumière
    const O = calque(g, 1), Lo = O.getContext('2d');
    Lo.setTransform(1, 0, 0, 1, 0, 0); Lo.clearRect(0, 0, O.width, O.height); Lo.setTransform(M); Lo.lineCap = 'round'; Lo.lineJoin = 'round';
    Lo.fillStyle = P[1]; Lo.fillRect(-500, -500, 1000, 1000);
    Lo.globalCompositeOperation = 'destination-out'; Lo.translate(lxL * 13, lyL * 13);
    { Lo.strokeStyle = Lo.fillStyle = '#000'; ligne(Lo, pp, 30);
      Lo.beginPath(); Lo.moveTo(-46, 4); Lo.bezierCurveTo(-60, -40, -62, -100, -54, -126); Lo.quadraticCurveTo(-4, -146, 52, -122);
      Lo.bezierCurveTo(60, -92, 56, -40, 44, 4); Lo.quadraticCurveTo(0, 14, -46, 4); Lo.closePath(); Lo.fill();
      for (let k = 3; k >= 0; k--) ligne(Lo, doigtsPts[k], LARG[k]); }
    L.setTransform(1, 0, 0, 1, 0, 0); L.globalAlpha = 0.85; L.drawImage(O, 0, 0); L.globalAlpha = 1;
    // lumière : un reflet doux sur le dos de la main, jointures à peine marquées
    L.setTransform(M); L.fillStyle = P[3]; L.globalAlpha = 0.28; L.beginPath(); L.ellipse(lxL * 22, -78 + lyL * 22, 20, 36, 0, 0, TAU); L.fill();
    L.globalAlpha = 0.18; BASES.forEach(([bx, by], k) => { if (flex[k] < 0.6) { L.beginPath(); L.ellipse(bx + lxL * 3, by + 6, 8, 5, 0, 0, TAU); L.fill(); } });
    L.globalAlpha = 1; L.globalCompositeOperation = 'source-over';
    // ombre portée douce, puis le calque
    g.save(); g.fillStyle = 'rgba(0,0,0,0.25)'; g.filter = 'blur(16px)'; g.beginPath(); g.ellipse(12, -66, 74, 92, 0, 0, TAU); g.fill(); g.restore();
    g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(C, 0, 0);
    g.restore();
  };
  EL.main.POSES = Object.keys(POSES);
  // démonstration pour la planche de validation (elements/vitrine.html) : 3 instants = 3 poses + une prise qui se lâche
  EL.main.demo = function (g, t) {
    g.fillStyle = '#0E1621'; g.fillRect(0, 0, 1080, 1920);
    const u = cl((t - 1) / 1.2), ap = u * u * (3 - 2 * u);
    EL.main(g, { x: 300, y: 620, angle: -0.15, echelle: 1.6, pose: 'ouverte', coude: [150, 1000], lumiere: -0.7 });
    EL.main(g, { x: 780, y: 640, angle: 0.25, echelle: 1.6, pose: 'pointe', cote: 'droite', coude: [950, 1000], peau: 'claire', lumiere: -0.7 });
    const doigts = [0, 1, 2, 3].map(k => lerp(0.85, 0.05, cl(ap * 1.4 - k * 0.12)));
    EL.main(g, { x: 540, y: 1420, angle: lerp(0, -0.35, ap), echelle: 1.7, doigts, pouce: lerp(0.55, 0.05, ap), ecart: lerp(0.35, 1, ap), coude: [420, 1900], peau: 'foncee', lumiere: -0.7 });
    EL.main(g, { x: 880, y: 1300, angle: 0.3, echelle: 1.0, pose: 'appuie', style: 'schema', coude: [1000, 1700] });
  };
})();
