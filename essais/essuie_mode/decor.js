// Décors et objets du Reel « le mode caché des essuie-glaces » (en_ep107_wipermode).
// Partagé par cles.html (images clés) et film.html. Dépend de tools/univers_canvas.js (lin, rad, rr, ss, spline…).
// Le dehors est une petite scène 3D projetée (bas du pare-brise, bord arrière du capot, bras d'essuie-glace) : le bras
// tourne vraiment autour de sa charnière, et le contact avec le bord du capot est calculé, pas posé à la main.
const poly = (pts, fill, stroke, lw) => { g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); if (fill) { g.fillStyle = fill; g.fill(); } if (stroke) { g.strokeStyle = stroke; g.lineWidth = lw || 2; g.stroke(); } };
const ell = (x, y, a, b, rot, fill) => { g.beginPath(); g.ellipse(x, y, a, b, rot, 0, TAU); g.fillStyle = fill; g.fill(); };
function glow(x, y, r, col, a = 1) { if (a < 0.01) return; g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = Math.min(1, a); g.fillStyle = rad(x, y, 0, r, [[0, col], [1, 'rgba(0,0,0,0)']]); g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore(); }
let seed = 7; const rn = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

// ------------------------------------------------------------------ le dehors, en 2,5D
// Vue de trois quarts, debout devant l'aile gauche, la nuit. Le pare-brise occupe le haut, le bord arrière du capot
// (LIP) passe juste sous le pied du pare-brise : au centre il couvre le pied des balais, à gauche (coin du capot) il
// descend et laisse le bout du balai dégagé. Un bras : racine R (cachée sous le capot), direction D au repos, U vers le
// haut du verre, N vers le spectateur (lever le bras = le bout vient vers nous, donc vers le bas de l'image).
const nrm = (x, y) => { const l = Math.hypot(x, y); return [x / l, y / l]; };
const D0 = nrm(-1, 0.13), U0 = nrm(0.30, -1), N0 = [-0.22, -0.97];
const ARMS = [{ R: [720, 1068], L: 480 }, { R: [1240, 1004], L: 460 }];   // conducteur (le nôtre), passager (au bord droit)
const lipY = x => 1046 - 0.235 * (x - 770) + 0.00012 * (x - 770) * (x - 770);   // bord du capot à l'écran
const glassY = x => 1088 - 0.13 * (x - 770);                                      // pied du pare-brise
// point du bras à la distance r : th = rotation dans le plan du verre, ph = levée vers le spectateur
function armAt(i, th, ph, r) {
  const A = ARMS[i], dx = Math.cos(th) * D0[0] + Math.sin(th) * U0[0] * 0.92, dy = Math.cos(th) * D0[1] + Math.sin(th) * U0[1] * 0.92;
  const c = Math.cos(ph), s = Math.sin(ph), k = 1 + 0.35 * s * r / A.L;   // la perspective grossit ce qui vient vers nous
  return [A.R[0] + r * (c * dx + s * N0[0] * 0.82), A.R[1] + r * (c * dy + s * N0[1] * 0.82), k];
}
// la levée s'arrête quand le bras touche le bord du capot : seulement si le bras est couché sous le bord (th petit)
function liftLimit(i, th) {
  // couché sous le bord (th petit), la charnière bute contre la tranche du capot après ~13° : mesuré sur la géométrie
  // (le pied du bras est 2-3 cm sous le bord) ; en position service, le bras est sorti de dessous et se lève librement
  if (th > 0.45) return { ph: 1.2, x: null };
  const x = ARMS[i].R[0] - 110; return { ph: 0.5, x, y: lipY(x) };
}
function sky() {
  g.fillStyle = lin(0, 0, 0, 1920, [[0, '#08101C'], [0.5, '#121C2A'], [1, '#0A0E15']]); g.fillRect(0, 0, 1080, 1920);
}
function flakes(t, n = 110, sd = 3, a = 1) {
  seed = sd;
  for (let i = 0; i < n; i++) {
    const x0 = rn() * 1180 - 50, sp = 40 + rn() * 90, r = 1.6 + rn() * 4.4, ph = rn() * 1920;
    const y = (ph + t * sp) % 2000 - 40, x = x0 + Math.sin(t * 0.9 + i) * 14;
    ell(x, y, r, r, 0, `rgba(236,243,255,${(0.25 + rn() * 0.55) * a})`);
  }
}
function snowTex(sd, a, x0, y0, w, h, n = 380) {
  seed = sd; for (let i = 0; i < n; i++) { const x = x0 + rn() * w, y = y0 + rn() * h, r = 1 + rn() * 3.2; ell(x, y, r, r * 0.7, 0, rn() < 0.5 ? `rgba(255,255,255,${a * 0.7})` : `rgba(150,170,195,${a * 0.35})`); }
}
// la voiture entière doit se lire au plan large (juge aveugle du 25/11 : 0/4, le verre sans cadre se lisait « vu de
// l'intérieur ») : pare-brise borné par le toit et les deux montants, rétro extérieur, capot entre deux ailes, la rue derrière
const GL = { TL: [250, 330], TR: [1390, 230], BR: [1480, glassY(1480)], BL: [40, glassY(40)] };
function street(t) {
  // façade de la maison derrière la voiture, fenêtres chaudes, lampe du porche ; neige au sol de part et d'autre
  g.fillStyle = lin(0, -1400, 0, 900, [[0, '#0A111C'], [1, '#16212F']]); g.fillRect(-1200, -1600, 3600, 2600);
  for (let k = 0; k < 9; k++) { const x = -700 + k * 330, y = -620 + (k % 2) * 40; rr(x, y, 150, 190, 8, k % 3 === 1 ? '#6E5A33' : '#C9974A'); rr(x + 70, y, 10, 190, 0, '#2A2418'); rr(x, y + 90, 150, 10, 0, '#2A2418'); glow(x + 75, y + 95, 220, 'rgba(255,190,110,0.10)'); }
  g.fillStyle = '#0C131D'; g.fillRect(-1200, -320, 3600, 40);
  glow(160, -220, 360, 'rgba(255,196,120,0.30)'); glow(160, -220, 50, 'rgba(255,236,200,0.95)');
  g.fillStyle = lin(0, 300, 0, 2200, [[0, '#56657A'], [1, '#8E9CB0']]); g.fillRect(-1200, 250, 3600, 2200);
  snowTex(41, 0.6, -1200, 250, 3600, 1900, 900);
}
function windshield(t) {
  street(t);
  // toit enneigé au-dessus du pare-brise
  poly([[GL.TL[0] - 60, GL.TL[1] + 6], [GL.TR[0] + 60, GL.TR[1] + 6], [GL.TR[0] + 20, GL.TR[1] - 130], [GL.TL[0] - 20, GL.TL[1] - 120]], '#1B283B');
  poly([[GL.TL[0] - 30, GL.TL[1] - 112], [GL.TR[0] + 30, GL.TR[1] - 122], [GL.TR[0] - 10, GL.TR[1] - 175], [GL.TL[0] + 10, GL.TL[1] - 165]], '#C9D4E2');
  // verre : reflet de la rue (maisons, lampe du porche), neige fine posée, plus épaisse en bas
  g.save(); poly([GL.TL, GL.TR, GL.BR, GL.BL]); g.clip();
  g.fillStyle = lin(0, 0, 0, 1100, [[0, '#141D2B'], [0.7, '#1C293A'], [1, '#243449']]); g.fillRect(-200, -200, 1500, 1400);
  // intérieur deviné derrière le verre : planche de bord, volant, appuie-têtes, rétroviseur intérieur
  // (c'est ce qui dit « pare-brise » au premier coup d'œil : sans lui, le verre se lit comme un ciel)
  g.save(); g.globalAlpha = 0.5;
  rr(150, 690, 190, 230, 60, '#111A26'); rr(830, 650, 180, 220, 60, '#111A26');               // appuie-têtes
  rr(120, 900, 260, 260, 40, '#0F1722'); rr(800, 860, 250, 280, 40, '#0F1722');               // dossiers
  g.beginPath(); g.moveTo(-200, 990); g.bezierCurveTo(300, 930, 800, 900, 1300, 880); g.lineTo(1300, 1200); g.lineTo(-200, 1200); g.closePath();
  g.fillStyle = lin(0, 880, 0, 1090, [[0, '#141D2A'], [1, '#090E15']]); g.fill();             // planche de bord
  g.strokeStyle = 'rgba(120,150,190,0.30)'; g.lineWidth = 4; g.beginPath(); g.moveTo(-200, 990); g.bezierCurveTo(300, 930, 800, 900, 1300, 880); g.stroke();
  g.strokeStyle = '#080C12'; g.lineWidth = 34; g.beginPath(); g.ellipse(380, 1010, 205, 120, -0.05, Math.PI * 1.02, Math.PI * 1.98); g.stroke();   // jante du volant
  g.strokeStyle = 'rgba(120,150,190,0.25)'; g.lineWidth = 5; g.beginPath(); g.ellipse(380, 996, 205, 118, -0.05, Math.PI * 1.08, Math.PI * 1.92); g.stroke();
  g.fillStyle = '#080C12'; g.fillRect(712, 330, 16, 120); rr(590, 440, 260, 74, 22, '#0A0F16');   // rétroviseur intérieur
  g.strokeStyle = 'rgba(140,170,210,0.35)'; g.lineWidth = 4; g.beginPath(); g.moveTo(610, 448); g.lineTo(830, 448); g.stroke();
  g.restore();
  // reflet : façades et fenêtres chaudes, la lampe du porche
  g.save(); g.filter = 'blur(9px)'; g.globalAlpha = 0.34; poly([[240, 640], [760, 600], [760, 960], [240, 1000]], '#2C3A50');
  [[300, 700], [420, 690], [560, 680], [300, 830], [560, 810], [680, 670]].forEach(([x, y], i) => rr(x, y, 70, 80, 5, i % 2 ? '#8E7642' : '#E9B65A')); g.restore();
  glow(640, 640, 200, 'rgba(255,196,120,0.35)'); glow(640, 640, 40, 'rgba(255,232,190,0.85)');
  g.save(); g.globalCompositeOperation = 'lighter'; g.fillStyle = lin(200, 0, 900, 1000, [[0, 'rgba(255,200,140,0)'], [0.48, 'rgba(255,210,160,0.10)'], [0.55, 'rgba(255,225,190,0.16)'], [0.62, 'rgba(255,200,140,0)']]); g.fillRect(-200, -200, 1500, 1400); g.restore();
  // neige posée sur le verre
  g.fillStyle = lin(0, 300, 0, 1080, [[0, 'rgba(205,218,236,0.04)'], [1, 'rgba(205,218,236,0.22)']]); g.fillRect(-200, -200, 1500, 1400);
  snowTex(17, 0.55, -100, 200, 1300, 900, 420);
  g.restore();
  // montants (A) gauche et droit, liseré clair
  poly([[GL.TL[0] - 70, GL.TL[1] - 10], GL.TL, GL.BL, [GL.BL[0] - 120, GL.BL[1] + 20]], '#141F2E');
  poly([GL.TR, [GL.TR[0] + 70, GL.TR[1] - 10], [GL.BR[0] + 120, GL.BR[1] + 20], GL.BR], '#141F2E');
  g.strokeStyle = 'rgba(160,190,225,0.45)'; g.lineWidth = 6; g.beginPath(); g.moveTo(GL.TL[0], GL.TL[1]); g.lineTo(GL.BL[0], GL.BL[1]); g.moveTo(GL.TR[0], GL.TR[1]); g.lineTo(GL.BR[0], GL.BR[1]); g.stroke();
  g.strokeStyle = 'rgba(160,190,225,0.30)'; g.beginPath(); g.moveTo(GL.TL[0], GL.TL[1]); g.lineTo(GL.TR[0], GL.TR[1]); g.stroke();
  // rétroviseur extérieur gauche, neige dessus
  poly([[GL.BL[0] - 90, GL.BL[1] - 120], [GL.BL[0] - 330, GL.BL[1] - 170], [GL.BL[0] - 360, GL.BL[1] - 40], [GL.BL[0] - 110, GL.BL[1] - 20]], '#1B283B');
  poly([[GL.BL[0] - 110, GL.BL[1] - 122], [GL.BL[0] - 330, GL.BL[1] - 170], [GL.BL[0] - 320, GL.BL[1] - 190], [GL.BL[0] - 120, GL.BL[1] - 140]], '#C9D4E2');
  glow(GL.BL[0] - 330, GL.BL[1] - 90, 40, 'rgba(255,170,60,0.6)');
  // grille d'auvent sombre sous le pied du verre
  g.fillStyle = '#06080B'; g.beginPath(); g.moveTo(GL.BL[0] - 20, glassY(GL.BL[0] - 20)); g.lineTo(GL.BR[0] + 20, glassY(GL.BR[0] + 20)); g.lineTo(GL.BR[0] + 20, lipY(GL.BR[0] + 20) + 40); g.lineTo(GL.BL[0] - 20, lipY(GL.BL[0] - 20) + 40); g.closePath(); g.fill();
  for (let x = 120; x < 1100; x += 34) { g.strokeStyle = '#11151B'; g.lineWidth = 6; g.beginPath(); g.moveTo(x, glassY(x) + 8); g.lineTo(x - 8, glassY(x) + 26); g.stroke(); }
}
function hoodPanel(t, warm = 0) {
  // la tôle bleu nuit sous le bord, la neige qui la couvre plus bas ; reflet du porche
  const pts = []; for (let x = -20; x <= 1560; x += 20) pts.push([x, lipY(x)]);
  // ailes : tôle plus sombre de part et d'autre du capot, la fente entre les deux
  poly([[-20, lipY(-20)], [-160, lipY(-160) + 30], [-760, 2300], [-560, 2300]], '#162236');
  poly([[1560, lipY(1560)], [1700, lipY(1700) + 30], [2400, 2300], [2200, 2300]], '#162236');
  const hood = pts.concat([[2200, 2300], [-560, 2300]]);
  g.save(); poly(hood); g.clip();
  poly(hood, lin(0, 1000, 0, 1920, [[0, '#2F4565'], [0.35, '#1F3049'], [1, '#0F1825']]));
  glow(420, 1300, 520, 'rgba(255,190,120,0.13)');
  g.save(); g.globalCompositeOperation = 'lighter'; g.fillStyle = lin(250, 1100, 700, 1500, [[0, 'rgba(255,200,150,0)'], [0.5, 'rgba(255,210,170,0.10)'], [1, 'rgba(255,200,150,0)']]); poly(hood); g.fill(); g.restore();
  // neige épaisse plus bas sur le capot, avec un bourrelet ; une bande de tôle libre près du bord (chaude, mouillée)
  const sn = []; for (let x = -600; x <= 2200; x += 20) sn.push([x, lipY(x) + 250 + 14 * Math.sin(x * 0.012) + 6 * Math.sin(x * 0.037)]);
  poly(sn.concat([[2200, 2300], [-600, 2300]]), lin(0, 1300, 0, 1920, [[0, '#9FAEC2'], [1, '#5E6C82']]));
  g.save(); poly(sn.concat([[2200, 2300], [-600, 2300]])); g.clip(); snowTex(29, 0.8, -600, 1150, 2800, 1100, 900); g.restore();
  g.strokeStyle = 'rgba(255,255,255,0.85)'; g.lineWidth = 9; g.beginPath(); sn.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.stroke();
  // gouttes sur la bande libre
  seed = 61; for (let i = 0; i < 40; i++) { const x = rn() * 1100, y = lipY(x) + 18 + rn() * 90; ell(x, y, 3 + rn() * 4, 2 + rn() * 3, 0, 'rgba(200,220,245,0.35)'); }
  // la balayette à neige posée dans la neige du capot (on allait déneiger)
  g.save(); g.translate(820, lipY(820) + 560); g.rotate(-0.30);
  rr(-260, -16, 330, 32, 14, '#3E5068'); rr(-260, -16, 330, 10, 6, 'rgba(255,255,255,0.18)');
  rr(70, -46, 60, 92, 10, '#1A1F27'); for (let k = 0; k < 9; k++) { g.strokeStyle = '#2A313B'; g.lineWidth = 6; g.beginPath(); g.moveTo(130, -40 + k * 10); g.lineTo(190, -44 + k * 11); g.stroke(); }
  rr(-140, -40, 120, 26, 10, 'rgba(235,242,252,0.85)');
  g.restore();
  g.restore();
  // fentes capot / ailes
  g.strokeStyle = '#05080D'; g.lineWidth = 8; g.beginPath(); g.moveTo(-20, lipY(-20)); g.lineTo(-560, 2300); g.moveTo(1560, lipY(1560)); g.lineTo(2200, 2300); g.stroke();
  g.strokeStyle = 'rgba(150,180,220,0.35)'; g.lineWidth = 3; g.beginPath(); g.moveTo(-10, lipY(-10) + 4); g.lineTo(-545, 2300); g.moveTo(1550, lipY(1550) + 4); g.lineTo(2185, 2300); g.stroke();
  // la tranche du bord : liseré clair + ombre sous le bord
  g.strokeStyle = 'rgba(0,0,0,0.6)'; g.lineWidth = 18; g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], p[1] - 6) : g.moveTo(p[0], p[1] - 6)); g.stroke();
  g.strokeStyle = '#7C98BC'; g.lineWidth = 5; g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.stroke();
}
// le bras et son balai, entre r0 et r1 (pour dessiner séparément ce qui passe sous le capot)
function armDraw(i, th, ph, r0, r1, frost = 0) {
  const A = ARMS[i], n = 30, P0 = [];
  for (let k = 0; k <= n; k++) P0.push(armAt(i, th, ph, r0 + (r1 - r0) * k / n));
  const off = (p, d) => { const a = armAt(i, th, ph, 0), b = armAt(i, th, ph, A.L); const v = nrm(b[0] - a[0], b[1] - a[1]); return [p[0] - v[1] * d * p[2], p[1] + v[0] * d * p[2]]; };
  const line = (pts, w, col, dd) => { g.strokeStyle = col; g.beginPath(); pts.forEach((p, k) => { const q = off(p, dd); k ? g.lineTo(q[0], q[1]) : g.moveTo(q[0], q[1]); }); g.lineWidth = w * (pts[0][2] + pts[pts.length - 1][2]) / 2; g.stroke(); };
  g.lineCap = 'round'; g.lineJoin = 'round';
  // balai : du tiers du bras au bout, côté verre (au-dessus à l'écran) ; caoutchouc + monture + reflet
  const bl = P0.filter((p, k) => (r0 + (r1 - r0) * k / n) > A.L * 0.18);
  if (bl.length > 1) { line(bl, 44, '#05070A', -16); line(bl, 24, '#232A33', -20); line(bl, 7, '#6F7A88', -27);
    if (frost > 0) line(bl, 10, `rgba(235,242,252,${0.8 * frost})`, -30); }
  // bras métallique : noir, arête claire
  line(P0, 32, '#0A0D12', 0); line(P0, 10, '#5A6575', -7); line(P0, 3, 'rgba(200,215,235,0.55)', -10);
  // pièce de fixation du balai au bout
  const e = armAt(i, th, ph, A.L * 0.62); if (r0 < A.L * 0.62 && r1 > A.L * 0.62) { const q = off(e, -12); rr(q[0] - 26 * e[2], q[1] - 16 * e[2], 52 * e[2], 32 * e[2], 8, '#1A1F27'); }
}
function chipMark(c) {
  if (c.a < 0.01) return; const x = c.x, y = lipY(x) + 4;
  g.save(); g.globalAlpha = c.a;
  // éclat : la peinture bleue partie, l'apprêt gris clair dessous, bord sombre (lu comme un trou, pas comme un flocon)
  poly([[x - 40, y + 6], [x - 16, y - 14], [x + 10, y - 10], [x + 34, y - 15], [x + 40, y + 9], [x + 12, y + 20], [x - 18, y + 16]], '#0A111B');
  poly([[x - 32, y + 5], [x - 13, y - 9], [x + 9, y - 6], [x + 28, y - 10], [x + 32, y + 7], [x + 10, y + 14], [x - 15, y + 11]], '#B9C0C8');
  poly([[x - 10, y + 2], [x + 6, y - 2], [x + 14, y + 6], [x - 2, y + 8]], '#7E5F49');
  g.restore();
  if (c.ring > 0.01) { g.save(); g.globalAlpha = c.ring; g.strokeStyle = ORANGE; g.lineWidth = 8; g.beginPath(); g.arc(x, y, 66 + 18 * (1 - c.ring), 0, TAU); g.stroke(); g.restore(); }
}
function chipBurst(x, k) {
  if (k <= 0 || k >= 1) return; const y = lipY(x);
  seed = 77; for (let i = 0; i < 16; i++) { const an = -Math.PI * (0.1 + 0.8 * rn()), sp = (70 + rn() * 190) * k, gy = 300 * k * k;
    g.save(); g.translate(x + Math.cos(an) * sp, y + Math.sin(an) * sp + gy); g.rotate(rn() * 6 + k * 9); g.globalAlpha = 1 - k;
    g.fillStyle = i % 3 ? '#2E4566' : '#9AA3AE'; g.fillRect(-7, -4, 14, 8); g.restore(); }
  glow(x, y, 150 * (1 - k), 'rgba(255,240,220,0.95)', 1 - k);
}
// la grande écaille qui saute et glisse sur le capot (k de 0 à 1 sur ~1,6 s), puis reste posée
function bigFlake(x, k) {
  if (k <= 0) return; const kk = Math.min(1, k), y0 = lipY(x);
  const px = x + 90 * kk, py = y0 - 120 * Math.sin(Math.PI * Math.min(1, kk * 1.8)) * (kk < 0.55 ? 1 : 0) + 230 * Math.max(0, kk - 0.3) / 0.7;
  g.save(); g.translate(px, py); g.rotate(kk * 7.5);
  poly([[-26, -8], [-6, -18], [24, -10], [20, 12], [-12, 16]], '#2F4565'); poly([[-26, -8], [-6, -18], [24, -10], [20, 12], [-12, 16]], null, '#B9C0C8', 4);
  g.restore();
}
function xrayLip(o) {
  // la tôle s'efface sur une bande au-dessus du pied des bras : on voit la racine cachée sous le bord
  const a = o.xray; if (a < 0.01) return;
  const top = [], bot = []; for (let x = 420; x <= 1000; x += 20) { top.push([x, lipY(x)]); bot.unshift([x, lipY(x) + 70]); }
  g.save(); g.globalAlpha = 0.82 * a; poly(top.concat(bot), '#0B121C'); g.restore();
  g.save(); g.globalAlpha = a;
  const R = ARMS[0].R, pv = [R[0] + 24, R[1] + 30];
  g.strokeStyle = '#59616D'; g.lineWidth = 26; g.lineCap = 'round'; g.beginPath(); g.moveTo(pv[0], pv[1]); g.lineTo(R[0], R[1]); g.stroke();
  ell(pv[0], pv[1], 34, 22, 0, '#66707D'); ell(pv[0], pv[1], 13, 9, 0, '#1A1F27');
  // la partie du bras couchée sous la tôle, en clair
  const lim = o.limR || 0;
  for (let r = 0; r < 90; r += 6) { const p = armAt(0, o.th || 0, o.ph || 0, r), q = armAt(0, o.th || 0, o.ph || 0, r + 6); { g.strokeStyle = 'rgba(170,185,205,0.9)'; g.lineWidth = 12; g.beginPath(); g.moveTo(p[0], p[1]); g.lineTo(q[0], q[1]); g.stroke(); } }
  g.strokeStyle = ORANGE; g.lineWidth = 7; g.setLineDash([24, 14]); g.beginPath(); top.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.stroke(); g.setLineDash([]);
  g.restore();
}
// o : { arms: [{th, ph}, {th, ph}], xray, chips, burst: {x, k} }
function outside(t, o) {
  const cz = o.cam || [2.0, 470, 1090];
  g.setTransform(1, 0, 0, 1, 0, 0); sky();
  g.setTransform(cz[0], 0, 0, cz[0], 540 - cz[1] * cz[0], 960 - cz[2] * cz[0]); windshield(t);
  const parts = o.arms.map((a, i) => {
    // ce qui est sous le bord du capot (racine) se dessine avant la tôle ; le reste après
    let rc = 0; for (let r = 0; r <= ARMS[i].L; r += 4) { const p = armAt(i, a.th, a.ph, r); if (p[1] > lipY(p[0]) - 3) rc = r; else if (r > 40) break; }
    return { i, a, rc };
  });
  parts.forEach(p => { if (p.rc > 0) armDraw(p.i, p.a.th, p.a.ph, 0, p.rc + 4, p.a.frost); });
  hoodPanel(t);
  parts.forEach(p => armDraw(p.i, p.a.th, p.a.ph, p.rc, ARMS[p.i].L, p.a.frost));
  (o.chips || []).forEach(chipMark);
  if (o.burst) { chipBurst(o.burst.x, o.burst.k); bigFlake(o.burst.x, o.burst.k * 0.55 / 1.6); }
  if (o.xray) xrayLip({ xray: o.xray, th: o.arms[0].th, ph: o.arms[0].ph });
}
function handTip(i, th, ph, sq, rr0 = 0.97, ks = 1) {
  const A = ARMS[i], p = armAt(i, th, ph, A.L * rr0), q = armAt(i, th, ph, A.L * rr0 - 60);
  const rot = Math.atan2(p[1] - q[1], p[0] - q[0]) + Math.PI;
  gripHand(p[0], p[1] - 12 * p[2], rot, 0.62 * p[2] * ks, sq);
}

