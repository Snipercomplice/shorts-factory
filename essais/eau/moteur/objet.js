// Objet du Reel « voiture dans l'eau » (en_ep72_sinking) pour le moteur réalisateur (contrat : tête de tools/realisateur_canvas.js).
// Dessins repris tels quels de essais/eau/film.html (v3 de Claude, gelée) : berline vue à fleur d'eau, portière vue du siège
// passager, interrupteur, marteau, gants. Ici AUCUN temps écrit à la main : tout vient de l'état s et des événements du
// découpage (act_keep, act_push, act_break, act_put = verbes du script, posés par le chef sur leur mot).
const AMBER = '#FFB04A', AMBER_L = '#FFD9A0', CAR = '#D9CDB3', CHROME = '#C9CED6';
const GL = '#1E2025', GL2 = '#2C2F35', GRIP = '#15171B', RED = '#D8322F', RED_D = '#7E1414', WARM = '#FFC774', ICE = '#DCE6F2';
const sm = (a, b, x) => { const u = cl((x - a) / (b - a)); return u * u * u * (u * (u * 6 - 15) + 10); };
const DK = window.DECOUPAGE, EVT = n => { const e = DK.events.find(e => e.name === n); return e ? e.t : null; };
const T_PUSH = EVT('act_push') ?? DK.revele[0] + 1, T_HIT = EVT('act_break') ?? DK.revele[1], T_PUT = EVT('act_put') ?? DK.geste[0];
const T_YANK = DK.croyance ? DK.croyance[1] : 7, T_REV = DK.revele[0];
const P_MONTEE = DK.plans.find(p => p.type === 'montee') || { a: DK.pic - 2 };
function spring(t, t0, d = 7, f = 16) { return t < t0 ? 0 : Math.exp(-(t - t0) * d) * Math.cos((t - t0) * f); }
function glow(x, y, r, col, a) { if (a < 0.01) return; g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = Math.min(1, a); g.fillStyle = rad(x, y, 0, r, [[0, col], [1, 'rgba(0,0,0,0)']]); g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore(); }
function grain(seed, a = 0.05) { g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = a; for (let i = 0; i < 700; i++) { g.fillStyle = i % 2 ? '#FFFFFF' : '#000000'; g.fillRect(rnd(seed * 7 + i) * 1080, rnd(seed * 13 + i * 3.1) * 1920, 2, 2); } g.restore(); }
function wave(x, t, k = 1) { return k * (9 * Math.sin(x * 0.011 + t * 2.1) + 5 * Math.sin(x * 0.027 - t * 3.3) + 2.5 * Math.sin(x * 0.061 + t * 5.2)); }
function bubbles(t, x0, x1, yTop, yBot, n, seed, speed = 160, a = 0.5, size = 1) {
  g.save(); g.globalCompositeOperation = 'lighter';
  for (let i = 0; i < n; i++) {
    const r = (2 + 7 * rnd(seed + i * 3.7)) * size, sp = speed * (0.6 + 0.8 * rnd(seed + i * 1.3));
    const span = yBot - yTop, y = yBot - ((t * sp + rnd(seed + i) * span) % span);
    const x = x0 + (x1 - x0) * rnd(seed + i * 2.1) + 10 * Math.sin(t * 3 + i);
    g.globalAlpha = a * (0.4 + 0.6 * rnd(seed + i * 5.3)); g.strokeStyle = 'rgba(180,240,220,0.8)'; g.lineWidth = 1.6;
    g.beginPath(); g.arc(x, y, r, 0, TAU); g.stroke(); g.fillStyle = 'rgba(220,255,240,0.5)'; g.beginPath(); g.arc(x - r * 0.35, y - r * 0.35, r * 0.25, 0, TAU); g.fill();
  }
  g.restore();
}
function motes(t, x0, y0, w, h, n, seed, a = 0.25) {          // particules en suspension dans l'eau, éclairées par les phares
  g.save(); g.globalCompositeOperation = 'lighter';
  for (let i = 0; i < n; i++) { const x = x0 + ((rnd(seed + i) * w + t * 14 * (rnd(seed + i * 2) - 0.5)) % w + w) % w, y = y0 + ((rnd(seed + i * 3) * h - t * 9) % h + h) % h;
    g.globalAlpha = a * rnd(seed + i * 7); g.fillStyle = '#9FE6CF'; g.fillRect(x, y, 2.5, 2.5); }
  g.restore();
}
// gant de mécanicien : index tendu, bout du doigt en (x, y), main qui vient d'en bas (angle rot)
function glovePoint(x, y, rot, k, a = 1, press = 0) {
  if (a < 0.01) return; g.save(); g.globalAlpha = a; g.translate(x, y); g.rotate(rot); g.scale(k, k);
  g.fillStyle = '#16181C'; g.beginPath(); g.moveTo(-70, 330); g.lineTo(150, 330); g.lineTo(190, 900); g.lineTo(-90, 900); g.fill();      // manche
  g.fillStyle = '#2B2F36'; g.beginPath(); g.moveTo(-62, 296); g.lineTo(144, 296); g.lineTo(146, 346); g.lineTo(-64, 346); g.fill();
  g.fillStyle = lin(-80, 120, 160, 300, [[0, GL2], [1, GL]]); g.beginPath(); g.moveTo(-60, 300); g.bezierCurveTo(-90, 230, -80, 150, -30, 120); g.lineTo(110, 118); g.bezierCurveTo(160, 130, 170, 230, 140, 300); g.closePath(); g.fill();
  g.fillStyle = GRIP; for (const xx of [30, 72, 112]) { g.beginPath(); g.roundRect(xx - 18, 118, 36, 46, 14); g.fill(); }
  const L = 150 - 18 * press;
  g.fillStyle = lin(-30, 0, 20, 0, [[0, GL], [0.5, GL2], [1, GL]]); g.beginPath(); g.roundRect(-32, 150 - L, 46, L, 22); g.fill();
  g.strokeStyle = 'rgba(160,170,184,0.25)'; g.lineWidth = 2; g.beginPath(); g.moveTo(-18, 172 - L); g.lineTo(-18, 120); g.stroke();
  g.fillStyle = 'rgba(0,0,0,0.35)'; g.fillRect(-28, 208 - L, 38, 3); g.fillRect(-28, 250 - L, 38, 3);
  g.fillStyle = lin(-110, 150, -40, 240, [[0, GL2], [1, GL]]); g.beginPath(); g.moveTo(-50, 170); g.bezierCurveTo(-100, 160, -122, 196, -110, 230); g.bezierCurveTo(-96, 262, -60, 262, -40, 250); g.fill();
  g.restore(); }
