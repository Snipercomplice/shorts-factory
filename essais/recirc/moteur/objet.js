// Objet du Reel « bouton d'air recyclé » (en_ep76_recirc), Reel 1 du gabarit « second frein » (editorial/gabarit_second_frein.md),
// pour le moteur réalisateur verrouillé (contrat : tête de tools/realisateur_canvas.js). Dessins d'après les six plans du
// second frein : écran partagé pare-brise / console de nuit, bouton laissé dans le noir jusqu'à son nom, coupe, geste ganté,
// retour au cadre de l'ouverture. AUCUN temps écrit à la main : tout vient de l'état s et des événements du découpage
// (act_close, act_touch, act_breathe, act_tap, act_let, act_pull = verbes du script posés par le chef sur leur mot).
const RED = '#E8343A', LINE = 'rgba(220,230,242,0.85)', ICE = '#DCE6F2', GREEN = '#5BE38A', AIRB = 'rgba(150,200,255,0.9)';
const sm = (a, b, x) => { const u = cl((x - a) / (b - a)); return u * u * u * (u * (u * 6 - 15) + 10); };
const DK = window.DECOUPAGE, EVT = n => { const e = DK.events.find(e => e.name === n); return e ? e.t : null; };
const R0 = DK.resultat[0], R1 = DK.resultat[1];
const T_TAP = EVT('act_tap') ?? DK.geste[0] + 0.3, T_LET = EVT('act_let') ?? T_TAP + 0.9, T_PULL = EVT('act_pull') ?? R0 - 0.6;
const bump = (k, a = 0.2, b = 0.75) => ss(0, a, k) * (1 - ss(b, 1, k));
function glow(x, y, r, col, a) { if (a < 0.01) return; g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = Math.min(1, a); g.fillStyle = rad(x, y, 0, r, [[0, col], [1, 'rgba(0,0,0,0)']]); g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore(); }
function tagTxt(s, x, y, size, col = LINE, al = 1, align = 'center', w = 700) { if (al < 0.01) return; g.save(); g.globalAlpha = al; g.font = `${w} ${size}px Inter, Arial, sans-serif`; g.fillStyle = col; g.textAlign = align; g.textBaseline = 'middle'; g.fillText(s, x, y); g.restore(); }

// ------------------------------------------------------------------ état du monde
// recirc = témoin vert du bouton d'air recyclé (1 allumé) ; fresh = témoin air extérieur ; stale = air vicié (0..1, suit la menace)
function monde(t, s) {
  const ph = s.phase, res = ph === 'geste' && t >= R0;
  let recirc = 1, fresh = 0, flow = 0;
  if (ph === 'geste') { const k = sm(T_TAP - 0.05, T_TAP + 0.12, t); recirc = 1 - k; fresh = k; flow = sm(T_LET - 0.1, T_LET + 0.8, t); }
  const stale = cl(s.menace);
  return { recirc, fresh, flow, stale, res };
}

// ------------------------------------------------------------------ icônes des boutons (trait fin, comme sur une console)
function iconCar(x, y, s, col) {                                    // silhouette de voiture de profil
  g.save(); g.translate(x, y); g.scale(s, s); g.strokeStyle = col; g.lineWidth = 4 / s * s; g.lineJoin = 'round';
  g.beginPath(); g.moveTo(-34, 10); g.lineTo(-34, -2); g.lineTo(-20, -4); g.lineTo(-10, -18); g.lineTo(14, -18); g.lineTo(24, -4); g.lineTo(34, -2); g.lineTo(34, 10); g.closePath(); g.stroke();
  for (const sx of [-20, 20]) { g.beginPath(); g.arc(sx, 11, 6, 0, TAU); g.stroke(); }
  g.restore();
}
function iconRecirc(x, y, s, col) {                                 // voiture + flèche qui tourne en boucle dedans
  iconCar(x, y + 6 * s, s, col);
  g.save(); g.translate(x, y - 2 * s); g.scale(s, s); g.strokeStyle = col; g.lineWidth = 4; g.beginPath(); g.arc(0, 0, 9, Math.PI * 0.15, Math.PI * 1.75); g.stroke();
  g.fillStyle = col; g.beginPath(); g.moveTo(9, -6); g.lineTo(13, 2); g.lineTo(4, 1); g.closePath(); g.fill(); g.restore();
}
function iconFresh(x, y, s, col) {                                  // voiture + flèche qui entre de dehors
  iconCar(x, y + 6 * s, s, col);
  g.save(); g.translate(x, y); g.scale(s, s); g.strokeStyle = col; g.lineWidth = 4; g.beginPath(); g.moveTo(-46, -26); g.quadraticCurveTo(-10, -34, 0, -6); g.stroke();
  g.fillStyle = col; g.beginPath(); g.moveTo(0, -2); g.lineTo(-7, -12); g.lineTo(5, -12); g.closePath(); g.fill(); g.restore();
}
function iconAC(x, y, s, col) { tagTxt('A/C', x, y, 34 * s, col, 1, 'center', 800); }
function iconDef(x, y, s, col) {                                    // dégivrage : pare-brise + vagues
  g.save(); g.translate(x, y); g.scale(s, s); g.strokeStyle = col; g.lineWidth = 4;
  g.beginPath(); g.moveTo(-26, 10); g.quadraticCurveTo(0, -24, 26, 10); g.stroke();
  for (const dx of [-10, 0, 10]) { g.beginPath(); g.moveTo(dx, 8); g.bezierCurveTo(dx - 5, 2, dx + 5, -4, dx, -10); g.stroke(); }
  g.restore();
}

