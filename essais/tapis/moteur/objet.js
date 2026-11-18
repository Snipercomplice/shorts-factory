// Objet du Reel « tapis d'hiver » pour le moteur réalisateur (contrat : tête de tools/realisateur_canvas.js).
// Dessins repris de essais/tapis/film.html (même plancher, mêmes tapis) ; ici, AUCUN temps : tout vient de l'état s.
const RED = '#E8343A', LINE = 'rgba(220,230,242,0.85)', ICE = '#DCE6F2';
const sm = (a, b, x) => { const u = cl((x - a) / (b - a)); return u * u * u * (u * (u * 6 - 15) + 10); };
const GAS = { x: 700, y: 455, w: 112, h: 250 }, BRK = { x: 330, y: 520, w: 230, h: 150 }, GAS_BOT = GAS.y + GAS.h, MAT0 = 905;
let S = null;                                           // état courant (pedals/boot le lisent)
const creepY = s => MAT0 - (MAT0 - (GAS_BOT - 60)) * s.menace;     // bord avant du tapis du dessus
const pedalDown = () => S.phase === 'montee' && S.pic > 0 ? 1 : 0;
const bump = k => ss(0, 0.15, k) * (1 - ss(0.5, 1, k));
const brakePress = () => (S.phase === 'ouverture' || S.phase === 'montee') ? Math.max(ss(0, 0.08, S.depuisPas) * (1 - ss(0.45, 0.75, S.depuisPas)), bump(S.k('act_brake', 0, 0.9))) : 0;
function glow(x, y, r, col, a) { if (a < 0.01) return; g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = a; g.fillStyle = rad(x, y, 0, r, [[0, col], [1, 'rgba(0,0,0,0)']]); g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore(); }
function carpetTex(x, y, w, h, base, seed, a = 0.18) {
  g.fillStyle = base; g.fillRect(x, y, w, h); g.save(); g.globalAlpha = a;
  for (let i = 0; i < 900; i++) { const px = x + rnd(seed + i) * w, py = y + rnd(seed + i * 1.7) * h; g.fillStyle = i % 3 ? '#000' : '#9AA3AE'; g.fillRect(px, py, 2, 2); }
  g.restore(); }

// ------------------------------------------------------------------ le plancher vu de dessus
function grommet(x, y, s, locked, turn = 0, lit = 0) {
  g.save(); g.translate(x, y);
  g.fillStyle = '#1A1D22'; g.beginPath(); g.ellipse(0, 0, 30 * s, 30 * s, 0, 0, TAU); g.fill();
  g.strokeStyle = '#7C8590'; g.lineWidth = 6 * s; g.beginPath(); g.ellipse(0, 0, 27 * s, 27 * s, 0, 0, TAU); g.stroke();
  if (locked !== null) {                                // tête de goupille quart de tour
    g.rotate(turn * Math.PI / 2); g.fillStyle = '#C9D0D8'; rr(-20 * s, -7 * s, 40 * s, 14 * s, 6 * s, '#C9D0D8');
    g.fillStyle = '#5B636E'; g.beginPath(); g.arc(0, 0, 5 * s, 0, TAU); g.fill();
  }
  g.restore(); glow(x, y, 70 * s, 'rgba(230,240,255,0.9)', lit * 0.5); }
function factoryMat(dx = 0, a = 1) {                    // tapis d'origine (moquette grise) sur sa goupille
  if (a < 0.01) return; g.save(); g.globalAlpha = a; g.translate(dx, 0);
  g.shadowColor = 'rgba(0,0,0,0.6)'; g.shadowBlur = 18;
  g.beginPath(); g.roundRect(210, 840, 660, 900, 34); g.fillStyle = '#545A62'; g.fill(); g.shadowColor = 'transparent';
  g.save(); g.clip(); carpetTex(210, 840, 660, 900, '#545A62', 31, 0.22); g.restore();
  g.strokeStyle = '#737A84'; g.lineWidth = 8; g.beginPath(); g.roundRect(222, 852, 636, 876, 28); g.stroke();
  g.restore(); }
