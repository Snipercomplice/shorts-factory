// Objet du Reel « rétroviseur » (en_ep75_mirrorout) pour le moteur réalisateur (contrat : tête de tools/realisateur_canvas.js).
// Dessins repris de essais/retros/film.html (fil « Produire le prochain Reel avec les moteurs ») : même rétro de nuit, même
// vue de dessus, même main gantée. Ici AUCUN temps écrit à la main : tout vient de l'état s et des événements du découpage
// (act_set, act_eat, act_fit, act_rest, act_turn, act_disappear, act_slide = verbes du script, posés par le chef sur leur mot).
const RED = '#E8343A', LINE = 'rgba(220,230,242,0.85)', ICE = '#DCE6F2', HEAD = '#FFF6E6';
const sm = (a, b, x) => { const u = cl((x - a) / (b - a)); return u * u * u * (u * (u * 6 - 15) + 10); };
const DK = window.DECOUPAGE, EVT = n => { const e = DK.events.find(e => e.name === n); return e ? e.t : null; };
const T_TURN = EVT('act_turn') ?? DK.geste[0] + 1.4, T_GONE = EVT('act_disappear') ?? DK.resultat[0] - 1.5;
const T_SLIDE = EVT('act_slide') ?? DK.resultat[0] + 0.6, R0 = DK.resultat[0], R1 = DK.resultat[1];
const CREUX = DK.creux[0];
function glow(x, y, r, col, a) { if (a < 0.01) return; g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = Math.min(1, a); g.fillStyle = rad(x, y, 0, r, [[0, col], [1, 'rgba(0,0,0,0)']]); g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore(); }

// ------------------------------------------------------------------ le monde, lu dans l'état
// a = réglage du miroir (0 habituel « on voit sa portière », −0,35 encore plus dedans, 1 tourné dehors) ; off = voisine (m derrière
// notre rétro) ; vis = part de la voisine qu'un miroir montre (jauge) ; kk = le passage du résultat (rétro intérieur → celui-ci)
function monde(t, s) {
  const ph = s.phase, res = ph === 'geste' && t >= R0;
  const prog = cl((s.menace - 0.44) / 0.5);                         // dans la coupe : la menace = la voisine qui remonte dans le trou
  let a = 0, off = 4.2, vis = 0, drift = 0, blink = 0, kk = 0;
  if (ph === 'croyance') a = -0.35 * s.k('act_set', 0, 1.0);
  if (ph === 'mecanisme') {
    off = lerp(16, 4.2, prog); vis = 1 - sm(0.5, 0.85, prog);
    drift = 0.9 * s.k('touche', 0, 0.25) * (1 - sm(DK.pic + 0.05, DK.pic + 0.4, t));
    if (t > CREUX && t < DK.pic) blink = ss(0, 0.03, s.depuisPas) * (1 - ss(0.18, 0.26, s.depuisPas));   // chaque cran du creux = un coup de clignotant
  }
  if (ph === 'geste' && !res) { a = sm(T_TURN - 0.1, T_GONE, t); vis = sm(0.55, 0.95, a); }    // le cône balaie le trou : la voisine apparaît
  if (res) { a = 1; kk = sm(T_SLIDE + 0.3, R1, t); off = lerp(15, 4.6, sm(R0 + 0.3, R1, t)); vis = 1; }
  return { a, off, vis, drift, blink, kk, res, prog };
}
const DOOR = a => Math.max(0, 820 * (0.20 - 0.24 * a));             // largeur de la bande de portière dans le miroir (px)

