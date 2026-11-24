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

// ================= décor : la ville la nuit à travers le pare-brise =================
function outside() {
  g.fillStyle = lin(0, 0, 0, 900, [[0, '#060a14'], [0.55, '#0d1526'], [1, '#1a2133']]); g.fillRect(0, 0, 1080, 1000);
  // immeubles lointains : silhouettes, fenêtres éteintes et allumées
  for (let i = 0; i < 16; i++) { const x = -40 + i * 72 + rnd(i) * 30, w = 60 + rnd(i + 3) * 50, h = 120 + rnd(i + 7) * 260, y = 640 - h;
    g.fillStyle = `rgba(${14 + rnd(i) * 8},${19 + rnd(i) * 8},${32 + rnd(i) * 10},1)`; g.fillRect(x, y, w, h + 200);
    for (let k = 0; k < 40; k++) if (rnd(i * 50 + k) > 0.72) { g.fillStyle = `rgba(255,${190 + rnd(k) * 50},${120 + rnd(k + 1) * 60},${0.25 + rnd(i + k) * 0.35})`;
      g.fillRect(x + 6 + (k % 4) * (w - 12) / 4, y + 10 + Math.floor(k / 4) * 22, 7, 9); } }
  // route mouillée et reflets
  g.fillStyle = lin(0, 640, 0, 980, [[0, '#121826'], [1, '#07090f']]); g.fillRect(0, 640, 1080, 360);
  // feux de la voiture de devant, tout près (elle a freiné) + reflets sur l'asphalte
  const car = (cx, cy, s) => {   // berline vue de l'arrière, feux stop allumés, reflets sur la route mouillée
    const X = v => cx + v * s, Y = v => cy + v * s;
    for (const sx of [-1, 1]) { g.fillStyle = lin(0, Y(60), 0, Y(330), [[0, 'rgba(255,40,30,0.32)'], [1, 'rgba(255,40,30,0)']]); g.fillRect(X(sx * 150 - 24), Y(60), 48 * s, 270 * s); }
    g.fillStyle = 'rgba(0,0,0,0.6)'; g.beginPath(); g.ellipse(X(0), Y(62), 230 * s, 22 * s, 0, 0, TAU); g.fill();
    // carrosserie
    g.fillStyle = lin(0, Y(-150), 0, Y(60), [[0, '#1b1f27'], [0.45, '#2a2f3a'], [0.5, '#14171d'], [1, '#0a0b0f']]);
    smooth([[X(-215), Y(40)], [X(-222), Y(-30)], [X(-200), Y(-62)], [X(-150), Y(-80)], [X(-120), Y(-150)], [X(120), Y(-150)], [X(150), Y(-80)], [X(200), Y(-62)], [X(222), Y(-30)], [X(215), Y(40)], [X(0), Y(48)]]); g.fill();
    // lunette arrière
    g.fillStyle = lin(0, Y(-145), 0, Y(-86), [[0, '#2b3a55'], [1, '#0d121c']]); smooth([[X(-108), Y(-142)], [X(108), Y(-142)], [X(138), Y(-88)], [X(-138), Y(-88)]]); g.fill();
    g.strokeStyle = 'rgba(190,210,240,0.25)'; g.lineWidth = 2 * s; g.beginPath(); g.moveTo(X(-150), Y(-80)); g.lineTo(X(150), Y(-80)); g.stroke();
    // feux arrière : barres qui s'enroulent sur les ailes, troisième feu en haut
    for (const sx of [-1, 1]) { g.fillStyle = '#ff2b20'; smooth([[X(sx * 205), Y(-52)], [X(sx * 120), Y(-60)], [X(sx * 118), Y(-34)], [X(sx * 210), Y(-26)]]); g.fill();
      glow(X(sx * 165), Y(-44), 170 * s, 'rgba(255,40,30,0.45)'); glow(X(sx * 165), Y(-44), 45 * s, 'rgba(255,190,170,0.8)'); }
    g.fillStyle = '#ff2b20'; g.fillRect(X(-40), Y(-150), 80 * s, 6 * s); glow(X(0), Y(-147), 80 * s, 'rgba(255,40,30,0.35)');
    // plaque éclairée, pare-chocs
    g.fillStyle = '#c9ccd2'; g.fillRect(X(-48), Y(-6), 96 * s, 26 * s); glow(X(0), Y(6), 60 * s, 'rgba(255,240,220,0.15)');
    g.strokeStyle = 'rgba(160,180,215,0.2)'; g.lineWidth = 2 * s; g.beginPath(); g.moveTo(X(-212), Y(26)); g.lineTo(X(212), Y(26)); g.stroke();
  };
  { const CZ = window.CARZ || 1; car(720 - 120 * (CZ - 1), 700 + 90 * (CZ - 1), 1.15 * CZ); }   // CARZ > 1 : la voiture de devant se rapproche (film v4)
  // bokeh : lampadaires et feux flous
  for (let i = 0; i < 22; i++) { const x = rnd(i + 90) * 1080, y = 380 + rnd(i + 40) * 330, r = 14 + rnd(i + 5) * 34, warm = rnd(i + 12) > 0.35;
    glow(x, y, r * 2.2, warm ? `rgba(255,170,80,${0.10 + rnd(i) * 0.12})` : `rgba(150,190,255,${0.08 + rnd(i) * 0.1})`);
  }
}

