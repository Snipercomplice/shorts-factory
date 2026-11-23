// Décor, objets et images clés du Reel « levier bloqué sur P » (partagé par cles.html et film.html).
const SKIN = '#C99877', SKIN_D = '#9E7258', VEST = '#C6E03A', VEST_D = '#8FA622';
const poly = (pts, fill, stroke, lw) => { g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); if (fill) { g.fillStyle = fill; g.fill(); } if (stroke) { g.strokeStyle = stroke; g.lineWidth = lw || 2; g.stroke(); } };
const ell = (x, y, a, b, rot, fill) => { g.beginPath(); g.ellipse(x, y, a, b, rot, 0, TAU); g.fillStyle = fill; g.fill(); };
function glow(x, y, r, col, a) { if (a < 0.01) return; g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = Math.min(1, a); g.fillStyle = rad(x, y, 0, r, [[0, col], [1, 'rgba(0,0,0,0)']]); g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore(); }
const line = (pts, col, w, cap = 'round') => { g.strokeStyle = col; g.lineWidth = w; g.lineCap = cap; g.lineJoin = 'round'; g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.stroke(); };

// ---------- le parking et la dépanneuse (vue à travers le pare-brise) ----------
function garage(beat) {
  g.fillStyle = lin(0, 0, 0, 640, [[0, '#18212C'], [1, '#2A343F']]); g.fillRect(0, 0, 1080, 640);
  for (let i = 0; i < 4; i++) poly([[0, 70 + i * 40], [1080, 70 + i * 40], [1080, 86 + i * 40], [0, 86 + i * 40]], 'rgba(8,12,18,0.6)');
  g.save(); shadow(50, 'rgba(190,225,255,0.6)'); rr(160, 128, 260, 9, 4, '#DCEBFF'); rr(700, 128, 230, 9, 4, '#DCEBFF'); g.restore(); noShadow();
  g.fillStyle = '#2E3944'; g.fillRect(0, 250, 1080, 210);
  g.fillStyle = lin(0, 440, 0, 640, [[0, '#36414C'], [1, '#202831']]); g.fillRect(0, 440, 1080, 200);
  [[60, 64], [960, 64]].forEach(([x, w]) => { g.fillStyle = lin(x, 0, x + w, 0, [[0, '#3C4854'], [1, '#232C36']]); g.fillRect(x, 150, w, 330); for (let k = 0; k < 4; k++) poly([[x + k * 20, 420], [x + k * 20 + 10, 420], [x + k * 20, 442], [x + k * 20 - 10, 442]], '#C9A227'); });
  // poutres de béton du plafond bas, numéro de niveau peint sur les piliers
  for (let i = 0; i < 3; i++) { const y = 20 + i * 44; rr(0, y, 1080, 26, 0, '#3B4652'); rr(0, y + 26, 1080, 8, 0, '#1A222B'); }
  [[60, 64], [960, 64]].forEach(([x, w]) => { rr(x + 4, 300, w - 8, 70, 6, '#E2B21C'); g.font = '900 50px Inter, Arial, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#141A20'; g.fillText('B2', x + w / 2, 337); });
  // tuyaux au plafond, panneau de sortie vert, voitures garées dans les places voisines, lignes de places au sol
  line([[0, 236], [1080, 236]], '#46525E', 14); line([[0, 252], [1080, 252]], '#3A4652', 9);
  rr(176, 262, 120, 44, 6, '#1E8E4E'); g.fillStyle = '#EFFFF4'; poly([[196, 284], [216, 272], [216, 296]], '#EFFFF4'); rr(220, 280, 56, 8, 3, '#EFFFF4');
  glow(236, 284, 120, 'rgba(60,220,120,0.35)', 1);
  [[-60, 1], [880, -1]].forEach(([x0, d]) => { // arrière d'une berline garée, de trois quarts
    rr(x0 + 20, 420, 240, 40, 16, '#5B6672'); rr(x0 + 40, 380, 200, 48, 18, '#4A5560'); rr(x0 + 56, 388, 168, 32, 10, '#141C26');
    rr(x0 + 10, 452, 260, 70, 14, '#66717D'); rr(x0 + 24, 466, 44, 20, 5, '#9B2A22'); rr(x0 + 212, 466, 44, 20, 5, '#9B2A22');
    rr(x0 + 20, 515, 56, 40, 10, '#0D1116'); rr(x0 + 204, 515, 56, 40, 10, '#0D1116'); });
  g.strokeStyle = 'rgba(244,241,234,0.35)'; g.lineWidth = 7; [[300, 480, 250, 640], [780, 480, 830, 640]].forEach(l => { g.beginPath(); g.moveTo(l[0], l[1]); g.lineTo(l[2], l[3]); g.stroke(); });
  // reflets ambrés du gyrophare au plafond et au sol
  glow(540, 120, 420, `rgba(255,170,50,${0.35 * beat})`, 1); glow(540, 600, 360, `rgba(255,170,50,${0.18 * beat})`, 1);
}
function towTruck(beat) {
  g.save(); g.translate(540, 0);
  ell(0, 600, 330, 30, 0, 'rgba(0,0,0,0.5)');
  // cabine (vue de dos) et rampe de gyrophares
  rr(-190, 186, 380, 150, 22, '#D9DCE0'); rr(-150, 206, 300, 80, 12, '#121A24');
  g.fillStyle = 'rgba(255,255,255,0.08)'; poly([[-140, 212], [-60, 212], [-110, 280], [-146, 280]], g.fillStyle);
  rr(-150, 160, 300, 30, 12, '#2A2F36');
  [-100, -40, 40, 100].forEach((x, i) => { const on = (i % 2 ? beat : 1 - beat); rr(x - 26, 162, 52, 24, 8, on > 0.5 ? '#FFB13B' : '#7A4A14'); glow(x, 174, 150, `rgba(255,175,60,${0.9 * on})`, 1); });
  // caisse, flancs, coffres à outils
  rr(-250, 320, 500, 170, 16, '#C9CDD2'); rr(-250, 320, 500, 22, 10, '#E7E9EC');
  rr(-236, 360, 120, 100, 8, '#AEB3B9'); rr(116, 360, 120, 100, 8, '#AEB3B9');
  [[-176, 380], [176, 380]].forEach(([x, y]) => rr(x - 22, y, 44, 8, 4, '#6C737B'));
  // potence : bras central incliné, treuil, chaîne et crochet
  rr(-40, 300, 80, 210, 10, '#2B3138'); rr(-30, 310, 60, 190, 8, '#3A424B');
  ell(0, 330, 30, 30, 0, '#1E242A'); ell(0, 330, 14, 14, 0, '#59616A');
  for (let k = 0; k < 7; k++) { g.strokeStyle = '#A8AEB5'; g.lineWidth = 5; g.beginPath(); g.ellipse(-62, 350 + k * 20, 6, 11, 0, 0, TAU); g.stroke(); }
  g.strokeStyle = '#C3C8CE'; g.lineWidth = 12; g.lineCap = 'round'; g.beginPath(); g.arc(-62, 512, 18, -0.2, Math.PI * 1.15); g.stroke(); line([[-62, 494], [-62, 486]], '#C3C8CE', 12);
  // lève-roues : barre transversale + deux fourches en L, au ras du sol, tourné vers nous
  rr(-30, 500, 60, 50, 6, '#2B3138');
  rr(-230, 540, 460, 34, 8, '#E2B21C'); rr(-230, 540, 460, 8, 4, '#F4CF4F');
  [-200, 160].forEach(x => { rr(x, 520, 40, 70, 6, '#E2B21C'); rr(x - 10, 580, 60, 18, 6, '#C99A10'); });
  // feux arrière, roues
  rr(-246, 420, 34, 56, 6, '#B3261E'); rr(212, 420, 34, 56, 6, '#B3261E');
  glow(-229, 448, 70, 'rgba(255,60,40,0.5)', 1); glow(229, 448, 70, 'rgba(255,60,40,0.5)', 1);
  rr(-250, 480, 90, 110, 18, '#0D1116'); rr(160, 480, 90, 110, 18, '#0D1116');
  g.restore();
}
function head(x, y, s, o) {
  g.save(); g.translate(x, y); g.scale(s, s);
  g.fillStyle = SKIN_D; g.beginPath(); g.ellipse(-37, 3, 7, 12, 0, 0, TAU); g.ellipse(37, 3, 7, 12, 0, 0, TAU); g.fill();
  g.fillStyle = rad(-8, -12, 6, 60, [[0, '#D9AA88'], [0.6, SKIN], [1, SKIN_D]]);
  g.beginPath(); g.moveTo(0, -48); g.bezierCurveTo(26, -48, 38, -30, 38, -4); g.bezierCurveTo(38, 22, 24, 42, 0, 46); g.bezierCurveTo(-24, 42, -38, 22, -38, -4); g.bezierCurveTo(-38, -30, -26, -48, 0, -48); g.fill();
  // casquette
  g.fillStyle = '#26303B'; g.beginPath(); g.moveTo(-42, -14); g.bezierCurveTo(-44, -56, 44, -56, 42, -14); g.closePath(); g.fill(); rr(-46, -20, 92, 12, 6, '#1B232C');
  const sm = o.smile;
  g.strokeStyle = '#2A1B14'; g.lineWidth = 3.4; g.lineCap = 'round'; g.beginPath();
  if (sm) { g.moveTo(-23, -10); g.quadraticCurveTo(-14, -15, -6, -11); g.moveTo(6, -11); g.quadraticCurveTo(14, -15, 23, -10); }
  else { g.moveTo(-23, -14); g.lineTo(-6, -8); g.moveTo(6, -8); g.lineTo(23, -14); }   // sourcils froncés
  g.stroke();
  g.fillStyle = '#F2EDE6'; g.beginPath(); g.ellipse(-14, 0, 7, 4.5, 0, 0, TAU); g.ellipse(14, 0, 7, 4.5, 0, 0, TAU); g.fill();
  g.fillStyle = '#3B2618'; g.beginPath(); g.arc(-14, 0, 3.6, 0, TAU); g.arc(14, 0, 3.6, 0, TAU); g.fill();
  g.fillStyle = 'rgba(120,72,52,0.4)'; g.beginPath(); g.moveTo(-2, 2); g.quadraticCurveTo(-7, 15, -5, 18); g.quadraticCurveTo(0, 21, 6, 18); g.quadraticCurveTo(2, 14, 1, 2); g.fill();
  g.strokeStyle = '#6A3A2C'; g.lineWidth = 3.4; g.beginPath(); if (sm) { g.moveTo(-12, 26); g.quadraticCurveTo(0, 36, 12, 26); } else { g.moveTo(-10, 30); g.quadraticCurveTo(0, 26, 10, 30); } g.stroke();
  g.restore();
}
function operator(o) {
  // le dépanneur, debout à droite de son camion, gilet fluo : il attend (bras croisés) ou lève le pouce
  const x = 830, s = 1.25;
  g.save(); g.translate(x, 0);
  // jambes (cachées sous la planche de bord plus bas), torse, gilet
  g.fillStyle = '#2B3442'; g.beginPath(); g.moveTo(-70, 520); g.lineTo(-62, 640); g.lineTo(62, 640); g.lineTo(70, 520); g.closePath(); g.fill();
  g.fillStyle = '#34404F'; g.beginPath(); g.moveTo(-86, 540); g.bezierCurveTo(-92, 400, -70, 352, -24, 346); g.lineTo(24, 346); g.bezierCurveTo(70, 352, 92, 400, 86, 540); g.closePath(); g.fill();
  g.fillStyle = VEST; g.beginPath(); g.moveTo(-78, 530); g.bezierCurveTo(-82, 410, -62, 362, -26, 352); g.lineTo(-10, 420); g.lineTo(10, 420); g.lineTo(26, 352); g.bezierCurveTo(62, 362, 82, 410, 78, 530); g.closePath(); g.fill();
  rr(-80, 450, 160, 14, 4, '#E8ECEF'); rr(-80, 492, 160, 14, 4, '#E8ECEF');
  g.fillStyle = 'rgba(0,0,0,0.18)'; g.beginPath(); g.moveTo(-78, 530); g.bezierCurveTo(-82, 410, -62, 362, -40, 356); g.bezierCurveTo(-56, 420, -58, 480, -52, 530); g.closePath(); g.fill();
  head(0, 300, s, o);
  if (o.thumb) {
    // bras droit levé, pouce en l'air
    line([[60, 380], [112, 330], [120, 250]], '#34404F', 40);
    ell(122, 232, 26, 30, 0, SKIN); line([[128, 214], [130, 184]], SKIN, 16);
    line([[-60, 380], [-80, 460], [-64, 520]], '#34404F', 40);
  } else if (o.hook) {
    // il tient le crochet levé, prêt à l'accrocher à NOTRE voiture ; l'autre main paume ouverte : « alors ? »
    const hx = -150, hy = 420;
    line([[-60, 384], [-110, 420], [hx + 14, hy + 4]], '#34404F', 40);
    let px = hx, py = hy + 20; for (let k = 0; k < 9; k++) { const u = (k + 1) / 9, nx = hx + (-290 - hx) * u, ny = hy + 30 + 120 * Math.sin(u * Math.PI * 0.9) + 60 * u; g.strokeStyle = '#B5BBC2'; g.lineWidth = 5; g.beginPath(); g.ellipse((px + nx) / 2, (py + ny) / 2, 10, 6, Math.atan2(ny - py, nx - px), 0, TAU); g.stroke(); px = nx; py = ny; }
    g.strokeStyle = '#D4D9DE'; g.lineWidth = 12; g.lineCap = 'round'; g.beginPath(); g.arc(hx - 4, hy + 30, 16, -0.2, Math.PI * 1.15); g.stroke();
    ell(hx, hy, 22, 20, 0, SKIN);
    line([[60, 380], [104, 430], [128, 404]], '#34404F', 40); ell(136, 396, 26, 14, -0.4, SKIN); for (let k = 0; k < 4; k++) line([[140 + k * 6, 388 - k * 2], [158 + k * 6, 374 - k * 4]], SKIN, 9);
  } else {
    // bras croisés sur la poitrine
    line([[-74, 384], [-60, 462], [40, 448]], '#2E3846', 42); line([[74, 384], [62, 452], [-36, 440]], '#3A4757', 42);
    ell(48, 446, 22, 18, 0, SKIN_D); ell(-44, 438, 22, 18, 0, SKIN);
  }
  g.restore();
}