// ------------------------------------------------------------------ le rétroviseur en gros plan
const M = { cx: 560, cy: 900, w: 820, h: 560 }, GX = M.cx - M.w / 2, GY = M.cy - M.h / 2;
function housingPath(x, y, w, h) {
  g.beginPath(); g.moveTo(x + 70, y + 40); g.lineTo(x + w - 40, y); g.quadraticCurveTo(x + w, y, x + w, y + 50); g.lineTo(x + w, y + h - 40);
  g.quadraticCurveTo(x + w, y + h, x + w - 50, y + h); g.lineTo(x + 90, y + h - 30); g.quadraticCurveTo(x, y + h - 40, x + 10, y + h * 0.55);
  g.lineTo(x + 20, y + 110); g.quadraticCurveTo(x + 24, y + 46, x + 70, y + 40); g.closePath(); }
function voisineDansMiroir(a, off, xEnd) {                           // où la voisine apparaît dans la glace (centre, échelle)
  const pan = a * M.w * 0.42, vpx = GX + M.w * 0.70 + pan, vpy = GY + M.h * 0.40, k = cl(1 - (off - 4) / 12);
  return { x: lerp(vpx - 40, GX + M.w * xEnd, Math.pow(k, 1.4)), y: lerp(vpy + 8, GY + M.h * 0.76, Math.pow(k, 1.5)), s: lerp(0.12, 1.25, Math.pow(k, 1.6)) };
}
function reflection(t, a, o = {}) {
  const gx = GX, gy = GY, gw = M.w, gh = M.h, pan = a * gw * 0.42, vpx = gx + gw * 0.70 + pan, vpy = gy + gh * 0.40;
  g.fillStyle = lin(0, gy, 0, gy + gh, [[0, '#0A1019'], [0.4, '#121A26'], [0.41, '#0B0E13'], [1, '#07090C']]); g.fillRect(gx, gy, gw, gh);
  glow(vpx - 120, vpy - 10, 420, 'rgba(120,150,200,0.35)', 0.5);
  for (let i = 0; i < 5; i++) { const k = ((t * 0.55 + i / 5) % 1), px = vpx - 40 - k * k * gw * 1.4, py = vpy - 30 - k * k * 260; glow(px, py, 30 + k * 80, 'rgba(255,190,120,0.8)', 0.6 * (1 - k)); }
  const yB = gy + gh + 40, lineAt = u => [gx + gw * u, yB];
  g.fillStyle = '#101317'; g.beginPath(); g.moveTo(vpx, vpy); g.lineTo(gx - 600, yB); g.lineTo(gx + gw + 400, yB); g.closePath(); g.fill();
  const dash = (u, w) => { const [bx, by] = lineAt(u); for (let i = 0; i < 9; i++) { const k0 = ((i / 9 + t * 1.6) % 1), k1 = k0 + 0.045, p0 = k0 * k0, p1 = Math.min(1, k1 * k1);
      g.strokeStyle = `rgba(220,226,232,${0.15 + 0.6 * p0})`; g.lineWidth = 1 + w * p0; g.beginPath(); g.moveTo(lerp(vpx, bx, p0), lerp(vpy, by, p0)); g.lineTo(lerp(vpx, bx, p1), lerp(vpy, by, p1)); g.stroke(); } };
  dash(-0.55, 10); dash(0.35, 14);
  g.strokeStyle = 'rgba(220,226,232,0.35)'; g.lineWidth = 4; { const [bx, by] = lineAt(-1.6); g.beginPath(); g.moveTo(vpx, vpy); g.lineTo(bx, by); g.stroke(); }
  if (o.seen > 0.01) {
    const { x, y, s } = voisineDansMiroir(a, o.off, o.xEnd ?? 0.30);
    g.save(); g.globalAlpha = o.seen;
    g.fillStyle = '#05070A'; g.beginPath(); g.roundRect(x - 210 * s, y - 120 * s, 420 * s, 190 * s, 40 * s); g.fill();
    g.fillStyle = 'rgba(120,140,170,0.25)'; g.beginPath(); g.moveTo(x - 150 * s, y - 120 * s); g.lineTo(x + 150 * s, y - 120 * s); g.lineTo(x + 115 * s, y - 200 * s); g.lineTo(x - 115 * s, y - 200 * s); g.closePath(); g.fill();
    g.restore();
    for (const sx of [-1, 1]) { glow(x + sx * 140 * s, y - 30 * s, 260 * s, 'rgba(255,246,230,1)', 0.9 * o.seen); g.save(); g.globalAlpha = o.seen; g.fillStyle = HEAD; g.beginPath(); g.ellipse(x + sx * 140 * s, y - 30 * s, 46 * s, 20 * s, 0, 0, TAU); g.fill(); g.restore(); }
    glow(x, y + 60 * s, 520 * s, 'rgba(255,240,215,0.6)', 0.5 * o.seen);
  }
  const door = DOOR(a);
  if (door > 1) {
    const x0 = gx + gw - door;
    g.fillStyle = lin(x0, 0, gx + gw, 0, [[0, '#2C3440'], [0.35, '#3E4856'], [1, '#1A2028']]); g.fillRect(x0, gy, door + 2, gh);
    g.fillStyle = 'rgba(200,215,235,0.25)'; g.fillRect(x0, gy, 4, gh);
    g.fillStyle = '#12161C'; g.fillRect(x0 + door * 0.35, gy + gh * 0.52, door * 0.5, 16);
    glow(x0 + door * 0.4, gy + gh * 0.3, 140, 'rgba(255,190,120,0.5)', 0.25);
    if (o.doorHi > 0.01) { g.save(); g.globalAlpha = o.doorHi; g.strokeStyle = LINE; g.lineWidth = 3; g.setLineDash([12, 10]); g.strokeRect(x0 + 6, gy + 6, Math.max(0, door - 12), gh - 12); g.restore(); }
  }
  if (o.flash > 0.01) glow(gx + gw - 6, gy + gh * 0.5, 260, 'rgba(230,240,255,1)', 0.7 * o.flash);   // « disappears » : le dernier fil de tôle s'éteint
}
function mirror(t, a, o = {}) {
  g.fillStyle = lin(0, 0, 0, 1920, [[0, '#04060A'], [0.5, '#070A0F'], [1, '#030406']]); g.fillRect(-400, -400, 1880, 2720);
  for (let i = 0; i < 4; i++) { const k = ((t * 0.35 + i / 4) % 1); glow(1200 - k * 1700, 520 + 260 * Math.sin(i * 2.1), 160, 'rgba(255,190,120,0.7)', 0.18 * (1 - Math.abs(k - 0.5) * 2)); }
  // vitre conducteur, à droite (côté portière) : le bord où l'on pose la tête
  g.fillStyle = 'rgba(120,140,170,0.05)'; g.fillRect(930, -400, 600, 2720);
  g.strokeStyle = `rgba(190,205,225,${0.12 + 0.5 * (o.window || 0)})`; g.lineWidth = 4 + 3 * (o.window || 0); g.beginPath(); g.moveTo(950, -400); g.lineTo(950, 2320); g.stroke();
  if (o.window > 0.01) glow(950, 600, 300, 'rgba(200,215,240,0.9)', 0.35 * o.window);
  g.fillStyle = '#0C0F14'; g.beginPath(); g.moveTo(M.cx + M.w / 2 - 20, M.cy - 40); g.lineTo(1180, M.cy - 140); g.lineTo(1180, M.cy + 170); g.lineTo(M.cx + M.w / 2 - 20, M.cy + 120); g.closePath(); g.fill();
  const x = GX, y = GY;
  g.save(); g.shadowColor = 'rgba(0,0,0,0.8)'; g.shadowBlur = 40; housingPath(x - 26, y - 26, M.w + 52, M.h + 52);
  g.fillStyle = lin(x, y, x, y + M.h, [[0, '#2A303A'], [0.5, '#161A21'], [1, '#0B0D11']]); g.fill(); g.restore();
  g.strokeStyle = 'rgba(190,205,225,0.22)'; g.lineWidth = 3; housingPath(x - 26, y - 26, M.w + 52, M.h + 52); g.stroke();
  g.save(); housingPath(x, y, M.w, M.h); g.clip();
  reflection(t, a, o);
  g.fillStyle = lin(x, y, x + M.w, y + M.h, [[0, 'rgba(255,255,255,0.06)'], [0.45, 'rgba(255,255,255,0)'], [0.55, 'rgba(255,255,255,0.03)'], [1, 'rgba(255,255,255,0)']]); g.fillRect(x, y, M.w, M.h);
  g.restore();
  g.strokeStyle = '#05070A'; g.lineWidth = 10; housingPath(x, y, M.w, M.h); g.stroke();
  if (o.spill > 0.01) {                                             // la voiture qu'aucun miroir ne montre : sa lumière, par la gauche
    glow(x - 120, M.cy + 120, 520, 'rgba(255,244,225,1)', 0.75 * o.spill);
    g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = 0.5 * o.spill; g.strokeStyle = 'rgba(255,240,220,0.9)'; g.lineWidth = 6;
    g.beginPath(); g.moveTo(x - 10, y + 120); g.quadraticCurveTo(x - 20, M.cy + 60, x + 60, y + M.h - 40); g.stroke(); g.restore();
    glow(x - 260, M.cy + 420, 380, 'rgba(255,236,210,0.8)', 0.4 * o.spill);
  }
}