// ------------------------------------------------------------------ la console (rangée de 4 boutons), à une échelle donnée
// o.lit : part de la console éclairée (0 = dans le noir, seul un témoin vert se devine) ; o.sweep : lampadaire qui glisse
function console_(t, cx, cy, sc, w, o = {}) {
  const BW = 190 * sc, BH = 132 * sc, GAP = 26 * sc, N = 4, x0 = cx - (N * BW + (N - 1) * GAP) / 2;
  g.fillStyle = lin(0, cy - 190 * sc, 0, cy + 190 * sc, [[0, '#121519'], [0.5, '#0D1013'], [1, '#08090C']]);
  g.beginPath(); g.roundRect(x0 - 50 * sc, cy - 170 * sc, N * BW + (N - 1) * GAP + 100 * sc, 340 * sc, 34 * sc); g.fill();
  g.strokeStyle = 'rgba(190,205,225,0.12)'; g.lineWidth = 3; g.stroke();
  // grilles d'aération au-dessus
  for (let i = 0; i < 2; i++) { const vx = cx + (i ? 1 : -1) * 240 * sc; g.fillStyle = '#07080A'; g.beginPath(); g.roundRect(vx - 170 * sc, cy - 150 * sc, 340 * sc, 70 * sc, 18 * sc); g.fill();
    g.strokeStyle = 'rgba(160,175,195,0.18)'; g.lineWidth = 2; for (let k = 1; k < 6; k++) { g.beginPath(); g.moveTo(vx - 160 * sc, cy - 150 * sc + k * 12 * sc); g.lineTo(vx + 160 * sc, cy - 150 * sc + k * 12 * sc); g.stroke(); } }
  const btn = [['ac', iconAC], ['def', iconDef], ['fresh', iconFresh], ['recirc', iconRecirc]], pos = {};
  btn.forEach(([id, ic], i) => {
    const bx = x0 + i * (BW + GAP), by = cy - BH / 2 + 30 * sc, press = id === 'recirc' ? (o.press || 0) : 0;
    pos[id] = [bx + BW / 2, by + BH / 2];
    g.save(); g.translate(0, press * 8 * sc);
    g.fillStyle = lin(0, by, 0, by + BH, [[0, '#23282F'], [1, '#15181C']]); g.beginPath(); g.roundRect(bx, by, BW, BH, 18 * sc); g.fill();
    g.strokeStyle = 'rgba(200,215,235,0.16)'; g.lineWidth = 2; g.stroke();
    const led = id === 'recirc' ? w.recirc : id === 'fresh' ? w.fresh : 0;
    const icol = `rgba(205,215,228,${0.25 + 0.6 * (o.lit ?? 1)})`;
    ic(bx + BW / 2, by + BH / 2 + 6 * sc, 1.25 * sc, icol);
    g.fillStyle = led > 0.02 ? `rgba(91,227,138,${0.35 + 0.65 * led})` : 'rgba(60,70,80,0.6)';
    g.beginPath(); g.roundRect(bx + BW / 2 - 26 * sc, by + 12 * sc, 52 * sc, 8 * sc, 4 * sc); g.fill();
    if (led > 0.02) glow(bx + BW / 2, by + 16 * sc, 70 * sc, 'rgba(91,227,138,1)', 0.7 * led);
    g.restore();
  });
  // le noir : tout sauf le témoin vert, jusqu'à ce que le bouton soit nommé
  const dark = 1 - (o.lit ?? 1);
  if (dark > 0.01) { g.save(); g.globalAlpha = 0.92 * dark; g.fillStyle = '#030405'; g.fillRect(x0 - 60 * sc, cy - 180 * sc, N * BW + (N - 1) * GAP + 120 * sc, 360 * sc); g.restore();
    const [lx] = pos.recirc; glow(lx, cy - BH / 2 + 46 * sc, 60 * sc, 'rgba(91,227,138,1)', 0.8 * dark * w.recirc);
    g.fillStyle = `rgba(91,227,138,${0.9 * w.recirc})`; g.beginPath(); g.roundRect(lx - 26 * sc, cy - BH / 2 + 42 * sc, 52 * sc, 8 * sc, 4 * sc); g.fill(); }
  if (o.sweep > 0 && o.sweep < 1) { g.save(); g.globalCompositeOperation = 'lighter'; g.translate(lerp(cx + 700 * sc, cx - 700 * sc, o.sweep), cy); g.rotate(-0.6);
    g.fillStyle = lin(-200, 0, 200, 0, [[0, 'rgba(210,222,240,0)'], [0.5, 'rgba(210,222,240,0.2)'], [1, 'rgba(210,222,240,0)']]); g.fillRect(-200, -900, 400, 1800); g.restore(); }
  return pos;
}