// gant qui serre (vu de dos) : poing fermé autour d'un objet en (x, y)
function gloveFist(x, y, rot, k, a = 1) {
  if (a < 0.01) return; g.save(); g.globalAlpha = a; g.translate(x, y); g.rotate(rot); g.scale(k, k);
  g.fillStyle = '#16181C'; g.beginPath(); g.moveTo(-40, 120); g.lineTo(150, 110); g.lineTo(260, 700); g.lineTo(10, 720); g.fill();
  g.fillStyle = lin(-90, -60, 140, 140, [[0, GL2], [1, GL]]); g.beginPath(); g.moveTo(-70, -40); g.bezierCurveTo(-80, -100, 60, -120, 120, -70); g.bezierCurveTo(170, -20, 170, 90, 120, 130); g.lineTo(-40, 135); g.bezierCurveTo(-80, 90, -84, 20, -70, -40); g.fill();
  g.fillStyle = GRIP; for (let i = 0; i < 4; i++) { g.beginPath(); g.roundRect(-78 + i * 2, -52 + i * 40, 52, 36, 15); g.fill(); }
  g.strokeStyle = 'rgba(190,200,214,0.22)'; g.lineWidth = 2.5; g.beginPath(); g.moveTo(-10, -60); g.bezierCurveTo(60, -80, 110, -40, 128, 20); g.stroke();
  g.fillStyle = lin(-120, 40, -40, 120, [[0, GL2], [1, GL]]); g.beginPath(); g.moveTo(-40, 60); g.bezierCurveTo(-110, 40, -128, 92, -98, 118); g.bezierCurveTo(-70, 140, -30, 120, -20, 104); g.fill();
  g.restore(); }
// petit marteau de secours rouge (tête pointue + coupe-ceinture), centré sur le manche
function rescueHammer(x, y, rot, k, a = 1) {
  if (a < 0.01) return; g.save(); g.globalAlpha = a; g.translate(x, y); g.rotate(rot); g.scale(k, k);
  g.fillStyle = lin(-16, 0, 16, 0, [[0, RED_D], [0.45, RED], [1, RED_D]]); g.beginPath(); g.roundRect(-16, -20, 32, 150, 12); g.fill();   // manche
  g.fillStyle = '#1A1A1E'; g.beginPath(); g.roundRect(-14, 90, 28, 44, 8); g.fill();                     // coupe-ceinture
  g.fillStyle = lin(0, -60, 0, -10, [[0, '#E8504B'], [1, RED_D]]); g.beginPath(); g.roundRect(-58, -58, 116, 44, 10); g.fill();  // tête
  g.fillStyle = lin(-80, 0, -50, 0, [[0, '#EEF2F6'], [1, '#7B828C']]); g.beginPath(); g.moveTo(-58, -50); g.lineTo(-82, -36); g.lineTo(-58, -22); g.fill();  // pointe acier
  g.fillStyle = lin(50, 0, 80, 0, [[0, '#7B828C'], [1, '#EEF2F6']]); g.beginPath(); g.moveTo(58, -50); g.lineTo(82, -36); g.lineTo(58, -22); g.fill();
  g.strokeStyle = 'rgba(255,220,210,0.35)'; g.lineWidth = 3; g.beginPath(); g.moveTo(-44, -52); g.lineTo(44, -52); g.stroke();
  g.restore(); }
function vignette(k = 0.55) { g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = rad(540, 900, 420, 1200, [[0, 'rgba(2,4,6,0)'], [1, `rgba(2,4,6,${k})`]]); g.fillRect(0, 0, 1080, 1920); g.restore(); }
function rimOn(a = 0.55, blur = 26) { g.shadowColor = `rgba(255,170,80,${a})`; g.shadowBlur = blur; g.shadowOffsetX = 0; g.shadowOffsetY = 0; }