function rubberMat(yTop, lift = 0, dirt = 0, lip = 0, grom = 1) {   // tapis caoutchouc : nervures, rebord
  const h = 640, x = 196 - lift * 18 + lift * 420, w = 688 + lift * 36, y = yTop - lift * 30;
  g.save();
  g.shadowColor = `rgba(0,0,0,${0.55 + lift * 0.3})`; g.shadowBlur = 16 + lift * 50; g.shadowOffsetY = 6 + lift * 40;
  g.beginPath(); g.roundRect(x, y, w, h, 30); g.fillStyle = '#16181C'; g.fill(); g.shadowColor = 'transparent';
  g.save(); g.clip();
  g.fillStyle = lin(0, y, 0, y + h, [[0, '#24272D'], [0.25, '#1A1C21'], [1, '#121418']]); g.fillRect(x, y, w, h);
  for (let i = 0; i < 7; i++) {                         // nervures
    const yy = y + 120 + i * 62; g.fillStyle = 'rgba(0,0,0,0.55)'; g.fillRect(x + 70, yy, w - 140, 14);
    g.fillStyle = 'rgba(170,185,205,0.22)'; g.fillRect(x + 70, yy - 3, w - 140, 3); }
  if (dirt > 0.01) {                                    // neige salée fondue, sur le caoutchouc
    g.globalAlpha = dirt; g.fillStyle = 'rgba(205,212,220,0.55)';
    for (let i = 0; i < 26; i++) { const px = x + 300 + (rnd(i * 3) - 0.5) * 260, py = y + 470 + (rnd(i * 7) - 0.5) * 170, r = 6 + rnd(i * 11) * 22; g.beginPath(); g.ellipse(px, py, r * 1.4, r, 0, 0, TAU); g.fill(); }
    g.globalAlpha = 1; }
  g.restore();
  // rebord avant : il se relève quand il bute sur la pédale
  g.strokeStyle = `rgba(150,165,185,${0.35 + 0.4 * lip})`; g.lineWidth = 6 + 6 * lip; g.beginPath(); g.moveTo(x + 40, y + 6 - lip * 10); g.lineTo(x + w - 40, y + 6 - lip * 10); g.stroke();
  g.strokeStyle = 'rgba(0,0,0,0.6)'; g.lineWidth = 10; g.beginPath(); g.roundRect(x + 14, y + 14, w - 28, h - 28, 24); g.stroke();
  if (grom) grommet(x + 74, y + 84, 0.9, null);         // œillet du tapis caoutchouc (vide)
  g.restore(); }
function pedals(t, dim = 1) {
  const pd = pedalDown(t), bp = brakePress(t);
  // bras des pédales, depuis le dessous du tableau de bord
  g.save();
  g.fillStyle = '#0B0D11'; g.fillRect(BRK.x + BRK.w / 2 - 18, 300, 36, BRK.y - 300 + 20 + bp * 30);
  // patin de frein
  const by = BRK.y + bp * 34, bs = 1 - bp * 0.06;
  g.translate(BRK.x + BRK.w / 2, by + BRK.h / 2); g.scale(bs, bs);
  rr(-BRK.w / 2, -BRK.h / 2, BRK.w, BRK.h, 22, '#2A2E35');
  g.fillStyle = 'rgba(0,0,0,0.5)'; for (let i = 0; i < 5; i++) g.fillRect(-BRK.w / 2 + 22, -BRK.h / 2 + 22 + i * 24, BRK.w - 44, 9);
  g.restore();
  // accélérateur (pédale suspendue longue) ; enfoncée : elle s'éloigne (plus petite, plus sombre)
  g.save(); const s = 1 - 0.13 * pd; g.translate(GAS.x + GAS.w / 2, GAS.y + GAS.h); g.scale(s, s);
  g.fillStyle = '#0B0D11'; g.fillRect(-14, -GAS.h - 160, 28, 170);
  rr(-GAS.w / 2, -GAS.h, GAS.w, GAS.h, 18, pd > 0.5 ? '#3A2224' : '#2A2E35');
  g.fillStyle = 'rgba(0,0,0,0.5)'; for (let i = 0; i < 8; i++) g.fillRect(-GAS.w / 2 + 16, -GAS.h + 18 + i * 28, GAS.w - 32, 10);
  g.restore();
  g.restore(); }
