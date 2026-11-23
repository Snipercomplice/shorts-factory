// Décors et objets du Reel rétro dégivré (rétro gelé, moufle et carte, tableau de clim, visage reflété).
// Partagé par cles.html (images clés) et film.html. Dépend de tools/univers_canvas.js (lin, rad, rr, shadow…).
const poly = (pts, fill, stroke, lw) => { g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); if (fill) { g.fillStyle = fill; g.fill(); } if (stroke) { g.strokeStyle = stroke; g.lineWidth = lw || 2; g.stroke(); } };
const ell = (x, y, a, b, rot, fill) => { g.beginPath(); g.ellipse(x, y, a, b, rot, 0, TAU); g.fillStyle = fill; g.fill(); };
function glow(x, y, r, col, a = 1) { if (a < 0.01) return; g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = Math.min(1, a); g.fillStyle = rad(x, y, 0, r, [[0, col], [1, 'rgba(0,0,0,0)']]); g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore(); }
let seed = 7; const rn = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

// ---------- la rue de nuit, floue derrière (lampadaires, maisons, voiture garée) ----------
function street() {
  g.fillStyle = lin(0, 0, 0, 1920, [[0, '#0A1220'], [0.55, '#141E2C'], [1, '#0B0F16']]); g.fillRect(0, 0, 1080, 1920);
  g.save(); g.filter = 'blur(14px)';
  // façades et fenêtres chaudes
  rr(-40, 520, 520, 520, 0, '#1A2433'); rr(560, 460, 600, 600, 0, '#162030');
  [[90, 640], [250, 640], [90, 800], [660, 600], [860, 600], [860, 780]].forEach(([x, y], i) => rr(x, y, 110, 120, 6, i % 3 ? '#3B3322' : '#E9B65A'));
  // trottoir enneigé
  g.fillStyle = '#5B6B80'; g.fillRect(0, 1040, 1080, 120);
  g.restore();
  glow(330, 300, 380, 'rgba(255,196,120,0.55)'); glow(330, 300, 90, 'rgba(255,230,190,0.9)');
  glow(900, 380, 260, 'rgba(255,196,120,0.35)');
  // neige qui tombe, nette au premier plan
  seed = 3; for (let i = 0; i < 90; i++) { const x = rn() * 1080, y = rn() * 1920, r = 1.5 + rn() * 4; ell(x, y, r, r, 0, `rgba(235,242,255,${0.25 + rn() * 0.5})`); }
}