// ------------------------------------------------------------------ le pare-brise de nuit + bloc d'instruments (bande haute)
// o.drift : la voiture dérive vers la ligne de rive ; o.alert : alerte « TAKE A BREAK » ; o.lids : paupières (0 ouvert, 1 fermé)
// o.sign : panneau REST AREA qui approche (résultat)
const WS = { x: 28, y: 150, w: 1024, h: 560 };
function windshield(t, o = {}) {
  const { x, y, w, h } = WS, hz = y + 190, cx = x + w / 2 - (o.drift || 0) * 230;
  g.save(); g.beginPath(); g.roundRect(x, y, w, h, 18); g.clip();
  g.fillStyle = lin(0, y, 0, y + h, [[0, '#04060A'], [0.34, '#0A0F17'], [1, '#06080C']]); g.fillRect(x, y, w, h);
  g.fillStyle = '#0C1016'; g.beginPath(); g.moveTo(cx - 24, hz); g.lineTo(cx + 24, hz); g.lineTo(cx + 760, y + h); g.lineTo(cx - 760, y + h); g.fill();
  const ph = (t * 1.3) % 1;
  for (const lane of [-1, 1]) {                                     // lignes de rive continues
    g.strokeStyle = `rgba(225,230,236,${lane > 0 && o.drift > 0.4 ? 0.85 : 0.5})`; g.lineWidth = 5; g.beginPath(); g.moveTo(cx + lane * 14, hz); g.lineTo(cx + lane * 640, y + h); g.stroke(); }
  for (let k = 0; k < 6; k++) { const u = ((k + ph) / 6) ** 2, yy = lerp(hz, y + h, u); g.fillStyle = `rgba(220,226,232,${0.2 + 0.5 * u})`; g.fillRect(cx - lerp(1, 7, u), yy, lerp(2, 14, u), lerp(3, 40, u)); }
  for (let i = 0; i < 3; i++) { const k = ((t * 0.45 + i / 3) % 1); glow(cx + lerp(40, 620, k * k), lerp(hz - 20, y - 80, k * k), 40 + 140 * k, 'rgba(255,190,120,0.8)', 0.5 * (1 - k)); }  // lampadaires
  if (o.sign > 0.01) {                                              // « Pull over » : l'aire de repos approche
    const k = o.sign, sx = cx + lerp(60, 280, k * k), sy = lerp(hz - 10, y + 120, k * k), sc = lerp(0.25, 1.15, k * k);
    g.fillStyle = '#1E6B3A'; g.beginPath(); g.roundRect(sx - 120 * sc, sy - 60 * sc, 240 * sc, 120 * sc, 10 * sc); g.fill();
    g.strokeStyle = 'rgba(240,240,235,0.9)'; g.lineWidth = 3 * sc; g.stroke();
    tagTxt('REST AREA', sx, sy - 14 * sc, 34 * sc, '#F4F1EA', 1, 'center', 800); tagTxt('1 MI', sx, sy + 28 * sc, 30 * sc, '#F4F1EA', 1, 'center', 700);
  }
  g.fillStyle = '#020306'; g.beginPath(); g.moveTo(x, y); g.lineTo(x + 80, y); g.lineTo(x, y + h); g.fill(); g.beginPath(); g.moveTo(x + w, y); g.lineTo(x + w - 80, y); g.lineTo(x + w, y + h); g.fill();
  // le bloc d'instruments en bas du pare-brise : l'alerte tasse de café
  const by = y + h - 120;
  g.fillStyle = lin(0, by, 0, y + h, [[0, 'rgba(6,8,11,0.6)'], [1, '#07090C']]); g.fillRect(x, by, w, 120);
  const al = o.alert || 0;
  if (al > 0.01) {
    const bx = x + w / 2; g.save(); g.globalAlpha = al;
    g.fillStyle = 'rgba(232,52,58,0.14)'; g.beginPath(); g.roundRect(bx - 230, by + 18, 460, 86, 16); g.fill();
    g.strokeStyle = 'rgba(232,52,58,0.8)'; g.lineWidth = 3; g.stroke();
    g.strokeStyle = '#F2B13A'; g.lineWidth = 5; g.beginPath(); g.roundRect(bx - 200, by + 42, 44, 40, 6); g.stroke();         // tasse
    g.beginPath(); g.arc(bx - 152, by + 62, 12, -Math.PI / 2, Math.PI / 2); g.stroke();
    for (const dx of [-188, -172]) { g.beginPath(); g.moveTo(bx + dx, by + 36); g.bezierCurveTo(bx + dx - 6, by + 30, bx + dx + 6, by + 26, bx + dx, by + 20); g.stroke(); }
    tagTxt('TAKE A BREAK', bx + 40, by + 62, 40, '#F4F1EA', 1, 'center', 800);
    g.restore();
    glow(bx, by + 60, 300, 'rgba(232,52,58,0.9)', 0.25 * al);
  }
  g.restore();
  // les paupières : deux bandes noires qui se ferment sur toute l'image (on ne voit jamais de visage)
  const L = o.lids || 0;
  if (L > 0.01) { g.save(); g.fillStyle = '#000'; const hh = 980 * L;
    g.beginPath(); g.moveTo(-300, -300); g.lineTo(1380, -300); g.lineTo(1380, hh - 60); g.quadraticCurveTo(540, hh + 80, -300, hh - 60); g.closePath(); g.fill();
    g.beginPath(); g.moveTo(-300, 2220); g.lineTo(1380, 2220); g.lineTo(1380, 1920 - hh + 60); g.quadraticCurveTo(540, 1920 - hh - 80, -300, 1920 - hh + 60); g.closePath(); g.fill(); g.restore(); }
}
// clignements : chaque fois que les yeux se ferment (act_close et crans de l'ouverture), puis plus rien après le geste
function paupieres(t, s) {
  const c = EVT('act_close'); let L = 0;
  if (c != null) for (const d of [0, 0.9]) { const u = t - (c + d); if (u > -0.05 && u < 0.6) L = Math.max(L, (d ? 0.55 : 0.8) * bump(cl((u + 0.05) / 0.6), 0.3, 0.6)); }
  return L;
}

