// Décors et objets du Reel « ta clé ferme toutes les vitres » (en_ep106_keywindows).
// Un seul lieu : une allée de maison, la nuit, sous la pluie ; la caméra est sous le porche (lumière chaude derrière elle),
// la berline est garée de profil à 8 m, côté conducteur vers nous (avant à gauche). Coordonnées du monde = cadre du plan
// « porche » (1080×1920 à zoom 1). La main et la clé sont au premier plan, hors du monde (parallaxe propre).
// Dépend de tools/univers_canvas.js (lin, rad, rr, ss, cl, lerp, ORANGE, CREAM…).
const poly = (pts, fill, stroke, lw) => { g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); if (fill) { g.fillStyle = fill; g.fill(); } if (stroke) { g.strokeStyle = stroke; g.lineWidth = lw || 2; g.stroke(); } };
const ell = (x, y, a, b, rot, fill) => { g.beginPath(); g.ellipse(x, y, a, b, rot, 0, TAU); g.fillStyle = fill; g.fill(); };
function glow(x, y, r, col, a = 1) { if (a < 0.01) return; g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = Math.min(1, a); g.fillStyle = rad(x, y, 0, r, [[0, col], [1, 'rgba(0,0,0,0)']]); g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore(); }
let seed = 7; const rn = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const AMBER = '#FFB238';

// ---------- géométrie de la voiture (profil, avant à gauche) ----------
const GROUND = 840;
const CAR = { x0: 110, x1: 970, sill: 770, belt: 640, roof: 500 };
// ouvertures de vitre : [bas-gauche, haut-gauche, haut-droit, bas-droit] ; la vitre monte de belt à top
const WIN = {
  front: { pts: [[318, 640], [392, 520], [560, 512], [560, 640]], x0: 318, x1: 560, top: 512 },
  rear: { pts: [[578, 640], [578, 512], [716, 516], [800, 640]], x0: 578, x1: 800, top: 512 },
};
const WHEELS = [[262, 772], [818, 772]];

