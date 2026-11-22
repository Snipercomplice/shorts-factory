// Personnages du Reel « levier bloqué sur P » (h 22/11 22:41 : « des gens avec un gros ovale en corps, c'est vraiment pas fou »).
// Anatomie dessinée : épaules, cou, bras en deux segments (coude), poignet, main à doigts articulés (phalanges, ongles, jointures).
// Chargé après univers_canvas.js et les aides de cles.html (poly, ell, line, lin, rad, shadow, noShadow, SKIN, SKIN_D).
const SK_HI = '#E2B597', SK_MID = '#C99877', SK_LO = '#A27459', SK_LINE = 'rgba(92,56,40,0.85)';

// segment épais effilé (bras, phalange) de a à b, largeurs wa → wb, contour foncé puis remplissage
function limb(a, b, wa, wb, fill, edge) {
  const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L;
  const pts = [[a[0] + nx * wa / 2, a[1] + ny * wa / 2], [b[0] + nx * wb / 2, b[1] + ny * wb / 2], [b[0] - nx * wb / 2, b[1] - ny * wb / 2], [a[0] - nx * wa / 2, a[1] - ny * wa / 2]];
  const path = () => { g.beginPath(); g.moveTo(...pts[0]); g.lineTo(...pts[1]); g.arc(b[0], b[1], wb / 2, Math.atan2(ny, nx), Math.atan2(ny, nx) + Math.PI, true); g.lineTo(...pts[3]); g.arc(a[0], a[1], wa / 2, Math.atan2(-ny, -nx), Math.atan2(-ny, -nx) + Math.PI, true); g.closePath(); };
  if (edge) { path(); g.strokeStyle = edge; g.lineWidth = 4; g.lineJoin = 'round'; g.stroke(); }
  path(); g.fillStyle = fill; g.fill();
}