// ------------------------------------------------------------------ gant (main droite, vue de côté), repris du rétroviseur
function glove(x, y, rot, s = 1, a = 1) {
  if (a < 0.01) return; g.save(); g.globalAlpha = a; g.translate(x, y); g.rotate(rot); g.scale(s, s);
  g.shadowColor = 'rgba(0,0,0,0.7)'; g.shadowBlur = 30; g.shadowOffsetY = 14;
  g.fillStyle = '#1C1F25'; g.fillRect(-72, 70, 144, 600);
  g.fillStyle = '#2F343C'; g.beginPath(); g.ellipse(0, 20, 82, 96, 0, 0, TAU); g.fill();
  g.beginPath(); g.roundRect(-18, -170, 36, 170, 18); g.fill();                      // l'index tendu
  for (let i = 0; i < 3; i++) { g.beginPath(); g.roundRect(-70 + i * 30 + (i > 0 ? 40 : 0), -60, 30, 80, 15); g.fill(); }
  g.beginPath(); g.roundRect(-124, -8, 34, 90, 16); g.fill();
  g.shadowColor = 'transparent'; g.strokeStyle = 'rgba(190,200,215,0.2)'; g.lineWidth = 3; g.beginPath(); g.ellipse(0, 20, 62, 72, 0, Math.PI * 1.1, Math.PI * 1.9); g.stroke();
  g.restore(); }