// ================= habitacle : pare-brise, montants, rétroviseur, tableau de bord =================
function cabin() {
  // cadre du pare-brise : pavillon en haut, montants A obliques
  g.fillStyle = lin(0, 0, 0, 260, [[0, '#0a0c11'], [1, '#171b24']]);
  g.beginPath(); g.moveTo(0, 0); g.lineTo(1080, 0); g.lineTo(1080, 250); g.quadraticCurveTo(540, 175, 0, 250); g.closePath(); g.fill();
  g.strokeStyle = 'rgba(120,140,175,0.22)'; g.lineWidth = 3; g.beginPath(); g.moveTo(0, 250); g.quadraticCurveTo(540, 175, 1080, 250); g.stroke();
  for (const sd of [-1, 1]) { const x0 = sd < 0 ? 0 : 1080;
    g.fillStyle = lin(x0, 0, x0 - sd * 260, 0, [[0, '#06080c'], [0.8, '#151a23'], [1, '#232a36']]);
    g.beginPath(); g.moveTo(x0, 220); g.lineTo(x0 + sd * -0, 1100); g.lineTo(x0 - sd * 120, 1100); g.quadraticCurveTo(x0 - sd * 210, 600, x0 - sd * 175, 230); g.closePath(); g.fill();
    g.strokeStyle = 'rgba(160,185,225,0.28)'; g.lineWidth = 3; g.beginPath(); g.moveTo(x0 - sd * 175, 232); g.quadraticCurveTo(x0 - sd * 210, 600, x0 - sd * 120, 1100); g.stroke(); }
  // rétroviseur intérieur
  g.fillStyle = '#0b0d12'; g.fillRect(526, 190, 28, 70);
  g.fillStyle = lin(0, 250, 0, 340, [[0, '#1d222c'], [1, '#0c0f15']]); g.beginPath(); g.roundRect(360, 250, 360, 96, 30); g.fill();
  g.fillStyle = lin(0, 262, 0, 334, [[0, '#2a3446'], [1, '#121824']]); g.beginPath(); g.roundRect(374, 262, 332, 72, 22); g.fill();
  glow(450, 300, 60, 'rgba(255,170,90,0.18)'); glow(640, 296, 40, 'rgba(160,190,255,0.14)');
  g.strokeStyle = 'rgba(200,215,240,0.25)'; g.lineWidth = 2; g.beginPath(); g.roundRect(374, 262, 332, 72, 22); g.stroke();
  // reflet sur le pare-brise : une diagonale très douce
  g.save(); g.globalCompositeOperation = 'lighter'; g.fillStyle = lin(200, 300, 520, 700, [[0, 'rgba(120,150,200,0)'], [0.5, 'rgba(120,150,200,0.05)'], [1, 'rgba(120,150,200,0)']]);
  poly([[180, 260], [330, 260], [700, 980], [550, 980]]); g.fill(); g.restore();
  // planche de bord : masse sombre en haut, arête éclairée, grain
  g.fillStyle = lin(0, 900, 0, 1920, [[0, '#191e28'], [0.08, '#11151d'], [1, '#05070a']]);
  g.beginPath(); g.moveTo(0, 1010); g.bezierCurveTo(260, 930, 820, 930, 1080, 1010); g.lineTo(1080, 1920); g.lineTo(0, 1920); g.closePath(); g.fill();
  g.strokeStyle = 'rgba(170,190,225,0.30)'; g.lineWidth = 3; g.beginPath(); g.moveTo(0, 1010); g.bezierCurveTo(260, 930, 820, 930, 1080, 1010); g.stroke();
  for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(255,255,255,${rnd(i) * 0.025})`; g.fillRect(rnd(i + 1) * 1080, 960 + rnd(i + 2) * 960, 2, 2); }
  // aérateurs aux deux bouts
  for (const x of [70, 1010]) { g.fillStyle = '#07090d'; g.beginPath(); g.roundRect(x - 60, 1060, 120, 70, 18); g.fill();
    g.strokeStyle = 'rgba(150,170,205,0.25)'; g.lineWidth = 2; for (let k = 0; k < 4; k++) { g.beginPath(); g.moveTo(x - 48, 1074 + k * 15); g.lineTo(x + 48, 1074 + k * 15); g.stroke(); } }
}

// ================= combiné d'instruments (derrière le volant) =================
function cluster() {
  g.fillStyle = '#06080c'; g.beginPath(); g.roundRect(250, 1040, 580, 250, 110); g.fill();
  for (const [cx, v] of [[400, 0.62], [680, 0.35]]) { const cy = 1170, r = 100;
    g.fillStyle = rad(cx, cy, 10, r, [[0, '#121a28'], [1, '#070a10']]); g.beginPath(); g.arc(cx, cy, r, 0, TAU); g.fill();
    for (let k = 0; k <= 12; k++) { const a = Math.PI * 0.75 + k / 12 * Math.PI * 1.5, r0 = k % 3 ? 82 : 74;
      g.strokeStyle = `rgba(210,225,250,${k % 3 ? 0.5 : 0.85})`; g.lineWidth = k % 3 ? 2 : 4; g.beginPath(); g.moveTo(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0); g.lineTo(cx + Math.cos(a) * 92, cy + Math.sin(a) * 92); g.stroke(); }
    const a = Math.PI * 0.75 + v * Math.PI * 1.5; g.strokeStyle = '#FF6B1A'; g.lineWidth = 5; g.lineCap = 'round';
    g.beginPath(); g.moveTo(cx - Math.cos(a) * 14, cy - Math.sin(a) * 14); g.lineTo(cx + Math.cos(a) * 80, cy + Math.sin(a) * 80); g.stroke(); glow(cx + Math.cos(a) * 60, cy + Math.sin(a) * 60, 40, 'rgba(255,107,26,0.25)');
    g.fillStyle = '#1a2230'; g.beginPath(); g.arc(cx, cy, 12, 0, TAU); g.fill();
    g.strokeStyle = 'rgba(160,185,225,0.35)'; g.lineWidth = 2; g.beginPath(); g.arc(cx, cy, r, 0, TAU); g.stroke(); }
}

// ================= volant : jante épaisse, branches, éclairée par le sac =================
const WC = [540, 1330], RX = 430, RY = 380, RW = 58;
function wheel(front) {
  // jante en tore : on la dessine en anneau elliptique avec un dégradé radial (dessus clair, dessous sombre)
  const ring = (rx, ry) => { g.beginPath(); g.ellipse(WC[0], WC[1], rx, ry, 0, 0, TAU); };
  g.save();
  if (!front) {
    // branches et moyeu (derrière le sac)
    g.fillStyle = '#0d1016';
    for (const a of [Math.PI, 0, Math.PI / 2]) { g.save(); g.translate(WC[0], WC[1]); g.rotate(a); g.beginPath(); g.moveTo(80, -46); g.lineTo(RX - 20, -30); g.lineTo(RX - 20, 30); g.lineTo(80, 60); g.closePath(); g.fill(); g.restore(); }
    g.restore(); return;
  }
  g.beginPath(); g.ellipse(WC[0], WC[1], RX + RW / 2, RY + RW / 2, 0, 0, TAU); g.ellipse(WC[0], WC[1], RX - RW / 2, RY - RW / 2, 0, 0, TAU, true);
  g.fillStyle = '#14171d'; g.fill('evenodd');
  g.clip('evenodd');
  // modelé : lumière blanche du sac sur la face intérieure, lumière froide du dessus, ombre dessous
  g.fillStyle = rad(WC[0], WC[1] - 60, RX - RW, RX + RW, [[0, 'rgba(225,230,240,0.55)'], [0.35, 'rgba(120,130,150,0.18)'], [0.6, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,0.6)']]);
  g.fillRect(0, 800, 1080, 1100);
  g.fillStyle = lin(0, WC[1] - RY, 0, WC[1] + RY, [[0, 'rgba(160,180,215,0.28)'], [0.5, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,0.5)']]); g.fillRect(0, 800, 1080, 1100);
  // grain du cuir et couture
  for (let i = 0; i < 1400; i++) { const a = rnd(i) * TAU, rr = (rnd(i + 9) - 0.5) * RW; g.fillStyle = `rgba(255,255,255,${0.02 + rnd(i + 4) * 0.03})`;
    g.fillRect(WC[0] + Math.cos(a) * (RX + rr), WC[1] + Math.sin(a) * (RY + rr), 2, 2); }
  g.setLineDash([7, 9]); g.strokeStyle = 'rgba(200,205,215,0.25)'; g.lineWidth = 2; ring(RX - RW * 0.28, RY - RW * 0.28); g.stroke(); g.setLineDash([]);
  g.restore();
  // liseré de lumière sur l'arête haute
  g.strokeStyle = 'rgba(200,215,240,0.35)'; g.lineWidth = 3; g.beginPath(); g.ellipse(WC[0], WC[1], RX + RW / 2 - 3, RY + RW / 2 - 3, 0, Math.PI * 1.1, Math.PI * 1.9); g.stroke();
}

// ================= l'airbag plein : tissu, coutures, plis, poudre =================
function airbag() {
  const cx = 560, cy = 1170, rx = 330, ry = 300;
  // ombre portée sur le volant
  g.fillStyle = 'rgba(0,0,0,0.45)'; g.beginPath(); g.ellipse(cx + 20, cy + 70, rx * 1.02, ry * 0.95, 0, 0, TAU); g.filter = 'blur(30px)'; g.fill(); g.filter = 'none';
  // forme : pas tout à fait ronde, gonflée vers le haut gauche (vers le bras)
  const pts = []; for (let i = 0; i < 18; i++) { const a = i / 18 * TAU, w = 1 + 0.025 * Math.sin(a * 3 + 1) + 0.015 * Math.sin(a * 5);
    pts.push([cx + Math.cos(a) * rx * w, cy + Math.sin(a) * ry * w]); }
  g.save(); smooth(pts); g.fillStyle = rad(cx - 90, cy - 110, 20, rx * 1.15, [[0, '#f6f7fa'], [0.45, '#dfe2e8'], [0.8, '#a9afbb'], [1, '#6c7381']]); g.fill();
  g.clip();
  // plis : arcs doux qui rayonnent depuis la couture centrale, ombre + lumière côte à côte
  const NF = window.BAG_PLIS || 7;   // film v4 : plis plus nombreux et plus marqués (le tissu se lit sur une image fixe)
  for (let i = 0; i < NF; i++) { const a = i / NF * TAU + rnd(i) * 0.5, r0 = 150 + rnd(i + 2) * 30, r1 = 220 + rnd(i + 5) * 90, bend = (rnd(i + 8) - 0.5) * 0.5;
    const p0 = [cx + Math.cos(a) * r0, cy + Math.sin(a) * r0 * 0.9], p1 = [cx + Math.cos(a + bend) * r1, cy + Math.sin(a + bend) * r1 * 0.9], c = [cx + Math.cos(a + bend * 0.5) * (r0 + r1) / 2 * 1.05, cy + Math.sin(a + bend * 0.5) * (r0 + r1) / 2 * 0.95];
    g.lineCap = 'round';
    g.strokeStyle = `rgba(70,78,95,${window.BAG_PLIS ? 0.34 : 0.16})`; g.lineWidth = 26; g.filter = window.BAG_PLIS ? 'blur(6px)' : 'blur(12px)'; g.beginPath(); g.moveTo(p0[0], p0[1]); g.quadraticCurveTo(c[0], c[1], p1[0], p1[1]); g.stroke();
    g.strokeStyle = `rgba(255,255,255,${window.BAG_PLIS ? 0.42 : 0.22})`; g.lineWidth = 12; g.beginPath(); g.moveTo(p0[0] + 9, p0[1] - 7); g.quadraticCurveTo(c[0] + 9, c[1] - 7, p1[0] + 9, p1[1] - 7); g.stroke(); g.filter = 'none'; }
  // couture circulaire du panneau avant + pli de pliage
  g.setLineDash([5, 7]); g.strokeStyle = 'rgba(90,96,110,0.45)'; g.lineWidth = 2.5; g.beginPath(); g.ellipse(cx - 6, cy - 4, 150, 135, -0.1, 0, TAU); g.stroke(); g.setLineDash([]);
  g.strokeStyle = 'rgba(255,255,255,0.5)'; g.lineWidth = 2; g.beginPath(); g.ellipse(cx - 8, cy - 7, 150, 135, -0.1, Math.PI * 1.05, Math.PI * 1.7); g.stroke();
  // lumière de bord (contre-jour bleu de la ville) et assombrissement du bas
  g.fillStyle = lin(0, cy - ry, 0, cy + ry, [[0, 'rgba(0,0,0,0)'], [0.7, 'rgba(0,0,0,0)'], [1, 'rgba(10,14,22,0.45)']]); g.fillRect(cx - rx * 1.2, cy - ry * 1.2, rx * 2.4, ry * 2.4);
  g.restore();
  g.strokeStyle = 'rgba(190,210,245,0.5)'; g.lineWidth = 3; smooth(pts); g.save(); g.clip(); g.lineWidth = 8; g.strokeStyle = 'rgba(190,210,245,0.25)'; g.stroke(); g.restore();
  // poudre de talc : nuage qui s'échappe des évents, en suspension (ralenti)
  for (let i = 0; i < 60; i++) { const a = rnd(i + 200) * TAU, d = ry * (0.95 + rnd(i + 300) * 0.5), x = cx + Math.cos(a) * d * 1.1, y = cy + Math.sin(a) * d, r = 20 + rnd(i + 400) * 60;
    glow(x, y, r, `rgba(230,234,242,${0.04 + rnd(i) * 0.06})`, 'source-over'); }
  for (let i = 0; i < 160; i++) { const a = rnd(i + 500) * TAU, d = ry * (0.9 + rnd(i + 600) * 0.9);
    g.fillStyle = `rgba(240,242,248,${0.15 + rnd(i) * 0.4})`; g.beginPath(); g.arc(cx + Math.cos(a) * d * 1.1, cy + Math.sin(a) * d, 1 + rnd(i + 700) * 2.5, 0, TAU); g.fill(); }
}

// ================= la main gauche, dos tourné vers nous, doigts écartés par le choc =================
// repère local : poignet en (0, 0), doigts vers -y ; unités ≈ px à l'échelle 1 (main de 210 de long)
const NEON = window.STYLE === 'neon', INK = NEON ? 'rgba(150,220,255,1)' : 'rgba(80,38,26,0.45)';
const haloStroke = () => { if (!NEON) { g.stroke(); return; } g.save(); g.shadowColor = 'rgba(90,190,255,0.95)'; g.shadowBlur = 22; g.stroke(); g.shadowBlur = 8; g.stroke(); g.restore(); };
const SK = NEON ? { hi: '#1c3560', base: '#152a4c', mid: '#11233f', low: '#0a1730', deep: '#050c1a' } : { hi: '#efc9ae', base: '#c98f6e', mid: '#a86c50', low: '#6d4130', deep: '#3e2219' };
// chaîne de phalanges : renvoie le contour gauche/droit et les articulations
function fingerShape(x0, y0, ang, segs) {
  // segs : [[longueur, largeur au départ, flexion], ...] ; la largeur gonfle légèrement aux articulations
  const J = [[x0, y0]], Wd = [segs[0][1]]; let a = ang, x = x0, y = y0;
  for (const [L, w, fl] of segs) { a += fl; x += Math.sin(a) * L; y -= Math.cos(a) * L; J.push([x, y]); Wd.push(w); }
  const left = [], right = [], N = J.length;
  for (let i = 0; i < N; i++) { const p = J[i], q = J[Math.min(N - 1, i + 1)], o = J[Math.max(0, i - 1)], dx = q[0] - o[0], dy = q[1] - o[1], L = Math.hypot(dx, dy) || 1;
    const w = (i === N - 1 ? Wd[N - 2] * 0.86 : Wd[i]) / 2 * (i > 0 && i < N - 1 ? 1.07 : 1);
    left.push([p[0] - dy / L * w, p[1] + dx / L * w]); right.push([p[0] + dy / L * w, p[1] - dx / L * w]);
    if (i > 0 && i < N - 1) { // taille entre deux articulations : un peu plus fine
      const m = [(J[i][0] + q[0]) / 2, (J[i][1] + q[1]) / 2], mw = Wd[i] / 2 * 0.93, ex = q[0] - J[i][0], ey = q[1] - J[i][1], el = Math.hypot(ex, ey);
      left.push([m[0] - ey / el * mw, m[1] + ex / el * mw]); right.push([m[0] + ey / el * mw, m[1] - ex / el * mw]); }
  }
  const tip = J[N - 1], pre = J[N - 2], ta = Math.atan2(tip[1] - pre[1], tip[0] - pre[0]), tw = Wd[N - 2] * 0.86 / 2;
  // le dernier point gauche/droit est remplacé par un arrondi : demi-ellipse un peu allongée vers l'avant
  left.pop(); right.pop(); const cap = [];
  for (let k = 0; k <= 8; k++) { const a = ta - Math.PI / 2 + k / 8 * Math.PI; cap.push([tip[0] - Math.cos(ta) * tw * 0.6 + Math.cos(a) * tw * (1 + 0.25 * Math.sin(k / 8 * Math.PI)), tip[1] - Math.sin(ta) * tw * 0.6 + Math.sin(a) * tw * (1 + 0.25 * Math.sin(k / 8 * Math.PI))]); }
  return { J, Wd, outline: [...left, ...cap.reverse(), ...right.reverse()], ta };
}
function drawFinger(F, light, nail = !NEON) {
  const { J, Wd, outline, ta } = F, N = J.length;
  g.save(); g.shadowColor = 'rgba(40,16,8,0.45)'; g.shadowBlur = 10; g.shadowOffsetX = 3; g.shadowOffsetY = 5;
  smooth(outline); g.fillStyle = SK.mid; g.fill(); g.restore();
  g.save(); smooth(outline); g.clip();
  // modelé cylindrique : une lumière (côté droit, le sac blanc), une ombre propre, un reflet de bord froid
  const p = J[0], q = J[N - 1], ax = q[0] - p[0], ay = q[1] - p[1], L = Math.hypot(ax, ay), nx = -ay / L, ny = ax / L, w = Wd[0] * 0.55;
  const mid = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2], st = [[0, SK.low], [0.25, SK.mid], [0.6, SK.base], [0.85, SK.hi], [1, SK.base]];
  g.fillStyle = lin(mid[0] + nx * w * light, mid[1] + ny * w * light, mid[0] - nx * w * light, mid[1] - ny * w * light, st); g.fillRect(mid[0] - 300, mid[1] - 300, 600, 600);
  // articulations : un peu plus rosées, un pli unique très doux
  for (let i = 1; i < N - 1; i++) { const [x, y] = J[i], a = Math.atan2(J[i + 1][1] - J[i - 1][1], J[i + 1][0] - J[i - 1][0]);
    if (!NEON) glow(x, y, Wd[i] * 0.5, 'rgba(190,85,70,0.16)', 'source-over');
    g.save(); g.translate(x, y); g.rotate(a); g.strokeStyle = 'rgba(105,55,40,0.28)'; g.lineWidth = 1.8; g.lineCap = 'round';
    g.beginPath(); g.moveTo(-2, -Wd[i] * 0.18); g.quadraticCurveTo(2.5, 0, -2, Wd[i] * 0.18); g.stroke(); g.restore(); }
  if (nail) { // ongle : plaque bombée simple, bord clair, un reflet
    const tip = J[N - 1], pre = J[N - 2], nl = Math.hypot(tip[0] - pre[0], tip[1] - pre[1]) * 0.55, nw = Wd[N - 2] * 0.56;
    g.save(); g.translate(tip[0] - Math.cos(ta) * nl * 0.42, tip[1] - Math.sin(ta) * nl * 0.42); g.rotate(ta + Math.PI / 2);
    g.beginPath(); g.moveTo(-nw / 2, nl / 2); g.lineTo(-nw / 2, -nl * 0.2); g.bezierCurveTo(-nw / 2, -nl * 0.62, nw / 2, -nl * 0.62, nw / 2, -nl * 0.2); g.lineTo(nw / 2, nl / 2); g.quadraticCurveTo(0, nl / 2 + nw * 0.12, -nw / 2, nl / 2); g.closePath();
    g.fillStyle = lin(-nw / 2, 0, nw / 2, 0, [[0, '#b27b6c'], [0.55, '#e3b9a9'], [1, '#c08b7b']]); g.fill();
    g.strokeStyle = 'rgba(120,62,50,0.35)'; g.lineWidth = 1.4; g.stroke();
    g.fillStyle = 'rgba(255,248,244,0.5)'; g.beginPath(); g.ellipse(nw * 0.12, -nl * 0.02, nw * 0.08, nl * 0.26, 0, 0, TAU); g.fill();
    g.restore(); }
  g.restore();
  g.strokeStyle = INK; g.lineWidth = NEON ? 3.4 : 1.6; smooth(outline.slice(1, -1), false); haloStroke();
}
function handBack(x, y, ang, s, spread = 1, curl = 0, X = 1) {
  g.save(); g.translate(x, y); g.rotate(ang); g.scale(s, s);
  // proportions : poignet 120 de large, jointures 168 sur un arc, dos de main 175 de long, majeur 172 (≈ dos de main)
  const K = [[-58, -156], [-20, -174], [20, -177], [58, -166]];
  const FD = [[0, -0.30, [[66, 35, 0], [34, 31, 0.08], [26, 28, 0.06]]], [1, -0.10, [[84, 39, 0], [46, 35, 0.05], [32, 31, 0.05]]],
              [2, 0.06, [[90, 40, 0], [50, 36, 0.04], [34, 32, 0.04]]], [3, 0.24, [[82, 40, 0], [45, 36, 0.0], [32, 32, 0.02]]]];
  const fingers = FD.map(([k, a, sg]) => { const sp = typeof spread === 'function' ? spread(k) : spread, cu = typeof curl === 'function' ? curl(k) : curl;   // chaque doigt a son propre retard
    return fingerShape(K[k][0], K[k][1] + 22, a * sp, sg.map(([L, w, f], n) => [L * (n ? 1 - 0.85 * cu : 1 - 0.45 * cu), w, f])); });
  // pouce : naît du bas du dos de main côté droit, écarté (~70°), raccourci par la perspective ; dessiné avant le dos de main
  drawFinger(fingerShape(62, -46, 0.85, [[48, 54, 0], [34, 45, -0.10], [26, 38, -0.05]]), 1);
  // dos de la main : se rétrécit vers le poignet ; le bord haut suit les jointures
  const backPts = [[-56, 8], [-68, -50], [-78, -110], [-80, -150], [-62, -168], [-20, -180], [20, -177], [56, -162], [72, -138], [76, -100], [70, -52], [56, 8], [0, 16]];
  g.save(); g.shadowColor = 'rgba(40,16,8,0.4)'; g.shadowBlur = 18; g.shadowOffsetY = 8; smooth(backPts); g.fillStyle = SK.mid; g.fill(); g.restore();
  g.save(); smooth(backPts); g.clip();
  g.fillStyle = lin(-85, 0, 85, 0, [[0, SK.low], [0.2, SK.mid], [0.55, SK.base], [0.82, SK.hi], [1, SK.base]]); g.fillRect(-120, -220, 240, 260);
  g.fillStyle = lin(0, -190, 0, 14, [[0, 'rgba(255,225,205,0.12)'], [0.6, 'rgba(0,0,0,0)'], [1, 'rgba(70,30,18,0.3)']]); g.fillRect(-120, -220, 240, 260);
  // tendons : quatre reliefs très doux (larges, flous), jamais des traits
  if (!NEON) { g.filter = 'blur(7px)'; g.lineCap = 'round';
  K.forEach(([kx, ky], i) => { const sx = -22 + i * 15;
    g.strokeStyle = 'rgba(255,228,210,0.16)'; g.lineWidth = 10; g.beginPath(); g.moveTo(sx, -10); g.quadraticCurveTo((sx + kx) / 2 + 4, -90, kx + 2, ky + 22); g.stroke();
    g.strokeStyle = 'rgba(110,52,36,0.12)'; g.lineWidth = 12; g.beginPath(); g.moveTo(sx - 12, -10); g.quadraticCurveTo((sx + kx) / 2 - 10, -90, kx - 14, ky + 24); g.stroke(); });
  g.filter = 'none'; }
  // jointures : relief osseux (reflet doux + ombre dessous)
  K.forEach(([kx, ky]) => { glow(kx, ky + 6, 24, 'rgba(195,90,72,0.16)', 'source-over');
    g.fillStyle = rad(kx + 4, ky + 2, 1, 20, [[0, 'rgba(255,236,220,0.55)'], [1, 'rgba(255,236,220,0)']]); g.beginPath(); g.ellipse(kx + 3, ky + 3, 17, 12, 0, 0, TAU); g.fill(); });
  g.restore();
  g.strokeStyle = INK; g.lineWidth = NEON ? 3.4 : 1.6; smooth(backPts.slice(10).concat(backPts.slice(0, 4)), false); haloStroke();
  // doigts par-dessus le bord haut du dos de main, puis palmures sombres entre les bases et jointures éclairées
  fingers.forEach(F => drawFinger(F, 1, !NEON && !window.NONAIL));
  for (let i = 0; i < 3; i++) { const a = K[i], b = K[i + 1]; glow((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 6, 9, 'rgba(90,40,26,0.35)', 'source-over'); }
  if (!NEON) K.forEach(([kx, ky]) => { g.fillStyle = rad(kx + 3, ky + 4, 1, 15, [[0, 'rgba(255,226,205,0.28)'], [1, 'rgba(255,226,205,0)']]); g.beginPath(); g.ellipse(kx + 3, ky + 4, 14, 10, 0, 0, TAU); g.fill(); });
  g.restore();
}

// ================= avant-bras : manche de veste, poignet, montre =================
function arm(wx, wy, ex, ey, ww, ew) {
  const dx = ex - wx, dy = ey - wy, L = Math.hypot(dx, dy), nx = -dy / L, ny = dx / L;
  const P = (u, sd, k = 1) => { const w = lerp(ww, ew, u) / 2 * k; return [wx + dx * u + nx * w * sd, wy + dy * u + ny * w * sd]; };
  if (NEON) {   // halo : avant-bras en silhouette sombre, deux bords lumineux qui s'éteignent vers le coude
    const sh = []; for (let i = 0; i <= 10; i++) sh.push(P(-0.02 + i / 10 * 1.07, 1)); for (let i = 10; i >= 0; i--) sh.push(P(-0.02 + i / 10 * 1.07, -1));
    g.save(); poly(sh); g.fillStyle = SK.mid; g.fill(); g.restore();
    [1, -1].forEach(sd => { const a = P(-0.02, sd), b = P(1.05, sd); g.save(); g.lineCap = 'round'; g.lineWidth = 3.4;
      g.strokeStyle = (() => { const gr = g.createLinearGradient(a[0], a[1], b[0], b[1]); gr.addColorStop(0, INK); gr.addColorStop(0.55, 'rgba(150,220,255,0.35)'); gr.addColorStop(1, 'rgba(150,220,255,0)'); return gr; })();
      g.beginPath(); g.moveTo(...a); g.lineTo(...b); haloStroke(); g.restore(); });
    return;
  }
  // peau du poignet (court, la manche commence vite)
  const skin = [P(-0.02, 1), P(0.16, 1.02), P(0.16, -1.02), P(-0.02, -1)];
  g.save(); poly(skin); g.fillStyle = lin(...P(0.07, 1), ...P(0.07, -1), [[0, SK.low], [0.35, SK.mid], [0.7, SK.base], [1, SK.hi]]); g.fill(); g.restore();
  // montre (window.NOWATCH : pas de montre sur ce poignet)
  if (!window.NOWATCH) {
  const m0 = P(0.05, 0.98), m1 = P(0.05, -0.98), m2 = P(0.11, -0.98), m3 = P(0.11, 0.98);
  smooth([m0, P(0.045, 0), m1, P(0.08, -1.0), m2, P(0.115, 0), m3, P(0.08, 1.0)]); g.fillStyle = lin(...P(0.08, 1), ...P(0.08, -1), [[0, '#0c0d10'], [0.5, '#2a2d33'], [1, '#0c0d10']]); g.fill();
  const c = P(0.08, 0.15), cr = ww * 0.3, an = Math.atan2(dy, dx);
  g.fillStyle = lin(c[0] - cr, c[1] - cr, c[0] + cr, c[1] + cr, [[0, '#d7dbe2'], [0.5, '#7d838e'], [1, '#2a2e35']]); g.beginPath(); g.ellipse(c[0], c[1], cr * 1.08, cr * 0.95, an, 0, TAU); g.fill();
  g.fillStyle = rad(c[0] - cr * 0.3, c[1] - cr * 0.3, 2, cr, [[0, '#2c3a52'], [1, '#0c111a']]); g.beginPath(); g.ellipse(c[0], c[1], cr * 0.86, cr * 0.75, an, 0, TAU); g.fill();
  g.strokeStyle = 'rgba(235,240,250,0.85)'; g.lineWidth = 3; g.lineCap = 'round'; g.beginPath(); g.moveTo(c[0], c[1]); g.lineTo(c[0] + cr * 0.5, c[1] - cr * 0.25); g.moveTo(c[0], c[1]); g.lineTo(c[0] - cr * 0.12, c[1] - cr * 0.6); g.stroke();
  g.fillStyle = 'rgba(255,255,255,0.35)'; g.beginPath(); g.ellipse(c[0] - cr * 0.3, c[1] - cr * 0.3, cr * 0.35, cr * 0.15, an - 0.6, 0, TAU); g.fill();
  }
  // manche : tissu sombre, revers, plis en zigzag (le bras va vers l'avant, la manche se tasse)
  const sl = []; for (let i = 0; i <= 12; i++) sl.push(P(0.15 + i / 12 * 0.9, 1, 1.12 + 0.05 * Math.sin(i * 2.1)));
  for (let i = 12; i >= 0; i--) sl.push(P(0.15 + i / 12 * 0.9, -1, 1.12 + 0.05 * Math.sin(i * 1.7 + 1)));
  g.save(); g.shadowColor = 'rgba(0,0,0,0.6)'; g.shadowBlur = 30; poly(sl); g.fillStyle = '#141a26'; g.fill(); g.restore();
  g.save(); poly(sl); g.clip();
  g.fillStyle = lin(...P(0.5, 1.2), ...P(0.5, -1.2), [[0, '#0b0f17'], [0.35, '#1c2537'], [0.62, '#2d3a52'], [0.8, '#3b4a66'], [1, '#121824']]); g.fillRect(0, 0, 1080, 1920);
  for (let k = 0; k < 4; k++) { const u = 0.26 + k * 0.17 + rnd(k) * 0.03, a = P(u, 1.2), b = P(u + 0.05 + rnd(k + 3) * 0.04, -0.1 + rnd(k + 1) * 0.5), c2 = P(u - 0.01, -1.2);
    g.lineCap = 'round'; g.filter = 'blur(4px)'; g.strokeStyle = 'rgba(0,0,0,0.35)'; g.lineWidth = 22; g.beginPath(); g.moveTo(...a); g.quadraticCurveTo(...b, ...c2); g.stroke();
    g.strokeStyle = 'rgba(140,165,210,0.13)'; g.lineWidth = 10; g.beginPath(); g.moveTo(a[0] + 10, a[1] - 8); g.quadraticCurveTo(b[0] + 10, b[1] - 8, c2[0] + 10, c2[1] - 8); g.stroke(); g.filter = 'none'; }
  for (let i = 0; i < 1500; i++) { g.fillStyle = `rgba(200,215,240,${rnd(i) * 0.05})`; const u = 0.15 + rnd(i + 1) * 0.9, sd = rnd(i + 2) * 2 - 1, p = P(u, sd, 1.1); g.fillRect(p[0], p[1], 2, 2); }
  g.restore();
  // revers de manche : bord épais
  const r0 = P(0.15, 1.16), r1 = P(0.15, -1.16), r2 = P(0.21, -1.18), r3 = P(0.21, 1.18);
  poly([r0, r1, r2, r3]); g.fillStyle = lin(...r0, ...r1, [[0, '#0e131c'], [0.6, '#334260'], [1, '#141a26']]); g.fill();
  g.strokeStyle = 'rgba(170,195,235,0.45)'; g.lineWidth = 3; g.beginPath(); g.moveTo(...r0); g.lineTo(...r1); g.stroke();
}