// Main qui empoigne, vue de côté (les doigts s'enroulent dans le plan de l'image autour de l'objet).
// Repère local : poignet en (0,0), dos de la main vers +x, doigts qui se replient vers +y×side. o.curl 0..1, o.side ±1,
// o.thumb 0..1 (pouce replié de l'autre côté), o.tense (jointures blanchies), o.sleeve / o.cuff (manche et bord côtelé).
function hand(x, y, rot, s, o = {}) {
  const c = o.curl ?? 0.8, sd = o.side ?? 1, th = o.thumb ?? 0.6, tense = o.tense ?? 0;
  g.save(); g.translate(x, y); g.rotate(rot); g.scale(s, s);
  const skin = lin(0, -50 * sd, 0, 50 * sd, [[0, SK_HI], [0.6, SK_MID], [1, SK_LO]]);
  if (o.sleeve || o.cuff) {
    if (o.sleeve) { g.save(); shadow(22, 'rgba(0,0,0,0.5)', 4, 10); poly([[-260, -56], [-10, -46], [-10, 46], [-260, 56]], o.sleeve); g.restore(); noShadow(); }
    poly([[-44, -50], [-4, -46], [-4, 46], [-44, 50]], o.cuff || 'rgba(0,0,0,0.25)');
    for (let k = 0; k < 6; k++) line([[-40 + k * 6, -48], [-40 + k * 6, 48]], 'rgba(0,0,0,0.18)', 2);
  }
  const finger = (b, L, w, curl, shade) => {   // doigt articulé : 3 phalanges, angles croissants vers la paume
    const ang = [0.15 * curl, 0.95 * curl, 0.85 * curl], len = [L * 0.45, L * 0.3, L * 0.25];
    let p = b, a = 0; const pts = [b];
    for (let k = 0; k < 3; k++) { a += ang[k] * sd; p = [p[0] + len[k] * Math.cos(a), p[1] + len[k] * Math.sin(a)]; pts.push(p); }
    const ws = [w, w * 0.92, w * 0.84, w * 0.76];
    // doigt d'un seul trait lisse (contour sombre puis chair) : des phalanges cerclées une à une se lisaient « robot » (aveugle 22/11)
    const path = () => { g.beginPath(); g.moveTo(pts[0][0], pts[0][1]); g.quadraticCurveTo(pts[1][0], pts[1][1], (pts[1][0] + pts[2][0]) / 2, (pts[1][1] + pts[2][1]) / 2); g.quadraticCurveTo(pts[2][0], pts[2][1], pts[3][0], pts[3][1]); };
    g.lineCap = 'round'; g.lineJoin = 'round';
    path(); g.strokeStyle = SK_LINE; g.lineWidth = w * 0.92 + 7; g.stroke();
    path(); g.strokeStyle = shade; g.lineWidth = w * 0.92; g.stroke();
    path(); g.strokeStyle = 'rgba(255,236,222,0.22)'; g.lineWidth = w * 0.28; g.save(); g.translate(0, -sd * w * 0.18); g.stroke(); g.restore();
    // un pli léger aux articulations, sans couper le doigt
    for (let k = 1; k < 3; k++) { const pa = Math.atan2(pts[k + 1][1] - pts[k - 1][1], pts[k + 1][0] - pts[k - 1][0]); g.save(); g.translate(pts[k][0], pts[k][1]); g.rotate(pa); g.strokeStyle = 'rgba(110,70,52,0.35)'; g.lineWidth = 2.2; g.beginPath(); g.moveTo(-2, -sd * ws[k] * 0.42); g.quadraticCurveTo(1, -sd * ws[k] * 0.3, 0, -sd * ws[k] * 0.12); g.stroke(); g.restore(); }
    // ongle sur la dernière phalange, côté dos
    const q = pts[3], pa = Math.atan2(pts[3][1] - pts[2][1], pts[3][0] - pts[2][0]);
    g.save(); g.translate(q[0], q[1]); g.rotate(pa); g.fillStyle = 'rgba(248,224,212,0.95)'; g.beginPath(); g.ellipse(-ws[3] * 0.35, -sd * ws[3] * 0.2, ws[3] * 0.42, ws[3] * 0.26, 0, 0, TAU); g.fill(); g.restore();
    return pts;
  };
  // doigts du fond (auriculaire, annulaire) plus sombres, puis paume, puis majeur et index devant
  const back = lin(0, 0, 160, 0, [[0, SK_MID], [1, SK_LO]]);
  finger([104, -14 * sd], 70, 22, c, back);
  finger([110, -4 * sd], 90, 24, c, back);
  // pouce, de l'autre côté de l'objet
  limb([40, 34 * sd], [78, (52 - 10 * th) * sd], 32, 26, skin, SK_LINE); limb([78, (52 - 10 * th) * sd], [108 + 6 * th, (48 - 34 * th) * sd], 26, 22, skin, SK_LINE);
  // dos de la main
  g.beginPath(); g.moveTo(-6, -36); g.bezierCurveTo(30, -46, 86, -42, 112, -26); g.bezierCurveTo(124, -8, 124, 16, 112, 30); g.bezierCurveTo(80, 44, 30, 44, -6, 38); g.closePath();
  g.strokeStyle = SK_LINE; g.lineWidth = 4; g.stroke(); g.fillStyle = skin; g.fill();
  g.strokeStyle = `rgba(110,70,52,${0.2 + 0.2 * tense})`; g.lineWidth = 2.6; [-18, -4, 10].forEach(yy => { g.beginPath(); g.moveTo(24, yy * 0.8); g.quadraticCurveTo(70, yy, 108, yy * 1.1); g.stroke(); });
  finger([114, 6 * sd], 100, 25, c, skin);
  finger([112, 18 * sd], 92, 25, c, skin);
  g.restore();
}

// Bras en deux segments avec coude et plis de manche ; renvoie la position du poignet
function arm(sh, el, wr, col, wU = 92, wF = 74) {
  const dark = 'rgba(0,0,0,0.28)';
  limb(sh, el, wU, wU * 0.86, col, null);
  limb(el, wr, wU * 0.86, wF, col, null);
  // plis au creux du coude et ombre portée sous le bras
  const mx = (el[0] * 3 + wr[0]) / 4, my = (el[1] * 3 + wr[1]) / 4;
  line([[el[0] - 18, el[1] - 10], [mx, my - 6]], dark, 4); line([[el[0] - 10, el[1] + 12], [mx + 6, my + 10]], dark, 3);
  line([[(sh[0] + el[0]) / 2 - 10, (sh[1] + el[1]) / 2 - 20], [(sh[0] + el[0]) / 2 + 20, (sh[1] + el[1]) / 2 - 8]], 'rgba(255,255,255,0.10)', 5);
}