function boot(t, k) {                                    // botte du conducteur, du bas vers le frein
  const bp = brakePress(t); if (k < 0.01) return;
  const x = BRK.x + BRK.w / 2 - 10, y = lerp(1500, 560, k) + bp * 36;
  g.save(); g.globalAlpha = Math.min(1, k * 1.4);
  g.shadowColor = 'rgba(0,0,0,0.7)'; g.shadowBlur = 30; g.shadowOffsetY = 18;
  g.fillStyle = lin(x - 80, 0, x + 80, 0, [[0, '#15171B'], [0.5, '#3A3E46'], [1, '#15171B']]);
  g.beginPath(); g.moveTo(x - 66, y + 420); g.lineTo(x - 76, y + 110); g.quadraticCurveTo(x - 72, y - 16, x, y - 24); g.quadraticCurveTo(x + 72, y - 16, x + 76, y + 110); g.lineTo(x + 66, y + 420); g.closePath(); g.fill();
  g.shadowColor = 'transparent'; g.fillStyle = lin(0, y + 180, 0, y + 430, [[0, 'rgba(14,16,20,0)'], [1, 'rgba(14,16,20,1)']]); g.fillRect(x - 90, y + 180, 180, 260);
  g.shadowColor = 'transparent'; g.strokeStyle = 'rgba(150,160,175,0.25)'; g.lineWidth = 3; g.beginPath(); g.moveTo(x - 70, y + 120); g.quadraticCurveTo(x, y + 90, x + 70, y + 120); g.stroke();
  g.restore(); }
function gloveFlat(x, y, rot, s = 1, a = 1) {           // main gantée vue de dessus, doigts vers le haut
  if (a < 0.01) return; g.save(); g.globalAlpha = a; g.translate(x, y); g.rotate(rot); g.scale(s, s);
  g.shadowColor = 'rgba(0,0,0,0.6)'; g.shadowBlur = 24; g.shadowOffsetY = 12;
  g.fillStyle = '#1C1F25'; g.fillRect(-70, 60, 140, 520);                       // manche
  g.fillStyle = '#2F343C'; g.beginPath(); g.ellipse(0, 20, 78, 92, 0, 0, TAU); g.fill();
  for (let i = 0; i < 4; i++) { g.beginPath(); g.roundRect(-66 + i * 35, -110 + Math.abs(i - 1.5) * 12, 30, 110, 15); g.fill(); }
  g.beginPath(); g.roundRect(-118, -10, 32, 86, 15); g.fill();
  g.shadowColor = 'transparent'; g.strokeStyle = 'rgba(190,200,215,0.18)'; g.lineWidth = 3; g.beginPath(); g.ellipse(0, 20, 60, 70, 0, Math.PI * 1.1, Math.PI * 1.9); g.stroke();
  g.restore(); }
function gapGauge(s, a = 1) {                            // la cote entre le bord du tapis et la pédale, dans la scène
  if (a < 0.01) return; const y1 = GAS_BOT + 8, y2 = Math.max(y1, creepY(s) - 6), x = GAS.x + GAS.w + 50, k = 1 - s.menace;
  const col = k < 0.25 ? RED : LINE;
  g.save(); g.globalAlpha = a; g.strokeStyle = col; g.lineWidth = 2.5;
  g.beginPath(); g.moveTo(x - 22, y1); g.lineTo(x + 22, y1); g.moveTo(x - 22, y2); g.lineTo(x + 22, y2); g.moveTo(x, y1); g.lineTo(x, y2); g.stroke();
  g.font = '600 30px Inter, Arial, sans-serif'; g.fillStyle = col; g.textBaseline = 'middle'; g.textAlign = 'left'; g.fillText('GAP', x + 34, (y1 + y2) / 2);
  g.restore(); }
function dashGlow(dim) {
  g.save(); g.fillStyle = lin(0, 0, 0, 380, [[0, '#07090D'], [1, '#0C0F14']]); g.fillRect(-300, -200, 1680, 580);
  g.fillStyle = '#05070A'; g.fillRect(-300, 300, 1680, 70); g.restore();
  glow(540, 250, 900, 'rgba(150,180,230,0.6)', 0.7 * dim); glow(540, 330, 420, 'rgba(210,225,255,0.6)', 0.25 * dim); }
