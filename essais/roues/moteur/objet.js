// Objet du Reel « roues braquées en attendant de tourner » (en_ep77_wheelsstraight), Reel 2 du gabarit « second frein »
// (editorial/gabarit_second_frein.md), pour le moteur réalisateur verrouillé (contrat : tête de tools/realisateur_canvas.js).
// Vue du siège la nuit (volant ganté, rétroviseur, clignotant), et en coupe la vue de dessus du carrefour : roues braquées,
// voiture de derrière, file d'en face. AUCUN temps écrit à la main : tout vient de l'état s et des événements du découpage
// (act_wait, act_turn, act_slow, act_hit, act_send, act_keep = verbes du script posés par le chef sur leur mot).
const RED = '#E8343A', LINE = 'rgba(220,230,242,0.85)', ICE = '#DCE6F2', GREEN = '#5BE38A', AMBER = '#F2B13A';
const sm = (a, b, x) => { const u = cl((x - a) / (b - a)); return u * u * u * (u * (u * 6 - 15) + 10); };
const DK = window.DECOUPAGE;
const EVTS = n => DK.events.filter(e => e.name === n).map(e => e.t);
const EVT = (n, i = 0) => { const l = EVTS(n); return l.length > i ? l[i] : null; };
const R0 = DK.resultat[0], R1 = DK.resultat[1], PIC = DK.pic, GESTE = DK.geste[0];
const T_KEEP = EVT('act_keep') ?? GESTE + 1.0;
const T_TURN_RES = EVTS('act_turn').find(x => x >= R0 - 0.5) ?? R0;
const T_TURN_CROY = EVTS('act_turn').find(x => x > DK.croyance[0] - 0.6 && x < DK.plans[2].a) ?? DK.croyance[0] + 0.3;
const T_SEND = EVTS('act_send').find(x => x < PIC) ?? PIC - 0.6;
const T_HIT = EVT('act_hit') ?? PIC - 1.9;
const T_SLOW = EVT('act_slow');
// h 18/11 22:41Z « tu ne montres pas la conséquence du tout au début » : de 0 s à « The car behind », la conséquence vue de
// dessus (on attend roues braquées, on est percuté, on part dans la file d'en face), puis retour au siège.
const ST_ = DK.textes.sous_titres, stDe = (re, d) => (ST_.find(x => re.test(x[2])) || [d])[0];
const AP_HIT = 0, AP_PUSH = [0, 0];                                 // (aperçu vue de dessus essayé puis retiré : un schéma, pas une scène)
const T_CRASH = stDe(/^down/, 3.48) + 0.05;                         // « …isn't slowing down. » : le choc
// h 23:07Z « il faut plus le montrer, là on dirait il est timide » : le choc dure ~1,4 s (sous « Where you end up » : on finit
// dans la file d'en face), second impact, puis 0,35 s de noir et retour au volant sur « depends on one thing ».
const T_NOIR0 = stDe(/^up depends/, 4.79) + 0.1, T_NOIR1 = T_NOIR0 + 0.35;
const bump = (k, a = 0.2, b = 0.75) => ss(0, a, k) * (1 - ss(b, 1, k));
function glow(x, y, r, col, a) { if (a < 0.01) return; g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = Math.min(1, a); g.fillStyle = rad(x, y, 0, r, [[0, col], [1, 'rgba(0,0,0,0)']]); g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore(); }
function tagTxt(s, x, y, size, col = LINE, al = 1, align = 'center', w = 700) { if (al < 0.01) return; g.save(); g.globalAlpha = al; g.font = `${w} ${size}px Inter, Arial, sans-serif`; g.fillStyle = col; g.textAlign = align; g.textBaseline = 'middle'; g.fillText(s, x, y); g.restore(); }