// ---------- la portière et le rétroviseur (vu de face, comme quand on se tient à côté) ----------
const MX = 520, MY = 900; // centre du miroir
function door() {
  // haut de portière bleu nuit givré, vitre latérale givrée en haut à droite
  g.fillStyle = lin(0, 1150, 0, 1920, [[0, '#26384F'], [1, '#121C29']]);
  g.beginPath(); g.moveTo(0, 1230); g.bezierCurveTo(400, 1180, 800, 1160, 1080, 1150); g.lineTo(1080, 1920); g.lineTo(0, 1920); g.fill();
  g.fillStyle = 'rgba(210,225,240,0.10)'; g.fillRect(0, 1240, 1080, 680);
  rr(0, 1222, 1080, 18, 0, '#0C131C');
  // vitre latérale (derrière le rétro), couverte de givre
  g.fillStyle = lin(780, 600, 1080, 1220, [[0, '#2A3A4D'], [1, '#3E5268']]);
  poly([[760, 1220], [880, 560], [1080, 520], [1080, 1220]], g.fillStyle);
  frostPatch([[760, 1220], [880, 560], [1080, 520], [1080, 1220]], 0.75, 11);
  rr(744, 1206, 340, 20, 8, '#0C131C');
  // poignée de portière givrée
  rr(250, 1420, 300, 70, 34, '#0E1620'); rr(262, 1428, 276, 54, 27, lin(0, 1428, 0, 1482, [[0, '#5D7189'], [1, '#2E3E52']])); frostPatch([[262, 1428], [538, 1428], [538, 1450], [262, 1450]], 0.6, 23);
  g.strokeStyle = 'rgba(160,190,225,0.25)'; g.lineWidth = 5; g.beginPath(); g.moveTo(0, 1600); g.bezierCurveTo(400, 1570, 800, 1560, 1080, 1550); g.stroke();
  // bras du rétro
  g.fillStyle = lin(700, 980, 860, 1180, [[0, '#2D4561'], [1, '#17253A']]);
  poly([[690, 1010], [840, 1060], [860, 1200], [730, 1200]], g.fillStyle);
  // neige posée sur le haut de portière
  g.fillStyle = '#E8EEF6'; g.beginPath(); g.moveTo(0, 1226); g.bezierCurveTo(300, 1196, 700, 1176, 1080, 1166); g.lineTo(1080, 1190); g.bezierCurveTo(700, 1196, 300, 1214, 0, 1246); g.fill();
}
function frostPatch(pts, a, sd) {
  g.save(); g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); g.clip();
  g.fillStyle = `rgba(214,228,242,${a})`; g.fillRect(0, 0, 1080, 1920);
  seed = sd; for (let i = 0; i < 260; i++) { const x = rn() * 1080, y = rn() * 1920; g.strokeStyle = `rgba(255,255,255,${0.2 + rn() * 0.5})`; g.lineWidth = 1 + rn() * 2; g.beginPath(); g.moveTo(x, y); const L = 10 + rn() * 34, an = rn() * TAU; g.lineTo(x + Math.cos(an) * L, y + Math.sin(an) * L); g.stroke(); }
  g.restore();
}
function mirrorPath(inset = 0) {
  const w = 380 - inset, h = 250 - inset * 0.7;
  g.beginPath();
  g.moveTo(MX - w, MY - h * 0.55);
  g.bezierCurveTo(MX - w + 40, MY - h - 10, MX + w - 120, MY - h - 20, MX + w, MY - h * 0.75);
  g.bezierCurveTo(MX + w + 30, MY - h * 0.2, MX + w + 10, MY + h * 0.7, MX + w - 60, MY + h * 0.95);
  g.bezierCurveTo(MX + w - 220, MY + h * 1.08, MX - w + 120, MY + h * 1.05, MX - w + 20, MY + h * 0.7);
  g.bezierCurveTo(MX - w - 25, MY + h * 0.3, MX - w - 20, MY - h * 0.1, MX - w, MY - h * 0.55);
  g.closePath();
}
// melt : 0 = tout givré, 1 = miroir clair au centre (ovale qui s'agrandit)
function mirror(melt, blink, streak, face, heat) {
  if (face === undefined) face = streak ? 'cold' : (melt > 0.5 ? 'surprised' : null);
  if (heat === undefined) heat = melt;
  streak = +streak;
  // coque : bleu nuit, ombre portée, neige sur le dessus
  g.save(); shadow(60, 'rgba(0,0,0,0.6)'); mirrorPath(-40); g.fillStyle = lin(MX, MY - 320, MX, MY + 320, [[0, '#35506F'], [0.5, '#22374F'], [1, '#121F30']]); g.fill(); g.restore(); noShadow();
  mirrorPath(-40); g.strokeStyle = 'rgba(160,190,225,0.35)'; g.lineWidth = 4; g.stroke();
  // clignotant répétiteur sur la coque (lumière d'objet)
  const bx = MX + 300, by = MY - 268;
  g.save(); g.translate(bx, by); g.rotate(-0.12); rr(-120, -16, 240, 32, 16, blink > 0.5 ? '#FFB347' : '#6B4316'); g.restore();
  if (blink > 0.5) { glow(bx, by, 300, 'rgba(255,150,40,0.55)'); glow(bx, by, 90, 'rgba(255,210,140,0.9)'); }
  // le verre : reflet de la rue (lampadaire, phares) sous le givre
  g.save(); mirrorPath(0); g.clip();
  g.fillStyle = lin(MX, MY - 260, MX, MY + 260, [[0, '#1B2A3E'], [1, '#0D1520']]); g.fillRect(MX - 420, MY - 300, 840, 600);
  // reflet : la rue derrière elle, une voiture qui arrive phares allumés
  g.save(); g.filter = 'blur(3px)';
  rr(MX - 380, MY + 40, 760, 260, 0, '#2B3646');
  rr(MX - 300, MY - 120, 180, 170, 8, '#1E2938'); rr(MX - 280, MY - 100, 60, 60, 4, '#E9B65A'); rr(MX + 90, MY - 170, 260, 210, 8, '#1A2433'); rr(MX + 130, MY - 140, 70, 70, 4, '#8E7642');
  rr(MX - 140, MY + 20, 300, 110, 30, '#3A4A5E');
  g.restore();
  glow(MX - 100, MY + 80, 120, 'rgba(240,248,255,0.9)'); glow(MX + 120, MY + 80, 120, 'rgba(240,248,255,0.9)');
  glow(MX - 230, MY - 190, 140, 'rgba(255,196,120,0.6)');
  if (face === 'cold') reflectFace(MX - 130, MY - 10);
  if (face === 'surprised') reflectFace(MX - 150, MY - 10, true);
  if (heat > 0.02) { // la résistance chauffante derrière le verre, en serpentin orange, qui rougeoie
    g.save(); g.globalCompositeOperation = 'lighter'; g.strokeStyle = `rgba(255,120,30,${0.55 * heat})`; g.lineWidth = 9; g.lineJoin = 'round';
    g.beginPath(); const x0 = MX - 330, x1 = MX + 330; for (let k = 0; k < 9; k++) { const y = MY - 180 + k * 46; if (k % 2 === 0) { g.moveTo(x0, y); g.lineTo(x1, y); g.lineTo(x1, y + 46); } else { g.moveTo(x1, y); g.lineTo(x0, y); g.lineTo(x0, y + 46); } } g.stroke();
    g.restore(); glow(MX, MY + 10, 380, `rgba(255,110,30,${0.35 * heat})`); }
  // le givre : épais, cristallin, avec un trou qui s'ouvre au centre quand ça chauffe
  const holeA = 30 + melt * 360, holeB = 20 + melt * 230;
  g.save();
  // deux découpes intersectées (trou de fonte, bande grattée) : leur recouvrement reste dégagé
  g.beginPath(); g.rect(MX - 450, MY - 320, 900, 640);
  if (melt > 0.02) g.ellipse(MX, MY + 10, holeA, holeB, -0.05, 0, TAU, true);
  g.clip('evenodd');
  if (streak > 0.01) { const e = streak; g.beginPath(); g.rect(MX - 450, MY - 320, 900, 640); g.moveTo(MX - 330, MY - 60); g.lineTo(MX - 300, MY + 70); g.lineTo(MX - 300 + 450 * e, MY + 70 - 80 * e); g.lineTo(MX - 330 + 460 * e, MY - 60 - 80 * e); g.closePath(); g.clip('evenodd'); }
  g.fillStyle = 'rgba(206,222,238,0.92)'; g.fillRect(MX - 450, MY - 320, 900, 640);
  seed = 21; for (let i = 0; i < 420; i++) { const x = MX - 420 + rn() * 840, y = MY - 280 + rn() * 560; const L = 8 + rn() * 40, an = rn() * TAU; g.strokeStyle = `rgba(255,255,255,${0.25 + rn() * 0.6})`; g.lineWidth = 1 + rn() * 2.4; g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(an) * L, y + Math.sin(an) * L); g.lineTo(x + Math.cos(an + 0.7) * L * 0.6, y + Math.sin(an + 0.7) * L * 0.6); g.stroke(); }
  // fougères de givre
  seed = 5; for (let k = 0; k < 9; k++) { let x = MX - 380 + rn() * 760, y = MY - 240 + rn() * 480, an = rn() * TAU; g.strokeStyle = 'rgba(255,255,255,0.7)'; g.lineWidth = 2; for (let s = 0; s < 6; s++) { const nx = x + Math.cos(an) * 26, ny = y + Math.sin(an) * 26; g.beginPath(); g.moveTo(x, y); g.lineTo(nx, ny); g.moveTo(nx, ny); g.lineTo(nx + Math.cos(an + 1) * 14, ny + Math.sin(an + 1) * 14); g.moveTo(nx, ny); g.lineTo(nx + Math.cos(an - 1) * 14, ny + Math.sin(an - 1) * 14); g.stroke(); x = nx; y = ny; an += (rn() - 0.5) * 0.6; } }
  g.restore();
  // bord du trou : givre qui fond en eau (liseré humide + gouttes)
  if (melt > 0.02) {
    g.strokeStyle = 'rgba(190,215,240,0.55)'; g.lineWidth = 16; g.beginPath(); g.ellipse(MX, MY + 10, holeA + 4, holeB + 4, -0.05, 0, TAU); g.stroke();
    seed = 9; for (let i = 0; i < 26; i++) { const an = rn() * TAU, r = 0.86 + rn() * 0.1; const x = MX + Math.cos(an) * holeA * r, y = MY + 10 + Math.sin(an) * holeB * r; ell(x, y, 5 + rn() * 6, 7 + rn() * 8, 0, 'rgba(225,240,255,0.75)'); ell(x - 2, y - 3, 2, 2, 0, 'rgba(255,255,255,0.95)'); }
    // filets d'eau qui coulent
    seed = 13; for (let i = 0; i < 6; i++) { const x = MX - holeA * 0.7 + rn() * holeA * 1.4; const y0 = MY + 10 + holeB * 0.9; g.strokeStyle = 'rgba(200,225,250,0.55)'; g.lineWidth = 5; g.beginPath(); g.moveTo(x, y0); g.quadraticCurveTo(x + 6, y0 + 40, x + 2, y0 + 60 + rn() * 50); g.stroke(); }
  }
  g.restore();
  if (streak > 0.01) { seed = 41; for (let i = 0; i < 40; i++) { const u = rn() * streak; const top = rn() < 0.5; const x = MX - 330 + u * 470 + (top ? 0 : 20), y = top ? MY - 60 + u * (-80) : MY + 70 + u * (-80); ell(x + (rn() - 0.5) * 12, y + (rn() - 0.5) * 12, 4 + rn() * 7, 3 + rn() * 5, rn() * 3, 'rgba(235,244,255,0.9)'); } }
  // liseré du verre
  mirrorPath(0); g.strokeStyle = '#0B121B'; g.lineWidth = 10; g.stroke();
  // neige posée sur la coque
  g.fillStyle = '#EEF3FA'; g.beginPath(); g.moveTo(MX - 400, MY - 175); g.bezierCurveTo(MX - 300, MY - 300, MX + 150, MY - 315, MX + 400, MY - 222); g.bezierCurveTo(MX + 250, MY - 270, MX - 200, MY - 268, MX - 400, MY - 175); g.fill();
}