// ------------------------------------------------------------------ la coupe : l'habitacle vu de côté, l'air qui tourne en rond
const CB = { cx: 540, cy: 900, s: 1.0 };
function cabin(t, s, w, o = {}) {
  const { cx, cy } = CB;
  g.fillStyle = '#05070A'; g.fillRect(-200, -200, 1480, 2320);
  // dehors : la nuit, l'air frais qui reste dehors (flèches bleues qui butent sur le volet fermé)
  // carrosserie en coupe
  g.save(); g.translate(cx, cy);
  g.strokeStyle = 'rgba(200,215,235,0.55)'; g.lineWidth = 6; g.lineJoin = 'round';
  g.beginPath(); g.moveTo(-470, 170); g.lineTo(-470, 40); g.lineTo(-330, 20); g.lineTo(-180, -200); g.lineTo(220, -200); g.lineTo(360, 10); g.lineTo(470, 30); g.lineTo(470, 170); g.closePath(); g.stroke();
  for (const sx of [-300, 300]) { g.beginPath(); g.arc(sx, 175, 70, 0, TAU); g.stroke(); }
  // l'air de l'habitacle : un voile qui passe du bleu au gris-rouge avec la menace
  const st = w.stale;
  g.save(); g.beginPath(); g.moveTo(-320, 150); g.lineTo(-320, 30); g.lineTo(-175, -185); g.lineTo(212, -185); g.lineTo(340, 20); g.lineTo(340, 150); g.closePath(); g.clip();
  g.fillStyle = `rgba(${Math.round(lerp(60, 150, st))},${Math.round(lerp(110, 70, st))},${Math.round(lerp(170, 80, st))},${0.16 + 0.32 * st})`; g.fillRect(-500, -300, 1000, 600);
  // la boucle : flèches qui tournent dans l'habitacle (vitesse fixe, plus serrées quand l'air se vicie)
  const n = 14;
  for (let i = 0; i < n; i++) { const a = (i / n) * TAU + t * 1.4, ex = Math.cos(a) * 230, ey = -40 + Math.sin(a) * 110, a2 = a + 0.22;
    g.strokeStyle = `rgba(${Math.round(lerp(150, 232, st))},${Math.round(lerp(200, 110, st))},${Math.round(lerp(255, 110, st))},${0.35 + 0.4 * (o.loop ?? 1)})`; g.lineWidth = 6; g.beginPath(); g.moveTo(ex, ey); g.lineTo(Math.cos(a2) * 230, -40 + Math.sin(a2) * 110); g.stroke(); }
  // l'haleine : petits points qui sortent de la tête et restent (plus nombreux avec la menace)
  const nd = Math.round(10 + 70 * st);
  for (let i = 0; i < nd; i++) { const a = rnd(i) * TAU + t * (0.6 + rnd(i + 9)), rr0 = 40 + rnd(i + 3) * 240;
    g.fillStyle = `rgba(230,170,160,${0.25 + 0.4 * rnd(i + 5)})`; g.beginPath(); g.arc(Math.cos(a) * rr0, -40 + Math.sin(a) * rr0 * 0.45, 4 + 3 * rnd(i + 7), 0, TAU); g.fill(); }
  g.restore();
  // le siège et la silhouette (pas de visage : une ombre de profil)
  g.fillStyle = '#14171C'; g.beginPath(); g.roundRect(-40, -40, 90, 200, 20); g.fill(); g.beginPath(); g.roundRect(-40, 120, 230, 50, 16); g.fill();
  g.fillStyle = '#0B0D10'; g.beginPath(); g.ellipse(30, -95, 46, 56, 0, 0, TAU); g.fill(); g.beginPath(); g.roundRect(-10, -40, 90, 160, 30); g.fill();
  const br = 0.5 + 0.5 * Math.sin(t * 3.2);                         // la respiration, du nez vers l'avant
  glow(84, -88, 40 + 30 * br, 'rgba(230,170,160,0.9)', 0.25 + 0.3 * s.k('act_breathe', 0, 0.4));
  // le volet d'entrée d'air, à la base du pare-brise : fermé (recyclé) ou ouvert
  const open = o.open || 0, fx = 360, fy = 26;
  g.save(); g.translate(fx, fy); g.rotate(lerp(0.05, -0.9, open)); g.fillStyle = open > 0.5 ? '#7FB6E8' : RED; g.fillRect(-6, -56, 12, 60); g.restore();
  // dehors, l'air frais : des flèches qui arrivent et butent (fermé) ou entrent (ouvert)
  for (let i = 0; i < 4; i++) { const k = ((t * 0.9 + i / 4) % 1), sx = lerp(640, 380, k), sy = lerp(-120, 10, k) + i * 6;
    const al = open > 0.5 ? 0.8 : 0.8 * (1 - ss(0.75, 1, k));
    g.strokeStyle = `rgba(150,200,255,${al})`; g.lineWidth = 5; g.beginPath(); g.moveTo(sx, sy); g.lineTo(sx - 46, sy + 12); g.stroke(); }
  g.restore();
}