// ------------------------------------------------------------------ état du monde
// braque : angle du volant (rad, négatif = à gauche) ; roues = angle des roues avant (vue de dessus) ; near = phares de derrière
function monde(t, s) {
  const ph = s.phase, res = ph === 'geste' && t >= R0;
  let braque = -0.85;
  if (ph === 'croyance') braque = lerp(-0.12, -0.85, sm(T_TURN_CROY - 0.05, T_TURN_CROY + 0.7, t));
  if (ph === 'geste') braque = lerp(-0.85, 0, sm(T_KEEP - 0.05, T_KEEP + 0.9, t));
  if (ph === 'ouverture' && t >= T_CRASH && t < T_NOIR1) braque -= 1.1 * sm(T_CRASH, T_CRASH + 0.45, t);   // le choc arrache le volant
  if (res) braque = lerp(0, -0.95, sm(T_TURN_RES + 0.1, T_TURN_RES + 1.4, t)) * (1 - sm(R1 - 0.6, R1, t));
  const roues = braque * 0.55;
  let near = cl(0.25 + 0.75 * s.menace + (T_SLOW != null ? 0.12 * bump(cl((t - T_SLOW) / 0.9)) : 0));
  if (ph === 'ouverture') near = t < T_NOIR1 ? lerp(0.22, 1, sm(1.6, T_CRASH, t))                     // « isn't slowing down » : les phares foncent jusqu'au choc
                                             : lerp(0.45, 0.8, sm(T_NOIR1, DK.plans[0].b, t));      // après le noir : la menace revient, plus lente
  return { braque, roues, near, res };
}

// ------------------------------------------------------------------ vue du siège : pare-brise de nuit, carrefour
const WS = { x: 28, y: 140, w: 1024, h: 600 };
function windshield(t, o = {}) {
  const { x, y, w, h } = WS, hz = y + 250, cx = x + w / 2;
  g.save(); g.beginPath(); g.roundRect(x, y, w, h, 18); g.clip();
  g.fillStyle = lin(0, y, 0, y + h, [[0, '#03050A'], [0.4, '#0A0E15'], [1, '#05070A']]); g.fillRect(x, y, w, h);
  // la route d'en face (gauche) et la nôtre (droite) jusqu'à l'horizon ; la rue transversale du carrefour
  g.fillStyle = '#0C1016'; g.beginPath(); g.moveTo(cx - 60, hz); g.lineTo(cx + 60, hz); g.lineTo(cx + 900, y + h); g.lineTo(cx - 900, y + h); g.fill();
  g.fillStyle = '#0E131A'; g.fillRect(x, hz + 40, w, 70);
  g.strokeStyle = 'rgba(242,177,58,0.7)'; g.lineWidth = 6; g.beginPath(); g.moveTo(cx - 6, hz); g.lineTo(cx - 70, y + h); g.stroke();   // ligne jaune
  for (let k = 0; k < 6; k++) { g.fillStyle = 'rgba(220,226,232,0.5)'; g.fillRect(x + 80 + k * 160, hz + 70, 80, 8); }               // passage piéton
  // feu vert suspendu (on peut tourner, mais on doit céder)
  g.fillStyle = '#111'; g.fillRect(cx + 150, y + 40, 46, 120); glow(cx + 173, y + 140, 70, 'rgba(91,227,138,1)', 0.8);
  g.fillStyle = GREEN; g.beginPath(); g.arc(cx + 173, y + 140, 14, 0, TAU); g.fill();
  // la file d'en face : paires de phares qui grossissent et passent à gauche
  if ((o.oncoming ?? 1) > 0.01) for (let i = 0; i < 3; i++) {
    const k = ((t * 0.32 + i / 3) % 1), kk = k * k, px = lerp(cx - 40, x - 140, kk), py = lerp(hz + 4, y + h + 60, kk), sp = lerp(6, 120, kk);
    for (const d of [-1, 1]) { glow(px + d * sp, py, 30 + 260 * kk, 'rgba(255,240,215,1)', (o.oncoming ?? 1) * (0.35 + 0.6 * kk)); g.fillStyle = 'rgba(255,248,235,0.95)'; g.beginPath(); g.arc(px + d * sp, py, 3 + 16 * kk, 0, TAU); g.fill(); }
  }
  g.fillStyle = '#020306'; g.beginPath(); g.moveTo(x, y); g.lineTo(x + 70, y); g.lineTo(x, y + h); g.fill(); g.beginPath(); g.moveTo(x + w, y); g.lineTo(x + w - 70, y); g.lineTo(x + w, y + h); g.fill();
  g.restore();
}
// le rétroviseur intérieur : la voiture de derrière, phares qui grossissent (near), éclat au pic
const MR = { x: 540, y: 272, w: 380, h: 104 };              // sous la jauge (70-190), jamais masqué
function mirror(t, w, flash = 0) {
  const { x, y } = MR, W = MR.w, H = MR.h;
  g.fillStyle = '#16191E'; g.fillRect(x - 8, y - H / 2 - 60, 16, 60);
  g.save(); g.beginPath(); g.roundRect(x - W / 2, y - H / 2, W, H, 26); g.fillStyle = '#05070A'; g.fill(); g.clip();
  const sp = lerp(26, 110, w.near), r = lerp(14, 70, w.near);
  for (const d of [-1, 1]) { glow(x + d * sp, y + 6, r * 2.6, 'rgba(255,245,225,1)', 0.45 + 0.5 * w.near + flash); g.fillStyle = 'rgba(255,250,240,0.98)'; g.beginPath(); g.arc(x + d * sp, y + 6, r * 0.35, 0, TAU); g.fill(); }
  g.restore();
  g.strokeStyle = 'rgba(200,215,235,0.35)'; g.lineWidth = 4; g.beginPath(); g.roundRect(x - W / 2, y - H / 2, W, H, 26); g.stroke();
}
// le clignotant gauche au tableau de bord
function blinker(t, x, y, sc = 1) {
  const on = (t * 1.6) % 1 < 0.5;
  g.save(); g.translate(x, y); g.scale(sc, sc); g.fillStyle = on ? GREEN : 'rgba(60,80,70,0.6)';
  g.beginPath(); g.moveTo(-40, 0); g.lineTo(-6, -30); g.lineTo(-6, -14); g.lineTo(36, -14); g.lineTo(36, 14); g.lineTo(-6, 14); g.lineTo(-6, 30); g.closePath(); g.fill(); g.restore();
  if (on) glow(x, y, 90 * sc, 'rgba(91,227,138,1)', 0.5);
}