function carFront() {                                          // origine : milieu du bas du pare-brise (= le bas des vitres)
  g.fillStyle = lin(0, -350, 0, -288, [[0, '#7A7262'], [1, '#3C382F']]); g.beginPath(); g.moveTo(-238, -298); g.quadraticCurveTo(0, -352, 238, -298); g.lineTo(252, -286); g.lineTo(-252, -286); g.fill();
  g.beginPath(); g.moveTo(-250, -290); g.lineTo(250, -290); g.lineTo(346, -12); g.lineTo(-346, -12); g.closePath();
  g.fillStyle = lin(0, -290, 0, -12, [[0, '#05070A'], [1, '#0D0F13']]); g.fill();
  g.save(); g.clip();
  glow(120, -10, 360, 'rgba(255,160,64,0.8)', 0.9);                               // tableau de bord
  g.fillStyle = '#040506'; g.beginPath(); g.ellipse(150, -186, 48, 60, 0, 0, TAU); g.fill();                         // conducteur, à contre-jour
  g.beginPath(); g.moveTo(34, -12); g.quadraticCurveTo(54, -118, 150, -120); g.quadraticCurveTo(246, -118, 266, -12); g.fill();
  g.strokeStyle = 'rgba(255,175,90,0.5)'; g.lineWidth = 3; g.beginPath(); g.ellipse(150, -186, 48, 60, 0, Math.PI * 0.05, Math.PI * 0.75); g.stroke();
  g.beginPath(); g.moveTo(246, -110); g.quadraticCurveTo(262, -80, 266, -14); g.stroke();
  g.strokeStyle = '#07080A'; g.lineWidth = 15; g.beginPath(); g.ellipse(150, -64, 94, 40, 0, Math.PI, TAU); g.stroke();
  g.fillStyle = 'rgba(255,190,110,0.55)'; for (let i = 0; i < 3; i++) { g.beginPath(); g.arc(-160 + i * 60, -26, 12, Math.PI, TAU); g.fill(); }   // cadrans
  g.globalCompositeOperation = 'lighter'; g.globalAlpha = 0.11; g.fillStyle = lin(-250, -290, 0, -12, [[0, 'rgba(255,255,255,0)'], [0.5, 'rgba(200,230,255,1)'], [1, 'rgba(255,255,255,0)']]);
  g.beginPath(); g.moveTo(-226, -290); g.lineTo(-120, -290); g.lineTo(-30, -12); g.lineTo(-150, -12); g.fill();
  g.restore();
  g.strokeStyle = '#3A362E'; g.lineWidth = 16; g.beginPath(); g.moveTo(-250, -290); g.lineTo(-346, -12); g.moveTo(250, -290); g.lineTo(346, -12); g.stroke();
  for (const s of [-1, 1]) { g.fillStyle = lin(0, -76, 0, 0, [[0, '#9A917A'], [1, '#3F3B31']]); g.beginPath(); g.moveTo(s * 352, -8); g.lineTo(s * 352, -58); g.quadraticCurveTo(s * 442, -76, s * 458, -38); g.quadraticCurveTo(s * 452, -2, s * 352, -8); g.fill();
    g.fillStyle = 'rgba(255,214,160,0.25)'; g.fillRect(s > 0 ? 360 : -440, -66, 80, 4); }
  g.beginPath(); g.moveTo(-350, -12); g.lineTo(350, -12); g.lineTo(412, 150); g.lineTo(-412, 150); g.closePath();
  g.fillStyle = lin(0, -12, 0, 150, [[0, '#B0A68D'], [0.45, '#8E8571'], [1, '#6A6354']]); g.fill();
  g.fillStyle = 'rgba(255,222,176,0.22)'; g.fillRect(-350, -12, 700, 6);
  g.strokeStyle = 'rgba(0,0,0,0.22)'; g.lineWidth = 3; g.beginPath(); g.moveTo(-92, -8); g.lineTo(-124, 148); g.moveTo(92, -8); g.lineTo(124, 148); g.stroke();
  g.fillStyle = lin(0, 150, 0, 350, [[0, '#7E7663'], [1, '#34312A']]); g.beginPath(); g.moveTo(-412, 150); g.lineTo(412, 150); g.quadraticCurveTo(432, 260, 420, 342); g.lineTo(-420, 342); g.quadraticCurveTo(-432, 260, -412, 150); g.fill();
  g.fillStyle = '#0B0C0E'; g.beginPath(); g.roundRect(-170, 182, 340, 82, 18); g.fill();
  g.strokeStyle = 'rgba(220,226,234,0.6)'; g.lineWidth = 4; g.beginPath(); g.roundRect(-170, 182, 340, 82, 18); g.stroke();
  g.fillStyle = 'rgba(255,255,255,0.05)'; for (let k = 0; k < 4; k++) g.fillRect(-158, 196 + k * 17, 316, 4);
  for (const s of [-1, 1]) { g.beginPath(); g.moveTo(s * 200, 184); g.lineTo(s * 392, 168); g.lineTo(s * 404, 214); g.lineTo(s * 212, 234); g.closePath(); g.fillStyle = '#FFF6E2'; g.fill(); }
  g.fillStyle = '#141518'; g.beginPath(); g.roundRect(-300, 292, 600, 34, 14); g.fill();
}
// ------------------------------------------------------------------ A : dehors (ouverture). La menace = l'eau qui monte vers le bas des vitres
const WY = 1050, LAMP = [870, 330];
const hbOf = s => 40 + 260 * Math.pow(1 - cl((s.menace - 0.3) / 0.16), 1.2) + 30 * Math.exp(-Math.max(0, s.t - 0.28) * 4) * Math.sin(Math.max(0, s.t - 0.28) * 8);
const ampA = t => 1 + 3 * (1 - ss(0, 1.8, t));
const surfY = (x, t) => WY + wave(x, t, ampA(t));
function clipAbove(t) { g.beginPath(); g.moveTo(-280, -280); g.lineTo(1360, -280); for (let x = 1360; x >= -280; x -= 20) g.lineTo(x, surfY(x, t)); g.closePath(); g.clip(); }
function clipBelow(t) { g.beginPath(); g.moveTo(-280, 2200); for (let x = -280; x <= 1360; x += 20) g.lineTo(x, surfY(x, t)); g.lineTo(1360, 2200); g.closePath(); g.clip(); }
function shotA(t, S) {
  const sh = 16 * jolt(t, 0, 1, 31, 4.5), sv = 12 * jolt(t, 0, 1, 23, 5);
  const H = hbOf(S), Yb = WY - H, roll = 0.022 * Math.sin(t * 1.3) * ss(0.3, 1.5, t) + 0.035 * jolt(t, 0, 1, 9, 3);
  const P = (lx, ly) => [540 + lx * Math.cos(roll) - ly * Math.sin(roll), Yb + lx * Math.sin(roll) + ly * Math.cos(roll)];
  g.save(); g.translate(sh, sv);
  // ---- au-dessus : la nuit, la rive, le lampadaire du quai
  g.save(); clipAbove(t);
  g.fillStyle = lin(0, 0, 0, WY, [[0, '#03060B'], [0.7, '#0A111C'], [1, '#121B26']]); g.fillRect(-280, -280, 1640, WY + 320);
  glow(LAMP[0], LAMP[1], 560, 'rgba(255,176,88,0.32)', 0.85); glow(LAMP[0], LAMP[1], 70, 'rgba(255,226,172,1)', 0.95);
  g.fillStyle = '#0A0C0F'; g.fillRect(LAMP[0] - 5, LAMP[1] + 12, 10, WY - LAMP[1] - 50); g.fillStyle = '#FFF0D2'; g.beginPath(); g.ellipse(LAMP[0], LAMP[1], 30, 11, 0, 0, TAU); g.fill();
  g.fillStyle = '#06080B'; g.beginPath(); g.moveTo(-80, WY); for (let x = -80; x <= 1160; x += 40) g.lineTo(x, WY - 44 - 14 * Math.sin(x * 0.013) - 8 * rnd(x)); g.lineTo(1160, WY + 20); g.lineTo(-80, WY + 20); g.fill();
  for (const [x, c] of [[120, 0.55], [300, 0.35], [640, 0.3]]) glow(x, WY - 50, 34, 'rgba(255,200,120,1)', c);
  g.save(); g.translate(540, Yb); g.rotate(roll); carFront();
  g.globalCompositeOperation = 'lighter'; glow(0, H + 60, 560, 'rgba(70,210,160,0.5)', 0.4);              // le vert des phares remonte sur le capot
  glow(LAMP[0] - 540, LAMP[1] - Yb, 900, 'rgba(255,170,80,0.18)', 0.5);                                     // contre-jour chaud du quai
  g.restore();
  // trait de lumière sur le bas des vitres, à « here »
  const sw = ss(HERE - 0.08, HERE + 0.5, t), hold = ss(HERE, HERE + 0.3, t);
  if (sw > 0.001) { g.save(); g.translate(540, Yb); g.rotate(roll); g.globalCompositeOperation = 'lighter';
    g.fillStyle = `rgba(255,236,200,${0.45 * hold})`; g.fillRect(-460, -15, 920, 4);
    const xs = -520 + 1040 * sw; g.fillStyle = lin(xs - 160, 0, xs + 160, 0, [[0, 'rgba(255,240,210,0)'], [0.5, 'rgba(255,240,210,1)'], [1, 'rgba(255,240,210,0)']]);
    g.globalAlpha = 1 - ss(HERE + 0.4, HERE + 0.55, t); g.fillRect(xs - 160, -18, 320, 9); glow(xs, -14, 120, 'rgba(255,230,190,1)', 0.6 * g.globalAlpha); g.restore(); }
  // phares au-dessus de l'eau (avant la plongée)
  for (const s of [-1, 1]) { const p = P(s * 300, 200); if (p[1] < surfY(p[0], t)) { glow(p[0], p[1], 200, 'rgba(255,240,210,1)', 0.7); } }
  g.restore();
  // ---- sous l'eau : vert sombre, la face avant noyée, les phares qui éclairent vers nous
  g.save(); clipBelow(t);
  g.fillStyle = lin(0, WY, 0, 1920, [[0, '#0D4034'], [0.35, '#062820'], [1, '#010705']]); g.fillRect(-280, WY - 60, 1640, 1200);
  g.save(); g.translate(540, Yb); g.rotate(roll); g.globalAlpha = 0.6; carFront(); g.restore();
  g.fillStyle = 'rgba(4,34,27,0.6)'; g.fillRect(-280, WY - 60, 1640, 1200);
  g.globalCompositeOperation = 'lighter';
  for (const s of [-1, 1]) { const p = P(s * 300, 200);
    for (let i = 0; i < 4; i++) { const a = s * (0.25 + i * 0.22) + 0.05 * Math.sin(t * 0.9 + i), L = 1300;
      g.globalAlpha = 0.07 + 0.03 * Math.sin(t * 1.7 + i * 2 + s); g.fillStyle = lin(p[0], p[1], p[0] + Math.sin(a) * L, p[1] + Math.cos(a) * L, [[0, 'rgba(150,255,220,1)'], [1, 'rgba(150,255,220,0)']]);
      g.beginPath(); g.moveTo(p[0], p[1]); g.lineTo(p[0] + Math.sin(a - 0.12) * L, p[1] + Math.cos(a - 0.12) * L); g.lineTo(p[0] + Math.sin(a + 0.12) * L, p[1] + Math.cos(a + 0.12) * L); g.fill(); }
    g.globalAlpha = 1; glow(p[0], p[1], 620, 'rgba(110,250,205,0.55)', 0.8); glow(p[0], p[1], 150, 'rgba(235,255,246,1)', 0.95); }
  g.globalAlpha = 1; motes(t, 0, WY, 1080, 870, 90, 11, 0.4);
  bubbles(t, 160, 920, WY + 10, Yb + 360, 26, 5, 210, 0.5);
  g.restore();
  // ---- la surface, vue par la tranche : ménisque clair
  g.save(); g.globalCompositeOperation = 'lighter'; g.strokeStyle = 'rgba(170,255,225,0.6)'; g.lineWidth = 4; g.beginPath();
  for (let x = -80; x <= 1160; x += 20) { const y = surfY(x, t); x === -80 ? g.moveTo(x, y) : g.lineTo(x, y); } g.stroke();
  g.lineWidth = 14; g.strokeStyle = 'rgba(120,220,190,0.12)'; g.stroke(); g.restore();
  // ---- gerbe de l'impact (0-1,4 s)
  if (t < 1.5) { g.save(); g.globalCompositeOperation = 'lighter';
    for (let i = 0; i < 110; i++) { const side = rnd(i * 5.1) < 0.5 ? -1 : 1, x0 = 540 + side * (250 + 260 * rnd(i * 2.9)), a0 = side * (0.15 + 0.7 * rnd(i * 3.1)), v = 700 + 1500 * rnd(i * 1.7), tt = t + 0.04;
      const x = x0 + Math.sin(a0) * v * tt * 0.6, y = WY - 20 - Math.cos(a0) * v * tt + 1500 * tt * tt;
      if (y > WY + 10) continue; g.globalAlpha = Math.max(0, 0.9 - t * 0.6) * (0.5 + 0.5 * rnd(i * 9)); g.fillStyle = i % 4 ? '#D8FFF2' : '#FFF1D8';
      g.beginPath(); g.arc(x, y, 3 + 10 * rnd(i * 4.4), 0, TAU); g.fill(); }
    g.globalAlpha = Math.max(0, 0.55 - t * 1.4); g.fillStyle = 'rgba(220,255,240,1)'; g.fillRect(-80, WY - 60, 1240, 120);
    glow(540, WY, 900, 'rgba(230,255,245,1)', Math.max(0, 0.7 - t * 3)); g.restore(); }
  g.restore();
}
const HERE = EVT('appui_ouverture') ?? 3.9;
// ------------------------------------------------------------------ B-E : dedans, la portière conducteur vue du siège passager
const SEAL = 900, P_HIT = [470, 610], SWC = [650, 1560];
function winPath() { g.beginPath(); g.moveTo(70, 256); g.quadraticCurveTo(70, 236, 92, 236); g.lineTo(740, 236); g.quadraticCurveTo(800, 236, 830, 290); g.lineTo(1100, 780); g.lineTo(1100, SEAL); g.lineTo(70, SEAL); g.closePath(); }
let ST = null, TT = 0;                                       // état et temps courants (les dessins repris les lisent)
// niveau de l'eau dehors par rapport au bord de la vitre (> 0 sous le bord, < 0 sur la vitre)
function lev() {
  const s = ST, ph = s.phase;
  if (ph === 'croyance') return 44;
  if (ph === 'mecanisme') return lerp(44, -330, sm(T_REV, T_REV + 1.0, TT));      // « once the water's up here » : elle monte sur la vitre
  if (ph === 'montee') return 6 + 38 * cl((1 - s.menace) / 0.48);                   // retour à maintenant : elle approche du bord, à un cheveu au pic
  return 6;                                                                          // geste : « while the water's still below it »
}
const glassDown = () => ST.phase === 'geste' ? sm(T_PUT + 0.25, T_PUT + 1.3, TT) : 0;
const swLight = () => (ST.phase === 'montee' && TT > DK.creux[0] && TT < DK.pic) ? 0.35 + 0.65 * (1 - ss(0, 0.06, ST.depuisPas) * (1 - ss(0.12, 0.3, ST.depuisPas))) : 1;
const chipA = () => ST.phase === 'mecanisme' ? sm(T_HIT, T_HIT + 0.12, TT) : 0;
const bowK = () => ST.phase === 'mecanisme' ? 10 * ST.k('act_push', 0, 0.9) - 6 * spring(TT, T_HIT, 8, 32) * (TT > T_HIT ? 1 : 0) : 0;
function outside(t, air) {
  const lv = lev(), L = SEAL + lv;
  const hor = lv >= 0 ? SEAL - 128 - (52 - cl(lv, 0, 52)) * 1.4 : L;
  // ciel, rive, lampadaire du quai (au loin, flou)
  g.fillStyle = lin(0, 236, 0, Math.max(300, hor), [[0, '#04070C'], [1, '#0F1925']]); g.fillRect(-200, 150, 1500, Math.max(0, hor - 150) + 2);
  glow(880, hor - 300, 340, 'rgba(255,176,88,0.32)', 0.9 * air); glow(880, hor - 300, 46, 'rgba(255,226,172,1)', 0.85 * air);
  g.fillStyle = '#07090C'; g.beginPath(); g.moveTo(-200, hor + 1); for (let x = -200; x <= 1300; x += 50) g.lineTo(x, hor - 22 - 9 * Math.sin(x * 0.011) - 6 * rnd(x + 3)); g.lineTo(1300, hor + 1); g.fill();
  if (lv >= 0) {                                               // le lac, juste sous la vitre : il clapote de plus en plus près
    g.fillStyle = lin(0, hor, 0, SEAL, [[0, '#0B1E1D'], [1, '#12403A']]); g.fillRect(-200, hor, 1500, SEAL - hor + 2);
    g.save(); g.globalCompositeOperation = 'lighter';
    for (let i = 0; i < 16; i++) { const u = i / 16, yy = hor + 4 + Math.pow(u, 1.5) * (SEAL - hor), w = 50 + u * 420;
      const xw = 880 + 60 * Math.sin(t * 1.3 + i * 2.1); g.globalAlpha = 0.5 - u * 0.25; g.fillStyle = WARM; g.fillRect(xw - w * 0.3, yy, w * 0.6, 2 + u * 4);
      g.globalAlpha = 0.16; g.fillStyle = 'rgba(120,230,200,1)'; g.fillRect(260 + 200 * Math.sin(t * 1.1 + i * 1.7) - w / 2, yy, w, 2 + u * 3); }
    const near = 1 - cl(lv / 60);                               // gerbes contre le bas du verre
    for (let k = 0; k < 4; k++) { const ph = (t * 0.8 + k * 0.29) % 1; if (ph > 0.4) continue; const q = ph / 0.4;
      for (let i = 0; i < 12; i++) { const x = 140 + 230 * k + 90 * (rnd(i + k * 13) - 0.5) + 40 * q * (rnd(i * 2) - 0.5), y = SEAL + 10 - (60 + 200 * near) * Math.sin(Math.PI * q) * (0.5 + 0.5 * rnd(i * 3 + k));
        g.globalAlpha = (0.25 + 0.5 * near) * (1 - q); g.fillStyle = '#D6FFF0'; g.beginPath(); g.arc(x, y, 3 + 6 * rnd(i * 5 + k), 0, TAU); g.fill(); } }
    g.restore();
  } else {                                                     // l'eau est sur la vitre : vert, éclairé par les phares (devant, à droite)
    g.fillStyle = lin(0, L, 0, SEAL, [[0, '#1B6E5A'], [0.5, '#0B3A30'], [1, '#05201A']]); g.fillRect(-200, L, 1500, SEAL - L + 2);
    g.save(); g.globalCompositeOperation = 'lighter'; glow(1150, L + 300, 700, 'rgba(110,250,205,0.5)', 0.6);
    motes(t, 0, L, 1100, SEAL - L, 50, 31, 0.45); bubbles(t, 60, 1060, L + 10, SEAL, 18, 41, 160, 0.45, 1.3);
    g.strokeStyle = 'rgba(200,255,235,0.75)'; g.lineWidth = 4; g.beginPath(); for (let x = -200; x <= 1300; x += 16) { const y = L + wave(x * 1.6, t * 1.4, 1.1); x === -200 ? g.moveTo(x, y) : g.lineTo(x, y); } g.stroke();
    g.lineWidth = 16; g.strokeStyle = 'rgba(150,240,210,0.14)'; g.stroke(); g.restore();
  }
}
function glassLayer(t) {
  const yG = lerp(236, SEAL, glassDown()), bow = bowK();
  const gd = glassDown(); if (gd > 0.02) { g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = 0.35 * gd; g.fillStyle = 'rgba(120,170,190,0.25)'; g.fillRect(-200, 150, 1500, yG - 150); g.restore(); }
  if (yG > SEAL - 2) return;
  g.save(); g.beginPath(); g.rect(-200, yG, 1500, SEAL - yG); g.clip();
  g.fillStyle = 'rgba(120,160,172,0.16)'; g.fillRect(-200, yG, 1500, SEAL - yG);
  g.globalCompositeOperation = 'lighter';
  g.globalAlpha = 0.09; g.fillStyle = lin(120, 236, 520, SEAL, [[0, 'rgba(255,255,255,0)'], [0.5, 'rgba(210,235,255,1)'], [1, 'rgba(255,255,255,0)']]);
  g.beginPath(); g.moveTo(130 + bow * 3, 236); g.lineTo(300 + bow * 3, 236); g.quadraticCurveTo(470 + bow * 9, 560, 620, SEAL); g.lineTo(440, SEAL); g.quadraticCurveTo(300 + bow * 9, 560, 130 + bow * 3, 236); g.fill();
  g.globalAlpha = 1; glow(1010, 760, 330, 'rgba(255,165,70,0.6)', 0.22);                     // reflet du tableau de bord
  if (bow > 0.5) { g.strokeStyle = `rgba(210,240,255,${0.05 + 0.012 * bow})`; g.lineWidth = 2;              // le verre plaqué : reflets qui se courbent
    for (const x of [220, 470, 720]) { g.beginPath(); g.moveTo(x, 240); g.quadraticCurveTo(x + bow * 7, (240 + SEAL) / 2, x, SEAL); g.stroke(); } }
  const lv = lev();                                            // gouttes qui ruissellent après les gerbes
  if (lv > 0 && lv < 60) { g.fillStyle = 'rgba(200,240,230,0.18)'; for (let i = 0; i < 14; i++) { const x = 100 + 70 * i + 20 * rnd(i), y0 = SEAL - 40 - 160 * rnd(i * 3), y = y0 + ((t * 40 + i * 37) % 120); g.fillRect(x, Math.min(y, SEAL), 3, 18); } }
  const ca = chipA();
  if (ca > 0.01) { g.save(); g.translate(P_HIT[0], P_HIT[1]); g.globalAlpha = ca; g.strokeStyle = 'rgba(255,255,255,0.9)'; g.lineWidth = 2.5;
    for (let i = 0; i < 10; i++) { const a = i * TAU / 10 + 0.4 * rnd(i), r = 18 + 30 * rnd(i * 4.1); g.beginPath(); g.moveTo(0, 0); g.lineTo(Math.cos(a) * r * 0.55, Math.sin(a) * r * 0.55); g.lineTo(Math.cos(a + 0.1) * r, Math.sin(a + 0.1) * r); g.stroke(); }
    g.beginPath(); g.arc(0, 0, 9, 0, TAU); g.stroke(); g.fillStyle = 'rgba(255,255,255,0.9)'; g.beginPath(); g.arc(0, 0, 4, 0, TAU); g.fill(); g.restore(); }
  g.restore();
  if (yG > 237) { g.save(); g.globalCompositeOperation = 'lighter'; g.fillStyle = 'rgba(225,242,248,0.9)'; g.fillRect(-200, yG - 3, 1500, 6); glow(560, yG, 620, 'rgba(170,235,225,0.6)', 0.45); g.restore(); }
}
function doorWorld(t, o) {
  g.fillStyle = '#060709'; g.fillRect(-800, -800, 2700, 4000);
  g.fillStyle = lin(0, -300, 0, 236, [[0, '#0B0C0F'], [1, '#18191D']]); g.fillRect(-800, -300, 2700, 540);   // pavillon
  g.save(); winPath(); g.clip(); outside(t, o.air); glassLayer(t); g.restore();
  g.strokeStyle = '#0A0B0D'; g.lineWidth = 24; winPath(); g.stroke(); g.strokeStyle = 'rgba(255,255,255,0.05)'; g.lineWidth = 2; winPath(); g.stroke();
  g.fillStyle = lin(0, SEAL - 4, 0, SEAL + 36, [[0, '#2B2E34'], [1, '#0D0E11']]); g.fillRect(-800, SEAL - 4, 2700, 40);            // lèche-vitre (le bord)
  g.fillStyle = 'rgba(214,222,232,0.6)'; g.fillRect(-800, SEAL - 7, 2700, 4);
  g.fillStyle = lin(0, SEAL + 36, 0, 2700, [[0, '#1B1D21'], [0.35, '#131417'], [1, '#070809']]); g.fillRect(-800, SEAL + 36, 2700, 2700);   // garnissage
  g.fillStyle = lin(0, SEAL + 36, 0, 1190, [[0, '#26282D'], [1, '#1A1B1F']]); g.fillRect(-800, SEAL + 36, 2700, 250);
  g.strokeStyle = 'rgba(255,255,255,0.07)'; g.setLineDash([12, 10]); g.lineWidth = 2; g.beginPath(); g.moveTo(-800, 1262); g.lineTo(1900, 1262); g.stroke(); g.setLineDash([]);
  g.fillStyle = '#0A0B0D'; g.beginPath(); g.roundRect(150, 1140, 260, 96, 44); g.fill();                                    // poignée intérieure
  g.fillStyle = lin(170, 0, 400, 0, [[0, '#585E66'], [0.5, '#D6DBE1'], [1, '#585E66']]); g.beginPath(); g.roundRect(184, 1166, 196, 26, 13); g.fill();
  g.fillStyle = lin(0, 1400, 0, 1800, [[0, '#2C2E33'], [0.22, '#202226'], [1, '#0C0D0F']]); g.beginPath(); g.moveTo(-800, 1520); g.quadraticCurveTo(400, 1410, 1900, 1370); g.lineTo(1900, 1800); g.quadraticCurveTo(400, 1820, -800, 1880); g.fill();   // accoudoir
  g.fillStyle = 'rgba(255,255,255,0.06)'; g.beginPath(); g.moveTo(-800, 1520); g.quadraticCurveTo(400, 1410, 1900, 1370); g.lineTo(1900, 1377); g.quadraticCurveTo(400, 1418, -800, 1527); g.fill();
  g.fillStyle = '#0A0B0C'; g.beginPath(); g.arc(240, 2170, 200, 0, TAU); g.fill();                                          // haut-parleur
  g.fillStyle = 'rgba(255,255,255,0.05)'; for (let i = 0; i < 120; i++) { const a = rnd(i) * TAU, r = 180 * Math.sqrt(rnd(i * 2)); g.fillRect(240 + Math.cos(a) * r, 2170 + Math.sin(a) * r, 4, 4); }
  g.save(); g.globalCompositeOperation = 'lighter';
  glow(1300, 1050, 1000, 'rgba(255,160,70,0.5)', 0.5 * o.dash);                                                              // tableau de bord (à droite, hors champ)
  glow(560, SEAL + 60, 760, 'rgba(70,200,160,0.5)', o.green);                                                                // le vert de l'eau par la vitre
  g.restore();
}
function switchPanel(t, press, k) {
  const L = swLight();
  g.save(); g.translate(SWC[0], SWC[1]); g.scale(k, k); g.rotate(-0.035);
  g.fillStyle = '#08090B'; g.beginPath(); g.roundRect(-250, -110, 500, 220, 40); g.fill();
  g.strokeStyle = 'rgba(214,222,232,0.35)'; g.lineWidth = 3; g.beginPath(); g.roundRect(-250, -110, 500, 220, 40); g.stroke();
  for (const [X, drv] of [[-110, true], [120, false]]) {
    const tilt = drv ? 14 * press : 0, a = drv ? L : 0.3 * L;
    g.fillStyle = '#050607'; g.beginPath(); g.roundRect(X - 92, -76, 184, 152, 26); g.fill();
    g.fillStyle = lin(0, -66 + tilt, 0, 66, [[0, '#50555D'], [0.45, '#33373D'], [1, '#1C1E22']]); g.beginPath(); g.roundRect(X - 80, -64 + tilt, 160, 128 - tilt * 0.7, 22); g.fill();
    g.strokeStyle = 'rgba(255,255,255,0.16)'; g.lineWidth = 3; g.beginPath(); g.moveTo(X - 62, -56 + tilt); g.lineTo(X + 62, -56 + tilt); g.stroke();
    g.save(); g.globalAlpha = a; g.strokeStyle = AMBER_L; g.lineWidth = 5; g.beginPath(); g.moveTo(X - 30, 22 + tilt); g.lineTo(X - 30, -12 + tilt); g.lineTo(X + 6, -12 + tilt); g.lineTo(X + 28, 10 + tilt); g.lineTo(X + 28, 22 + tilt); g.closePath(); g.stroke();
    g.fillStyle = AMBER_L; g.beginPath(); g.moveTo(X + 50, -22 + tilt); g.lineTo(X + 62, -6 + tilt); g.lineTo(X + 38, -6 + tilt); g.fill(); g.beginPath(); g.moveTo(X + 50, 26 + tilt); g.lineTo(X + 62, 10 + tilt); g.lineTo(X + 38, 10 + tilt); g.fill(); g.restore();
    glow(X, 0, drv ? 300 : 120, 'rgba(255,160,60,0.75)', a * (drv ? 0.8 : 0.25));
  }
  g.restore();
}
function hammerStrike(t) {                                   // le marteau frappe la vitre sur « breaks » : une étoile, le verre tient
  if (ST.phase !== 'mecanisme' || t < T_HIT - 0.75) return;
  const u = sm(T_HIT - 0.7, T_HIT, t), back = t > T_HIT ? 0.16 * Math.max(0, Math.sin(Math.min(Math.PI, (t - T_HIT) * 7))) + 0.6 * ss(T_HIT + 0.45, T_HIT + 1.2, t) : 0;
  const d = Math.max(1 - u, back), k = lerp(2.0, 3.0, d), r = -0.72;
  const tip = [P_HIT[0] + 520 * d, P_HIT[1] + 820 * d], tl = [-82 * k, -36 * k];
  const ox = tip[0] - (tl[0] * Math.cos(r) - tl[1] * Math.sin(r)), oy = tip[1] - (tl[0] * Math.sin(r) + tl[1] * Math.cos(r));
  g.save(); rimOn(0.5, 30);
  const hx = ox + (-Math.sin(r)) * 118 * k, hy = oy + Math.cos(r) * 118 * k;
  gloveFist(hx, hy, r - 0.35, k * 0.62, 1); rescueHammer(ox, oy, r, k, 1); g.restore();
  if (t > T_HIT) glow(P_HIT[0], P_HIT[1], 260, 'rgba(255,255,255,1)', 0.9 * Math.max(0, 1 - (t - T_HIT) / 0.22));
}
// trousseau au premier plan (croyance) : il tinte sur « kept », le marteau est arraché à la fin de la phrase
const KEYS = [900, 360];
const hammerPos = t => { const v = sm(T_YANK, T_YANK + 0.2, t); return [KEYS[0] + 30 + 460 * v, KEYS[1] + 520 + 1100 * v, v]; };
function keysFG(t) {
  if (ST.phase !== 'croyance') return;
  const sw = 0.09 * Math.sin(t * 2.3) + 0.3 * ST.ressort('act_keep') + (t > T_YANK ? 0.3 * spring(t, T_YANK, 2.4, 7.5) : 0);
  g.save(); g.translate(KEYS[0], KEYS[1]); g.rotate(sw);
  g.save(); g.filter = 'blur(2px)'; rimOn(0.45, 20);
  g.fillStyle = lin(-20, 0, 20, 0, [[0, '#6E747C'], [0.5, '#D3D8DE'], [1, '#6E747C']]); g.fillRect(-18, 0, 36, 190);
  g.strokeStyle = '#B9BEC6'; g.lineWidth = 11; g.beginPath(); g.arc(0, 250, 62, 0, TAU); g.stroke();
  for (const [dx, rot, l] of [[-46, 0.4, 250], [30, -0.25, 220]]) { g.save(); g.translate(dx, 300); g.rotate(rot); g.fillStyle = lin(-18, 0, 18, 0, [[0, '#6E747C'], [0.5, '#D3D8DE'], [1, '#6E747C']]);
    g.beginPath(); g.roundRect(-22, 0, 44, 70, 12); g.fill(); g.fillRect(-11, 62, 22, l - 62); for (let q = 0; q < 4; q++) g.fillRect(11, 110 + q * 30, 12, 15); g.restore(); }
  g.restore();
  const [hx, hy, v] = hammerPos(t), a = 1 - ss(T_YANK + 0.12, T_YANK + 0.26, t);
  if (a > 0.01) { g.save(); rimOn(0.4, 24);
    if (v < 0.02) { g.strokeStyle = '#B9BEC6'; g.lineWidth = 6; g.beginPath(); g.moveTo(10, 300); g.lineTo(26, 420); g.stroke(); }
    rescueHammer(30 + 460 * v, 520 + 1100 * v, -0.12 + 1.1 * v, 2.4, a); g.restore(); }
  g.restore();
}
function interieur(t, s) {
  ST = s; TT = t;
  const o = { air: 1 + 0.8 * glassDown() + 1.2 * s.resultat, dash: 0.8, green: s.phase === 'mecanisme' ? lerp(0.12, 0.45, sm(T_REV, T_REV + 1, t)) : 0.12 };
  const sh = s.phase === 'mecanisme' ? 12 * jolt(t, T_HIT, 1, 40, 8) : 0;
  g.save(); g.translate(sh, 0);
  doorWorld(t, o);
  const k = s.phase === 'montee' ? lerp(1, 1.42, sm(P_MONTEE.a, DK.pic - 0.3, t)) : s.phase === 'geste' ? 1.42 : 1;
  const pr = s.phase === 'geste' ? sm(T_PUT - 0.08, T_PUT, t) * (1 - sm(T_PUT + 1.4, T_PUT + 1.7, t)) : 0;
  if (s.phase === 'montee' || s.phase === 'geste' || s.phase === 'croyance') switchPanel(t, pr, k);
  if (s.phase === 'montee' && s.pic > 0) glow(SWC[0] - 110 * k, SWC[1], 520, 'rgba(255,180,90,1)', 0.9 * s.pic);   // le pic : l'interrupteur s'allume plein cadre
  hammerStrike(t);
  if (s.phase === 'geste') { const inK = sm(T_PUT - 0.6, T_PUT - 0.06, t), outK = ss(T_PUT + 1.4, T_PUT + 2.0, t);
    const fx = SWC[0] - 110 * k + 10, fy = SWC[1] - 40 * k + 14 * pr * k;
    g.save(); rimOn(0.6, 34); glovePoint(fx + 260 * (1 - inK) + 200 * outK, fy + 520 * (1 - inK) + 420 * outK, -0.42, 0.95 * k, 1, pr); g.restore(); }
  if (s.phase === 'mecanisme') {                               // « it pushes so hard » : la pression de l'eau, en flèches contre le verre
    const pa = s.k('act_push', 0, 0.4) * (1 - sm(T_HIT - 0.2, T_HIT, t));
    if (pa > 0.01) { g.save(); g.globalAlpha = pa; g.strokeStyle = 'rgba(200,255,235,0.8)'; g.fillStyle = 'rgba(200,255,235,0.8)'; g.lineWidth = 6;
      for (const [x, y] of [[230, 420], [470, 380], [700, 460], [330, 700], [620, 700]]) { const d = 26 * Math.sin(t * 9 + x); g.beginPath(); g.moveTo(x, y - 70 + d); g.lineTo(x, y + 20 + d); g.stroke();
        g.beginPath(); g.moveTo(x - 18, y + 10 + d); g.lineTo(x + 18, y + 10 + d); g.lineTo(x, y + 40 + d); g.fill(); }
      g.restore(); }
  }
  g.restore();
  keysFG(t);
}