// son visage, vu dans la bande grattée du miroir : bonnet, yeux plissés par le froid, écharpe
function reflectFace(x, y, surprised) {
  g.save(); g.translate(x, y); g.scale(1.25, 1.25);
  g.fillStyle = '#2C1E19'; g.beginPath(); g.ellipse(0, 40, 120, 140, 0, 0, TAU); g.fill();
  g.fillStyle = rad(-10, 0, 10, 110, [[0, '#E2B391'], [0.7, '#C99877'], [1, '#9E7258']]);
  g.beginPath(); g.ellipse(0, 10, 82, 100, 0, 0, TAU); g.fill();
  ell(-36, 46, 22, 13, 0, 'rgba(230,110,100,0.45)'); ell(36, 46, 22, 13, 0, 'rgba(230,110,100,0.45)');
  g.strokeStyle = '#2A1B14'; g.lineWidth = 6; g.lineCap = 'round';
  if (surprised) {
    ell(-30, 0, 13, 15, 0, '#F2EDE6'); ell(30, 0, 13, 15, 0, '#F2EDE6'); ell(-30, 2, 7, 8, 0, '#3B2618'); ell(30, 2, 7, 8, 0, '#3B2618');
    g.lineWidth = 5; g.beginPath(); g.moveTo(-50, -34); g.quadraticCurveTo(-30, -46, -12, -36); g.moveTo(12, -36); g.quadraticCurveTo(30, -46, 50, -34); g.stroke();
    ell(0, 62, 14, 18, 0, '#5A2A22');
  } else {
  g.beginPath(); g.moveTo(-50, -2); g.quadraticCurveTo(-30, 8, -12, 0); g.moveTo(12, 0); g.quadraticCurveTo(30, 8, 50, -2); g.stroke();
  g.lineWidth = 5; g.beginPath(); g.moveTo(-52, -26); g.lineTo(-14, -18); g.moveTo(14, -18); g.lineTo(52, -26); g.stroke();
  g.lineWidth = 5; g.beginPath(); g.moveTo(-22, 62); g.quadraticCurveTo(0, 54, 22, 62); g.stroke(); }
  g.fillStyle = '#B8352B'; g.beginPath(); g.moveTo(-96, -20); g.bezierCurveTo(-100, -140, 100, -140, 96, -20); g.closePath(); g.fill();
  rr(-104, -40, 208, 40, 18, '#8E241D'); ell(0, -130, 26, 24, 0, '#EDE6DA');
  g.fillStyle = '#4A5B70'; g.beginPath(); g.moveTo(-110, 90); g.quadraticCurveTo(0, 130, 110, 90); g.lineTo(120, 170); g.lineTo(-120, 170); g.fill();
  g.restore();
}