// ------------------------------------------------------------------ l'objet pour le moteur
const CC = { cx: 540, cy: 1120, sc: 1.0 };                         // console de l'écran partagé (bande basse)
const CZ = { cx: 540, cy: 1060, sc: 1.08 };                        // console en gros plan (croyance, geste)
function btnPos(c) { const BW = 190 * c.sc, GAP = 26 * c.sc, x0 = c.cx - (4 * BW + 3 * GAP) / 2; return i => [x0 + i * (BW + GAP) + BW / 2, c.cy + 30 * c.sc]; }
const OBJET = {
  lumiere: s => s.phase === 'mecanisme' ? { x: CB.cx, y: CB.cy - 40, r: 1000, couleur: 'rgba(200,150,140,0.8)' }
                                         : { x: 540, y: 520, r: 1250, couleur: 'rgba(255,225,200,0.9)' },
  danger: { x: CB.cx + 30, y: CB.cy - 95 },
  cadres: { ouverture: [540, 900], croyance: [540, 1000], mecanisme: [540, 900], geste: [540, 960] },
  inserts: {
    pic(t, s, R) {                                                  // la conséquence : la voiture vue d'en haut passe la ligne de rive
      g.fillStyle = '#06070A'; g.fillRect(-R, -R, 2 * R, 2 * R);
      g.fillStyle = '#0E1116'; g.fillRect(-R * 0.6, -R, R * 1.2, 2 * R);
      g.fillStyle = 'rgba(225,230,236,0.85)'; g.fillRect(R * 0.42, -R, 8, 2 * R);
      for (let k = 0; k < 5; k++) { const yy = ((k / 5 + s.depuisPic * 1.5) % 1) * 2 * R - R; g.fillStyle = 'rgba(225,230,236,0.6)'; g.fillRect(-4, yy, 8, 30); }
      const k = sm(-0.05, 0.6, s.depuisPic), x = lerp(0, R * 0.48, k), rot = lerp(0, 0.22, k);
      g.save(); g.translate(x, 10); g.rotate(rot); g.fillStyle = '#2A3038'; g.beginPath(); g.roundRect(-30, -56, 60, 112, 16); g.fill();
      g.fillStyle = '#0B0D10'; g.fillRect(-22, -30, 44, 26); g.restore();
      g.strokeStyle = RED; g.lineWidth = 6; for (let i = 0; i < 2; i++) { const r = 70 + i * 26 + 18 * ((s.depuisPic * 3 + i / 2) % 1); g.globalAlpha = 0.85 - i * 0.3; g.beginPath(); g.arc(x, 10, r, -0.6, 0.6); g.stroke(); }
      g.globalAlpha = 1; tagTxt('OFF THE ROAD', 0, R - 34, 26, ICE, 1, 'center', 800);
    },
    resultat(t, s, R) {                                             // le détail du geste : témoin « air extérieur » allumé
      g.fillStyle = '#0B0D10'; g.fillRect(-R, -R, 2 * R, 2 * R);
      iconFresh(0, 4, 2.3, 'rgba(225,232,240,0.95)');
      g.fillStyle = GREEN; g.beginPath(); g.roundRect(-46, -R * 0.62, 92, 12, 6); g.fill(); glow(0, -R * 0.6, 120, 'rgba(91,227,138,1)', 0.8);
    },
    resultatTexte: () => 'OUTSIDE AIR',
  },
  points: { resultat: [btnPos(CZ)(2)[0], btnPos(CZ)(2)[1]] },
  ancres: {                                                         // où est chaque chose nommée (le chef y pose l'étiquette, au mot)
    eye: (s) => s.phase === 'ouverture' ? [540, 260] : null,
    highway: (s) => s.phase === 'ouverture' || (s.phase === 'geste' && s.t >= R0) ? [300, 330] : null,
    button: (s) => s.phase === 'ouverture' ? btnPos(CC)(3) : s.phase === 'mecanisme' ? null : [btnPos(CZ)(3)[0], btnPos(CZ)(3)[1] - 130],
    car: (s) => s.phase === 'croyance' ? [btnPos(CZ)(3)[0], btnPos(CZ)(3)[1] + 110] : s.phase === 'mecanisme' ? [CB.cx - 330, CB.cy + 250] : null,
    arrow: (s) => s.phase === 'croyance' ? [btnPos(CZ)(3)[0] + 40, btnPos(CZ)(3)[1] - 40] : null,
    smell: (s) => s.phase === 'croyance' ? [820, 520] : null,
    air: (s) => s.phase === 'mecanisme' ? [CB.cx - 120, CB.cy - 60] : s.phase === 'geste' ? [btnPos(CZ)(2)[0], 640] : null,
    mile: () => null,
  },
  jauge(t, s, al) {                                                 // T2 : l'air de l'habitacle, de FRESH à STALE, sans chiffre
    const w = monde(t, s), v = w.stale;
    g.save(); g.globalAlpha = al;
    g.fillStyle = 'rgba(4,6,9,0.78)'; g.beginPath(); g.roundRect(150, 70, 780, 120, 18); g.fill();
    g.strokeStyle = 'rgba(220,230,242,0.28)'; g.lineWidth = 2; g.stroke();
    tagTxt('CABIN AIR', 190, 108, 28, LINE, 1, 'left', 600);
    g.fillStyle = 'rgba(220,230,242,0.12)'; g.beginPath(); g.roundRect(190, 136, 700, 26, 13); g.fill();
    g.fillStyle = lin(190, 0, 890, 0, [[0, '#7FB6E8'], [0.55, '#C9A0A0'], [1, RED]]); g.beginPath(); g.roundRect(190, 136, Math.max(26, 700 * v), 26, 13); g.fill();
    tagTxt(v > 0.5 ? 'STALE' : 'FRESH', 890, 108, 30, v > 0.5 ? RED : '#9CC8F0', 1, 'right', 800);
    g.restore();
  },
  exterieur(t, s) {
    const w = monde(t, s);
    g.fillStyle = lin(0, 0, 0, 1920, [[0, '#04060A'], [0.5, '#070A0F'], [1, '#030406']]); g.fillRect(-400, -400, 1880, 2720);
    if (s.phase === 'ouverture') {                                  // écran partagé : la route qui dérive, l'alerte, la console dans le noir
      const btn = (DK.textes.etiquettes || []).find(e => e.ancre === 'button' && e.phase === 'ouverture');
      const lit = btn ? 0.15 * sm(btn.a, btn.a + 0.3, t) : 0;
      windshield(t, { drift: 0.25 + 0.35 * cl(s.menace) + 0.15 * s.ressortPas, alert: 0.6 + 0.4 * Math.abs(Math.sin(t * 3.5)), lids: paupieres(t, s) });
      const tch = EVT('act_touch');
      console_(t, CC.cx, CC.cy, CC.sc, w, { lit, sweep: tch != null ? (t - tch + 0.2) / 1.6 : -1 });
    } else if (s.phase === 'croyance') {                            // le bouton nommé, allumé ; les odeurs de dehors butent sur la grille
      windshield(t, { drift: 0.2, alert: 0.25 });
      g.save(); g.globalAlpha = 0.85; g.fillStyle = '#030405'; g.fillRect(WS.x, WS.y, WS.w, WS.h); g.restore();
      // camion devant, fumées qui arrivent et rebondissent sur le haut de la console (« keeps smells out » : vrai)
      for (let i = 0; i < 7; i++) { const k = ((t * 0.35 + i / 7) % 1), x = lerp(900, 560 + 40 * Math.sin(i), k), y = lerp(330, 780, k) - 120 * ss(0.8, 1, k);
        g.fillStyle = `rgba(150,130,100,${0.32 * (1 - ss(0.82, 1, k))})`; g.beginPath(); g.arc(x, y, 40 + 30 * k, 0, TAU); g.fill(); }
      g.strokeStyle = 'rgba(220,230,242,0.5)'; g.setLineDash([14, 12]); g.lineWidth = 3; g.beginPath(); g.moveTo(140, 820); g.lineTo(940, 820); g.stroke(); g.setLineDash([]);
      console_(t, CZ.cx, CZ.cy, CZ.sc, w, { lit: 1 });
      glow(btnPos(CZ)(3)[0], btnPos(CZ)(3)[1], 260, 'rgba(91,227,138,1)', 0.18);
    } else if (!w.res) {                                            // « Tap it off. Let outside air in. Still sleepy? Pull over. »
      windshield(t, { drift: 0.15, alert: 0.25 * (1 - w.fresh) });
      g.save(); g.globalAlpha = 0.85 * (1 - 0.5 * w.flow); g.fillStyle = '#030405'; g.fillRect(WS.x, WS.y, WS.w, WS.h); g.restore();
      const press = bump(cl((t - T_TAP + 0.25) / 0.6), 0.35, 0.7);
      const pos = console_(t, CZ.cx, CZ.cy, CZ.sc, w, { lit: 1, press });
      if (w.flow > 0.01) for (let i = 0; i < 10; i++) { const k = ((t * 0.8 + i / 10) % 1), x = 340 + i * 44 + 30 * Math.sin(t * 2 + i), y = lerp(860, 300, k);   // l'air du dehors qui monte des grilles
        g.strokeStyle = `rgba(150,200,255,${0.55 * w.flow * (1 - k)})`; g.lineWidth = 5; g.beginPath(); g.moveTo(x, y); g.bezierCurveTo(x + 20, y - 30, x - 20, y - 60, x, y - 90); g.stroke(); }
      const [bx, by] = pos.recirc, push = ss(T_TAP - 0.5, T_TAP - 0.05, t) * (1 - ss(T_TAP + 0.5, T_TAP + 1.1, t));
      glove(bx + 40, lerp(1700, by + 170, push), -0.12, 0.95, push);
      if (t > T_TAP - 0.05 && t < T_TAP + 0.4) glow(bx, by, 220, 'rgba(255,255,255,1)', 0.5 * (1 - (t - T_TAP) / 0.4));
    } else {                                                        // résultat : retour au cadre de l'ouverture, air frais, aire de repos
      windshield(t, { drift: lerp(0.15, 0, sm(R0, R1, t)), alert: 0, sign: sm(R0 - 0.2, R1 + 0.6, t) });
      console_(t, CC.cx, CC.cy, CC.sc, w, { lit: 1 });
      for (let i = 0; i < 8; i++) { const k = ((t * 0.8 + i / 8) % 1), x = 330 + i * 60, y = lerp(1000, 760, k);
        g.strokeStyle = `rgba(150,200,255,${0.5 * (1 - k)})`; g.lineWidth = 4; g.beginPath(); g.moveTo(x, y); g.lineTo(x, y - 40); g.stroke(); }
    }
  },
  coupe(t, s) {
    const w = monde(t, s);
    cabin(t, s, w, { open: 0, loop: 0.6 + 0.4 * s.revele });
    if (s.pic > 0) { g.save(); g.globalCompositeOperation = 'lighter'; g.fillStyle = rad(CB.cx, CB.cy - 60, 0, 1200, [[0, `rgba(255,120,110,${0.5 * s.pic})`], [1, 'rgba(255,80,80,0)']]); g.fillRect(-200, -200, 1480, 2320); g.restore(); }
  },
};