const OBJET = {
  lumiere: s => s.phase === 'ouverture' ? { x: 540, y: WY + 260, r: 1300, couleur: 'rgba(110,250,205,0.9)' }
    : (s.phase === 'montee' || s.phase === 'geste') ? { x: SWC[0] - 110, y: SWC[1], r: 1200, couleur: 'rgba(255,170,80,0.9)' }
    : { x: 560, y: 620, r: 1300, couleur: 'rgba(110,250,205,0.8)' },
  danger: { x: 560, y: SEAL },
  points: { resultat: [560, 640] },
  cadres: { ouverture: [540, 960], croyance: [560, 1150], mecanisme: [540, 760], montee: [640, 1330], geste: [600, 1120] },
  inserts: {
    pic(t, s, R) {                                            // la conséquence : l'eau à un cheveu du bord de la vitre
      g.fillStyle = '#0A0D10'; g.fillRect(-R, -R, 2 * R, 2 * R);
      g.fillStyle = 'rgba(120,160,172,0.25)'; g.fillRect(-R, -R, 2 * R, R - 8);
      g.fillStyle = '#2B2E34'; g.fillRect(-R, -8, 2 * R, 26); g.fillStyle = 'rgba(214,222,232,0.7)'; g.fillRect(-R, -10, 2 * R, 4);
      const y = 40 - 18 * sm(-0.02, 0.3, s.depuisPic);
      g.fillStyle = '#0F4A3C'; g.beginPath(); g.moveTo(-R, R); for (let x = -R; x <= R; x += 8) g.lineTo(x, y + 18 + 5 * Math.sin(x * 0.08 + t * 9)); g.lineTo(R, R); g.fill();
      g.strokeStyle = '#E8343A'; g.lineWidth = 6; g.beginPath(); g.moveTo(R * 0.55, y + 10); g.lineTo(R * 0.55, 4); g.stroke();
      g.fillStyle = '#E8343A'; g.beginPath(); g.moveTo(R * 0.55 - 14, 22); g.lineTo(R * 0.55 + 14, 22); g.lineTo(R * 0.55, 2); g.fill();
    },
  },
  ancres: {
    car: s => [540 - 300, WY - hbOf(s) - 15],                                 // le bas des vitres, vu de dehors
    water: s => s.phase === 'mecanisme' ? [300, SEAL + Math.min(-40, (ST ? lev() : -200))] : [420, SEAL + 18],
    hammer: s => { const [x, y, v] = hammerPos(s.t), w = 0.09 * Math.sin(s.t * 2.3); return v < 0.05 ? [KEYS[0] + (x - KEYS[0]) * Math.cos(w) - (y - KEYS[1]) * Math.sin(w), KEYS[1] + (x - KEYS[0]) * Math.sin(w) + (y - KEYS[1]) * Math.cos(w) - 40] : null; },
    glass: () => P_HIT,
    switch: s => { const k = s.phase === 'montee' ? lerp(1, 1.42, sm(P_MONTEE.a, DK.pic - 0.3, s.t)) : 1.42; return [SWC[0] - 110 * k, SWC[1] - 80 * k]; },
    window: s => { ST = s; TT = s.t; return [620, lerp(236, SEAL, glassDown()) + 4]; },
  },
  exterieur(t, s) {
    ST = s; TT = t;
    if (s.phase === 'ouverture') { shotA(t, s); return; }
    interieur(t, s);
  },
  coupe(t, s) { interieur(t, s); },                            // la coupe : derrière la vitre, l'eau plaque le verre
};