// ---------- la main gantée qui gratte avec une carte ----------
function cardHand(x, y, rot, scraping) {
  g.save(); g.translate(x, y); g.rotate(rot);
  // copeaux de givre arrachés sous la carte
  if (scraping) { seed = 31; for (let i = 0; i < 22; i++) { const px = -150 + rn() * 300, py = 30 + rn() * 130; ell(px, py, 3 + rn() * 7, 2 + rn() * 5, rn() * 3, `rgba(240,248,255,${0.5 + rn() * 0.5})`); } }
  // la carte : bleue, puce dorée, pliée par l'effort
  g.save(); g.rotate(-0.05);
  g.fillStyle = lin(-170, -100, 170, 10, [[0, '#2E6FD8'], [1, '#1B4BA8']]);
  g.beginPath(); g.moveTo(-170, -100); g.lineTo(170, -110); g.quadraticCurveTo(178, -40, 172, 10); g.lineTo(-168, 20); g.quadraticCurveTo(-176, -40, -170, -100); g.fill();
  rr(-130, -70, 54, 42, 8, '#E2C063'); g.strokeStyle = '#A88A2E'; g.lineWidth = 2; g.strokeRect(-122, -62, 38, 26);
  g.fillStyle = 'rgba(255,255,255,0.75)'; g.font = '600 24px Inter, Arial'; g.fillText('•••• 4821', -40, -10);
  g.strokeStyle = 'rgba(255,255,255,0.25)'; g.lineWidth = 3; g.beginPath(); g.moveTo(-160, -95); g.lineTo(160, -104); g.stroke();
  g.restore();
  // moufle grise tricotée : le corps enveloppe le bord de la carte, le pouce dessus
  const M1 = '#5B6372', M2 = '#3C434F', M3 = '#7D8696';
  g.fillStyle = lin(-40, -340, 160, -40, [[0, M3], [0.5, M1], [1, M2]]);
  g.beginPath(); g.moveTo(-60, -40); g.bezierCurveTo(-150, -60, -170, -230, -80, -300); g.bezierCurveTo(0, -350, 120, -330, 150, -250); g.lineTo(170, -120); g.bezierCurveTo(175, -70, 120, -30, 60, -30); g.closePath(); g.fill();
  g.fillStyle = lin(120, -200, 220, -20, [[0, M3], [1, M2]]); g.beginPath(); g.ellipse(160, -70, 46, 78, -0.6, 0, TAU); g.fill();
  g.strokeStyle = 'rgba(0,0,0,0.35)'; g.lineWidth = 4; g.beginPath(); g.moveTo(122, -150); g.quadraticCurveTo(140, -100, 120, -50); g.stroke();
  // tricot : torsades et motif de flocons blancs
  g.strokeStyle = 'rgba(255,255,255,0.12)'; g.lineWidth = 4; for (let i = 0; i < 7; i++) { g.beginPath(); g.moveTo(-110 + i * 36, -300); g.quadraticCurveTo(-100 + i * 36, -170, -110 + i * 34, -50); g.stroke(); }
  [[-60, -200], [20, -230], [80, -170], [-10, -130]].forEach(([fx, fy]) => { g.strokeStyle = 'rgba(240,244,250,0.75)'; g.lineWidth = 4; for (let k = 0; k < 3; k++) { const an = k * Math.PI / 3; g.beginPath(); g.moveTo(fx - Math.cos(an) * 14, fy - Math.sin(an) * 14); g.lineTo(fx + Math.cos(an) * 14, fy + Math.sin(an) * 14); g.stroke(); } });
  // poignet côtelé et manche de manteau rouge
  rr(-120, -380, 260, 90, 30, '#4A515E'); g.strokeStyle = 'rgba(0,0,0,0.3)'; g.lineWidth = 4; for (let i = 0; i < 9; i++) { g.beginPath(); g.moveTo(-100 + i * 28, -376); g.lineTo(-100 + i * 28, -296); g.stroke(); }
  g.fillStyle = lin(0, -900, 200, -380, [[0, '#B8352B'], [1, '#7A1E18']]); poly([[-130, -370], [150, -370], [260, -900], [-60, -930]], g.fillStyle);
  g.strokeStyle = 'rgba(0,0,0,0.25)'; g.lineWidth = 6; g.beginPath(); g.moveTo(20, -420); g.quadraticCurveTo(80, -600, 70, -820); g.stroke();
  g.restore();
}
function steam() { g.save(); g.filter = 'blur(10px)'; seed = 51; for (let i = 0; i < 7; i++) { const x = MX - 220 + i * 70 + rn() * 30; g.strokeStyle = 'rgba(235,242,255,0.35)'; g.lineWidth = 18; g.beginPath(); g.moveTo(x, MY - 120); g.bezierCurveTo(x - 40, MY - 260, x + 40, MY - 340, x - 10, MY - 480); g.stroke(); } g.restore(); }
function breath(x, y, a) { g.save(); g.filter = 'blur(18px)'; [[0, 0, 110], [90, -30, 90], [170, -60, 70]].forEach(([dx, dy, r]) => ell(x + dx, y + dy, r, r * 0.7, 0, `rgba(230,238,250,${a})`)); g.restore(); }