// ------------------------------------------------------------------ la vue de dessus (coupe, et la jauge en petit)
const TV = { cx: 690, cy: 470, s: 92 }, LW = 3.7;
function topView(t, cx, cy, s, o) {
  const a = o.a, off = o.off, dr = o.drift || 0;
  g.save(); g.translate(cx, cy);
  g.fillStyle = '#0B0E12'; g.fillRect(-LW * 1.9 * s, -6 * s, LW * 3.0 * s, 26 * s);
  for (let i = -3; i < 10; i++) { const yy = ((i * 3.2 + t * 9) % 32) - 6; g.fillStyle = 'rgba(220,226,232,0.55)'; g.fillRect(-LW * 0.62 * s - 2, yy * s, 4, 1.4 * s); }
  g.fillStyle = 'rgba(220,226,232,0.35)'; g.fillRect(-LW * 1.62 * s - 2, -6 * s, 4, 26 * s); g.fillRect(LW * 0.95 * s, -6 * s, 4, 26 * s);
  if (o.lane > 0.01) { g.save(); g.globalAlpha = 0.16 * o.lane; g.fillStyle = ICE; g.fillRect(-LW * 1.62 * s, -6 * s, LW * s, 26 * s); g.restore(); }   // « the next lane »
  const ox = dr * LW * 0.45, deg = Math.PI / 180;
  const cone = (px, py, a0, a1, col, al) => { g.save(); g.globalAlpha = al; g.fillStyle = col; g.beginPath(); g.moveTo(px * s, py * s);
    g.lineTo((px - Math.sin(a0) * 30) * s, (py + Math.cos(a0) * 30) * s); g.lineTo((px - Math.sin(a1) * 30) * s, (py + Math.cos(a1) * 30) * s); g.closePath(); g.fill(); g.restore(); };
  const ca = o.cones ?? 1;
  if (ca > 0.01) {
    g.save(); g.beginPath(); g.rect(-LW * 1.9 * s, -6 * s, LW * 3.0 * s, 26 * s); g.clip();
    cone(0.9 + ox, 0.5, -0.19, 0.19, 'rgba(190,210,240,0.22)', ca);
    const i0 = lerp(-2, 16, a) * deg, i1 = lerp(16, 36, a) * deg;
    cone(ox, 0, i0, i1, 'rgba(190,210,240,0.30)', ca);
    if (a < 0.6 && (o.doorHi || 0) > 0.01) { g.save(); g.globalAlpha = o.doorHi * (1 - a / 0.6); g.beginPath(); g.moveTo(ox * s, 0); g.lineTo((ox - Math.sin(i0) * 30) * s, Math.cos(i0) * 30 * s);
      g.lineTo((ox - Math.sin(Math.max(i0, 5 * deg)) * 30) * s, Math.cos(5 * deg) * 30 * s); g.closePath(); g.fillStyle = 'rgba(232,52,58,0.35)'; g.fill(); g.restore(); }
    g.restore();
  }
  const car = (x, y, col, line, lit, pulse = 0) => { g.save(); g.translate(x * s, y * s);
    g.fillStyle = col; g.beginPath(); g.roundRect(-0.95 * s, -1.6 * s, 1.9 * s, 4.6 * s, 0.45 * s); g.fill();
    g.strokeStyle = line; g.lineWidth = Math.max(1.5, s * 0.06) * (1 + 1.5 * pulse); g.stroke();
    g.fillStyle = 'rgba(120,140,170,0.35)'; g.beginPath(); g.roundRect(-0.75 * s, -0.7 * s, 1.5 * s, 0.9 * s, 0.2 * s); g.fill();
    g.fillStyle = 'rgba(120,140,170,0.25)'; g.beginPath(); g.roundRect(-0.72 * s, 1.8 * s, 1.44 * s, 0.6 * s, 0.2 * s); g.fill();
    if (lit) { glow(-0.55 * s, -1.75 * s, 2.6 * s, 'rgba(255,246,230,1)', 0.35); glow(0.55 * s, -1.75 * s, 2.6 * s, 'rgba(255,246,230,1)', 0.35); }
    g.restore(); };
  car(0.9 + ox, 0.9, '#2B323D', 'rgba(220,230,242,0.6)', true);
  if (o.blink > 0.01) { g.save(); g.globalAlpha = o.blink; g.fillStyle = '#FFB13B'; g.beginPath(); g.arc((0.05 + ox) * s, -1.5 * s, 0.22 * s, 0, TAU); g.arc((0.05 + ox) * s, 3.4 * s, 0.22 * s, 0, TAU); g.fill(); g.restore(); glow((0.05 + ox) * s, -1.5 * s, 1.4 * s, 'rgba(255,177,59,1)', 0.6 * o.blink); }
  const v = o.vis, vc = v > 0.5 ? 'rgba(220,230,242,0.85)' : RED;
  car(-LW + 0.9, off - 0.9, v > 0.5 ? '#2B323D' : '#3A1C20', vc, true, o.pulse || 0);
  if (o.miniTag) { g.save(); g.font = `600 ${Math.max(18, s * 0.42)}px Inter, Arial, sans-serif`; g.fillStyle = vc; g.textAlign = 'right'; g.textBaseline = 'middle'; g.fillText(v > 0.5 ? 'SEEN' : 'HIDDEN', (-LW - 0.4) * s, (off + 1.2) * s); g.restore(); }
  g.restore();
}
const voisineTV = off => [TV.cx + (-LW + 0.9) * TV.s, TV.cy + (off - 0.2) * TV.s];   // centre de la voisine dans la coupe (monde)