// ------------------------------------------------------------------ le volant ganté (vu du siège)
function glove(px, py, ang, sc = 1) {                              // poing fermé sur la jante, avant-bras vers le bas
  g.save(); g.translate(px, py);
  g.strokeStyle = '#1A1D22'; g.lineWidth = 110 * sc; g.lineCap = 'round'; g.beginPath(); g.moveTo(0, 0); g.lineTo(px < 540 ? -120 * sc : 120 * sc, 900 * sc); g.stroke();
  g.rotate(ang);
  g.shadowColor = 'rgba(0,0,0,0.7)'; g.shadowBlur = 24; g.fillStyle = '#2F343C'; g.beginPath(); g.ellipse(0, 0, 78 * sc, 62 * sc, 0, 0, TAU); g.fill(); g.shadowColor = 'transparent';
  g.strokeStyle = 'rgba(190,200,215,0.25)'; g.lineWidth = 3; for (let i = -1; i <= 1; i++) { g.beginPath(); g.moveTo(i * 26 * sc, -40 * sc); g.lineTo(i * 26 * sc, 30 * sc); g.stroke(); }
  g.restore();
}
function wheel(t, cx, cy, Rw, rot, o = {}) {
  g.save(); g.translate(cx, cy); g.rotate(rot);
  g.strokeStyle = '#1E2228'; g.lineWidth = 64; g.beginPath(); g.arc(0, 0, Rw, 0, TAU); g.stroke();
  g.strokeStyle = 'rgba(200,215,235,0.16)'; g.lineWidth = 4; g.beginPath(); g.arc(0, 0, Rw + 30, 0, TAU); g.stroke(); g.beginPath(); g.arc(0, 0, Rw - 30, 0, TAU); g.stroke();
  g.fillStyle = '#191C21'; for (const a of [Math.PI, 0, Math.PI / 2]) { g.save(); g.rotate(a); g.fillRect(0, -26, Rw - 20, 52); g.restore(); }
  g.fillStyle = '#23272E'; g.beginPath(); g.roundRect(-120, -95, 240, 190, 50); g.fill();
  g.strokeStyle = 'rgba(200,215,235,0.2)'; g.lineWidth = 3; g.stroke();
  // repère du haut du volant (bande claire à midi) : on lit l'angle au premier coup d'œil
  g.strokeStyle = 'rgba(244,241,234,0.75)'; g.lineWidth = 64; g.beginPath(); g.arc(0, 0, Rw, -Math.PI / 2 - 0.07, -Math.PI / 2 + 0.07); g.stroke();
  g.restore();
  if (o.hands !== false) for (const a of [-Math.PI * 5 / 6, -Math.PI / 6]) { const aa = a + rot; glove(cx + Math.cos(aa) * Rw, cy + Math.sin(aa) * Rw, aa + Math.PI / 2, o.sc ?? 1); }
}
function handPos(cx, cy, Rw, rot) { const aa = -Math.PI * 5 / 6 + rot; return [cx + Math.cos(aa) * Rw, cy + Math.sin(aa) * Rw]; }