// ---------- le tableau de bord : panneau de climatisation la nuit ----------
function dash(pressed, o = {}) {
  const fin = o.finger === undefined ? 1 : o.finger;
  g.fillStyle = lin(0, 0, 0, 1920, [[0, '#0B1018'], [1, '#05080C']]); g.fillRect(-400, -400, 1880, 2720);
  // pare-brise givré en haut, lumière bleutée de la rue
  g.fillStyle = lin(0, 0, 0, 520, [[0, '#2A3B52'], [1, '#18222F']]); g.fillRect(0, 0, 1080, 520);
  frostPatch([[0, 0], [1080, 0], [1080, 520], [0, 520]], 0.55, 17);
  glow(300, 160, 300, 'rgba(255,196,120,0.25)');
  // planche de bord
  g.fillStyle = lin(0, 470, 0, 760, [[0, '#262C35'], [1, '#14181E']]); g.beginPath(); g.moveTo(0, 520); g.bezierCurveTo(300, 470, 780, 470, 1080, 520); g.lineTo(1480, 2400); g.lineTo(-400, 2400); g.fill();
  // aérateurs
  [[150, 640], [930, 640]].forEach(([x, y]) => { rr(x - 110, y - 50, 220, 100, 26, '#0D1015'); for (let i = 0; i < 5; i++) rr(x - 96, y - 38 + i * 18, 192, 6, 3, '#2B313A'); });
  // façade de climatisation : deux molettes, une rangée de boutons
  rr(120, 760, 840, 640, 40, '#1A1F27'); rr(130, 770, 820, 620, 34, lin(0, 770, 0, 1390, [[0, '#232A33'], [1, '#161A20']]));
  [[290, 960, '#3A8CFF', '#FF5A3A'], [790, 960, null, null]].forEach(([x, y, c1, c2], k) => {
    ell(x, y, 130, 130, 0, '#0E1116'); ell(x, y, 112, 112, 0, lin(x, y - 112, x, y + 112, [[0, '#4A525D'], [1, '#22272E']]));
    for (let i = 0; i < 24; i++) { const an = i / 24 * TAU; g.strokeStyle = '#2A3038'; g.lineWidth = 4; g.beginPath(); g.moveTo(x + Math.cos(an) * 100, y + Math.sin(an) * 100); g.lineTo(x + Math.cos(an) * 112, y + Math.sin(an) * 112); g.stroke(); }
    ell(x, y, 66, 66, 0, '#1A1E24');
    if (k === 0) { g.lineWidth = 10; g.lineCap = 'round'; g.strokeStyle = c1; g.beginPath(); g.arc(x, y, 145, Math.PI * 0.8, Math.PI * 1.3); g.stroke(); g.strokeStyle = c2; g.beginPath(); g.arc(x, y, 145, Math.PI * 1.7, Math.PI * 2.2); g.stroke(); }
    else { for (let i = 0; i < 5; i++) { const an = Math.PI * (0.8 + i * 0.35); ell(x + Math.cos(an) * 148, y + Math.sin(an) * 148, 7 + i * 2, 7 + i * 2, 0, '#8D96A3'); } }
    rr(x - 8, y - 60, 16, 40, 8, '#EDEFF2');
  });
  // commande des rétroviseurs au centre : pavé 4 flèches + bascule L/R, icône de rétro (le piège du 3-2-1)
  { const x = 540, y = 960; ell(x, y, 78, 78, 0, '#0E1116'); ell(x, y, 68, 68, 0, lin(x, y - 68, x, y + 68, [[0, '#454D58'], [1, '#262B33']]));
    g.fillStyle = '#C9D0DA'; [[0, -46], [46, 0], [0, 46], [-46, 0]].forEach(([dx, dy]) => { g.save(); g.translate(x + dx, y + dy); g.rotate(Math.atan2(dy, dx) + Math.PI / 2); poly([[0, -12], [11, 6], [-11, 6]], '#C9D0DA'); g.restore(); });
    g.save(); g.translate(x, y); g.strokeStyle = '#C9D0DA'; g.lineWidth = 4; g.beginPath(); g.moveTo(-20, -10); g.quadraticCurveTo(0, -20, 22, -12); g.lineTo(20, 12); g.quadraticCurveTo(0, 18, -18, 10); g.closePath(); g.stroke(); g.restore();
    rr(x - 50, y + 92, 100, 40, 20, '#0E1116'); rr(x - 44, y + 96, 44, 32, 16, '#3B434E'); g.font = '800 22px Inter, Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#C9D0DA'; g.fillText('L', x - 22, y + 112); g.fillText('R', x + 24, y + 112);
    if (o.cross > 0.01) { g.save(); g.globalAlpha = o.cross; g.strokeStyle = 'rgba(244,241,234,0.9)'; g.lineWidth = 14; g.lineCap = 'round'; g.beginPath(); g.moveTo(x - 70, y - 70); g.lineTo(x + 70, y + 70); g.moveTo(x + 70, y - 70); g.lineTo(x - 70, y + 70); g.stroke(); g.restore(); } }
  // rangée de boutons : A/C, recyclage, pare-brise avant, LUNETTE ARRIÈRE (la nôtre), auto
  const btns = ['ac', 'recirc', 'front', 'rear', 'auto'];
  btns.forEach((b, i) => {
    const x = 210 + i * 165, y = 1230, on = b === 'rear' && pressed;
    const dy = on ? 6 : 0;
    rr(x - 70, y - 64 + dy, 140, 128, 22, '#0C0F13');
    rr(x - 64, y - 60 + dy, 128, 118, 18, lin(0, y - 60, 0, y + 60, [[0, '#3B434E'], [1, '#262C34']]));
    // voyant au-dessus de l'icône
    rr(x - 22, y - 46 + dy, 44, 9, 4, on ? '#FF9A2E' : '#3A3F46'); if (on) { glow(x, y - 42 + dy, 120, 'rgba(255,150,40,0.85)'); glow(x, y - 42 + dy, 40, 'rgba(255,220,170,1)'); }
    g.save(); g.translate(x, y + 14 + dy); g.strokeStyle = on ? '#FFE2B8' : '#C9D0DA'; g.fillStyle = g.strokeStyle; g.lineWidth = 5; g.lineCap = 'round'; g.lineJoin = 'round';
    if (b === 'ac') { g.font = '800 40px Inter, Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('A/C', 0, 0); }
    if (b === 'auto') { g.font = '800 34px Inter, Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('AUTO', 0, 0); }
    if (b === 'recirc') { g.beginPath(); g.moveTo(-36, 20); g.quadraticCurveTo(-46, -26, 0, -26); g.quadraticCurveTo(40, -26, 34, 6); g.stroke(); poly([[24, 0], [44, 0], [34, 16]], g.fillStyle); g.beginPath(); g.moveTo(-44, 22); g.lineTo(44, 22); g.stroke(); }
    if (b === 'front') { g.beginPath(); g.moveTo(-40, 22); g.quadraticCurveTo(0, -36, 40, 22); g.closePath(); g.stroke(); for (let k = -1; k <= 1; k++) { g.beginPath(); g.moveTo(k * 14, 14); g.quadraticCurveTo(k * 14 + 8, 2, k * 14, -10); g.quadraticCurveTo(k * 14 - 8, -20, k * 14, -30); g.stroke(); } }
    if (b === 'rear') { g.strokeRect(-40, -24, 80, 48); for (let k = -1; k <= 1; k++) { g.beginPath(); g.moveTo(k * 16, 16); g.quadraticCurveTo(k * 16 + 8, 6, k * 16, -4); g.quadraticCurveTo(k * 16 - 8, -14, k * 16, -30); g.stroke(); } }
    g.restore();
  });
  // doigt (gant noir) qui appuie sur le bouton lunette arrière, venant du bas à droite
  const fx = 210 + 3 * 165, fy = 1250;
  if (fin < 0.01) return;
  g.save(); g.translate(fx + 10 + (1 - fin) * 260, fy + (pressed ? 10 : -30) + (1 - fin) * 700); g.rotate(-0.42);
  // index ganté tendu (gant noir), large, bout arrondi, pli de phalange ; poing replié derrière
  g.fillStyle = lin(-40, 0, 60, 260, [[0, '#4A5059'], [1, '#22262C']]);
  g.beginPath(); g.moveTo(-44, 10); g.bezierCurveTo(-46, -36, 46, -36, 44, 10); g.lineTo(52, 230); g.lineTo(-56, 236); g.closePath(); g.fill();
  g.strokeStyle = 'rgba(0,0,0,0.45)'; g.lineWidth = 4; g.beginPath(); g.moveTo(-36, 90); g.quadraticCurveTo(0, 100, 38, 88); g.moveTo(-40, 170); g.quadraticCurveTo(0, 182, 44, 168); g.stroke();
  g.fillStyle = 'rgba(255,255,255,0.10)'; g.beginPath(); g.ellipse(-14, 20, 10, 40, 0, 0, TAU); g.fill();
  g.fillStyle = lin(-140, 200, 200, 520, [[0, '#3A3F47'], [1, '#17191D']]);
  g.beginPath(); g.moveTo(-70, 210); g.bezierCurveTo(-170, 240, -190, 420, -110, 520); g.lineTo(190, 520); g.bezierCurveTo(230, 400, 170, 230, 60, 210); g.closePath(); g.fill();
  [[-90, 300], [-80, 370], [-60, 440]].forEach(([x, y]) => { g.strokeStyle = 'rgba(0,0,0,0.5)'; g.lineWidth = 4; g.beginPath(); g.arc(x + 40, y, 50, 2.4, 3.9); g.stroke(); });
  g.fillStyle = lin(0, 500, 0, 900, [[0, '#B8352B'], [1, '#6E1A15']]); poly([[-130, 500], [210, 500], [290, 900], [-170, 920]], g.fillStyle);
  g.restore();
}