// ------------------------------------------------------------------ main gantée
function gloveSide(x, y, rot, s = 1, a = 1) {
  if (a < 0.01) return; g.save(); g.globalAlpha = a; g.translate(x, y); g.rotate(rot); g.scale(s, s);
  g.shadowColor = 'rgba(0,0,0,0.7)'; g.shadowBlur = 30; g.shadowOffsetY = 14;
  g.fillStyle = '#1C1F25'; g.fillRect(-72, 70, 144, 600);
  g.fillStyle = '#2F343C'; g.beginPath(); g.ellipse(0, 20, 82, 96, 0, 0, TAU); g.fill();
  for (let i = 0; i < 4; i++) { g.beginPath(); g.roundRect(-70 + i * 37, -118 + Math.abs(i - 1.5) * 12, 32, 116, 16); g.fill(); }
  g.beginPath(); g.roundRect(-124, -8, 34, 90, 16); g.fill();
  g.shadowColor = 'transparent'; g.strokeStyle = 'rgba(190,200,215,0.2)'; g.lineWidth = 3; g.beginPath(); g.ellipse(0, 20, 62, 72, 0, Math.PI * 1.1, Math.PI * 1.9); g.stroke();
  glow(-30, -40, 160, 'rgba(255,200,140,0.6)', 0.12);
  g.restore(); }