// ------------------------------------------------------------------ la main gantée qui tient le balai
// (x, y) = point de prise ; rot = angle du bras à l'écran ; la manche rouge part vers le bas à gauche (le spectateur)
function gripHand(x, y, rot, sc = 1, squeeze = 0) {
  g.save(); g.translate(x, y); g.rotate(rot); g.scale(sc, sc);
  const M1 = '#5B6372', M2 = '#3C434F', M3 = '#7D8696';
  // manche rouge et poignet (derrière)
  g.save(); g.rotate(-rot + 0.55);
  g.fillStyle = lin(0, 120, 0, 900, [[0, '#B8352B'], [1, '#6E1A15']]); poly([[-120, 150], [150, 130], [300, 900], [-160, 950]], g.fillStyle);
  g.strokeStyle = 'rgba(0,0,0,0.25)'; g.lineWidth = 6; g.beginPath(); g.moveTo(10, 200); g.quadraticCurveTo(70, 450, 50, 800); g.stroke();
  rr(-125, 70, 270, 100, 34, '#4A515E'); g.strokeStyle = 'rgba(0,0,0,0.3)'; g.lineWidth = 4; for (let i = 0; i < 9; i++) { g.beginPath(); g.moveTo(-104 + i * 29, 76); g.lineTo(-104 + i * 29, 164); g.stroke(); }
  g.restore();
  // moufle enroulée sur le balai : corps au-dessus, pouce dessous
  g.fillStyle = lin(-120, -150, 140, 90, [[0, M3], [0.5, M1], [1, M2]]);
  g.beginPath(); g.moveTo(-120, 30); g.bezierCurveTo(-150, -70, -90, -150 + squeeze * 10, 10, -150 + squeeze * 10); g.bezierCurveTo(110, -150, 150, -60, 130, 10); g.bezierCurveTo(120, 70, 40, 95, -30, 95); g.bezierCurveTo(-90, 95, -112, 70, -120, 30); g.closePath(); g.fill();
  g.strokeStyle = 'rgba(255,255,255,0.12)'; g.lineWidth = 4; for (let i = 0; i < 6; i++) { g.beginPath(); g.moveTo(-100 + i * 40, -130); g.quadraticCurveTo(-92 + i * 40, -20, -100 + i * 38, 80); g.stroke(); }
  [[60, -40]].forEach(([fx, fy]) => { g.strokeStyle = 'rgba(240,244,250,0.75)'; g.lineWidth = 4; for (let k = 0; k < 3; k++) { const an = k * Math.PI / 3; g.beginPath(); g.moveTo(fx - Math.cos(an) * 13, fy - Math.sin(an) * 13); g.lineTo(fx + Math.cos(an) * 13, fy + Math.sin(an) * 13); g.stroke(); } });
  // pli des doigts qui serrent
  // séparation du pouce, dressé sur le côté (sans elle, la moufle ronde se lisait comme un visage)
  g.fillStyle = lin(-170, -120, -90, 20, [[0, M3], [1, M2]]); g.beginPath(); g.ellipse(-128, -40, 34, 74, -0.35, 0, TAU); g.fill();
  g.strokeStyle = 'rgba(0,0,0,0.35)'; g.lineWidth = 5; g.beginPath(); g.moveTo(-112, -100); g.quadraticCurveTo(-96, -40, -108, 20); g.stroke();
  // pouce sous le balai
  g.fillStyle = lin(-40, 40, 60, 140, [[0, M1], [1, M2]]); g.beginPath(); g.ellipse(-20, 92, 70, 34, 0.25, 0, TAU); g.fill();
  g.restore();
}