// Elle, buste de trois quarts (vue du siège passager), pull violet à col rond, cheveux longs ; renvoie ses épaules
function womanTorso(x, y, s) {
  g.save(); g.translate(x, y); g.scale(s, s);
  const P = '#4C3D5E', PD = '#2F2540', PH = '#66547A';
  // cheveux qui tombent dans le dos (derrière le buste)
  g.fillStyle = '#33251B'; g.beginPath(); g.moveTo(-120, -170); g.bezierCurveTo(-190, -40, -170, 120, -150, 210); g.lineTo(40, 200); g.bezierCurveTo(20, 60, 10, -60, -20, -170); g.closePath(); g.fill();
  // buste : trapèzes, épaules carrées, poitrine, taille, le tout incliné vers elle-même (elle tire)
  g.fillStyle = lin(-200, 0, 220, 0, [[0, PD], [0.45, P], [1, PH]]);
  g.beginPath(); g.moveTo(-40, -150);
  g.bezierCurveTo(-90, -140, -170, -120, -200, -80);          // épaule gauche (loin)
  g.bezierCurveTo(-230, 0, -220, 300, -200, 800);            // flanc gauche
  g.lineTo(140, 800);
  g.bezierCurveTo(150, 400, 170, 120, 190, -20);              // flanc droit
  g.bezierCurveTo(200, -80, 180, -110, 140, -130);            // épaule droite (près)
  g.bezierCurveTo(90, -150, 50, -156, 20, -152); g.closePath(); g.fill();
  // col rond côtelé, clavicule, plis du pull qui tire vers le bras droit
  g.strokeStyle = PD; g.lineWidth = 16; g.beginPath(); g.ellipse(-8, -146, 52, 18, -0.1, 0.1, Math.PI - 0.1); g.stroke();
  g.strokeStyle = 'rgba(0,0,0,0.25)'; g.lineWidth = 4;
  [[-120, 60, 120, -40], [-140, 160, 130, 40], [-150, 280, 110, 150]].forEach(([x0, y0, x1, y1]) => { g.beginPath(); g.moveTo(x0, y0); g.quadraticCurveTo((x0 + x1) / 2, (y0 + y1) / 2 + 30, x1, y1); g.stroke(); });
  g.strokeStyle = 'rgba(255,255,255,0.10)'; g.lineWidth = 6; g.beginPath(); g.moveTo(170, -60); g.bezierCurveTo(176, 40, 168, 200, 158, 360); g.stroke();
  // mèche devant l'épaule droite
  g.fillStyle = '#3A2A1F'; g.beginPath(); g.moveTo(40, -170); g.bezierCurveTo(70, -100, 76, -40, 60, 30); g.bezierCurveTo(46, -30, 30, -100, 10, -168); g.closePath(); g.fill();
  g.restore();
  return { right: [x + 150 * s, y - 100 * s], left: [x - 170 * s, y - 90 * s] };
}