const bump = (k, a = 0.2, b = 0.75) => ss(0, a, k) * (1 - ss(b, 1, k));

// ------------------------------------------------------------------ rétro intérieur (résultat) : les phares en sortent par la gauche
const IM = { x: 300, y: 520, w: 480, h: 120 };
function insideMirror(t, al) {
  if (al < 0.01) return; const { x, y, w, h } = IM;
  g.save(); g.globalAlpha = al;
  g.fillStyle = '#0B0D11'; g.beginPath(); g.roundRect(x - 14, y - 14, w + 28, h + 28, 40); g.fill();
  g.save(); g.beginPath(); g.roundRect(x, y, w, h, 30); g.clip(); g.fillStyle = lin(0, y, 0, y + h, [[0, '#0F1520'], [1, '#06080B']]); g.fillRect(x, y, w, h);
  const px = lerp(x + w * 0.55, x - 120, sm(R0 + 0.4, T_SLIDE + 0.75, t)), sc = lerp(0.5, 1.1, sm(R0, T_SLIDE + 0.75, t));
  for (const sx of [-1, 1]) { glow(px + sx * 50 * sc, y + h * 0.62, 90 * sc, 'rgba(255,246,230,1)', 0.9); g.fillStyle = HEAD; g.beginPath(); g.ellipse(px + sx * 50 * sc, y + h * 0.62, 16 * sc, 7 * sc, 0, 0, TAU); g.fill(); }
  g.restore(); g.strokeStyle = 'rgba(190,205,225,0.3)'; g.lineWidth = 3; g.beginPath(); g.roundRect(x, y, w, h, 30); g.stroke();
  g.restore();
}