// ------------------------------------------------------------------ l'habitacle : colonne de direction, levier, pare-brise
// o : { lit 0..1 (contact mis), stalk 0..1 (levier poussé vers le haut), hold 0..1 (anneau de maintien), finger 0..1,
//       press 0..1 (doigt sur START), wipe 0..1 (montée des balais), labelA }
const SP = [[300, 1010], [760, 1030]];   // pivots des balais vus de l'intérieur (sous la planche)
function cabin(t, o) {
  g.fillStyle = '#05070A'; g.fillRect(-400, -400, 1880, 2720);
  // ---- pare-brise : la neige qui couvre, la rue derrière, devinée
  const W0 = 70, W1 = 960;
  const wpath = () => { g.beginPath(); g.moveTo(-60, 140); g.quadraticCurveTo(540, 60, 1140, 140); g.lineTo(1140, W1); g.quadraticCurveTo(540, 900, -60, W1); g.closePath(); };
  g.save(); wpath(); g.clip();
  g.fillStyle = lin(0, 80, 0, 960, [[0, '#0E1726'], [1, '#1A2536']]); g.fillRect(-100, 0, 1300, 1000);
  g.save(); g.filter = 'blur(8px)'; rr(-40, 420, 520, 520, 0, '#1C2736'); rr(600, 380, 560, 560, 0, '#18222F'); [[40, 520], [200, 520], [60, 700], [700, 480], [880, 480], [700, 660], [880, 660]].forEach(([x, y], i) => rr(x, y, 110, 120, 6, i % 3 ? '#C99A4A' : '#F2C470')); g.fillStyle = '#2A3442'; g.fillRect(-60, 860, 1200, 120); g.restore();
  glow(250, 300, 360, 'rgba(255,196,120,0.5)'); glow(250, 300, 60, 'rgba(255,232,190,0.9)');
  // neige collée au verre (couche) ; les balais qui montent la poussent et dégagent un arc
  if (!window._sn) { window._sn = document.createElement('canvas'); window._sn.width = 1080; window._sn.height = 1000; }
  const sc = window._sn, s = sc.getContext('2d'), gg = g; s.setTransform(1, 0, 0, 1, 0, 0); s.clearRect(0, 0, 1080, 1000);
  g = s; g.fillStyle = lin(0, 0, 0, 1000, [[0, 'rgba(120,138,162,0.92)'], [1, 'rgba(160,176,198,0.95)']]); g.fillRect(0, 0, 1080, 1000); snowTex(41, 0.9, 0, 0, 1080, 1000, 900); glow(260, 300, 420, 'rgba(255,196,120,0.18)');
  g.globalCompositeOperation = 'destination-out';
  SP.forEach(([px, py], i) => { const a1 = Math.PI + 0.06, a0 = Math.PI + 0.06 + (0.75 * o.wipe), L = i ? 620 : 640;
    g.lineWidth = L * 0.58; g.lineCap = 'butt'; g.strokeStyle = 'rgba(0,0,0,0.5)'; if (o.wipe > 0.01) { g.lineWidth = 34; g.beginPath(); g.arc(px, py, L * 0.98, a1, a0); g.stroke(); } });
  g.globalCompositeOperation = 'source-over'; g = gg;
  g.drawImage(sc, 0, 0);
  // balais vus de l'intérieur : silhouettes sombres qui balaient vers le haut
  SP.forEach(([px, py], i) => { if (o.wipe < 0.005) return; const an = Math.PI + 0.06 + 0.75 * o.wipe, L = i ? 620 : 640;
    const ex = px + Math.cos(an) * L, ey = py + Math.sin(an) * L;
    g.strokeStyle = '#06080B'; g.lineCap = 'round'; g.lineWidth = 16; g.beginPath(); g.moveTo(px, py); g.lineTo(ex, ey); g.stroke();
    const bx = px + Math.cos(an) * (L * 0.45), by = py + Math.sin(an) * (L * 0.45);
    g.lineWidth = 24; g.beginPath(); g.moveTo(bx, by); g.lineTo(ex + Math.cos(an) * 30, ey + Math.sin(an) * 30); g.stroke();
    // bourrelet de neige poussé au bout de l'arc
    ell(ex + Math.cos(an) * 46, ey + Math.sin(an) * 46, 46, 22, an + Math.PI / 2, 'rgba(235,242,252,0.95)'); });
  flakes(t, 70, 9, 0.7);
  g.restore();
  // cadre du pare-brise et montants
  g.strokeStyle = '#0A0D12'; g.lineWidth = 46; wpath(); g.stroke();
  // ---- planche de bord
  g.fillStyle = lin(0, 900, 0, 1200, [[0, '#262C35'], [1, '#12161B']]);
  g.beginPath(); g.moveTo(-100, 960); g.quadraticCurveTo(540, 880, 1180, 960); g.lineTo(1180, 2100); g.lineTo(-100, 2100); g.fill();
  g.strokeStyle = 'rgba(160,175,195,0.18)'; g.lineWidth = 4; g.beginPath(); g.moveTo(-100, 966); g.quadraticCurveTo(540, 886, 1180, 966); g.stroke();
  // combiné d'instruments (à gauche, derrière le volant) : allumé tant que le contact est mis
  const lit = o.lit;
  rr(-60, 1040, 520, 300, 60, '#07090C');
  g.save(); g.globalAlpha = 0.25 + 0.75 * lit;
  [[110, 1190], [330, 1190]].forEach(([x, y]) => { g.strokeStyle = '#2B3340'; g.lineWidth = 14; g.beginPath(); g.arc(x, y, 92, Math.PI * 0.8, Math.PI * 2.2); g.stroke();
    g.strokeStyle = `rgba(255,255,255,${0.15 + 0.6 * lit})`; g.lineWidth = 4; for (let k = 0; k <= 10; k++) { const an = Math.PI * (0.8 + 1.4 * k / 10); g.beginPath(); g.moveTo(x + Math.cos(an) * 74, y + Math.sin(an) * 74); g.lineTo(x + Math.cos(an) * 86, y + Math.sin(an) * 86); g.stroke(); } });
  g.restore();
  if (lit > 0.01) { glow(220, 1190, 330, `rgba(120,170,255,${0.22 * lit})`); }
  // volant : jante en haut à gauche (premier plan)
  g.save(); g.lineCap = 'round';
  g.strokeStyle = '#0B0D11'; g.lineWidth = 88; g.beginPath(); g.ellipse(220, 1560, 470, 360, 0, Math.PI * 1.03, Math.PI * 1.97); g.stroke();
  g.strokeStyle = '#2A2F37'; g.lineWidth = 16; g.beginPath(); g.ellipse(220, 1538, 470, 342, 0, Math.PI * 1.08, Math.PI * 1.92); g.stroke();
  g.restore();
  // colonne et commodo
  rr(380, 1500, 260, 220, 50, '#101318'); rr(395, 1515, 230, 190, 44, lin(0, 1515, 0, 1705, [[0, '#1E232A'], [1, '#0F1216']]));
  // bouton START/STOP à droite de la colonne
  const BX = 905, BY = 1075; ell(BX, BY, 78, 78, 0, '#0B0D11'); ell(BX, BY, 64, 64, 0, lin(BX, BY - 64, BX, BY + 64, [[0, '#3A414B'], [1, '#1D2127']]));
  g.strokeStyle = lit > 0.5 ? '#FF9A2E' : '#3A3F46'; g.lineWidth = 6; g.beginPath(); g.arc(BX, BY, 70, 0, TAU); g.stroke(); if (lit > 0.5) glow(BX, BY, 150, `rgba(255,150,40,${0.5 * lit})`);
  g.fillStyle = '#C9D0DA'; g.font = '800 24px Inter, Arial'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('ENGINE', BX, BY - 14); g.fillText('START STOP', BX, BY + 18);
  // ---- le levier des essuie-glaces : sort de la colonne vers la droite ; monte quand on le pousse
  stalk(o);
  // doigt ganté sur START (appui « engine off »)
  if (o.press > 0.01) pressFinger(BX, BY, o.press, o.pressDown);
}
const STK = [430, 1480];   // racine du levier, à droite de la colonne
function stalkTip(a) { const L = 560, an = -0.10 - 0.16 * a; return [STK[0] + Math.cos(an) * L, STK[1] + Math.sin(an) * L, an]; }
function stalk(o) {
  const [tx, ty, an] = stalkTip(o.stalk);
  g.save(); g.translate(STK[0], STK[1]); g.rotate(an); g.scale(1.55, 1.55);
  // tige qui s'épaissit vers le bout, molette annelée
  g.fillStyle = lin(0, -30, 0, 30, [[0, '#3A414B'], [1, '#14171C']]);
  g.beginPath(); g.moveTo(0, -22); g.lineTo(250, -30); g.lineTo(250, 30); g.lineTo(0, 22); g.closePath(); g.fill();
  rr(250, -40, 112, 80, 30, lin(0, -40, 0, 40, [[0, '#4A525D'], [1, '#1C2026']]));
  for (let k = 0; k < 6; k++) rr(262 + k * 15, -38, 6, 76, 3, 'rgba(0,0,0,0.35)');
  // marquages imprimés sur la tige (comme sur les vrais) : MIST ↑, puis OFF INT LO HI
  g.fillStyle = '#C9D0DA'; g.font = '800 22px Inter, Arial'; g.textAlign = 'center'; g.textBaseline = 'middle';
  ['HI', 'LO', 'INT', 'OFF'].forEach((s, k) => g.fillText(s, 34 + k * 44, 2));
  g.fillStyle = o.hold > 0.01 ? ORANGE : '#C9D0DA'; g.font = '800 20px Inter, Arial'; g.fillText('MIST', 222, 2);
  g.restore();
  // anneau de maintien autour de la molette (repère qui évolue avec le geste)
  if (o.hold > 0.001) { g.save(); g.lineCap = 'round'; g.strokeStyle = 'rgba(244,241,234,0.18)'; g.lineWidth = 16; g.beginPath(); g.arc(tx - 40, ty, 130, 0, TAU); g.stroke();
    g.strokeStyle = ORANGE; g.beginPath(); g.arc(tx - 40, ty, 130, -Math.PI / 2, -Math.PI / 2 + TAU * Math.min(1, o.hold)); g.stroke(); g.restore(); }
  // doigts gantés qui poussent la molette par en dessous
  if (o.finger > 0.01) { const f = o.finger;
    g.save(); g.translate(tx - 50 + (1 - f) * 120, ty + 60 + (1 - f) * 520); g.rotate(-0.2);
    g.fillStyle = lin(0, 0, 0, 300, [[0, '#4A5059'], [1, '#22262C']]);
    g.beginPath(); g.moveTo(-70, 0); g.bezierCurveTo(-74, -40, 70, -44, 74, 0); g.lineTo(84, 210); g.lineTo(-90, 220); g.closePath(); g.fill();
    g.strokeStyle = 'rgba(0,0,0,0.45)'; g.lineWidth = 4; [30, 90].forEach(y => { g.beginPath(); g.moveTo(-60, y); g.quadraticCurveTo(0, y + 10, 64, y - 2); g.stroke(); });
    g.beginPath(); g.moveTo(-10, -20); g.lineTo(-14, 200); g.stroke();
    g.fillStyle = lin(0, 180, 0, 900, [[0, '#B8352B'], [1, '#6E1A15']]); poly([[-110, 200], [120, 190], [220, 900], [-170, 920]], g.fillStyle);
    g.restore(); }
}
function pressFinger(x, y, f, down) {
  g.save(); g.translate(x + 30 + (1 - f) * 260, y + 30 + (down ? 8 : -24) + (1 - f) * 700); g.rotate(-0.42);
  g.fillStyle = lin(-40, 0, 60, 260, [[0, '#4A5059'], [1, '#22262C']]);
  g.beginPath(); g.moveTo(-44, 10); g.bezierCurveTo(-46, -36, 46, -36, 44, 10); g.lineTo(52, 230); g.lineTo(-56, 236); g.closePath(); g.fill();
  g.strokeStyle = 'rgba(0,0,0,0.45)'; g.lineWidth = 4; g.beginPath(); g.moveTo(-36, 90); g.quadraticCurveTo(0, 100, 38, 88); g.stroke();
  g.fillStyle = lin(-140, 200, 200, 520, [[0, '#3A3F47'], [1, '#17191D']]);
  g.beginPath(); g.moveTo(-70, 210); g.bezierCurveTo(-170, 240, -190, 420, -110, 520); g.lineTo(190, 520); g.bezierCurveTo(230, 400, 170, 230, 60, 210); g.closePath(); g.fill();
  g.fillStyle = lin(0, 500, 0, 900, [[0, '#B8352B'], [1, '#6E1A15']]); poly([[-130, 500], [210, 500], [290, 900], [-170, 920]], g.fillStyle);
  g.restore();
}