// ------------------------------------------------------------------ le schéma de dessus des roues avant (relié au volant)
function frontTires(cx, cy, sc, ang, col = 'rgba(220,230,242,0.9)', arrow = 0, arrowCol = RED) {
  g.save(); g.translate(cx, cy); g.scale(sc, sc);
  g.strokeStyle = 'rgba(200,215,235,0.45)'; g.lineWidth = 4; g.beginPath(); g.roundRect(-110, -150, 220, 330, 50); g.stroke();
  for (const d of [-1, 1]) { g.save(); g.translate(d * 128, -70); g.rotate(ang); g.fillStyle = col; g.beginPath(); g.roundRect(-20, -46, 40, 92, 10); g.fill(); g.restore(); }
  if (arrow > 0.01) {                                               // où un choc par l'arrière pousse la voiture : dans l'axe des roues
    g.save(); g.rotate(ang); g.globalAlpha = arrow; g.strokeStyle = arrowCol; g.lineWidth = 10; g.setLineDash([22, 16]);
    g.beginPath(); g.moveTo(0, -160); g.lineTo(0, -160 - 260 * arrow); g.stroke(); g.setLineDash([]);
    g.fillStyle = arrowCol; g.beginPath(); g.moveTo(0, -450); g.lineTo(-30, -400); g.lineTo(30, -400); g.closePath(); g.fill(); g.restore();
  }
  g.restore();
}

// ------------------------------------------------------------------ la coupe : le carrefour vu de dessus
// notre voie : x 620-780 (on monte) ; file d'en face : x 300-460 (descend) ; rue transversale : y 560-860
const TOP = { lane: 700, opp: 380, stop: 1060, crossA: 560, crossB: 860 };
function carTop(x, y, rot, body = '#2A3038', o = {}) {
  g.save(); g.translate(x, y); g.rotate(rot);
  if (o.tires !== undefined) for (const d of [-1, 1]) { g.save(); g.translate(d * 52, -62); g.rotate(o.tires); g.fillStyle = 'rgba(220,230,242,0.95)'; g.beginPath(); g.roundRect(-11, -24, 22, 48, 6); g.fill(); g.restore(); }
  g.fillStyle = body; g.beginPath(); g.roundRect(-48, -100, 96, 200, 26); g.fill();
  g.fillStyle = '#0B0D10'; g.beginPath(); g.roundRect(-36, -58, 72, 40, 10); g.fill(); g.beginPath(); g.roundRect(-36, 40, 72, 30, 10); g.fill();
  if (o.head) for (const d of [-1, 1]) { glow(d * 30, -104, 160, 'rgba(255,240,215,1)', o.head); g.fillStyle = 'rgba(255,250,240,0.95)'; g.fillRect(d * 30 - 10, -104, 20, 6); }
  if (o.brake) for (const d of [-1, 1]) { g.fillStyle = RED; g.fillRect(d * 30 - 10, 98, 20, 6); glow(d * 30, 100, 60, 'rgba(232,52,58,1)', 0.6 * o.brake); }
  if (o.blink) { const on = (o.t * 1.6) % 1 < 0.5; if (on) { glow(-44, -96, 50, 'rgba(242,177,58,1)', 0.9); glow(-44, 96, 50, 'rgba(242,177,58,1)', 0.9); } }
  g.restore();
}
function intersection(t) {
  g.fillStyle = '#05070A'; g.fillRect(-200, -200, 1480, 2320);
  g.fillStyle = '#0D1117'; g.fillRect(220, -200, 640, 2320); g.fillRect(-200, TOP.crossA, 1480, TOP.crossB - TOP.crossA);
  g.strokeStyle = 'rgba(242,177,58,0.75)'; g.lineWidth = 6;
  for (const yy of [[-200, TOP.crossA], [TOP.crossB, 2120]]) { g.beginPath(); g.moveTo(540, yy[0]); g.lineTo(540, yy[1]); g.stroke(); }
  g.fillStyle = 'rgba(220,226,232,0.55)'; for (let k = 0; k < 8; k++) g.fillRect(240 + k * 78, TOP.crossB + 14, 44, 30);
  g.fillStyle = 'rgba(220,226,232,0.85)'; g.fillRect(560, TOP.crossB + 60, 300, 8);       // ligne d'arrêt de notre voie
}
// position de notre voiture et de celle de derrière, selon la phase (coupe = avant/après le choc ; résultat = virage)
function topScene(t, s, w, mode) {
  intersection(t);
  const ap = mode === 'apercu';
  const kPush = mode === 'coupe' ? sm(PIC - 0.02, PIC + 0.7, t) : ap ? sm(AP_PUSH[0], AP_PUSH[1], t) : 0;
  // la file d'en face : une voiture qui arrive (phares), plus proche au pic
  const oy = mode === 'coupe' ? lerp(-150, 600, sm(DK.plans[2].a, PIC + 0.6, t)) : ap ? lerp(250, 640, sm(0, AP_PUSH[1], t)) : lerp(260, 1900, sm(R0 - 0.6, T_TURN_RES + 0.2, t));
  if (mode === 'coupe' || ap || t < T_TURN_RES + 0.3) carTop(TOP.opp, oy, Math.PI, '#3A3024', { head: 0.9 });
  // la voiture de derrière : approche jusqu'au contact au pic
  const by = mode === 'coupe' ? lerp(2050, TOP.stop + 205, sm(DK.plans[2].a, PIC, t)) - (kPush * 40)
           : ap ? lerp(1750, TOP.stop + 205, sm(0, AP_HIT, t)) - (kPush * 40) : TOP.stop + 260;
  carTop(TOP.lane, by, 0, '#262B33', { head: mode !== 'resultat' ? 0.9 : 0.5, brake: mode !== 'resultat' ? 0 : 1 });
  // nous : roues braquées ; poussés dans l'axe des roues (vers la file d'en face) au pic ; virage au résultat quand c'est dégagé
  let x = TOP.lane, y = TOP.stop, rot = 0, tires = w.roues;
  if (mode === 'coupe' || ap) { const dir = -0.62; x = lerp(TOP.lane, TOP.opp + 40, kPush); y = TOP.stop - 330 * kPush; rot = dir * kPush * 0.7; tires = -0.5; }
  else { const k = sm(T_TURN_RES + 0.2, R1 - 0.2, t); const a = -Math.PI / 2 * k; x = TOP.lane - 260 * (1 - Math.cos(-a)) * 1.2; y = TOP.stop - 330 * Math.sin(-a) - 120 * k; rot = a; tires = k > 0.02 && k < 0.95 ? -0.5 : w.roues; }
  carTop(x, y, rot, '#4A5361', { tires, blink: 1, t });
  return { x, y };
}