function plancher(s, o) {
  const t = s.t;
  carpetTex(-300, 300, 1680, 1900, '#1E2126', 7, 0.25);
  g.fillStyle = lin(0, 340, 0, 700, [[0, 'rgba(0,0,0,0.65)'], [1, 'rgba(0,0,0,0)']]); g.fillRect(-300, 340, 1680, 360);
  dashGlow(s.lumiere);
  if (o.fa > 0.01) { factoryMat(o.fdx || 0, o.fa); grommet(284 + (o.fdx || 0), 924, 0.9, true, 0, 0); }
  if (o.bareP) grommet(284, 924, 0.9, true, 0, 0);
  pedals(t, 1);
  rubberMat(o.matY, o.lift || 0, o.dirt || 0, o.lip || 0, 1);
  if (o.lockTurn !== undefined) grommet(270, o.matY + 84, 0.9, true, o.lockTurn, o.postLit || 0);
  if (o.boot) boot(t, o.boot);
}
const OBJET = {
  lumiere: s => ({ x: 560, y: 330, r: 1150, couleur: 'rgba(170,195,240,0.9)' }),
  danger: { x: 756, y: 640 },
  points: { resultat: [270, 990] },
  inserts: {
    pic(t, s, R) {                                      // la conséquence : le compte-tours saute au rouge
      const v = lerp(0.12, 0.93, sm(-0.02, 0.35, s.depuisPic)) + 0.015 * Math.sin(t * 40), A0 = Math.PI * 0.75, A1 = Math.PI * 2.25;
      for (let i = 0; i <= 8; i++) { const an = lerp(A0, A1, i / 8); g.strokeStyle = i >= 6 ? RED : ICE; g.lineWidth = 5; g.beginPath(); g.moveTo(Math.cos(an) * (R - 26), Math.sin(an) * (R - 26)); g.lineTo(Math.cos(an) * R, Math.sin(an) * R); g.stroke(); }
      g.strokeStyle = RED; g.lineWidth = 10; g.beginPath(); g.arc(0, 0, R - 8, lerp(A0, A1, 0.75), A1); g.stroke();
      const an = lerp(A0, A1, v); g.strokeStyle = '#FFF2EE'; g.lineWidth = 7; g.lineCap = 'round'; g.beginPath(); g.moveTo(0, 0); g.lineTo(Math.cos(an) * (R - 20), Math.sin(an) * (R - 20)); g.stroke();
      g.font = '600 24px Inter, Arial, sans-serif'; g.fillStyle = ICE; g.textAlign = 'center'; g.fillText('RPM', 0, 70); },
    resultat(t, s, R) { g.fillStyle = '#17191D'; g.fillRect(-R, -R, 2 * R, 2 * R); grommet(0, 0, 2.6, true, s.resultat, 0); },
    resultatTexte: s => s.resultat > 0.95 ? 'LOCKED' : 'POST',
  },
  cadres: { ouverture: [600, 900], croyance: [540, 1000], mecanisme: [540, 960], montee: [600, 860], geste: [500, 1000] },
  ancres: {                                             // où est chaque chose nommée (le chef y pose l'étiquette, au mot)
    mat: (s, ph) => [ph === 'croyance' ? 760 : 700, creepY(s) + 300],
    post: (s, ph) => ph === 'mecanisme' ? [330, 924] : ph === 'geste' ? [270, creepY(s) + 84] : [284, 924],
    pedal: () => [756, 560],
    factory: (s, ph) => ph === 'geste' ? [430 - 820 * s.k('act_pull', 0, 0.8), 1650] : [430, 1650],
  },
  exterieur(t, s) {
    S = s;
    if (s.phase === 'croyance') {                       // la croyance jouée : on soulève le tapis d'hiver, l'ancien est dessous, on repose
      const lift = 1 - s.k('act_lay', 0, 0.9);          // « I'd lay my rubber mat right over the old one » : il se pose sur le mot
      plancher(s, { fa: 1, matY: creepY(s), lift, dirt: sm(0.85, 1, s.croyance), boot: 0 });
    } else if (s.phase === 'geste') {                   // la main sort l'ancien tapis, le caoutchouc retombe et se verrouille
      const out = s.k('act_pull', 0, 0.8), lift = sm(0, 0.12, s.geste) * (1 - s.k('act_hook', 0, 0.25));
      plancher(s, { fa: 1 - sm(0.4, 0.5, s.geste), fdx: -820 * out, matY: creepY(s), lift, dirt: 1, lockTurn: s.k('act_hook', 0, 0.1) > 0 ? s.resultat : undefined, postLit: s.resultat * (1 - ss(0.9, 1, s.resultat) * 0.5) });
      gloveFlat(lerp(330, -490, out), 1300, -1.35, 1, ss(0, 0.06, s.geste) * (1 - ss(0.85, 1, out)));
      gloveFlat(310, creepY(s) + 234, -0.15 + 0.5 * s.resultat, 0.8, s.k('act_hook', 0, 0.2) * (1 - ss(0.98, 1, s.resultat)));
    } else {
      plancher(s, { fa: 1, matY: creepY(s), lip: sm(0.85, 1, s.menace), boot: 1 });
    }
    gapGauge(s, s.phase === 'geste' ? 1 - s.resultat : 1);
  },
  coupe(t, s) {                                         // coupe du plancher vue de côté : la goupille ne tient qu'un tapis
    const cy = 1000, px = 330, post = Math.max(s.revele, s.k('act_hold', 0, 0.3));
    glow(540, 300, 900, 'rgba(150,180,230,0.5)', 0.35);
    g.save(); g.translate(540, cy); g.scale(1, 1.9); g.translate(-540, -cy);
    g.fillStyle = lin(0, cy + 60, 0, cy + 140, [[0, '#6C747F'], [1, '#2A2F36']]); g.fillRect(40, cy + 60, 1000, 60);
    carpetTex(40, cy + 20, 1000, 40, '#2A2D33', 3, 0.3);
    g.fillStyle = '#C9D0D8'; g.fillRect(px - 12, cy - 34, 24, 100); rr(px - 34, cy - 46, 68, 18, 6, '#DDE3EA');
    carpetTex(60, cy - 22, 900, 42, '#3B3F45', 9, 0.25); g.fillStyle = '#06080B'; g.fillRect(px - 16, cy - 22, 32, 42); g.fillStyle = '#C9D0D8'; g.fillRect(px - 12, cy - 22, 24, 42); rr(px - 34, cy - 46, 68, 18, 6, '#DDE3EA');
    const dx = 230 * cl(s.menace - 0.3);
    g.save(); g.translate(dx, 0);
    g.fillStyle = '#17191D'; g.beginPath(); g.roundRect(50, cy - 70, 860, 48, 10); g.fill();
    g.fillStyle = 'rgba(160,175,195,0.18)'; g.fillRect(60, cy - 70, 840, 4);
    for (let i = 0; i < 12; i++) { g.fillStyle = '#0D0E11'; g.fillRect(110 + i * 64, cy - 70, 22, 12); }
    g.fillStyle = '#17191D'; g.beginPath(); g.moveTo(905, cy - 70); g.quadraticCurveTo(940, cy - 72, 948, cy - 120); g.lineTo(932, cy - 122); g.quadraticCurveTo(926, cy - 86, 900, cy - 84); g.fill();
    g.restore();
    g.save(); g.translate(1000, cy - 250); g.rotate(-0.25); g.fillStyle = '#3A3F47'; g.fillRect(-8, -200, 16, 200); rr(-18, -6, 36, 110, 10, '#5B636E'); g.restore();
    g.restore();
    glow(px, cy - 70, 150, 'rgba(230,240,255,0.9)', 0.55 * post);
    // la cote du coup, dans la coupe : le jeu entre le bord du tapis et la pédale (détail du montage à la main, perdu en v1)
    const x1 = 950 + dx, x2 = 1000, yc = cy + (-190) * 1.9;
    if (x2 - x1 > 4) { g.save(); g.strokeStyle = s.menace > 0.75 ? RED : LINE; g.lineWidth = 2.5; g.beginPath(); g.moveTo(x1 + 2, yc); g.lineTo(x2, yc); g.moveTo(x1 + 2, yc - 20); g.lineTo(x1 + 2, yc + 20); g.moveTo(x2, yc - 20); g.lineTo(x2, yc + 20); g.stroke();
      g.font = '600 28px Inter, Arial, sans-serif'; g.fillStyle = g.strokeStyle; g.textAlign = 'right'; g.fillText('GAP', x1 - 10, yc + 8); g.restore(); }
  },
};