// Le dépanneur, en pied jusqu'aux hanches : sweat à capuche sombre, gilet fluo à bandes, gants de travail, casquette.
// o.pose 'hook' (crochet levé d'une main, l'autre paume ouverte) ou 'thumb' (pouce levé)
function operatorBody(x, y, s, o) {
  g.save(); g.translate(x, y); g.scale(s, s);
  const HD = '#2C3542', HDL = '#3B4656', GL = '#7D8794', GLD = '#59626D';
  // jambes jusqu'aux genoux (pantalon de travail)
  poly([[-58, 250], [-8, 250], [-14, 420], [-62, 420]], '#222A35'); poly([[8, 250], [58, 250], [62, 420], [14, 420]], '#273040');
  // buste : épaules larges, poitrine, hanches plus étroites
  g.fillStyle = lin(-110, 0, 110, 0, [[0, HD], [0.6, HDL], [1, HD]]);
  g.beginPath(); g.moveTo(-30, 0); g.bezierCurveTo(-70, 4, -104, 16, -112, 50); g.bezierCurveTo(-118, 120, -96, 200, -74, 260); g.lineTo(74, 260); g.bezierCurveTo(96, 200, 118, 120, 112, 50); g.bezierCurveTo(104, 16, 70, 4, 30, 0); g.closePath(); g.fill();
  // capuche tombée autour du cou
  g.fillStyle = '#242C37'; g.beginPath(); g.ellipse(0, 6, 54, 22, 0, 0, TAU); g.fill();
  // gilet fluo ouvert, bandes réfléchissantes horizontales et bretelles
  g.fillStyle = lin(-100, 0, 100, 0, [[0, VEST_D], [0.5, VEST], [1, VEST_D]]);
  g.beginPath(); g.moveTo(-34, 4); g.bezierCurveTo(-80, 10, -100, 30, -104, 60); g.bezierCurveTo(-106, 130, -92, 200, -76, 256); g.lineTo(-18, 256); g.lineTo(-14, 60); g.closePath(); g.fill();
  g.beginPath(); g.moveTo(34, 4); g.bezierCurveTo(80, 10, 100, 30, 104, 60); g.bezierCurveTo(106, 130, 92, 200, 76, 256); g.lineTo(18, 256); g.lineTo(14, 60); g.closePath(); g.fill();
  [[150, 14], [196, 14]].forEach(([yy, hh]) => { rr(-100, yy, 84, hh, 3, '#E6EAEE'); rr(16, yy, 84, hh, 3, '#E6EAEE'); });
  rr(-60, 10, 14, 140, 4, '#E6EAEE'); rr(46, 10, 14, 140, 4, '#E6EAEE');
  head(0, -56, 1.25, { smile: o.pose === 'thumb' ? 1 : 0 });
  // bras : épaule → coude → poignet, manches de sweat, gants
  const glove = (gx, gy, r, open) => { g.save(); g.translate(gx, gy); g.rotate(r);
    g.fillStyle = GL; g.beginPath(); g.roundRect(-20, -22, 42, 44, 14); g.fill(); g.fillStyle = GLD; g.fillRect(-24, -24, 12, 48);
    if (open) for (let k = 0; k < 4; k++) limb([18, -16 + k * 11], [44, -22 + k * 14], 11, 10, GL, null); g.restore(); };
  if (o.pose === 'thumb') {
    arm([96, 40], [140, 110], [150, 10], HDL, 44, 36); glove(150, -6, -1.4, 0); limb([150, -24], [152, -56], 14, 12, GL, null);
    arm([-96, 40], [-116, 140], [-90, 230], HD, 44, 36); glove(-88, 238, 0.2, 0);
  } else {
    // crochet tenu à hauteur de poitrine, chaîne qui retombe vers le camion
    arm([-96, 40], [-150, 120], [-120, 60], HD, 44, 36);
    let px = -126, py = 64; for (let k = 0; k < 10; k++) { const u = (k + 1) / 10, nx = -126 - 190 * u, ny = 70 + 150 * Math.sin(u * 2.4) + 40 * u; g.strokeStyle = '#B5BBC2'; g.lineWidth = 4.5; g.beginPath(); g.ellipse((px + nx) / 2, (py + ny) / 2, 9, 5, Math.atan2(ny - py, nx - px), 0, TAU); g.stroke(); px = nx; py = ny; }
    g.strokeStyle = '#D4D9DE'; g.lineWidth = 11; g.lineCap = 'round'; g.beginPath(); g.arc(-130, 92, 15, -0.2, Math.PI * 1.15); g.stroke();
    glove(-122, 58, -0.6, 0);
    arm([96, 40], [150, 110], [196, 64], HDL, 44, 36); glove(204, 56, -0.5, 1);
  }
  g.restore();
}