// ------------------------------------------------------------------ l'objet pour le moteur
const SW = { cx: 540, cy: 1190, R: 330 };                          // volant, vue du siège
const MANU = { x: 900, y: 420 };                                   // le manuel du conducteur ouvert, dans le coin du pare-brise (autorité du geste)
function manualBook(t) {
  const ta = EVTS('appui_geste')[0] ?? GESTE, k = sm(GESTE - 0.1, GESTE + 0.4, t) * (1 - sm(T_KEEP + 1.6, T_KEEP + 2.2, t));
  if (k < 0.01) return;
  g.save(); g.globalAlpha = k; g.translate(MANU.x, MANU.y); g.rotate(-0.08);
  g.fillStyle = '#1B2330'; g.beginPath(); g.roundRect(-74, -50, 148, 100, 8); g.fill();
  for (const d of [-1, 1]) { g.fillStyle = '#E9E4D8'; g.beginPath(); g.roundRect(d < 0 ? -68 : 2, -44, 66, 88, 4); g.fill();
    g.fillStyle = 'rgba(40,48,60,0.55)'; for (let i = 0; i < 6; i++) g.fillRect((d < 0 ? -60 : 10), -32 + i * 12, i === 2 && d > 0 ? 30 : 50, 4); }
  g.fillStyle = '#FF6B1A'; g.fillRect(10, -8, 50, 5);                 // la ligne citée, surlignée
  g.restore();
}                          // volant, vue du siège
const OBJET = {
  lumiere: s => s.phase === 'mecanisme' ? { x: TOP.lane, y: TOP.stop + 300, r: 1100, couleur: 'rgba(255,230,200,0.85)' }
                                         : { x: MR.x, y: MR.y, r: 1250, couleur: 'rgba(255,235,210,0.9)' },
  danger: { x: TOP.opp + 60, y: TOP.stop - 300 },
  cadres: { ouverture: [540, 900], croyance: [540, 960], mecanisme: [540, 900], geste: [540, 940] },
  inserts: {
    pic(t, s, R) {                                                  // la conséquence : la file d'en face, phares en pleine face
      g.fillStyle = '#05070A'; g.fillRect(-R, -R, 2 * R, 2 * R);
      const k = sm(-0.05, 0.6, s.depuisPic);
      for (const d of [-1, 1]) glow(d * lerp(30, 70, k), -R * 0.1, lerp(60, 200, k), 'rgba(255,240,215,1)', 0.9);
      g.save(); g.translate(lerp(R * 0.5, 0, k), R * 0.35); g.rotate(lerp(0.2, -0.5, k)); g.fillStyle = '#4A5361'; g.beginPath(); g.roundRect(-26, -50, 52, 100, 14); g.fill(); g.restore();
      g.strokeStyle = RED; g.lineWidth = 6; for (let i = 0; i < 2; i++) { const r = 60 + i * 26 + 18 * ((s.depuisPic * 3 + i / 2) % 1); g.globalAlpha = 0.85 - i * 0.3; g.beginPath(); g.arc(0, R * 0.3, r, -2.4, -0.7); g.stroke(); }
      g.globalAlpha = 1; tagTxt('ONCOMING', 0, R - 34, 26, ICE, 1, 'center', 800);
    },
    resultat(t, s, R) {                                             // le détail : roues droites, puis le virage une fois dégagé
      g.fillStyle = '#0B0D10'; g.fillRect(-R, -R, 2 * R, 2 * R);
      frontTires(0, 20, 0.62, 0, 'rgba(225,232,240,0.95)');
      g.fillStyle = GREEN; g.beginPath(); g.roundRect(-46, -R * 0.66, 92, 12, 6); g.fill(); glow(0, -R * 0.64, 120, 'rgba(91,227,138,1)', 0.8);
    },
    resultatTexte: () => 'WHEELS STRAIGHT',
  },
  points: { resultat: [TOP.lane - 160, TOP.stop - 300] },
  ancres: {                                                         // où est chaque chose nommée (le chef y pose l'étiquette, au mot)
    car: (s) => s.phase === 'ouverture' ? [MR.x + MR.w / 2 - 10, MR.y + 30] : s.phase === 'mecanisme' ? [TOP.lane + 60, TOP.stop + 330] : null,
    hand: (s) => s.phase === 'ouverture' ? handPos(SW.cx, SW.cy, SW.R, -0.85) : null,
    wheel: (s) => s.phase === 'croyance' ? [SW.cx + 210, SW.cy - 250] : s.phase === 'mecanisme' ? [TOP.lane - 60, TOP.stop - 70] : s.phase === 'geste' ? [540 + 140, 470] : null,
    traffic: (s) => s.phase === 'mecanisme' ? [TOP.opp, 420] : null,
    manual: (s) => s.phase === 'geste' ? [MANU.x - 70, MANU.y] : null,
  },
  jauge(t, s, al) {                                                 // T2 : où un choc par l'arrière vous envoie, sans chiffre
    const w = monde(t, s);                                          // roues braquées = un choc vous envoie dans la file d'en face : rouge dès 0 s
    let v = w.res ? cl(s.menace) : Math.max(cl(s.menace), 0.85 * cl(Math.abs(w.braque) / 0.85));
    if (s.phase === 'geste' && !w.res) v = Math.min(v, 1 - 0.8 * sm(T_KEEP + 0.2, T_KEEP + 1.2, t));   // roues redressées (act_keep) : la jauge retombe
    g.save(); g.globalAlpha = al;
    g.fillStyle = 'rgba(4,6,9,0.78)'; g.beginPath(); g.roundRect(150, 70, 780, 120, 18); g.fill();
    g.strokeStyle = 'rgba(220,230,242,0.28)'; g.lineWidth = 2; g.stroke();
    tagTxt("IF YOU'RE HIT", 190, 108, 28, LINE, 1, 'left', 600);
    g.fillStyle = 'rgba(220,230,242,0.12)'; g.beginPath(); g.roundRect(190, 136, 700, 26, 13); g.fill();
    g.fillStyle = lin(190, 0, 890, 0, [[0, '#7FB6E8'], [0.55, '#C9A0A0'], [1, RED]]); g.beginPath(); g.roundRect(190, 136, Math.max(26, 700 * v), 26, 13); g.fill();
    tagTxt(v > 0.5 ? 'ONCOMING LANE' : 'STRAIGHT AHEAD', 890, 108, 30, v > 0.5 ? RED : '#9CC8F0', 1, 'right', 800);
    g.restore();
  },
  exterieur(t, s) {
    const w = monde(t, s);
    g.fillStyle = lin(0, 0, 0, 1920, [[0, '#04060A'], [0.5, '#070A0F'], [1, '#030406']]); g.fillRect(-400, -400, 1880, 2720);
    if (w.res) { topScene(t, s, w, 'resultat'); return; }
    const crash = s.phase === 'ouverture' && t >= T_CRASH && t < T_NOIR1;   // h 22:41Z : le choc en vue du siège, puis noir
    const kS = crash ? sm(T_CRASH, T_NOIR0, t) : 0;
    if (crash) {                                                     // la cabine encaisse : coup vers l'avant, secousse, lacet vers la gauche
      const dt = t - T_CRASH, e = Math.exp(-dt * 3.2) * 75, punch = 1 + 0.16 * Math.exp(-dt * 7) + 0.08 * kS;
      g.save(); g.translate(540, 700); g.scale(punch, punch); g.rotate(0.2 * kS); g.translate(-540 + e * Math.sin(t * 83) + 400 * kS, -700 + e * Math.cos(t * 67) - 90 * Math.exp(-dt * 6));
    }
    windshield(t, { oncoming: s.phase === 'croyance' ? 0.5 : 1 });
    mirror(t, w, crash ? 1.6 * (1 - cl((t - T_CRASH) / 0.7)) : s.phase === 'ouverture' && T_SLOW != null ? 0.3 * bump(cl((t - T_SLOW) / 0.8)) : 0);
    blinker(t, 540, 830, 0.9);
    if (s.phase === 'croyance' || s.phase === 'geste') {           // les roues avant, reliées au volant (le volant tourne, elles aussi)
      g.save(); g.globalAlpha = 0.85; g.fillStyle = '#030405'; g.fillRect(WS.x + 120, WS.y + 205, WS.w - 240, WS.h - 215); g.restore();
      const straight = s.phase === 'geste' ? sm(T_KEEP - 0.05, T_KEEP + 0.9, t) : 0;
      frontTires(540, 560, 0.62, w.roues, 'rgba(220,230,242,0.9)', s.phase === 'geste' ? 1 : 0, straight > 0.5 ? '#7FB6E8' : RED);
    }
    if (s.phase === 'geste') manualBook(t);
    wheel(t, SW.cx, SW.cy, SW.R, w.braque);
    if (s.phase === 'ouverture') { const ta = EVT('appui_ouverture'); if (ta != null) { const [hx, hy] = handPos(SW.cx, SW.cy, SW.R, w.braque); glow(hx, hy, 200, 'rgba(255,225,190,1)', 0.35 * bump(cl((t - ta) / 1.4))); } }
    if (crash) {
      // le pare-brise se fend au choc (dans le repère de la cabine, il bouge avec elle)
      const kc = sm(T_CRASH + 0.02, T_CRASH + 0.12, t);
      if (kc > 0) { g.save(); g.globalAlpha = 0.85 * kc; g.strokeStyle = 'rgba(235,242,250,0.9)'; g.lineWidth = 3; const cx0 = 690, cy0 = 360;
        for (let i = 0; i < 11; i++) { const a = i * 0.57 + 0.3, L = (120 + 160 * ((i * 37) % 7) / 7) * kc; g.beginPath(); g.moveTo(cx0, cy0);
          g.lineTo(cx0 + Math.cos(a) * L * 0.5 + 14 * Math.sin(i * 3), cy0 + Math.sin(a) * L * 0.5); g.lineTo(cx0 + Math.cos(a) * L, cy0 + Math.sin(a) * L); g.stroke(); }
        for (const r of [40, 85]) { g.beginPath(); g.arc(cx0, cy0, r * kc, 0, TAU); g.stroke(); } g.restore(); }
      g.restore();
      const dt = t - T_CRASH, k2 = kS * kS;
      glow(540, 2100, 1900, 'rgba(255,246,230,1)', 0.8 * Math.exp(-dt * 4.5));   // les phares de derrière inondent la cabine
      g.fillStyle = `rgba(232,52,58,${0.08 + 0.12 * kS})`; g.fillRect(-400, -400, 1880, 2720);
      // la file d'en face : une voiture entière qui arrive (carrosserie sombre, calandre, phares durs), jusqu'à remplir l'écran
      const ox = lerp(430, 540, kS), oy = lerp(420, 700, k2), sp = lerp(40, 330, k2), ka = sm(0.15, 0.5, kS);
      for (const d of [-1, 1]) glow(ox + d * sp, oy, lerp(90, 700, k2), 'rgba(255,242,220,1)', 0.25 + 0.35 * kS);
      g.save(); g.globalAlpha = ka;
      g.fillStyle = '#07090C'; g.beginPath(); g.roundRect(ox - sp * 1.6, oy - sp * 0.9, sp * 3.2, sp * 1.9, sp * 0.3); g.fill();          // carrosserie
      g.fillStyle = '#151A21'; g.beginPath(); g.roundRect(ox - sp * 1.25, oy - sp * 0.95, sp * 2.5, sp * 0.55, sp * 0.15); g.fill();     // pare-brise d'en face
      g.fillStyle = '#1C222B'; g.fillRect(ox - sp * 0.55, oy - sp * 0.08, sp * 1.1, sp * 0.3);                                            // calandre
      g.strokeStyle = '#2A313B'; g.lineWidth = Math.max(2, sp * 0.03); for (let i = 1; i < 4; i++) { g.beginPath(); g.moveTo(ox - sp * 0.55, oy - sp * 0.08 + i * sp * 0.075); g.lineTo(ox + sp * 0.55, oy - sp * 0.08 + i * sp * 0.075); g.stroke(); }
      g.restore();
      for (const d of [-1, 1]) { g.fillStyle = 'rgba(255,252,245,1)'; g.beginPath(); g.ellipse(ox + d * sp, oy, lerp(8, 120, k2), lerp(6, 55, k2), 0, 0, TAU); g.fill();
        glow(ox + d * sp, oy, lerp(30, 260, k2), 'rgba(255,255,250,1)', 0.9); }
      const fl = 1 - cl(dt / 0.3); if (fl > 0) { g.fillStyle = `rgba(255,250,240,${0.9 * fl})`; g.fillRect(-400, -400, 1880, 2720); }
      const f2 = 1 - cl((t - T_NOIR0 + 0.12) / 0.1); if (t > T_NOIR0 - 0.12 && f2 > 0) { g.fillStyle = `rgba(255,250,240,${0.9 * f2})`; g.fillRect(-400, -400, 1880, 2720); }   // second impact
      const nb = sm(T_NOIR0 - 0.06, T_NOIR0 + 0.04, t); if (nb > 0) { g.fillStyle = `rgba(0,0,0,${nb})`; g.fillRect(-400, -400, 1880, 2720); }
    }
  },
  coupe(t, s) {
    const w = monde(t, s);
    const me = topScene(t, s, w, 'coupe');
    const kArrow = sm(T_SEND - 0.1, T_SEND + 0.5, t) * (1 - sm(PIC, PIC + 0.3, t));
    if (kArrow > 0.01) {                                            // « those wheels send you… » : la flèche part dans l'axe des roues
      g.save(); g.translate(TOP.lane, TOP.stop); g.rotate(-0.62); g.globalAlpha = kArrow; g.strokeStyle = RED; g.lineWidth = 10; g.setLineDash([22, 16]);
      g.beginPath(); g.moveTo(0, -130); g.lineTo(0, -130 - 330 * kArrow); g.stroke(); g.setLineDash([]);
      g.fillStyle = RED; g.beginPath(); g.moveTo(0, -500); g.lineTo(-30, -450); g.lineTo(30, -450); g.closePath(); g.fill(); g.restore();
    }
    if (t > T_HIT - 0.05 && t < T_HIT + 0.5) glow(TOP.lane, TOP.stop + 120, 260, 'rgba(255,230,200,1)', 0.35 * (1 - (t - T_HIT) / 0.5));
    if (s.pic > 0) { g.save(); g.globalCompositeOperation = 'lighter'; g.fillStyle = rad(me.x, me.y, 0, 1200, [[0, `rgba(255,120,110,${0.55 * s.pic})`], [1, 'rgba(255,80,80,0)']]); g.fillRect(-200, -200, 1480, 2320); g.restore(); }
  },
};