// ---------- l'habitacle ----------
function cabin(beat) {
  poly([[0, 0], [1080, 0], [1080, 60], [0, 40]], '#0A0E14');
  poly([[0, 0], [76, 0], [16, 640], [0, 640]], '#0A0E14'); poly([[1080, 0], [1014, 0], [1068, 640], [1080, 640]], '#0A0E14');
  rr(440, 34, 200, 70, 18, '#0C1017'); rr(450, 42, 180, 52, 12, '#1A2330');
  g.fillStyle = lin(0, 560, 0, 1000, [[0, '#1E252F'], [0.35, '#151B23'], [1, '#0D1118']]);
  g.beginPath(); g.moveTo(0, 610); g.bezierCurveTo(300, 560, 800, 560, 1080, 600); g.lineTo(1080, 1010); g.lineTo(0, 1010); g.closePath(); g.fill();
  g.strokeStyle = `rgba(255,180,70,${0.22 + 0.3 * beat})`; g.lineWidth = 4; g.beginPath(); g.moveTo(0, 610); g.bezierCurveTo(300, 560, 800, 560, 1080, 600); g.stroke();
  // écran central éteint (reflet du gyrophare)
  rr(370, 650, 400, 210, 22, '#05070A'); g.fillStyle = lin(370, 650, 770, 860, [[0, `rgba(255,190,90,${0.06 + 0.06 * beat})`], [0.45, 'rgba(255,255,255,0)']]); g.beginPath(); g.roundRect(370, 650, 400, 210, 22); g.fill();
  [[246, 710], [834, 710]].forEach(([x, y]) => { rr(x, y, 90, 124, 16, '#090C11'); for (let k = 0; k < 5; k++) rr(x + 10, y + 14 + k * 21, 70, 8, 4, '#1B222C'); });
  // volant à gauche, combiné éteint derrière
  g.strokeStyle = '#06080B'; g.lineWidth = 80; g.beginPath(); g.arc(-60, 1020, 300, -1.25, 0.9); g.stroke();
  g.strokeStyle = 'rgba(255,255,255,0.06)'; g.lineWidth = 6; g.beginPath(); g.arc(-60, 1020, 336, -1.2, 0.6); g.stroke();
  // console en perspective
  poly([[330, 970], [800, 970], [1000, 1920], [130, 1920]], lin(0, 970, 0, 1920, [[0, '#141A23'], [1, '#1F2732']]));
  poly([[330, 970], [800, 970], [1000, 1920], [130, 1920]], null, 'rgba(255,255,255,0.07)', 4);
  g.fillStyle = lin(0, 1300, 330, 1920, [[0, '#283344'], [1, '#18202B']]); g.beginPath(); g.moveTo(0, 1330); g.bezierCurveTo(120, 1290, 230, 1380, 190, 1920); g.lineTo(0, 1920); g.closePath(); g.fill();
  poly([[934, 1180], [1080, 1150], [1080, 1920], [1024, 1920]], lin(900, 1200, 1080, 1920, [[0, '#1A2029'], [1, '#10141B']]));
  [[480, 1760], [690, 1770]].forEach(([x, y]) => { ell(x, y, 90, 60, 0, '#06080B'); g.strokeStyle = 'rgba(255,255,255,0.10)'; g.lineWidth = 5; g.beginPath(); g.ellipse(x, y, 90, 60, 0, 0, TAU); g.stroke(); });
}
// platine P R N D ; pos 0 = P, 2 = N ; le petit cache est À CÔTÉ DU P (open 0..1), keyIn = clé enfoncée dans la fente
const PL = { x: 380, y: 1040, w: 360, h: 540 }, SLOT_X = 560, LET_X = 680, CAP = { x: 440, y: 1128, s: 60 };
const letterY = i => 1150 + i * 110;
function plate(pos, cap, keyIn) {
  rr(PL.x, PL.y, PL.w, PL.h, 34, '#0A0D12'); g.strokeStyle = 'rgba(255,255,255,0.16)'; g.lineWidth = 4; g.beginPath(); g.roundRect(PL.x, PL.y, PL.w, PL.h, 34); g.stroke();
  rr(SLOT_X - 24, 1100, 48, 420, 24, '#020304');
  ['P', 'R', 'N', 'D'].forEach((c, i) => { g.font = '800 60px Inter, Arial, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = Math.round(pos) === i ? 'rgba(244,241,234,0.95)' : 'rgba(244,241,234,0.32)'; g.fillText(c, LET_X, letterY(i)); });
  // le cache (et la fente sous lui)
  const { x, y, s } = CAP;
  rr(x, y, s, s, 10, '#05070A'); rr(x + s / 2 - 5, y + 14, 10, s - 28, 4, '#000');           // fente
  if (cap.open > 0) {
    const a = cap.open;
    g.strokeStyle = ORANGE; g.lineWidth = 3; g.beginPath(); g.roundRect(x - 2, y - 2, s + 4, s + 4, 11); g.stroke();
    // volet relevé sur sa charnière (bord haut) : on voit son dessous, plus clair, au-dessus de la fente
    g.save(); g.translate(x, y); poly([[0, 0], [s, 0], [s + 6, -s * 0.9 * a], [-6, -s * 0.9 * a]], '#5A6470'); poly([[4, -4], [s - 4, -4], [s, -s * 0.8 * a], [0, -s * 0.8 * a]], '#77818C');
    line([[0, 0], [s, 0]], '#2A3038', 4); g.restore();
  } else {
    rr(x, y, s, s, 10, '#141A22'); g.strokeStyle = 'rgba(255,255,255,0.22)'; g.lineWidth = 3; g.beginPath(); g.roundRect(x, y, s, s, 10); g.stroke();
    rr(x + 20, y + s - 16, 20, 6, 3, '#030405');
  }
}
function knob(pos, shake) {
  const kx = SLOT_X + shake, ky = 1210 + pos * 110;
  ell(SLOT_X, 1150, 62, 34, 0, '#06080B');
  line([[SLOT_X, 1150], [kx, ky - 40]], lin(SLOT_X - 20, 0, SLOT_X + 20, 0, [[0, '#6B7480'], [1, '#2B323B']]), 28);
  g.save(); shadow(30, 'rgba(0,0,0,0.6)', 0, 16); g.fillStyle = lin(kx - 80, ky - 220, kx + 80, ky - 40, [[0, '#3B4551'], [1, '#161B22']]); g.beginPath(); g.roundRect(kx - 80, ky - 232, 160, 204, 62); g.fill(); g.restore(); noShadow();
  rr(kx - 96, ky - 172, 26, 72, 10, '#525C68');
  return [kx, ky];
}
function gripHand(kx, ky, strain) {
  // main droite du conducteur refermée sur le pommeau (venue du bas à gauche), tendons et jointures blanchies quand elle force
  const SK = lin(kx - 220, ky - 240, kx + 90, ky, [[0, '#D0A184'], [1, '#93694F']]), SKD = 'rgba(70,40,28,0.55)';
  g.save(); shadow(26, 'rgba(0,0,0,0.5)', 6, 14);
  line([[110, 1730], [250, 1440], [kx - 215, ky + 20]], lin(120, 1700, kx, ky, [[0, '#2A3442'], [1, '#3B4757']]), 172, 'butt');
  line([[kx - 215, ky + 20], [kx - 150, ky - 90]], SK, 122);
  g.fillStyle = SK; g.beginPath(); g.ellipse(kx - 118, ky - 132, 86, 106, -0.25, 0, TAU); g.fill();
  g.restore(); noShadow();
  for (let i = 0; i < 4; i++) { const y = ky - 210 + i * 45, w = [152, 164, 158, 140][i];
    line([[kx - 96, y], [kx - 10, y - 10], [kx - 96 + w, y + 6]], SK, 44);
    line([[kx - 80, y + 22], [kx - 10, y + 12], [kx - 100 + w, y + 27]], SKD, 3);
    if (strain) { g.fillStyle = 'rgba(255,240,228,0.55)'; g.beginPath(); g.ellipse(kx - 96 + w - 6, y, 13, 10, 0, 0, TAU); g.fill(); } }   // jointures blanchies
  line([[kx - 150, ky - 202], [kx - 90, ky - 270], [kx + 12, ky - 250]], SK, 48);
  if (strain) { line([[kx - 200, ky + 10], [kx - 150, ky - 80]], 'rgba(255,230,210,0.25)', 6); line([[kx - 180, ky + 20], [kx - 128, ky - 70]], 'rgba(255,230,210,0.2)', 5); }
}
function strainMarks(kx, ky, a) {
  // le levier tremble sans partir : traits de vibration de part et d'autre du pommeau, butée sous le pommeau
  g.save(); g.globalAlpha = a; g.strokeStyle = 'rgba(244,241,234,0.85)'; g.lineWidth = 7; g.lineCap = 'round';
  for (const sx of [-1, 1]) for (let k = 0; k < 3; k++) { const x = kx + sx * (118 + k * 26), y0 = ky - 190 + k * 8; g.beginPath(); g.moveTo(x, y0); g.quadraticCurveTo(x + sx * 10, y0 + 40, x, y0 + 80); g.stroke(); }
  g.restore();
}
function carKey(x, y, rot, s = 1) {
  // clé de contact : tête noire à boutons, lame métal
  g.save(); g.translate(x, y); g.rotate(rot); g.scale(s, s);
  g.save(); shadow(18, 'rgba(0,0,0,0.6)', 4, 8);
  g.fillStyle = lin(-20, 0, 20, 0, [[0, '#E3E6EA'], [1, '#8E959D']]); poly([[-9, 0], [9, 0], [9, 120], [0, 134], [-9, 120]], g.fillStyle);
  rr(-48, -128, 96, 136, 34, '#1A1F26'); g.restore(); noShadow();
  rr(-30, -108, 60, 22, 8, '#2C333C'); rr(-30, -78, 60, 22, 8, '#2C333C'); ell(0, -36, 12, 12, 0, '#2C333C');
  g.restore();
}
function vign() { g.fillStyle = rad(540, 1100, 520, 1320, [[0, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,0.5)']]); g.fillRect(0, 0, 1080, 1920); }

// ---------- les trois images ----------
function shot1(t) {
  const beat = 0.5 + 0.5 * Math.sin(t * 9);
  garage(beat); towTruck(beat); operator({ smile: 0, thumb: 0, hook: 1 }); cabin(beat);
  plate(0, { open: 0 });
  const sh = 7 * Math.sin(t * 60);
  const [kx, ky] = knob(0, sh); gripHand(kx, ky, 1);
  // la main gauche vient aider, par-dessus le pommeau : deux mains = elle force
  const S2 = lin(kx - 60, ky - 330, kx + 60, ky - 200, [[0, '#D6A88A'], [1, '#9A6E54']]);
  g.save(); shadow(24, 'rgba(0,0,0,0.5)', 4, 12);
  line([[60, 980], [260, 1010], [kx - 70, ky - 270]], lin(60, 980, kx, ky - 260, [[0, '#273140'], [1, '#384455']]), 130, 'butt');
  g.fillStyle = S2; g.beginPath(); g.ellipse(kx - 20, ky - 262, 92, 62, 0.15, 0, TAU); g.fill(); g.restore(); noShadow();
  for (let i = 0; i < 4; i++) { const x = kx - 64 + i * 38; line([[x, ky - 280], [x + 12, ky - 230], [x + 10, ky - 196]], S2, 34); g.fillStyle = 'rgba(255,240,228,0.55)'; g.beginPath(); g.ellipse(x + 6, ky - 268, 11, 9, 0, 0, TAU); g.fill(); }
  strainMarks(kx, ky, 1);
  // elle tire vers elle (traits de traction sous les mains) ; le levier bute : éclat au pied, à la hauteur du P
  g.save(); g.strokeStyle = 'rgba(244,241,234,0.7)'; g.lineCap = 'round';
  [[-60, 6], [0, 8], [60, 6]].forEach(([dx, w]) => { g.lineWidth = w; g.beginPath(); g.moveTo(kx + dx - 60, ky + 40); g.lineTo(kx + dx - 90, ky + 150); g.stroke(); });
  g.restore();
  g.save(); g.translate(SLOT_X, 1150); g.fillStyle = 'rgba(244,241,234,0.9)'; g.beginPath(); for (let k = 0; k < 16; k++) { const r = k % 2 ? 22 : 58, a = k / 16 * TAU; g.lineTo(r * Math.cos(a), r * 0.6 * Math.sin(a)); } g.closePath(); g.fill(); g.restore();
  glow(540, 520, 1300, `rgba(255,170,60,${0.08 * beat})`, 1); vign();
}
// ---------- gros plan (images 2 et 3) : la platine vue d'en haut, le cache à gauche du P en grand ----------
const Z = { slot: 610, let: 900, cap: { x: 250, y: 470, s: 190 } };
const zY = i => 560 + i * 250;
function zPlate(pos, open) {
  // console en cuir grainé, platine laquée noire, lettres P R N D
  g.fillStyle = lin(0, 0, 1080, 1920, [[0, '#1B222C'], [1, '#0E1218']]); g.fillRect(-600, -600, 2280, 3120);
  for (let i = 0; i < 900; i++) { const x = rnd(i * 3.1) * 1080, y = rnd(i * 7.7) * 1920; g.fillStyle = i % 2 ? 'rgba(255,255,255,0.025)' : 'rgba(0,0,0,0.12)'; g.fillRect(x, y, 3, 3); }
  line([[60, 0], [60, 1920]], 'rgba(255,255,255,0.05)', 6); line([[1020, 0], [1020, 1920]], 'rgba(255,255,255,0.05)', 6);
  g.save(); shadow(40, 'rgba(0,0,0,0.7)', 0, 18); rr(140, 300, 860, 1460, 70, '#07090C'); g.restore(); noShadow();
  g.fillStyle = lin(140, 300, 1000, 1760, [[0, 'rgba(255,255,255,0.09)'], [0.35, 'rgba(255,255,255,0)'], [1, 'rgba(255,255,255,0.03)']]); g.beginPath(); g.roundRect(140, 300, 860, 1460, 70); g.fill();
  g.strokeStyle = 'rgba(255,255,255,0.16)'; g.lineWidth = 5; g.beginPath(); g.roundRect(140, 300, 860, 1460, 70); g.stroke();
  rr(Z.slot - 50, 420, 100, 1150, 50, '#000'); line([[Z.slot - 30, 440], [Z.slot - 30, 1550]], 'rgba(255,255,255,0.06)', 4);
  ['P', 'R', 'N', 'D'].forEach((c, i) => { g.font = '800 150px Inter, Arial, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = Math.round(pos) === i ? '#F4F1EA' : 'rgba(244,241,234,0.28)'; g.fillText(c, Z.let, zY(i)); });
  const { x, y, s } = Z.cap;
  rr(x, y, s, s, 26, '#020304');
  g.strokeStyle = 'rgba(255,255,255,0.12)'; g.lineWidth = 4; g.beginPath(); g.roundRect(x, y, s, s, 26); g.stroke();
  if (open) {
    // fente dégagée (liseré orange = le seul orange), volet relevé sur sa charnière haute : on voit son dessous
    rr(x + s / 2 - 22, y + 40, 44, s - 80, 12, '#000'); g.strokeStyle = ORANGE; g.lineWidth = 6; g.beginPath(); g.roundRect(x + s / 2 - 26, y + 36, 52, s - 72, 14); g.stroke();
    glow(x + s / 2, y + s / 2, 160, 'rgba(255,107,26,0.25)', 1);
    const h = s * 0.75 * open;
    poly([[x - 4, y + 4], [x + s + 4, y + 4], [x + s + 18, y - h], [x - 18, y - h]], '#5D6772');
    poly([[x + 14, y - 6], [x + s - 14, y - 6], [x + s - 2, y - h + 16], [x + 2, y - h + 16]], '#808A95');
    line([[x - 4, y + 4], [x + s + 4, y + 4]], '#22282F', 8);
    if (open > 0.5) { const lx = x + s / 2, ly = y - h / 2; g.strokeStyle = '#2A3038'; g.lineWidth = 7; g.beginPath(); g.arc(lx, ly - 8, 15, Math.PI, 0); g.stroke(); rr(lx - 22, ly - 8, 44, 32, 6, '#2A3038'); }
  } else {
    rr(x, y, s, s, 26, '#161C24'); g.fillStyle = lin(x, y, x + s, y + s, [[0, 'rgba(255,255,255,0.10)'], [1, 'rgba(255,255,255,0)']]); g.beginPath(); g.roundRect(x, y, s, s, 26); g.fill();
    rr(x + s / 2 - 34, y + s - 34, 68, 12, 6, '#030405');
  }
}
function zKnob(pos) {
  // pommeau vu d'en haut, plus près de l'objectif : grosse masse sombre sur la fente
  const cy = zY(pos) - 120;
  g.save(); shadow(60, 'rgba(0,0,0,0.75)', 0, 40);
  g.fillStyle = lin(Z.slot - 200, cy - 260, Z.slot + 200, cy + 240, [[0, '#4A5562'], [0.5, '#232A33'], [1, '#12161C']]);
  g.beginPath(); g.roundRect(Z.slot - 170, cy - 250, 340, 470, 140); g.fill(); g.restore(); noShadow();
  rr(Z.slot - 204, cy - 120, 40, 140, 18, '#5E6875');   // bouton de déverrouillage latéral
  g.strokeStyle = 'rgba(255,255,255,0.12)'; g.lineWidth = 6; g.beginPath(); g.arc(Z.slot - 40, cy - 60, 150, 3.6, 4.6); g.stroke();
  return cy;
}
function fist(x, y, rot, s, sleeve) {
  // main refermée vue de dessus, poignet vers (sleeve) ; doigts repliés en rangée, pouce par-dessus
  const S = lin(-120, -120, 120, 120, [[0, '#D6A88A'], [1, '#93694F']]);
  g.save(); g.translate(x, y); g.rotate(rot); g.scale(s, s);
  g.save(); shadow(34, 'rgba(0,0,0,0.6)', 10, 18);
  line([[0, 60], [0, 900]], lin(-100, 0, 100, 0, [[0, '#2E2540'], [1, '#4A3B5A']]), 210, 'butt');   // sa manche violette (continuité avec l'ouverture)
  g.fillStyle = S; g.beginPath(); g.ellipse(0, 0, 118, 100, 0, 0, TAU); g.fill(); g.restore(); noShadow();
  for (let i = 0; i < 4; i++) { const fx = -84 + i * 56; g.fillStyle = S; g.beginPath(); g.ellipse(fx, -80, 30, 38, 0, 0, TAU); g.fill(); line([[fx - 20, -60], [fx + 20, -60]], 'rgba(70,40,28,0.45)', 3); g.fillStyle = 'rgba(255,235,220,0.25)'; g.beginPath(); g.ellipse(fx - 6, -98, 12, 8, 0, 0, TAU); g.fill(); }
  line([[-110, 10], [-60, -40], [10, -46]], S, 56); line([[-60, -10], [0, -30]], 'rgba(70,40,28,0.35)', 3);
  g.restore();
}
function keyLong(x, y, rot, s, bladeLen = 1) {
  // clé : tête à boutons + lame (origine = pointe de la lame), dessinée vers le bas depuis la pointe
  g.save(); g.translate(x, y); g.rotate(rot); g.scale(s, s);
  g.save(); shadow(24, 'rgba(0,0,0,0.6)', 6, 12);
  const L = 260 * bladeLen;
  g.fillStyle = lin(-22, 0, 22, 0, [[0, '#F1F3F5'], [1, '#8E959D']]); poly([[-20, 18], [0, 0], [20, 18], [20, L], [-20, L]], g.fillStyle);
  for (let k = 0; k < 4; k++) line([[-20, 50 + k * 50], [-8, 70 + k * 50]], 'rgba(0,0,0,0.25)', 4);
  rr(-100, L, 200, 280, 80, '#1A1F26'); g.restore(); noShadow();
  rr(-60, L + 50, 120, 46, 18, '#2C333C'); rr(-60, L + 116, 120, 46, 18, '#2C333C'); ell(0, L + 210, 20, 20, 0, '#2C333C');
  g.restore();
}
function keyInHand(tx, ty, R, blade) {
  // la clé (pointe dans la fente), puis sa main droite qui la tient par la tête, venue de la gauche ; manche violette
  keyLong(tx, ty, R, 0.85, blade);
  const Lb = 260 * blade;
  g.save(); g.translate(tx, ty); g.rotate(R); g.scale(0.85, 0.85);
  g.strokeStyle = '#8D96A0'; g.lineWidth = 6; g.beginPath(); g.arc(0, Lb + 61, 11, Math.PI, 0); g.stroke(); rr(-15, Lb + 61, 30, 20, 4, '#8D96A0');
  g.restore();
  // la main : poignet dans le prolongement de la tête de clé, doigts vers la pointe
  const dx = -Math.sin(R), dy = Math.cos(R), e = 0.85 * (Lb + 180);
  const ex = tx + dx * e, ey = ty + dy * e, wx = ex + dx * 150, wy = ey + dy * 150;
  g.save(); shadow(26, 'rgba(0,0,0,0.5)', 6, 12);
  arm([wx + dx * 700, wy + dy * 700], [wx + dx * 330, wy + dy * 330 + 30], [wx, wy], '#55456A', 150, 118); g.restore(); noShadow();
  hand(wx, wy, Math.atan2(-dy, -dx), 1.3, { curl: 0.72, side: 1, thumb: 0.5, cuff: '#45375A' });
}
function shot2(t) {
  zPlate(0, 1); zKnob(0);
  // la pointe de la clé entre dans la fente découverte sous le petit volet
  const { x, y, s } = Z.cap;
  keyInHand(x + s / 2, y + s / 2 - 10, 0.55, 0.8);
  vign();
}
function shot3(t) {
  // même angle que l'image 2 : la clé est enfoncée ; la main gauche a descendu le levier sur N
  zPlate(2, 1);
  const { x, y, s } = Z.cap;
  keyInHand(x + s / 2 + 8, y + s / 2 - 10, 0.55, 0.45);
  const cy = zKnob(2);
  g.save(); shadow(30, 'rgba(0,0,0,0.55)', 8, 14);
  arm([150, 1990], [260, 1500], [Z.slot - 200, cy + 150], '#433452', 170, 130); g.restore(); noShadow();
  hand(Z.slot - 210, cy + 150, -0.75, 1.55, { curl: 0.85, side: 1, thumb: 0.4, tense: 0.5, cuff: '#3A2D48' });
  vign();
}
// ---------- ouverture vue du siège passager : son visage, ses deux mains sur le levier, la dépanneuse derrière le pare-brise ----------
function driverFace(x, y, s, t, relief = 0) {
  g.save(); g.translate(x, y); g.scale(s, s); g.rotate(-0.1);
  // cheveux longs derrière, cou
  g.fillStyle = '#3A2A1F'; g.beginPath(); g.moveTo(-46, -20); g.bezierCurveTo(-66, 40, -60, 80, -44, 100); g.lineTo(44, 100); g.bezierCurveTo(60, 80, 66, 40, 46, -20); g.closePath(); g.fill();
  g.fillStyle = lin(0, 26, 0, 70, [[0, '#6E4F3C'], [1, SKIN_D]]); poly([[-16, 26], [-18, 70], [18, 70], [16, 26]], g.fillStyle);
  g.fillStyle = SKIN_D; g.beginPath(); g.ellipse(-37, 3, 7, 12, 0, 0, TAU); g.fill();
  g.fillStyle = rad(-8, -12, 6, 60, [[0, '#D9AA88'], [0.6, SKIN], [1, SKIN_D]]);
  g.beginPath(); g.moveTo(0, -48); g.bezierCurveTo(26, -48, 38, -30, 38, -4); g.bezierCurveTo(38, 22, 24, 42, 0, 46); g.bezierCurveTo(-24, 42, -38, 22, -38, -4); g.bezierCurveTo(-38, -30, -26, -48, 0, -48); g.fill();
  g.fillStyle = 'rgba(190,110,90,0.22)'; g.beginPath(); g.ellipse(-20, 14, 9, 6, 0, 0, TAU); g.ellipse(20, 14, 9, 6, 0, 0, TAU); g.fill();
  g.fillStyle = '#3A2A1F'; g.beginPath(); g.moveTo(-42, 4); g.bezierCurveTo(-48, -44, -18, -62, 6, -59); g.bezierCurveTo(34, -57, 50, -38, 42, 4); g.bezierCurveTo(30, -22, 14, -30, -2, -30); g.bezierCurveTo(-18, -26, -30, -18, -42, 4); g.fill();
  if (relief < 0.5) {
  // effort : sourcils bas et serrés, yeux plissés vers le levier, dents serrées
  g.strokeStyle = '#2A1B14'; g.lineWidth = 4; g.lineCap = 'round'; g.beginPath(); g.moveTo(-25, -16); g.lineTo(-7, -8); g.moveTo(7, -8); g.lineTo(25, -16); g.stroke();
  g.fillStyle = '#F2EDE6'; g.beginPath(); g.ellipse(-14, 0, 7, 3, 0, 0, TAU); g.ellipse(14, 0, 7, 3, 0, 0, TAU); g.fill();
  g.fillStyle = '#3B2618'; g.beginPath(); g.arc(-11, 1, 2.8, 0, TAU); g.arc(17, 1, 2.8, 0, TAU); g.fill();
  line([[-22, -4], [-6, -3]], '#2A1B14', 2.5); line([[6, -3], [22, -4]], '#2A1B14', 2.5);
  g.fillStyle = 'rgba(120,72,52,0.4)'; g.beginPath(); g.moveTo(-2, 2); g.quadraticCurveTo(-7, 15, -5, 18); g.quadraticCurveTo(0, 21, 6, 18); g.quadraticCurveTo(2, 14, 1, 2); g.fill();
  rr(-14, 24, 28, 10, 3, '#F4F0EA'); g.strokeStyle = '#6A3A2C'; g.lineWidth = 2.6; g.beginPath(); g.roundRect(-14, 24, 28, 10, 3); g.stroke(); line([[-14, 29], [14, 29]], 'rgba(0,0,0,0.3)', 1.5);
  line([[-30, 6], [-24, 18]], 'rgba(120,70,50,0.35)', 2); line([[30, 6], [24, 18]], 'rgba(120,70,50,0.35)', 2);   // plis de l'effort
  } else {
  // soulagement : sourcils levés, yeux ouverts, sourire bouche ouverte
  g.strokeStyle = '#2A1B14'; g.lineWidth = 4; g.lineCap = 'round'; g.beginPath(); g.moveTo(-25, -15); g.quadraticCurveTo(-16, -21, -7, -16); g.moveTo(7, -16); g.quadraticCurveTo(16, -21, 25, -15); g.stroke();
  g.fillStyle = '#F2EDE6'; g.beginPath(); g.ellipse(-14, 0, 7.5, 5, 0, 0, TAU); g.ellipse(14, 0, 7.5, 5, 0, 0, TAU); g.fill();
  g.fillStyle = '#3B2618'; g.beginPath(); g.arc(-12, 0, 3.6, 0, TAU); g.arc(16, 0, 3.6, 0, TAU); g.fill();
  g.fillStyle = '#FFF'; g.beginPath(); g.arc(-11, -1.4, 1.2, 0, TAU); g.arc(17, -1.4, 1.2, 0, TAU); g.fill();
  g.fillStyle = 'rgba(120,72,52,0.4)'; g.beginPath(); g.moveTo(-2, 2); g.quadraticCurveTo(-7, 15, -5, 18); g.quadraticCurveTo(0, 21, 6, 18); g.quadraticCurveTo(2, 14, 1, 2); g.fill();
  g.fillStyle = '#6A2E2A'; g.beginPath(); g.moveTo(-14, 25); g.quadraticCurveTo(0, 40, 14, 25); g.closePath(); g.fill(); rr(-11, 25, 22, 5, 2, '#F4F0EA');
  }
  if (relief < 0.5) {
  g.fillStyle = 'rgba(210,235,255,0.75)'; g.beginPath(); g.moveTo(34, -30); g.quadraticCurveTo(42, -18, 36, -12); g.quadraticCurveTo(28, -18, 34, -30); g.fill();   // goutte de sueur
  }
  g.restore();
}
function shot1b(t) {
  const beat = 0.5 + 0.5 * Math.sin(t * 9);
  // pare-brise : le parking, la dépanneuse, le dépanneur qui tient son crochet
  g.save(); g.translate(170, 20); g.scale(0.84, 0.84); garage(beat); towTruck(beat); operatorBody(850, 350, 0.95, { pose: 'hook' }); g.restore();
  poly([[0, 0], [1080, 0], [1080, 40], [0, 70]], '#0A0E14'); poly([[0, 0], [300, 0], [160, 560], [0, 620]], '#0A0E14'); poly([[1030, 0], [1080, 0], [1080, 480], [1060, 480]], '#0A0E14');
  rr(560, 28, 190, 60, 16, '#0C1017');
  // planche de bord en biais, écran éteint
  g.fillStyle = lin(0, 480, 0, 900, [[0, '#1E252F'], [1, '#0D1118']]); g.beginPath(); g.moveTo(0, 640); g.bezierCurveTo(300, 520, 700, 470, 1080, 470); g.lineTo(1080, 900); g.lineTo(0, 900); g.closePath(); g.fill();
  g.strokeStyle = `rgba(255,180,70,${0.2 + 0.3 * beat})`; g.lineWidth = 4; g.beginPath(); g.moveTo(0, 640); g.bezierCurveTo(300, 520, 700, 470, 1080, 470); g.stroke();
  rr(640, 560, 300, 170, 18, '#05070A');
  // siège conducteur (appui-tête, dossier), volant
  g.fillStyle = lin(0, 600, 0, 1920, [[0, '#1C2430'], [1, '#121820']]); g.beginPath(); g.moveTo(-20, 700); g.bezierCurveTo(60, 640, 200, 640, 230, 760); g.lineTo(250, 1920); g.lineTo(-20, 1920); g.closePath(); g.fill();
  g.strokeStyle = '#06080B'; g.lineWidth = 46; g.beginPath(); g.ellipse(70, 860, 80, 220, 0.15, 0, TAU); g.stroke();
  // console et platine, premier plan à droite
  poly([[540, 1150], [1080, 1080], [1080, 1920], [560, 1920]], lin(0, 1100, 0, 1920, [[0, '#161C25'], [1, '#202833']]));
  const sh = 6 * Math.sin(t * 60);
  g.save(); g.translate(790, 1560); g.rotate(-0.08);
  rr(-170, -260, 340, 560, 34, '#0A0D12'); g.strokeStyle = 'rgba(255,255,255,0.16)'; g.lineWidth = 4; g.beginPath(); g.roundRect(-170, -260, 340, 560, 34); g.stroke();
  rr(-24, -210, 48, 420, 24, '#020304');
  ['P', 'R', 'N', 'D'].forEach((c, i) => { g.font = '800 64px Inter, Arial, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = i ? 'rgba(244,241,234,0.32)' : '#F4F1EA'; g.fillText(c, 110, -150 + i * 110); });
  rr(-140, -200, 64, 64, 10, '#141A22'); g.strokeStyle = 'rgba(255,255,255,0.22)'; g.lineWidth = 3; g.beginPath(); g.roundRect(-140, -200, 64, 64, 10); g.stroke();
  line([[0, -190], [sh, -300]], '#4A525C', 30);
  g.save(); shadow(30, 'rgba(0,0,0,0.6)', 0, 14); g.fillStyle = lin(-80, -500, 80, -280, [[0, '#46505C'], [1, '#161B22']]); g.beginPath(); g.roundRect(-80 + sh, -500, 160, 220, 64); g.fill(); g.restore(); noShadow();
  rr(-104 + sh, -440, 26, 80, 10, '#5E6875');
  g.restore();
  // elle : buste penché en arrière (elle tire), tête tournée vers le levier
  const lean = 5 * Math.sin(t * 40);
  const S = womanTorso(250 + lean, 1180, 1.0);
  driverFace(245 + lean, 960, 3.0, t);
  // deux bras tendus vers le pommeau, mains empilées du même côté : elle tire de tout son poids
  const KX = 770 + sh, KY = 1130;
  arm([300, 1330], [500, 1390], [KX - 70, KY + 150], '#433452', 84, 64);
  hand(KX - 74, KY + 146, 0.05, 0.92, { curl: 0.85, side: 1, thumb: 0.5, tense: 1, cuff: '#3A2D48' });
  arm(S.right, [560, 1150], [KX - 70, KY + 10], '#55456A', 94, 70);
  hand(KX - 74, KY + 6, 0.0, 1.0, { curl: 0.85, side: 1, thumb: 0.5, tense: 1, cuff: '#45375A' });
  // tremblement du levier et traction
  g.save(); g.strokeStyle = 'rgba(244,241,234,0.85)'; g.lineWidth = 7; g.lineCap = 'round';
  for (let k = 0; k < 3; k++) { const x = KX + 140 + k * 26; g.beginPath(); g.moveTo(x, KY - 70); g.quadraticCurveTo(x + 12, KY, x, KY + 70); g.stroke(); }
  g.restore();
  glow(700, 300, 1200, `rgba(255,170,60,${0.08 * beat})`, 1); vign();
}