const OBJET = {
  // la lumière EST la voiture cachée : ses phares par la gauche du rétro, puis la voisine dans la coupe
  lumiere: s => s.phase === 'mecanisme' ? { x: voisineTV(4.2)[0], y: voisineTV(4.2)[1], r: 1100, couleur: 'rgba(255,240,220,0.9)' }
                                         : { x: 140, y: 1000, r: 1250, couleur: 'rgba(255,240,220,0.9)' },
  danger: { x: voisineTV(4.2)[0], y: voisineTV(4.2)[1] },
  points: { resultat: [GX + M.w * 0.35, GY + M.h * 0.62] },
  cadres: { ouverture: [560, 930], croyance: [560, 930], mecanisme: [540, 960], geste: [560, 930] },
  inserts: {
    pic(t, s, R) {                                                  // la conséquence : la voiture du trou, phares et klaxon, à la vitre
      g.fillStyle = '#06070A'; g.fillRect(-R, -R, 2 * R, 2 * R);
      const k = sm(-0.02, 0.25, s.depuisPic), sc = lerp(0.8, 1.15, k);
      g.fillStyle = '#0E1116'; g.beginPath(); g.roundRect(-120 * sc, -20 * sc, 240 * sc, 110 * sc, 26 * sc); g.fill();
      for (const sx of [-1, 1]) { glow(sx * 70 * sc, 20 * sc, 150 * sc, 'rgba(255,246,230,1)', 1); g.fillStyle = HEAD; g.beginPath(); g.ellipse(sx * 70 * sc, 20 * sc, 34 * sc, 15 * sc, 0, 0, TAU); g.fill(); }
      g.strokeStyle = RED; g.lineWidth = 6; g.lineCap = 'round';
      for (let i = 0; i < 3; i++) { const r = 60 + i * 26 + 20 * ((s.depuisPic * 3 + i / 3) % 1); g.globalAlpha = 0.9 - i * 0.25; g.beginPath(); g.arc(0, -70, r, Math.PI * 1.2, Math.PI * 1.8); g.stroke(); }
      g.globalAlpha = 1; g.font = '700 26px Inter, Arial, sans-serif'; g.fillStyle = ICE; g.textAlign = 'center'; g.fillText('HONK', 0, 118);
    },
  },
  ancres: {                                                         // où est chaque chose nommée (le chef y pose l'étiquette, au mot)
    mirror: (s, ph) => s.phase === 'geste' && s.t >= R0 ? [IM.x + IM.w / 2, IM.y + IM.h] : [GX + 110, GY + 30],
    car: (s, ph) => {
      const w = monde(s.t, s);
      if (s.phase === 'ouverture') return [GX - 60, M.cy + 110];                       // sa lumière, hors de tout miroir
      if (s.phase === 'mecanisme') return [voisineTV(w.off)[0], voisineTV(w.off)[1] + 1.6 * TV.s];
      if (w.res) { const p = voisineDansMiroir(1, lerp(9, 4.4, w.kk), 0.35); return w.kk > 0.15 ? [p.x, p.y - 30 * p.s] : [IM.x + 40, IM.y + IM.h * 0.6]; }
      const d = DOOR(w.a); return d > 26 ? [GX + M.w - d / 2, M.cy - 120] : null;      // notre portière dans le miroir ; partie, plus d'étiquette
    },
    strip: () => [TV.cx - 18, TV.cy + 2.6 * TV.s],
    lane: () => [TV.cx + (-LW * 1.12) * TV.s, TV.cy + 8.5 * TV.s],
    gap: (s) => { const w = monde(s.t, s); return [voisineTV(w.off)[0], voisineTV(w.off)[1] - 2.0 * TV.s]; },
    head: () => [950, 640],
  },
  jauge(t, s, al) {                                                 // T2 : part de la voisine visible, vue de dessus en petit + %
    const w = monde(t, s), v = w.vis;
    g.save(); g.globalAlpha = al;
    if (s.phase === 'mecanisme') {                                  // la coupe EST la vue de dessus : seulement le pourcentage
      g.font = '600 28px Inter, Arial, sans-serif'; g.fillStyle = LINE; g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillText('IN YOUR MIRRORS', 90, 130);
      g.font = '800 96px Inter, Arial, sans-serif'; g.fillStyle = v > 0.5 ? ICE : RED; g.fillText(`${Math.round(v * 100)} %`, 84, 220);
    } else {
      g.fillStyle = 'rgba(4,6,9,0.78)'; g.beginPath(); g.roundRect(130, 120, 820, 330, 18); g.fill();
      g.strokeStyle = 'rgba(220,230,242,0.28)'; g.lineWidth = 2; g.stroke();
      g.save(); g.beginPath(); g.roundRect(150, 140, 380, 290, 12); g.clip(); topView(t, 400, 190, 22, { a: w.a, off: w.res ? w.off : 4.2, vis: v, cones: 1 }); g.restore();
      g.font = '600 28px Inter, Arial, sans-serif'; g.fillStyle = LINE; g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillText('IN YOUR MIRRORS', 570, 210);
      g.font = '800 120px Inter, Arial, sans-serif'; g.fillStyle = v > 0.5 ? ICE : RED; g.fillText(`${Math.round(v * 100)} %`, 565, 330);
    }
    g.restore();
  },
  exterieur(t, s) {
    const w = monde(t, s);
    if (s.phase === 'ouverture') {                                  // les phares d'une voiture qu'aucun miroir ne montre
      const spill = (0.55 + 0.45 * cl((s.menace - 0.3) / 0.14)) * (0.85 + 0.15 * Math.sin(t * 5)) + 0.25 * s.ressortPas;
      mirror(t, 0, { spill });
    } else if (s.phase === 'croyance') {                            // « I set my mirrors » : la main règle la glace vers l'intérieur, sur le mot
      const kSet = s.k('act_set', 0, 1.0), push = sm(-0.5, 0, s.t - EVT('act_set')) * (1 - sm(1.2, 1.8, s.t - EVT('act_set')));
      const e = (DK.textes.etiquettes || []).find(e => e.ancre === 'car' && e.phase === 'croyance');   // « my own car » : la bande cerclée au mot
      mirror(t, w.a, { spill: 0.55, doorHi: e ? sm(e.a, e.a + 0.3, t) * (1 - sm(e.b, e.b + 0.4, t)) : 0 });
      gloveSide(lerp(300, 260, kSet), lerp(1500, 1010, push), -0.25, 0.8, push);
    } else if (!w.res) {                                            // « Rest your head… turn the mirror out until your car just disappears »
      const rest = s.k('act_rest', 0, 0.4) * (1 - sm(T_TURN + 0.4, T_TURN + 0.9, t));
      mirror(t, w.a, { window: rest, flash: s.k('act_disappear', 0, 0.12) * (1 - sm(0.15, 0.6, t - T_GONE)) });
      const push = ss(T_TURN - 0.4, T_TURN, t) * (1 - ss(T_GONE - 0.1, T_GONE + 0.4, t));
      gloveSide(lerp(860, 900, w.a), lerp(1560, 1060, push), 0.22, 0.8, push);
      const ra = ss(T_TURN, T_TURN + 0.3, t) * (1 - ss(T_GONE - 0.3, T_GONE, t));
      if (ra > 0.01) { g.save(); g.globalAlpha = ra; g.strokeStyle = LINE; g.lineWidth = 3; g.beginPath(); g.arc(M.cx, M.cy - 380, 220, Math.PI * 1.15, Math.PI * 1.85); g.stroke();
        const ex = M.cx + Math.cos(Math.PI * 1.15) * 220, ey = M.cy - 380 + Math.sin(Math.PI * 1.15) * 220; g.fillStyle = LINE; g.beginPath(); g.moveTo(ex - 6, ey - 14); g.lineTo(ex - 20, ey + 10); g.lineTo(ex + 10, ey + 6); g.fill(); g.restore(); }
    } else {                                                        // résultat : la voiture glisse du rétro intérieur dans celui-ci, sans trou
      mirror(t, 1, { seen: w.kk, off: lerp(9, 4.4, w.kk), xEnd: 0.35 });
      insideMirror(t, ss(R0, R0 + 0.3, t) * (1 - ss(R1 - 0.2, R1 + 0.2, t)));
    }
  },
  coupe(t, s) {                                                     // la portière mange le cône du rétro ; une voiture entière tient dans le trou
    const w = monde(t, s);
    g.fillStyle = '#05070A'; g.fillRect(-200, -200, 1480, 2320);
    topView(t, TV.cx, TV.cy, TV.s, { a: 0, off: w.off, vis: w.vis, drift: w.drift, blink: w.blink, miniTag: true,
      cones: sm(DK.revele[0] - 0.1, DK.revele[0] + 0.4, t), doorHi: Math.max(s.k('act_eat', 0, 0.3), sm(DK.revele[0] + 0.3, DK.revele[0] + 0.6, t) * 0.6),
      lane: s.k('act_eat', 0, 0.4) * (1 - sm(1.4, 2.0, t - (EVT('act_eat') || 0))), pulse: bump(s.k('act_fit', 0, 0.6)) });
    if (s.pic > 0) {                                                // ses phares en plein cadre : la lumière vient de la voiture cachée
      const [hx, hy] = voisineTV(w.off); g.save(); g.globalCompositeOperation = 'lighter';
      g.fillStyle = rad(hx, hy - 200, 0, 1300, [[0, `rgba(255,248,235,${0.9 * s.pic})`], [0.35, `rgba(255,236,210,${0.55 * s.pic})`], [1, 'rgba(255,200,160,0)']]); g.fillRect(-200, -200, 1480, 2320); g.restore();
    }
  },
};