let _skyC = null;
function sky() {
  // le ciel et les maisons sont statiques et flous : rendus une fois dans une image, puis posés (le flou coûte cher par image)
  if (!_skyC) { _skyC = document.createElement('canvas'); _skyC.width = 2280; _skyC.height = 1500; const gg = g; g = _skyC.getContext('2d'); g.translate(600, 300); skyDraw(); g = gg; }
  g.fillStyle = '#060A12'; g.fillRect(-1200, -1200, 3480, 900); g.fillStyle = '#0A0E15'; g.fillRect(-1200, 1150, 3480, 3000);
  g.drawImage(_skyC, -600, -300);
  glow(30, 640, 220, 'rgba(240,170,80,0.25)'); glow(1110, 600, 240, 'rgba(240,170,80,0.22)');
  g.fillStyle = '#0B1018'; g.fillRect(1004, 220, 10, 640); rr(950, 210, 90, 22, 10, '#0B1018');
  glow(990, 236, 330, 'rgba(150,185,235,0.32)'); glow(990, 236, 70, 'rgba(225,238,255,0.95)');
}
function skyDraw() {
  // ciel de pluie, maisons voisines et lampadaire, flous (profondeur 3)
  g.fillStyle = lin(0, -300, 0, 1200, [[0, '#060A12'], [0.45, '#0E1726'], [0.7, '#141F2E'], [1, '#0A0E15']]); g.fillRect(-600, -300, 2280, 1500);
  g.save(); g.filter = 'blur(10px)';
  // maison d'en face (derrière la voiture) : toit, façade, fenêtres chaudes
  poly([[-200, 520], [160, 330], [520, 520]], '#121A27'); rr(-170, 510, 660, 330, 0, '#162131');
  poly([[560, 470], [900, 280], [1280, 470]], '#101826'); rr(590, 460, 660, 380, 0, '#141E2D');
  [[-60, 600, 1], [150, 600, 0], [330, 600, 1], [690, 560, 1], [880, 560, 0], [1060, 560, 1], [690, 700, 0]].forEach(([x, y, on]) => {
    rr(x, y, 110, 120, 6, on ? '#E2A955' : '#2E2A22'); if (on) { g.fillStyle = 'rgba(60,40,15,0.6)'; g.fillRect(x + 52, y, 6, 120); }
  });
  g.restore();
}
function driveway(t) {
  // asphalte mouillé : reflets étirés des lumières, flaques qui frémissent sous les gouttes
  g.fillStyle = lin(0, GROUND - 30, 0, 1920, [[0, '#121922'], [0.25, '#0E141C'], [1, '#07090D']]); g.fillRect(-1200, GROUND - 40, 3480, 2600);
  g.fillStyle = '#1A222D'; g.fillRect(-1200, GROUND - 46, 3480, 10);   // bordure du trottoir d'en face
  if (!_drC) { _drC = document.createElement('canvas'); _drC.width = 2280; _drC.height = 1200; const gg = g; g = _drC.getContext('2d'); g.translate(600, -(GROUND - 60)); drivewayRefl(); g = gg; }
  g.drawImage(_drC, -600, GROUND - 60);
  driveRipples(t);
}
let _drC = null;
function drivewayRefl() {
  g.save(); g.filter = 'blur(6px)';
  [[30, 'rgba(226,169,85,0.10)'], [205, 'rgba(226,169,85,0.06)'], [990, 'rgba(160,190,235,0.13)'], [745, 'rgba(226,169,85,0.07)']].forEach(([x, c]) => { g.fillStyle = lin(0, GROUND, 0, GROUND + 520, [[0, c], [1, 'rgba(0,0,0,0)']]); g.fillRect(x - 22, GROUND + 10, 44, 520); });
  g.restore();
  // reflet de la voiture dans l'eau (sombre, vertical)
  g.save(); g.globalAlpha = 0.18; g.filter = 'blur(5px)'; g.translate(0, 2 * GROUND + 26); g.scale(1, -1); carBody(); g.restore();
}
function driveRipples(t) {
  // flaques et ronds de pluie
  seed = 77; const P = [[210, 980, 190, 26], [700, 1060, 260, 34], [420, 1240, 330, 46], [880, 1370, 220, 40], [120, 1500, 300, 52]];
  P.forEach(([x, y, w, h]) => { ell(x, y, w, h, 0, 'rgba(120,150,190,0.10)'); ell(x, y - h * 0.2, w * 0.9, h * 0.5, 0, 'rgba(160,190,230,0.05)'); });
  for (let i = 0; i < 26; i++) {
    const [px, py, pw, ph] = P[i % P.length], ph0 = rn(), sp = 0.7 + rn() * 0.6;
    const u = ((t * sp + ph0) % 1), x = px + (rn() - 0.5) * pw * 1.4, y = py + (rn() - 0.5) * ph * 1.2, r = 6 + u * 46;
    g.strokeStyle = `rgba(200,220,250,${0.32 * (1 - u)})`; g.lineWidth = 2; g.beginPath(); g.ellipse(x, y, r, r * 0.22, 0, 0, TAU); g.stroke();
  }
}
// ---------- la berline (gris bleu foncé, éclairée par le porche) ----------
function bodyPath() {
  g.beginPath();
  g.moveTo(118, 735); g.bezierCurveTo(112, 690, 120, 650, 168, 636);   // nez
  g.lineTo(300, 616); g.bezierCurveTo(340, 560, 380, 510, 420, 498);   // capot, montant de pare-brise
  g.bezierCurveTo(520, 480, 680, 484, 730, 500);                         // pavillon
  g.bezierCurveTo(780, 520, 830, 590, 860, 618);                         // lunette arrière
  g.lineTo(950, 628); g.bezierCurveTo(968, 650, 972, 700, 962, 742);     // malle, pare-chocs arrière
  g.lineTo(118, 742); g.closePath();
}
function carBody() {
  // silhouette seule (reflets dans l'eau)
  bodyPath(); g.fillStyle = '#2B3A4D'; g.fill();
  WHEELS.forEach(([x, y]) => ell(x, y, 74, 74, 0, '#090B0E'));
}
function interior(o) {
  // ce qu'on voit par une vitre ouverte : appuie-têtes, dossiers, volant, montant central ; tissu clair qui se mouille
  g.fillStyle = '#121821'; g.fillRect(300, 480, 520, 170);
  g.fillStyle = 'rgba(226,169,85,0.03)'; g.fillRect(300, 480, 520, 170);   // lumière du porche qui entre, à peine
  if (o.dome > 0.01) { g.fillStyle = rad(560, 470, 10, 260, [[0, `rgba(255,214,150,${0.85 * o.dome})`], [1, 'rgba(255,214,150,0)']]); g.fillRect(300, 470, 520, 180); }
  // volant (vu de côté : une ellipse fine) et tableau de bord
  g.fillStyle = '#151A21'; poly([[300, 600], [360, 560], [420, 566], [420, 650], [300, 650]], '#151A21');
  g.strokeStyle = '#20262E'; g.lineWidth = 12; g.beginPath(); g.ellipse(404, 590, 18, 62, -0.35, 3.6, 6.0); g.stroke();
  // sièges avant et arrière : dossier + appuie-tête, tissu gris clair
  const seat = (x, wet, k) => {
    g.fillStyle = lin(x, 540, x + 90, 650, [[0, '#646C77'], [1, '#383E46']]);
    g.beginPath(); g.moveTo(x, 650); g.bezierCurveTo(x - 6, 610, x + 4, 570, x + 22, 560); g.lineTo(x + 96, 556); g.bezierCurveTo(x + 104, 590, x + 102, 630, x + 98, 650); g.closePath(); g.fill();
    rr(x + 26, 516, 58, 38, 14, '#59606A'); rr(x + 40, 552, 6, 10, 2, '#22262C'); rr(x + 64, 552, 6, 10, 2, '#22262C');
    g.strokeStyle = 'rgba(0,0,0,0.25)'; g.lineWidth = 3; g.beginPath(); g.moveTo(x + 10, 600); g.lineTo(x + 96, 598); g.stroke();
    // le tissu fonce là où la pluie tombe (repère : le siège se mouille), quelques gouttes qui brillent ; jamais sur l'appuie-tête
    if (wet > 0.01) { g.save(); g.beginPath(); g.moveTo(x, 650); g.bezierCurveTo(x - 6, 610, x + 4, 570, x + 22, 560); g.lineTo(x + 96, 556); g.bezierCurveTo(x + 104, 590, x + 102, 630, x + 98, 650); g.closePath(); g.clip();
      g.fillStyle = rad(x + 30, 600, 4, 40 + 70 * wet, [[0, `rgba(8,10,14,${0.75 * wet})`], [1, 'rgba(8,10,14,0)']]); g.fillRect(x - 10, 540, 130, 120);
      seed = 900 + k; for (let i = 0; i < 9; i++) { const px = x + 10 + rn() * 80, py = 566 + rn() * 80; if (rn() < wet) ell(px, py, 1.6, 1.6, 0, 'rgba(210,228,255,0.6)'); }
      g.restore(); }
  };
  seat(452, o.wetF || 0, 1); seat(640, o.wetR || 0, 2);
  if (o.open > 0.02) { const tt = o.t || 0; seed = 404; g.save(); g.globalAlpha = o.open;
    for (let i = 0; i < 70; i++) { const x0 = 320 + rn() * 480, sp = 520 + rn() * 260, ph = rn() * 300, L = 14 + rn() * 12; const y = 470 + ((ph + tt * sp) % 190);
      g.strokeStyle = 'rgba(215,230,255,0.85)'; g.lineWidth = 2.2; g.beginPath(); g.moveTo(x0 - (y - 470) * 0.07, y); g.lineTo(x0 - (y - 470) * 0.07 - 1, y + L); g.stroke(); }
    for (let i = 0; i < 18; i++) { const x0 = 330 + rn() * 460, ph = rn(), u = ((tt * 2.2) + ph) % 1, y0 = rn() < 0.5 ? 634 : 560 + rn() * 70;
      g.strokeStyle = `rgba(225,238,255,${0.95 * (1 - u)})`; g.lineWidth = 2.2; g.beginPath(); g.ellipse(x0, y0, 3 + u * 10, 1.5 + u * 4, 0, Math.PI, TAU); g.stroke();
      for (let q = -1; q <= 1; q++) ell(x0 + q * (4 + u * 9), y0 - u * 12 * (1 - u) * 4, 1.4, 1.4, 0, `rgba(230,240,255,${0.9 * (1 - u)})`); }
    g.restore(); }
  if (o.open > 0.02) { g.save(); g.globalAlpha = o.open; g.fillStyle = 'rgba(160,190,230,0.30)'; g.fillRect(320, 628, 236, 12);
    [[372, 0.9], [430, 1.3], [505, 1.1]].forEach(([x, sp], i) => { const u = ((o.t || 0) * sp + i * 0.37) % 1; g.strokeStyle = 'rgba(210,228,255,0.6)'; g.lineWidth = 2.5; g.beginPath(); g.moveTo(x, 600); g.lineTo(x + 2, 600 + 34 * u); g.stroke(); ell(x + 2, 600 + 34 * u, 2.8, 3.6, 0, 'rgba(225,238,255,0.85)'); });
    g.restore(); }
  // montant central (pied B) entre les deux vitres ; plafonnier allumé (elle vient de descendre)
  g.fillStyle = '#0D1117'; g.fillRect(556, 480, 26, 170);
  if (o.dome > 0.01) { rr(540, 482, 58, 10, 4, `rgba(255,236,200,${o.dome})`); }
}
function glass(w, p, o) {
  // vitre : monte du bas de l'ouverture (p = 0) jusqu'en haut (p = 1) ; reflets du ciel, gouttes qui glissent quand elle est fermée
  const W = WIN[w], y = lerp(W.pts[0][1] - 7, W.top, p);
  g.save(); poly(W.pts); g.clip();
  g.fillStyle = 'rgba(14,22,33,0.94)'; g.fillRect(W.x0 - 20, y, W.x1 - W.x0 + 40, 700);
  g.fillStyle = lin(W.x0, y, W.x1, y + 140, [[0, 'rgba(170,200,240,0.20)'], [0.5, 'rgba(170,200,240,0.04)'], [1, 'rgba(226,169,85,0.10)']]); g.fillRect(W.x0 - 20, y, W.x1 - W.x0 + 40, 700);
  g.strokeStyle = 'rgba(230,242,255,0.9)'; g.lineWidth = 4; g.beginPath(); g.moveTo(W.x0 - 20, y + 2); g.lineTo(W.x1 + 20, y + 2); g.stroke();   // tranche de la vitre, brillante
  g.fillStyle = lin(0, y, 0, y + 60, [[0, 'rgba(200,225,255,0.35)'], [1, 'rgba(200,225,255,0)']]); g.fillRect(W.x0 - 20, y + 4, W.x1 - W.x0 + 40, 60);
  g.strokeStyle = 'rgba(255,255,255,0.18)'; g.lineWidth = 14; g.beginPath(); g.moveTo(W.x0 + 30, y + 120); g.lineTo(W.x0 + 90, y + 20); g.moveTo(W.x0 + 70, y + 130); g.lineTo(W.x0 + 120, y + 40); g.stroke();
  if (p < 0.9) { const tt = o.t || 0; seed = w === 'front' ? 611 : 677; for (let i = 0; i < 12; i++) { const px = W.x0 + 10 + rn() * (W.x1 - W.x0 - 20), u = ((tt * (2 + rn())) + rn()) % 1;
      g.strokeStyle = `rgba(235,244,255,${0.9 * (1 - u)})`; g.lineWidth = 2; g.beginPath(); g.ellipse(px, y, 3 + u * 9, 1 + u * 5, 0, Math.PI, TAU); g.stroke();
      ell(px - 6 - u * 6, y - 14 * u * (1 - u) * 4, 1.6, 1.6, 0, `rgba(235,244,255,${1 - u})`); ell(px + 6 + u * 6, y - 12 * u * (1 - u) * 4, 1.6, 1.6, 0, `rgba(235,244,255,${1 - u})`); } }
  // gouttes : plus nombreuses quand la vitre est haute, elles glissent
  if (p > 0.15) { seed = w === 'front' ? 311 : 377; for (let i = 0; i < 34; i++) { const px = W.x0 + rn() * (W.x1 - W.x0), sp = 20 + rn() * 60, y0 = rn() * 140; const py = W.top + ((y0 + (o.t || 0) * sp) % 140); if (py < y + 4) continue; const r = 1.2 + rn() * 2;
    ell(px, py, r, r * 1.25, 0, 'rgba(225,238,255,0.7)'); g.strokeStyle = 'rgba(220,235,255,0.18)'; g.lineWidth = r * 0.9; g.beginPath(); g.moveTo(px, py - 4); g.lineTo(px + 1, py - 18 - rn() * 20); g.stroke(); } }
  g.restore();
}
function car(o) {
  // o : { pF, pR (vitres 0..1), flash (0..1 clignotants), wetF, wetR, xray (0..1), motor (0..1 rotation), t }
  // 1. intérieur par les ouvertures
  g.save(); poly(WIN.front.pts); poly(WIN.rear.pts); g.restore();
  g.save(); g.beginPath(); [WIN.front, WIN.rear].forEach(W => { W.pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); }); g.clip(); interior(o); g.restore();
  glass('front', o.pF, o); glass('rear', o.pR, o);
  // 2. carrosserie avec les deux ouvertures percées (règle evenodd)
  g.save(); g.beginPath();
  g.moveTo(118, 735); g.bezierCurveTo(112, 690, 120, 650, 168, 636); g.lineTo(300, 616); g.bezierCurveTo(340, 560, 380, 510, 420, 498);
  g.bezierCurveTo(520, 480, 680, 484, 730, 500); g.bezierCurveTo(780, 520, 830, 590, 860, 618); g.lineTo(950, 628);
  g.bezierCurveTo(968, 650, 972, 700, 962, 742); g.lineTo(118, 742); g.closePath();
  [WIN.front, WIN.rear].forEach(W => { const P = W.pts; g.moveTo(P[0][0], P[0][1]); for (let i = 1; i < P.length; i++) g.lineTo(P[i][0], P[i][1]); g.closePath(); });
  g.fillStyle = lin(0, 490, 0, 745, [[0, '#4A5D74'], [0.35, '#34465B'], [0.55, '#2A394B'], [1, '#18222E']]); g.fill('evenodd');
  g.restore();
  // lumière chaude du porche sur le flanc (vient de la caméra, en bas à gauche) et liseré froid du lampadaire sur le toit
  g.save(); bodyPath(); g.clip();
  g.fillStyle = rad(380, 760, 40, 620, [[0, 'rgba(255,190,110,0.20)'], [1, 'rgba(255,190,110,0)']]); g.fillRect(100, 480, 880, 280);
  g.strokeStyle = 'rgba(190,215,250,0.55)'; g.lineWidth = 5; g.beginPath(); g.moveTo(420, 500); g.bezierCurveTo(520, 482, 680, 486, 730, 502); g.bezierCurveTo(780, 522, 830, 592, 860, 620); g.stroke();
  // ligne de caisse claire, bas de caisse sombre
  g.strokeStyle = 'rgba(200,220,245,0.25)'; g.lineWidth = 3; g.beginPath(); g.moveTo(170, 656); g.bezierCurveTo(400, 650, 700, 648, 950, 650); g.stroke();
  g.fillStyle = 'rgba(0,0,0,0.30)'; g.fillRect(100, 712, 900, 40);
  g.restore();
  // joints de vitre (noirs) et pied B
  g.strokeStyle = '#0A0E13'; g.lineWidth = 9; g.lineJoin = 'round'; [WIN.front, WIN.rear].forEach(W => poly(W.pts, null, '#0A0E13', 9));
  rr(560, 508, 18, 134, 3, '#0A0E13');
  seed = 515; for (let i = 0; i < 30; i++) { const x = 320 + rn() * 480, y = 646 + rn() * 14, r = 1.5 + rn() * 2.5; ell(x, y, r, r * 0.8, 0, 'rgba(220,235,255,0.55)'); }
  // portières : découpes, poignées
  g.strokeStyle = 'rgba(5,8,12,0.75)'; g.lineWidth = 3;
  [[312, 642, 300, 742], [569, 642, 569, 742], [806, 642, 800, 742]].forEach(([a, b, c, d]) => { g.beginPath(); g.moveTo(a, b); g.lineTo(c, d); g.stroke(); });
  [[505, 672], [745, 672]].forEach(([x, y]) => { rr(x - 34, y - 9, 68, 18, 9, '#121820'); rr(x - 30, y - 7, 60, 9, 5, 'rgba(200,220,245,0.35)'); });
  // rétroviseur (avec répétiteur de clignotant)
  g.fillStyle = lin(300, 590, 340, 640, [[0, '#4A5D74'], [1, '#26323F']]); g.beginPath(); g.moveTo(300, 622); g.bezierCurveTo(292, 596, 312, 584, 344, 590); g.lineTo(352, 628); g.closePath(); g.fill();
  // optiques : phare avant, feu arrière, clignotants ambre
  g.fillStyle = '#C9D3DE'; g.beginPath(); g.moveTo(124, 664); g.bezierCurveTo(140, 646, 190, 638, 232, 640); g.lineTo(226, 662); g.bezierCurveTo(190, 668, 150, 676, 126, 684); g.closePath(); g.fill();
  rr(918, 640, 46, 30, 8, '#5A1612'); rr(924, 644, 34, 12, 5, '#8E231B');
  const fl = o.flash || 0;
  [[132, 682, 30, 10], [936, 664, 26, 8], [322, 616, 20, 6]].forEach(([x, y, w, h]) => { rr(x - w / 2, y - h / 2, w, h, h / 2, fl > 0.05 ? AMBER : '#6A4A1E'); glow(x, y, 160, 'rgba(255,170,50,0.85)', fl); glow(x, y, 40, 'rgba(255,230,180,1)', fl); });
  // roues
  WHEELS.forEach(([x, y]) => {
    ell(x, y - 6, 92, 84, 0, '#0A0D12');   // passage de roue
    ell(x, y, 72, 72, 0, '#111418'); ell(x, y, 46, 46, 0, lin(x, y - 46, x, y + 46, [[0, '#8E98A6'], [1, '#3C444F']]));
    for (let k = 0; k < 5; k++) { const an = k / 5 * TAU; g.strokeStyle = '#2A3039'; g.lineWidth = 8; g.beginPath(); g.moveTo(x + Math.cos(an) * 12, y + Math.sin(an) * 12); g.lineTo(x + Math.cos(an) * 42, y + Math.sin(an) * 42); g.stroke(); }
    ell(x, y, 11, 11, 0, '#1A1E24');
  });
  // ombre au sol
  g.fillStyle = 'rgba(0,0,0,0.45)'; g.beginPath(); g.ellipse(540, 846, 470, 16, 0, 0, TAU); g.fill();
  if (o.xray > 0.01) xray(o);
}
// ---------- la portière vue en transparence : lève-vitre et moteur ----------
function xray(o) {
  const a = o.xray;
  const door = (x0, x1, W, p, sp, k) => {
    g.save(); g.globalAlpha = a;
    g.beginPath(); g.moveTo(x0, 650); g.lineTo(x1, 650); g.lineTo(x1, 736); g.lineTo(x0, 736); g.closePath();
    g.fillStyle = 'rgba(8,12,18,0.88)'; g.fill();
    // la vitre continue dans la portière : on voit son bas qui descend/monte
    const yTop = lerp(W.pts[0][1] - 7, W.top, p), gh = 150, yb = yTop + gh;
    g.save(); g.beginPath(); g.rect(x0, 646, x1 - x0, 92); g.clip();
    g.fillStyle = 'rgba(120,160,210,0.38)'; g.fillRect(W.x0 + 10, yTop, W.x1 - W.x0 - 20, gh); g.strokeStyle = 'rgba(190,220,255,0.85)'; g.lineWidth = 3; g.strokeRect(W.x0 + 10, yTop, W.x1 - W.x0 - 20, gh);
    // rail du lève-vitre
    const cx = (W.x0 + W.x1) / 2; g.strokeStyle = 'rgba(200,215,235,0.55)'; g.lineWidth = 6; g.beginPath(); g.moveTo(cx - 40, 650); g.lineTo(cx - 40, 736); g.moveTo(cx + 40, 650); g.lineTo(cx + 40, 736); g.stroke();
    // bras en ciseaux reliant le bas de la vitre au moteur
    const my = 716, mx = cx; const by = Math.min(736, yb);
    g.strokeStyle = 'rgba(220,230,245,0.8)'; g.lineWidth = 7; g.lineCap = 'round'; g.beginPath(); g.moveTo(mx - 60, my); g.lineTo(cx + 46, by - 8); g.moveTo(mx + 60, my); g.lineTo(cx - 46, by - 8); g.stroke();
    g.restore();
    if (sp > 0 && p < 0.99) { const ax = W.x1 - 26, ay = 700 - ((o.t || 0) * 40 % 20); g.strokeStyle = 'rgba(244,241,234,0.9)'; g.lineWidth = 5; g.lineCap = 'round';
      g.beginPath(); g.moveTo(ax, ay + 26); g.lineTo(ax, ay - 22); g.moveTo(ax - 10, ay - 10); g.lineTo(ax, ay - 22); g.lineTo(ax + 10, ay - 10); g.stroke(); }
    // moteur : cylindre orange qui tourne (le seul objet chaud de la portière)
    const mx2 = cx, my2 = 712;
    rr(mx2 - 36, my2 - 18, 72, 36, 12, ORANGE); glow(mx2, my2, 110, 'rgba(255,120,40,0.7)', sp > 0 ? 1 : 0.35);
    g.save(); g.translate(mx2 + 44, my2); g.rotate((o.motor || 0) * TAU * 6 + k); ell(0, 0, 16, 16, 0, '#FFC28A');
    for (let i = 0; i < 8; i++) { g.rotate(TAU / 8); rr(-3, -20, 6, 8, 2, '#FFC28A'); } ell(0, 0, 6, 6, 0, '#7A3510'); g.restore();
    g.restore();
  };
  door(318, 566, WIN.front, o.pF, o.spin || 0, 0); door(572, 802, WIN.rear, o.pR, o.spin || 0, 1);
  // fils : de chaque moteur vers l'avant (le boîtier qui reçoit la clé), sous le tableau de bord
  if (a > 0.3) { g.save(); g.globalAlpha = (a - 0.3) / 0.7 * (o.wire === undefined ? 1 : o.wire); g.strokeStyle = 'rgba(255,140,60,0.85)'; g.lineWidth = 4; g.setLineDash([10, 8]); g.lineDashOffset = -(o.t || 0) * 60;
    g.beginPath(); g.moveTo(687, 728); g.lineTo(442, 728); g.lineTo(300, 700); g.stroke(); g.setLineDash([]); g.restore(); }
}
// ---------- pluie (espace écran, deux couches de profondeur) ----------
function rain(t, k = 1) {
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); seed = 5;
  for (let i = 0; i < 150; i++) {
    const near = i < 40, x0 = rn() * 1180 - 50, sp = near ? 2600 : 1500 + rn() * 600, L = near ? 70 + rn() * 50 : 26 + rn() * 26, y0 = rn() * 2400;
    const y = (y0 + t * sp) % 2400 - 240, x = x0 - (y + 240) * 0.07;
    g.strokeStyle = near ? `rgba(215,228,250,${0.22 * k})` : `rgba(190,210,240,${(0.16 + rn() * 0.12) * k})`; g.lineWidth = near ? 3.2 : 1.6;
    g.beginPath(); g.moveTo(x, y); g.lineTo(x - L * 0.07, y + L); g.stroke();
  }
  g.restore();
}
// ---------- premier plan : le bord du porche (poteau, lumière chaude) ----------
function porch(k) {
  // k : 0 = hors champ, 1 = en place ; vit en espace écran, parallaxe plus forte que le monde
  if (k < 0.01) return;
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = k;
  // poteau du porche à gauche, flou
  g.save(); g.filter = 'blur(6px)'; g.fillStyle = lin(0, 0, 120, 0, [[0, '#2A2218'], [1, '#17130E']]); g.fillRect(-60 - (1 - k) * 200, -40, 150, 2000); g.restore();
  // la lumière du porche tombe d'en haut à gauche : halo chaud sur le bord du cadre et sur les gouttes
  glow(40, -60, 620, 'rgba(255,190,110,0.22)');
  g.restore();
}
// ---------- la clé télécommande tenue dans le gant ----------
// repère local : la clé debout, centre (0, 0), 280 × 500 ; boutons de haut en bas : verrouiller, déverrouiller, coffre, alarme
const KEY_BTN = { lock: [0, -128], unlock: [0, -12], trunk: [0, 104], panic: [0, 196] };
function padlock(x, y, open, col) {
  g.save(); g.translate(x, y); g.strokeStyle = col; g.fillStyle = col; g.lineWidth = 7; g.lineCap = 'round';
  rr(-24, -6, 48, 38, 7, col);
  g.beginPath(); if (open) { g.moveTo(14, -6); g.lineTo(14, -18); g.arc(0, -18, 14, 0, Math.PI, true); g.lineTo(-14, -30); } else { g.moveTo(-14, -6); g.lineTo(-14, -18); g.arc(0, -18, 14, Math.PI, 0); g.lineTo(14, -6); } g.stroke();
  ell(0, 10, 5, 5, 0, '#14171C'); g.restore();
}
function fob(o) {
  // o : { press: 'lock'|'unlock'|null, depth 0..1, ring 0..1 (progression du maintien, orange), led 0..1, hi: bouton surligné }
  g.save();
  // anneau et clé métallique qui pendent en haut
  g.strokeStyle = '#8A929E'; g.lineWidth = 10; g.beginPath(); g.arc(0, -300, 46, 0, TAU); g.stroke();
  g.strokeStyle = 'rgba(255,255,255,0.35)'; g.lineWidth = 3; g.beginPath(); g.arc(0, -300, 46, 3.6, 4.6); g.stroke();
  // coque noire brillante
  g.fillStyle = lin(-140, -250, 140, 250, [[0, '#2C3139'], [0.5, '#16191E'], [1, '#0B0D10']]);
  g.beginPath(); g.roundRect(-140, -250, 280, 500, 120); g.fill();
  g.strokeStyle = 'rgba(255,255,255,0.12)'; g.lineWidth = 4; g.beginPath(); g.roundRect(-132, -242, 264, 484, 112); g.stroke();
  g.fillStyle = 'rgba(255,255,255,0.10)'; g.beginPath(); g.ellipse(-80, -120, 22, 120, 0.05, 0, TAU); g.fill();   // reflet
  // œillet de l'anneau
  rr(-30, -262, 60, 30, 14, '#0B0D10');
  // voyant
  const led = o.led || 0; ell(0, -212, 9, 9, 0, led > 0.05 ? '#FF4A2E' : '#3A1612'); glow(0, -212, 70, 'rgba(255,80,40,0.9)', led);
  // boutons caoutchouc
  Object.entries(KEY_BTN).forEach(([b, [x, y]]) => {
    const down = o.press === b ? (o.depth || 0) : 0, r = b === 'panic' ? 46 : 58;
    ell(x, y + 4, r + 6, r + 4, 0, '#07080A');
    ell(x, y + down * 4, r, r - 3, 0, b === 'panic' ? lin(0, y - r, 0, y + r, [[0, '#C8382C'], [1, '#7E1C15']]) : lin(0, y - r, 0, y + r, [[0, '#3A4049'], [1, '#22262C']]));
    if (o.hi === b) { g.strokeStyle = ORANGE; g.lineWidth = 6; g.beginPath(); g.ellipse(x, y, r + 10, r + 8, 0, 0, TAU); g.stroke(); }
    const col = b === 'panic' ? '#FFD9D2' : '#D5DBE3';
    if (b === 'lock') padlock(x, y + down * 4, false, col);
    if (b === 'unlock') padlock(x, y + down * 4, true, col);
    if (b === 'trunk') { g.save(); g.translate(x, y + down * 4); g.strokeStyle = col; g.lineWidth = 6; g.lineJoin = 'round'; g.beginPath(); g.moveTo(-30, 14); g.lineTo(-30, -4); g.lineTo(-10, -16); g.lineTo(26, -16); g.lineTo(32, 14); g.closePath(); g.stroke(); g.beginPath(); g.moveTo(16, -16); g.lineTo(34, -34); g.stroke(); g.restore(); }
    if (b === 'panic') { g.save(); g.translate(x, y); g.fillStyle = col; g.font = '900 22px Inter, Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('PANIC', 0, 2); g.restore(); }
  });
  // anneau de maintien autour du bouton pressé (le seul orange de la clé)
  if (o.ring > 0.001 && o.press) { const [x, y] = KEY_BTN[o.press]; g.save(); g.lineCap = 'round';
    g.strokeStyle = 'rgba(255,107,26,0.25)'; g.lineWidth = 12; g.beginPath(); g.arc(x, y, 78, 0, TAU); g.stroke();
    g.strokeStyle = ORANGE; g.beginPath(); g.arc(x, y, 78, -Math.PI / 2, -Math.PI / 2 + TAU * Math.min(1, o.ring)); g.stroke();
    if (o.ring >= 1) glow(x, y, 160, 'rgba(255,120,40,0.55)');
    g.restore(); }
  g.restore();
}
function gloveBack() {
  // paume et doigts derrière la clé (on voit les bouts de doigts qui dépassent à gauche) ; gant tricoté gris de la série
  const M1 = '#5B6372', M2 = '#3C434F', M3 = '#7D8696';
  g.fillStyle = lin(-200, 0, 200, 400, [[0, M3], [0.5, M1], [1, M2]]);
  g.beginPath(); g.moveTo(-150, 60); g.bezierCurveTo(-210, 120, -200, 330, -110, 420); g.lineTo(220, 470); g.bezierCurveTo(250, 330, 220, 150, 150, 80); g.closePath(); g.fill();
  // quatre bouts de doigts qui enroulent le bord gauche
  [[-150, -60], [-162, 30], [-160, 118], [-146, 196]].forEach(([x, y], i) => { g.fillStyle = lin(x - 40, y, x + 30, y, [[0, M2], [1, M3]]); g.beginPath(); g.ellipse(x, y, 40, 46, -0.2, 0, TAU); g.fill();
    g.strokeStyle = 'rgba(0,0,0,0.3)'; g.lineWidth = 3; g.beginPath(); g.arc(x + 10, y, 30, 2.0, 3.6); g.stroke(); });
}
function thumb(x, y, press) {
  // pouce ganté, vient d'en bas à droite ; press 0..1 l'écrase sur le bouton
  const M1 = '#5B6372', M2 = '#3C434F', M3 = '#7D8696';
  g.save(); g.translate(x, y); g.rotate(-0.55);
  const sq = 1 - 0.08 * press;
  g.scale(1 + 0.05 * press, sq);
  g.fillStyle = lin(-50, -40, 60, 300, [[0, M3], [0.6, M1], [1, M2]]);
  g.beginPath(); g.moveTo(-48, 10); g.bezierCurveTo(-52, -44, 52, -44, 50, 10); g.lineTo(72, 330); g.lineTo(-70, 340); g.closePath(); g.fill();
  g.strokeStyle = 'rgba(0,0,0,0.35)'; g.lineWidth = 4; g.beginPath(); g.moveTo(-40, 110); g.quadraticCurveTo(0, 124, 44, 108); g.stroke();
  g.strokeStyle = 'rgba(255,255,255,0.10)'; g.lineWidth = 4; for (let i = 0; i < 4; i++) { g.beginPath(); g.moveTo(-30 + i * 20, 150); g.lineTo(-34 + i * 22, 320); g.stroke(); }
  g.fillStyle = 'rgba(255,255,255,0.12)'; g.beginPath(); g.ellipse(-16, 14, 10, 34, 0, 0, TAU); g.fill();
  g.restore();
}
function sleeve() {
  // poignet côtelé et manche de manteau rouge (même manteau que le rétro)
  rr(40, 430, 300, 110, 34, '#4A515E'); g.strokeStyle = 'rgba(0,0,0,0.3)'; g.lineWidth = 4; for (let i = 0; i < 10; i++) { g.beginPath(); g.moveTo(60 + i * 28, 436); g.lineTo(60 + i * 28, 534); g.stroke(); }
  g.fillStyle = lin(0, 520, 300, 1100, [[0, '#B8352B'], [1, '#6E1A15']]); poly([[30, 520], [350, 520], [520, 1200], [60, 1240]], g.fillStyle);
  g.strokeStyle = 'rgba(0,0,0,0.25)'; g.lineWidth = 6; g.beginPath(); g.moveTo(190, 560); g.quadraticCurveTo(260, 760, 280, 1000); g.stroke();
  // gouttes sur la manche
  seed = 61; for (let i = 0; i < 14; i++) ell(60 + rn() * 300, 560 + rn() * 500, 4, 5, 0, 'rgba(255,220,210,0.35)');
}
// la main entière : position écran (x, y), échelle s, pouce sur un bouton (ou en attente), écrasement, anneau, voyant
function keyHand(x, y, s, o) {
  g.save(); g.translate(x, y); g.scale(s, s); g.rotate(o.rot || -0.12);
  sleeve(); gloveBack(); fob(o);
  const tgt = o.thumbAt || [70, 40];
  thumb(tgt[0] + 40, tgt[1] + 30, o.depth || 0);
  // gouttes sur la coque
  seed = 41; for (let i = 0; i < 9; i++) { const px = -110 + rn() * 220, py = -220 + rn() * 440; ell(px, py, 3 + rn() * 3, 4 + rn() * 3, 0, 'rgba(220,235,255,0.35)'); }
  g.restore();
}
// les ondes radio qui partent de la clé vers la voiture (espace écran, de A vers B)
function waves(ax, ay, bx, by, t, a) {
  if (a < 0.01) return;
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.lineCap = 'round';
  const an = Math.atan2(by - ay, bx - ax), D = Math.hypot(bx - ax, by - ay);
  for (let k = 0; k < 5; k++) {
    const u = ((t * 1.1) + k / 5) % 1, r = 40 + u * (D - 40);
    g.strokeStyle = `rgba(255,140,60,${0.95 * a * (1 - u * 0.7) * ss(0, 0.08, u)})`; g.lineWidth = 9;
    g.beginPath(); g.arc(ax, ay, r, an - 0.28 + u * 0.1, an + 0.28 - u * 0.1); g.stroke();
  }
  g.restore();
}

function bokeh(z) {
  const a = cl((z - 1.4) / 1.2); if (a < 0.01) return;
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = a; seed = 222;
  for (let i = 0; i < 9; i++) { const x = rn() * 1080, y = 80 + rn() * 470, r = 50 + rn() * 70, warm = rn() < 0.7;
    g.globalCompositeOperation = 'lighter'; g.fillStyle = rad(x, y, 0, r, [[0, warm ? 'rgba(240,170,80,0.22)' : 'rgba(150,185,235,0.18)'], [0.75, warm ? 'rgba(240,170,80,0.16)' : 'rgba(150,185,235,0.12)'], [1, 'rgba(0,0,0,0)']]); g.fillRect(x - r, y - r, 2 * r, 2 * r);
    g.strokeStyle = warm ? 'rgba(250,200,120,0.14)' : 'rgba(180,205,240,0.12)'; g.lineWidth = 3; g.beginPath(); g.arc(x, y, r * 0.74, 0, TAU); g.stroke(); g.globalCompositeOperation = 'source-over'; }
  g.restore();
}


// ---------- ouverture : penché au-dessus de la portière, on voit dans l'habitacle par la vitre baissée ----------
// (le plan que voit quelqu'un qui revient vers sa voiture : volant, siège, ceinture, la pluie qui tombe dedans)
function cabinTop(t, wet) {
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
  g.fillStyle = '#0A0D12'; g.fillRect(0, 0, 1080, 1920);
  // plancher et console au fond (haut du cadre), dans l'ombre
  g.fillStyle = lin(0, 0, 0, 700, [[0, '#07090C'], [1, '#12161C']]); g.fillRect(0, 0, 1080, 760);
  // console centrale et levier de vitesses (haut droite)
  poly([[560, 120], [1080, 60], [1080, 520], [640, 560]], lin(600, 100, 900, 520, [[0, '#1B2027'], [1, '#262C34']]));
  rr(800, 200, 120, 210, 40, '#11151A'); ell(860, 260, 46, 52, 0, lin(820, 210, 900, 310, [[0, '#4A525D'], [1, '#22272E']])); rr(848, 300, 24, 90, 10, '#2A3038');
  // planche de bord à gauche (vers l'avant de la voiture), avec le combiné éteint
  poly([[0, 120], [420, 80], [380, 700], [0, 780]], lin(0, 100, 380, 700, [[0, '#14181E'], [1, '#1E242C']]));
  rr(60, 250, 230, 120, 40, '#0B0E12'); ell(130, 310, 46, 46, 0, '#14181E'); ell(230, 310, 46, 46, 0, '#14181E');
  // volant vu d'en haut : jante, trois branches, coussin d'airbag
  g.save(); g.translate(300, 840); g.rotate(-0.12);
  g.strokeStyle = '#1C2128'; g.lineWidth = 58; g.beginPath(); g.ellipse(0, 0, 250, 165, 0, 0, TAU); g.stroke();
  g.strokeStyle = 'rgba(255,214,150,0.22)'; g.lineWidth = 10; g.beginPath(); g.ellipse(0, -6, 262, 176, 0, 3.6, 5.9); g.stroke();
  g.strokeStyle = '#232931'; g.lineWidth = 46; g.beginPath(); g.moveTo(-230, 10); g.lineTo(0, 10); g.lineTo(230, 10); g.moveTo(0, 10); g.lineTo(0, 150); g.stroke();
  ell(0, 10, 92, 66, 0, lin(-90, -60, 90, 70, [[0, '#2E353F'], [1, '#171B21']])); ell(0, 6, 30, 20, 0, '#3A424D');
  g.restore();
  // siège conducteur vu d'en haut : assise au premier plan (bas), dossier qui part vers la droite, appuie-tête
  const SC = [[250, 1120], [880, 1060], [940, 1460], [180, 1510]];
  const SB = [[820, 1060], [1080, 1010], [1080, 1520], [930, 1470]];
  poly(SB, lin(820, 1000, 1080, 1500, [[0, '#5C636D'], [1, '#353A42']]));
  poly(SC, lin(0, 1060, 0, 1510, [[0, '#6A717B'], [1, '#3B4048']]));
  g.strokeStyle = 'rgba(0,0,0,0.35)'; g.lineWidth = 6; g.beginPath(); g.moveTo(420, 1105); g.lineTo(380, 1495); g.moveTo(700, 1080); g.lineTo(720, 1475); g.stroke();
  g.fillStyle = 'rgba(0,0,0,0.25)'; g.beginPath(); g.moveTo(820, 1060); g.lineTo(880, 1060); g.lineTo(940, 1460); g.lineTo(930, 1470); g.closePath(); g.fill();
  // ceinture qui pend du montant (droite) jusqu'à la boucle
  g.strokeStyle = '#1A1E24'; g.lineWidth = 34; g.beginPath(); g.moveTo(1080, 760); g.quadraticCurveTo(980, 980, 960, 1240); g.stroke();
  rr(930, 1230, 60, 40, 8, '#8A929C');
  // l'eau : le tissu fonce depuis le milieu de l'assise, une flaque qui brille, des gouttes posées
  g.save(); poly(SC); g.clip();
  g.fillStyle = rad(560, 1300, 20, 120 + 300 * wet, [[0, `rgba(10,12,16,${0.85 * wet})`], [1, 'rgba(10,12,16,0)']]); g.fillRect(150, 1040, 820, 500);
  g.fillStyle = `rgba(170,200,240,${0.28 * wet})`; g.beginPath(); g.ellipse(560, 1310, 80 + 140 * wet, 26 + 40 * wet, -0.05, 0, TAU); g.fill();
  g.strokeStyle = `rgba(230,240,255,${0.35 * wet})`; g.lineWidth = 3; g.beginPath(); g.ellipse(540, 1296, 50 + 90 * wet, 12 + 22 * wet, -0.05, 3.4, 5.6); g.stroke();
  seed = 71; for (let i = 0; i < 40; i++) { const x = 220 + rn() * 700, y = 1080 + rn() * 420, r = 2 + rn() * 4; ell(x, y, r, r * 0.8, 0, 'rgba(225,238,255,0.55)'); }
  g.restore();
  g.save(); poly(SB); g.clip(); g.fillStyle = rad(960, 1260, 10, 100 + 160 * wet, [[0, `rgba(10,12,16,${0.7 * wet})`], [1, 'rgba(10,12,16,0)']]); g.fillRect(800, 1000, 300, 520); g.restore();
  // lumière : plafonnier (chaud, d'en haut) et porche (bas gauche)
  glow(620, 380, 700, 'rgba(255,205,140,0.22)'); glow(140, 1700, 500, 'rgba(255,190,110,0.18)');
  // la pluie qui tombe DEDANS : traits nets qui finissent sur l'assise et le volant, en couronnes
  seed = 31; for (let i = 0; i < 80; i++) { const x0 = 120 + rn() * 900, sp = 1800 + rn() * 500, ph = rn() * 1600, L = 60 + rn() * 50, yEnd = 900 + rn() * 600;
    const y = ((ph + t * sp) % 1700) - 150; if (y > yEnd) continue; g.strokeStyle = `rgba(220,234,255,${0.45 + rn() * 0.35})`; g.lineWidth = 3; g.beginPath(); g.moveTo(x0 - y * 0.05, y); g.lineTo(x0 - (y + L) * 0.05, Math.min(yEnd, y + L)); g.stroke(); }
  seed = 47; for (let i = 0; i < 30; i++) { const onSeat = rn() < 0.7, x0 = onSeat ? 240 + rn() * 660 : 80 + rn() * 460, y0 = onSeat ? 1110 + rn() * 380 : 700 + rn() * 260, u = ((t * (1.7 + rn())) + rn()) % 1;
    g.strokeStyle = `rgba(235,244,255,${0.8 * (1 - u)})`; g.lineWidth = 2.5; g.beginPath(); g.ellipse(x0, y0, 6 + u * 30, 2 + u * 9, 0, 0, TAU); g.stroke();
    const sg = (i % 2 ? 1 : -1); ell(x0 + sg * (10 + u * 30), y0 - 40 * u * (1 - u) * 4, 3, 3, 0, `rgba(235,244,255,${0.9 * (1 - u)})`); }
  // haut de la portière au premier plan : la rainure vide (la vitre est descendue), garniture et rebord mouillés
  g.fillStyle = lin(0, 1530, 0, 1920, [[0, '#2A3442'], [1, '#121820']]);   // garniture intérieure (accoudoir)
  g.beginPath(); g.moveTo(-40, 1600); g.bezierCurveTo(300, 1540, 700, 1515, 1120, 1500); g.lineTo(1120, 1640); g.bezierCurveTo(700, 1660, 300, 1690, -40, 1740); g.closePath(); g.fill();
  g.fillStyle = '#050608'; g.beginPath(); g.moveTo(-40, 1730); g.bezierCurveTo(300, 1680, 700, 1650, 1120, 1630); g.lineTo(1120, 1676); g.bezierCurveTo(700, 1696, 300, 1726, -40, 1778); g.closePath(); g.fill();   // rainure de la vitre
  g.strokeStyle = 'rgba(210,230,255,0.9)'; g.lineWidth = 5; g.beginPath(); g.moveTo(-40, 1768); g.bezierCurveTo(300, 1716, 700, 1686, 1120, 1666); g.stroke();   // la tranche de la vitre, tout au fond de la rainure
  g.fillStyle = lin(0, 1760, 0, 1920, [[0, '#4A5D74'], [1, '#26323F']]);   // tôle extérieure
  g.beginPath(); g.moveTo(-40, 1782); g.bezierCurveTo(300, 1730, 700, 1700, 1120, 1680); g.lineTo(1120, 1960); g.lineTo(-40, 1960); g.closePath(); g.fill();
  seed = 53; for (let i = 0; i < 34; i++) { const x = rn() * 1080, y = 1560 + rn() * 340, r = 3 + rn() * 5; ell(x, y, r, r * 0.8, 0, 'rgba(225,238,255,0.55)'); }
  g.restore();
}
