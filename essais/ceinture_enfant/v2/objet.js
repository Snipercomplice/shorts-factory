// Objet du Reel ceinture « nouvelle forme » (en_ep80_childbelt_v2, h 19/11 15:53Z : même sujet que la v1, refait en
// fonctions pour une comparaison côte à côte). Repris de essais/ceinture_enfant/moteur/objet.js (v1, intacte) avec :
//   - décor de JOUR en couleur (lunette arrière sur ciel et arbres, banquette claire, rehausseur bleu canard) : fiche « jour » ;
//   - plan A = la PREUVE (sangle bloquée, ciseaux ouverts, manuel Toyota en médaillon) ; plan B = « not jammed » ;
//   - coupe : bascule du cliquet, rentrée cran par cran, flèches « IN » oui / « OUT » non sur « only goes one way. In. » ;
//   - plan D (relance) = la scène : la sangle vide tirée à fond, elle revient cran par cran et serre (pic), on tire en vain,
//     les ciseaux reviennent (boucle sur 0 s) ;
//   - plan E : on boucle la place vide (clac), puis la remise à zéro en médaillon (la bobine rentre à fond, le cliquet se
//     relève), puis la fin : bouton S'ABONNER puis ENVOYER, montrés et touchés sur leur mot.
// AUCUN temps écrit à la main : tout vient du découpage (événements act_* posés par le chef, mots des sous-titres).
const RED = '#E8343A', LINE = 'rgba(232,238,245,0.92)', ICE = '#DCE6F2', BLUE = '#7FB6E8', ORANGE_ = '#FF6B1A';
const sm = (a, b, x) => { const u = cl((x - a) / (b - a)); return u * u * u * (u * (u * 6 - 15) + 10); };
const DK = window.DECOUPAGE;
const EVTS = n => DK.events.filter(e => e.name === n).map(e => e.t);
const EVT = (n, i = 0) => { const l = EVTS(n); return l.length > i ? l[i] : null; };
const ST = DK.textes.sous_titres;
const tMot = (re, apres = 0) => { const s = ST.find(([a, , l]) => a >= apres && re.test(l.replace(/\*/g, ''))); return s ? s[0] : null; };
const R0 = DK.resultat[0], R1 = DK.resultat[1], PIC = DK.pic, GESTE = DK.geste[0];
const PL = DK.plans, P = n => PL.find(p => p.type === n), COUPE_A = P('mecanisme').a, MONTEE_A = P('montee').a;
const pullDans = (a, b, d) => EVTS('act_pull').find(x => x >= a - 0.1 && x < b) ?? d;
// plan A, la preuve
const T_MANU = tMot(/manual/) ?? 4.6, T_SCI0 = tMot(/scissors/) ?? 6.4, T_LACHE = DK.events.find(e => e.name === 'appui_ouverture')?.t ?? 3.6;
// ouverture refaite (h 19/11 17:31Z) : la sangle sortie rentre (« winds back in »), un cran par « click », puis serre sur « won't let go »
const T_WIND = tMot(/winds/) ?? 1.1, CLICS0 = ST.filter(([a, , l]) => a < T_LACHE && /^click/i.test(l.replace(/\*/g, ''))).map(x => x[0]);
// plan B
const T_TUG0 = PL[1].a + 0.12, T_JAM = tMot(/jammed/, PL[1].a - 0.2) ?? PL[1].a + 0.3, T_JOB = tMot(/job/, PL[1].a) ?? PL[1].a + 1.3;
// coupe
const T_UNW = pullDans(COUPE_A, MONTEE_A, COUPE_A + 0.2), T_SW = EVT('act_switch') ?? COUPE_A + 2;
const T_ONE = tMot(/one way|only goes/, COUPE_A) ?? MONTEE_A - 1.6, T_IN = tMot(/^In\.?$/, T_ONE) ?? MONTEE_A - 0.6;
// plan D, la scène
const T_OUT = pullDans(MONTEE_A, PIC, MONTEE_A + 1.4);                  // « pulls it all the way out »
const T_W0 = EVT('act_wrap') ?? T_OUT + 1.1;                             // « it wraps their neck » : la sangle revient
const N_CRANS = 4, CRANS = Array.from({ length: N_CRANS }, (_, i) => T_W0 + i * (PIC - 0.12 - T_W0) / (N_CRANS - 1));
const T_TUG = pullDans(PIC + 0.3, GESTE, PIC + 1.4);                     // « Pull as hard as you want »
const T_INCH = tMot(/inch/, PIC) ?? T_TUG + 1.2, T_SCI1 = tMot(/scissors/, PIC) ?? GESTE - 0.6;
// plan E
const T_BUCK = EVT('act_buckle') ?? GESTE + 0.8, T_CLAC = T_BUCK + 0.85;
const T_STUCK = tMot(/Already/, GESTE) ?? GESTE + 4, T_ROLL = EVT('act_roll') ?? T_STUCK + 1.4, T_RESET = EVT('act_reset') ?? T_ROLL + 1.3;
const T_FOLLOW = EVT('act_follow') ?? DK.dur - 3, T_SEND = EVT('act_send') ?? T_FOLLOW + 0.7;
const FIN_A = T_FOLLOW - 0.18;
const bump = (k, a = 0.2, b = 0.75) => ss(0, a, k) * (1 - ss(b, 1, k));
function glow(x, y, r, col, a) { if (a < 0.01) return; g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = Math.min(1, a); g.fillStyle = rad(x, y, 0, r, [[0, col], [1, 'rgba(0,0,0,0)']]); g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore(); }
function tagTxt(s, x, y, size, col = LINE, al = 1, align = 'center', w = 700) { if (al < 0.01) return; g.save(); g.globalAlpha = al; g.font = `${w} ${size}px Inter, Arial, sans-serif`; g.textAlign = align; g.textBaseline = 'middle';
  g.lineJoin = 'round'; g.strokeStyle = 'rgba(5,8,12,0.75)'; g.lineWidth = size * 0.22; g.strokeText(s, x, y); g.fillStyle = col; g.fillText(s, x, y); g.restore(); }

// ------------------------------------------------------------------ matières (motifs tirés une fois)
function motif(w, h, draw) { const k = document.createElement('canvas'); k.width = w; k.height = h; const q = k.getContext('2d'); draw(q, w, h); return g.createPattern(k, 'repeat'); }
const SERGE = motif(24, 24, (q, w, h) => { q.fillStyle = '#272C34'; q.fillRect(0, 0, w, h);
  for (let i = -h; i < w + h; i += 4) { q.strokeStyle = 'rgba(255,255,255,0.075)'; q.lineWidth = 1.5; q.beginPath(); q.moveTo(i, 0); q.lineTo(i + h, h); q.stroke();
    q.strokeStyle = 'rgba(0,0,0,0.28)'; q.lineWidth = 1; q.beginPath(); q.moveTo(i + 2, 0); q.lineTo(i + 2 + h, h); q.stroke(); } });
let gs = 7; const grnd = () => (gs = (gs * 16807) % 2147483647) / 2147483647;
const GRAIN = motif(160, 160, (q, w, h) => { for (let i = 0; i < 1400; i++) { const v = grnd() < 0.5 ? 255 : 0; q.fillStyle = `rgba(${v},${v},${v},${0.025 + grnd() * 0.03})`; q.fillRect(grnd() * w, grnd() * h, 1.5, 1.5); } });
const TISSU = motif(18, 18, (q, w, h) => { q.fillStyle = '#5A6272'; q.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 3) { q.fillStyle = y % 6 ? 'rgba(255,255,255,0.05)' : 'rgba(0,0,0,0.16)'; q.fillRect(0, y, w, 1.5); } for (let x = 0; x < w; x += 3) { q.fillStyle = 'rgba(0,0,0,0.08)'; q.fillRect(x, 0, 1, h); } });
const LUM = { x: 980, y: 140, dx: -0.55, dy: 0.83 };                   // le soleil par la lunette arrière

// ------------------------------------------------------------------ sangle : ruban texturé le long d'une courbe
function catmull(P, n = 16) { const out = []; for (let i = 0; i < P.length - 1; i++) { const p0 = P[Math.max(0, i - 1)], p1 = P[i], p2 = P[i + 1], p3 = P[Math.min(P.length - 1, i + 2)];
    for (let k = 0; k < n; k++) { const t = k / n, t2 = t * t, t3 = t2 * t; out.push([0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3),
      0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)]); } }
  out.push(P[P.length - 1]); return out; }
function longueurs(C) { const L = [0]; for (let i = 1; i < C.length; i++) L.push(L[i - 1] + Math.hypot(C[i][0] - C[i - 1][0], C[i][1] - C[i - 1][1])); return L; }
function troncon(C, a, b) { const L = longueurs(C), T = L[L.length - 1], out = []; for (let i = 0; i < C.length; i++) if (L[i] >= a * T && L[i] <= b * T) out.push(C[i]); return out.length > 1 ? out : null; }
// opts : tension (0-1, traits rouges et tremblement), reperes (coutures fixes par rapport au bout de la languette : elles
// filent vers le renvoi quand la sangle rentre)
function ruban(C, w, o = {}) {
  if (!C || C.length < 2) return;
  const Lf = [], Rt = [], N = [];
  for (let i = 0; i < C.length; i++) { const a = C[Math.max(0, i - 1)], b = C[Math.min(C.length - 1, i + 1)]; let dx = b[0] - a[0], dy = b[1] - a[1]; const d = Math.hypot(dx, dy) || 1; dx /= d; dy /= d;
    const nx = -dy, ny = dx; N.push([nx, ny, dx, dy]); Lf.push([C[i][0] + nx * w / 2, C[i][1] + ny * w / 2]); Rt.push([C[i][0] - nx * w / 2, C[i][1] - ny * w / 2]); }
  const poly = () => { g.beginPath(); g.moveTo(Lf[0][0], Lf[0][1]); Lf.forEach(p => g.lineTo(p[0], p[1])); for (let i = Rt.length - 1; i >= 0; i--) g.lineTo(Rt[i][0], Rt[i][1]); g.closePath(); };
  g.save(); g.shadowColor = 'rgba(0,0,0,0.42)'; g.shadowBlur = 26; g.shadowOffsetX = 10; g.shadowOffsetY = 18; poly(); g.fillStyle = '#1E2229'; g.fill(); g.restore();
  g.save(); poly(); g.clip(); g.fillStyle = SERGE; g.fillRect(-200, -200, 1480, 2320);
  for (let i = 0; i < C.length - 1; i++) { const [, , tx, ty] = N[i]; const face = cl(0.5 + 0.5 * (tx * LUM.dx + ty * LUM.dy)), a = 0.32 * Math.pow(face, 3);
    if (a < 0.01) continue; g.beginPath(); g.moveTo(Lf[i][0], Lf[i][1]); g.lineTo(Lf[i + 1][0], Lf[i + 1][1]); g.lineTo(Rt[i + 1][0], Rt[i + 1][1]); g.lineTo(Rt[i][0], Rt[i][1]); g.closePath();
    g.fillStyle = `rgba(255,236,205,${a})`; g.fill(); }
  const bord = (S, col, lw) => { g.beginPath(); g.moveTo(S[0][0], S[0][1]); S.forEach(p => g.lineTo(p[0], p[1])); g.strokeStyle = col; g.lineWidth = lw; g.stroke(); };
  bord(Lf, 'rgba(220,232,245,0.30)', 4); bord(Rt, 'rgba(0,0,0,0.6)', 6);
  const dec = (S, k) => S.map((p, i) => [lerp(C[i][0], p[0], k), lerp(C[i][1], p[1], k)]);
  bord(dec(Lf, 0.78), 'rgba(200,215,232,0.16)', 2); bord(dec(Rt, 0.78), 'rgba(200,215,232,0.10)', 2);
  if (o.reperes) { const L = longueurs(C), T = L[L.length - 1];      // coutures transversales, comptées depuis la languette
    g.strokeStyle = 'rgba(225,235,245,0.32)'; g.lineWidth = 3;
    for (let d = 150; d < T - 30; d += 150) { const s = T - d; let i = 0; while (i < L.length - 1 && L[i + 1] < s) i++;
      const [nx, ny] = N[i]; g.beginPath(); g.moveTo(C[i][0] + nx * w * 0.38, C[i][1] + ny * w * 0.38); g.lineTo(C[i][0] - nx * w * 0.38, C[i][1] - ny * w * 0.38); g.stroke(); } }
  if (o.tension > 0.01) { g.globalAlpha = o.tension; bord(Lf, 'rgba(232,52,58,0.75)', 5); bord(Rt, 'rgba(232,52,58,0.55)', 5); g.globalAlpha = 1; }
  g.fillStyle = GRAIN; g.fillRect(-200, -200, 1480, 2320);
  g.restore();
}

// ------------------------------------------------------------------ pièces
function anneau(x, y, a) {                                              // renvoi de sangle vissé dans le montant
  g.save(); g.translate(x, y); g.rotate(a); g.scale(0.62, 0.62);
  g.save(); g.shadowColor = 'rgba(0,0,0,0.7)'; g.shadowBlur = 30; g.shadowOffsetY = 14;
  g.fillStyle = lin(-120, -70, 120, 90, [[0, '#3A414B'], [0.5, '#232830'], [1, '#14181D']]); g.beginPath(); g.roundRect(-120, -78, 240, 156, 46); g.fill(); g.restore();
  g.strokeStyle = 'rgba(190,210,235,0.35)'; g.lineWidth = 3; g.beginPath(); g.roundRect(-118, -76, 236, 152, 44); g.stroke();
  g.fillStyle = '#07090C'; g.beginPath(); g.roundRect(-92, 6, 184, 30, 15); g.fill();
  g.fillStyle = lin(-92, 0, 92, 0, [[0, '#59616C'], [0.5, '#D7DEE6'], [1, '#4A515B']]); g.fillRect(-92, 34, 184, 5);
  g.fillStyle = rad(-6, -40, 2, 30, [[0, '#E8EEF4'], [0.5, '#8E98A4'], [1, '#3A414A']]); g.beginPath(); g.arc(0, -34, 26, 0, TAU); g.fill();
  g.strokeStyle = '#2A3038'; g.lineWidth = 6; g.beginPath(); g.moveTo(-14, -34); g.lineTo(14, -34); g.moveTo(0, -48); g.lineTo(0, -20); g.stroke();
  g.restore();
}
function languette(x, y, a) {                                           // pêne métallique et sa partie plastique
  g.save(); g.translate(x, y); g.rotate(a); g.scale(0.72, 0.72);
  g.save(); g.shadowColor = 'rgba(0,0,0,0.7)'; g.shadowBlur = 24; g.shadowOffsetY = 12;
  g.fillStyle = lin(-70, 0, 70, 0, [[0, '#20252C'], [1, '#0E1115']]); g.beginPath(); g.roundRect(-74, -150, 148, 120, 26); g.fill(); g.restore();
  g.fillStyle = lin(-48, 0, 48, 0, [[0, '#5D6672'], [0.35, '#F2F6FA'], [0.5, '#B8C2CD'], [0.75, '#7E8894'], [1, '#3E454E']]);
  g.beginPath(); g.moveTo(-46, -40); g.lineTo(46, -40); g.lineTo(46, 90); g.quadraticCurveTo(46, 112, 24, 112); g.lineTo(-24, 112); g.quadraticCurveTo(-46, 112, -46, 90); g.closePath(); g.fill();
  g.fillStyle = '#0A0C0F'; g.beginPath(); g.roundRect(-22, 30, 44, 34, 8); g.fill();
  g.fillStyle = 'rgba(255,255,255,0.65)'; g.fillRect(-30, -36, 6, 120);
  g.restore();
}
const BOUCLE = { x: 950, y: 1495, a: -0.2 }, LANG = { x: 915, y: 1430, a: -0.25 };
function boucle(eclat = 0) {
  g.save(); g.translate(BOUCLE.x, BOUCLE.y); g.rotate(BOUCLE.a); g.scale(0.72, 0.72);
  g.fillStyle = lin(-60, 0, 60, 0, [[0, '#2A3038'], [1, '#101318']]); g.beginPath(); g.roundRect(-62, -40, 124, 180, 30); g.fill();
  g.fillStyle = '#B4262C'; g.beginPath(); g.roundRect(-40, -10, 80, 40, 10); g.fill(); g.fillStyle = 'rgba(255,255,255,0.3)'; g.fillRect(-32, -6, 64, 4);
  g.restore();
  glow(BOUCLE.x - 20, BOUCLE.y - 50, 160, 'rgba(160,205,255,1)', 0.7 * eclat);
}
function gant(px, py, ang, sc = 1, bras = [-1, 1]) {                    // main gantée qui pince la sangle (avant-bras hors champ)
  g.save(); g.translate(px, py);
  const ex = bras[0] * 520 * sc, ey = bras[1] * 520 * sc;                 // manche sombre qui se perd dans la nuit
  g.strokeStyle = lin(0, 0, ex, ey, [[0, '#15181D'], [0.6, 'rgba(10,12,15,0.9)'], [1, 'rgba(6,8,10,0)']]); g.lineWidth = 104 * sc; g.lineCap = 'butt'; g.beginPath(); g.moveTo(0, 0); g.lineTo(ex, ey); g.stroke();
  g.rotate(ang);
  g.shadowColor = 'rgba(0,0,0,0.7)'; g.shadowBlur = 24; g.fillStyle = '#2F343C'; g.beginPath(); g.ellipse(0, 0, 80 * sc, 62 * sc, 0, 0, TAU); g.fill(); g.shadowColor = 'transparent';
  g.strokeStyle = 'rgba(190,200,215,0.25)'; g.lineWidth = 3; for (let i = -1; i <= 1; i++) { g.beginPath(); g.moveTo(i * 26 * sc, -40 * sc); g.lineTo(i * 26 * sc, 30 * sc); g.stroke(); }
  g.restore();
}
function ciseaux(x, y, ouv, a) {                                        // ciseaux d'acier qui se ferment sur la sangle
  g.save(); g.translate(x, y); g.rotate(a);
  for (const d of [-1, 1]) { g.save(); g.rotate(d * ouv * 0.45);
    g.fillStyle = lin(0, -14, 0, 14, [[0, '#F2F6FA'], [0.5, '#9AA4AF'], [1, '#4A525C']]); g.beginPath(); g.moveTo(0, -10 * d); g.lineTo(230, -3 * d); g.lineTo(240, 6 * d); g.lineTo(0, 14 * d); g.closePath(); g.fill();
    g.strokeStyle = '#2A3038'; g.lineWidth = 16; g.beginPath(); g.ellipse(-110, d * 34, 62, 34, d * 0.25, 0, TAU); g.stroke();
    g.strokeStyle = 'rgba(200,210,225,0.25)'; g.lineWidth = 3; g.beginPath(); g.ellipse(-110, d * 34, 62, 34, d * 0.25, 0, TAU); g.stroke();
    g.fillStyle = '#2A3038'; g.fillRect(-55, d * 6 - 8, 60, 16); g.restore(); }
  g.fillStyle = rad(-3, -3, 1, 14, [[0, '#E9EEF3'], [1, '#535B65']]); g.beginPath(); g.arc(0, 0, 11, 0, TAU); g.fill();
  g.restore();
}


// ------------------------------------------------------------------ décor de jour, tiré une fois (banquette claire, lunette sur ciel, rehausseur bleu canard)
function rehausseur(q, X) {
  const shade = (x0, x1) => q.createLinearGradient(x0, 0, x1, 0);
  const part = (path, base, x0, x1) => { q.save(); q.shadowColor = 'rgba(20,30,40,0.45)'; q.shadowBlur = 34; q.shadowOffsetY = 16; path(); q.fillStyle = base; q.fill(); q.restore();
    q.save(); path(); q.clip(); q.globalAlpha = 0.28; q.fillStyle = TISSU; q.fillRect(0, 0, 1080, 1920); q.globalAlpha = 1;
    const s = shade(x0, x1); s.addColorStop(0, 'rgba(0,0,0,0.30)'); s.addColorStop(0.55, 'rgba(0,0,0,0)'); s.addColorStop(1, 'rgba(255,238,210,0.28)'); q.fillStyle = s; q.fillRect(0, 0, 1080, 1920); q.restore(); };
  part(() => { q.beginPath(); q.moveTo(X - 260, 1560); q.lineTo(X - 280, 760); q.bezierCurveTo(X - 290, 520, X - 200, 450, X, 450); q.bezierCurveTo(X + 200, 450, X + 290, 520, X + 280, 760); q.lineTo(X + 260, 1560); q.closePath(); }, '#2C6C88', X - 290, X + 290);
  part(() => { q.beginPath(); q.roundRect(X - 190, 500, 380, 280, 70); }, '#3B82A0', X - 190, X + 190);
  part(() => { q.beginPath(); q.moveTo(X - 200, 840); q.lineTo(X + 200, 840); q.quadraticCurveTo(X + 225, 840, X + 228, 870); q.lineTo(X + 240, 1330); q.lineTo(X - 240, 1330); q.lineTo(X - 228, 870); q.quadraticCurveTo(X - 225, 840, X - 200, 840); q.closePath(); }, '#347793', X - 240, X + 240);
  part(() => { q.beginPath(); q.roundRect(X - 250, 1330, 500, 230, 50); }, '#3B82A0', X - 250, X + 250);
  for (const d of [-1, 1]) part(() => { q.beginPath(); q.roundRect(X + d * 250 - 70, 1250, 140, 180, 40); }, '#255C75', X + d * 250 - 70, X + d * 250 + 70);
  q.strokeStyle = 'rgba(255,255,255,0.28)'; q.lineWidth = 2.5; q.setLineDash([9, 8]);
  q.beginPath(); q.roundRect(X - 170, 520, 340, 240, 58); q.stroke(); q.beginPath(); q.moveTo(X - 175, 880); q.lineTo(X - 185, 1300); q.moveTo(X + 175, 880); q.lineTo(X + 185, 1300); q.stroke(); q.setLineDash([]);
  const clip = (x, y, w, h, a) => { q.save(); q.translate(x, y); q.rotate(a); const gr = q.createLinearGradient(0, -h / 2, 0, h / 2); gr.addColorStop(0, '#E2484D'); gr.addColorStop(1, '#7A1C20'); q.fillStyle = gr; q.beginPath(); q.roundRect(-w / 2, -h / 2, w, h, 12); q.fill(); q.restore(); };
  clip(X + 205, 800, 92, 40, -0.15); clip(X + 250, 1400, 110, 42, 0);
}
const SIEGE_X = 690, GUIDE_E = [SIEGE_X - 205, 806], GUIDE_B = [SIEGE_X - 250, 1402];
function guides() {                                                      // guides rouges du rehausseur, PAR-DESSUS la sangle
  const clip = (x, y, w, h, a) => { g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = lin(0, -h / 2, 0, h / 2, [[0, '#E2484D'], [1, '#7A1C20']]); g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 12); g.fill(); g.fillStyle = 'rgba(255,255,255,0.25)'; g.fillRect(-w / 2 + 8, -h / 2 + 5, w - 16, 4); g.restore(); };
  clip(GUIDE_E[0], GUIDE_E[1], 104, 46, 0.35); clip(GUIDE_B[0], GUIDE_B[1], 120, 46, 0.03);
}
function fond(avecSiege) {
  const k = document.createElement('canvas'); k.width = 1480; k.height = 2320; const q = k.getContext('2d');   // marge de 200 px : la caméra peut reculer
  q.fillStyle = '#596170'; q.fillRect(0, 0, 1480, 2320); q.translate(200, 200);
  // la lunette arrière : ciel de jour, arbres et toits flous
  q.save(); q.beginPath(); q.moveTo(-250, -220); q.lineTo(1330, -220); q.lineTo(1330, 410); q.quadraticCurveTo(540, 340, -250, 410); q.clip();
  let gr = q.createLinearGradient(0, -220, 0, 420); gr.addColorStop(0, '#7DB9E8'); gr.addColorStop(1, '#D9ECF8'); q.fillStyle = gr; q.fillRect(-250, -220, 1580, 640);
  q.filter = 'blur(9px)';
  q.fillStyle = '#C7835F'; q.beginPath(); q.moveTo(300, 330); q.lineTo(420, 240); q.lineTo(560, 330); q.fill(); q.fillStyle = '#EDE3D2'; q.fillRect(320, 330, 220, 90);
  let s = 5; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 16; i++) { const x = -200 + r() * 1500, y = 300 + r() * 80, rr_ = 60 + r() * 90; q.fillStyle = i % 3 ? '#5F8F5A' : '#7AA86E'; q.beginPath(); q.ellipse(x, y, rr_, rr_ * 0.8, 0, 0, TAU); q.fill(); }
  q.restore();
  const halo = (r_, col, a) => { const h = q.createRadialGradient(LUM.x, LUM.y, 0, LUM.x, LUM.y, r_); h.addColorStop(0, col); h.addColorStop(1, 'rgba(0,0,0,0)'); q.save(); q.globalCompositeOperation = 'lighter'; q.globalAlpha = a; q.fillStyle = h; q.fillRect(-200, -200, 1480, 2320); q.restore(); };
  halo(380, 'rgba(255,246,220,1)', 0.75);
  // la banquette (dossier flou)
  q.save(); q.filter = 'blur(4px)';
  q.fillStyle = TISSU; q.beginPath(); q.moveTo(-250, 430); q.quadraticCurveTo(540, 360, 1330, 430); q.lineTo(1330, 2180); q.lineTo(-250, 2180); q.fill();
  gr = q.createLinearGradient(0, 380, 0, 1980); gr.addColorStop(0, 'rgba(255,240,215,0.10)'); gr.addColorStop(1, 'rgba(20,24,32,0.35)'); q.fillStyle = gr; q.fillRect(-250, 360, 1580, 1840);
  q.strokeStyle = 'rgba(30,34,44,0.35)'; q.lineWidth = 6; q.beginPath(); q.moveTo(-250, 1240); q.quadraticCurveTo(540, 1200, 1330, 1240); q.stroke();
  q.restore();
  // rai de soleil en diagonale sur la banquette
  q.save(); q.globalCompositeOperation = 'lighter'; q.globalAlpha = 0.10; q.fillStyle = '#FFF1D6'; q.beginPath(); q.moveTo(760, 380); q.lineTo(1100, 380); q.lineTo(700, 2100); q.lineTo(300, 2100); q.fill(); q.restore();
  if (avecSiege) { q.save(); q.filter = 'blur(2px)'; rehausseur(q, SIEGE_X); q.restore(); }
  const pil = () => { q.beginPath(); q.moveTo(-220, -220); q.lineTo(250, -220); q.lineTo(250, -20); q.bezierCurveTo(250, 600, 260, 1000, 345, 1980); q.lineTo(360, 2180); q.lineTo(-220, 2180); q.closePath(); };
  q.save(); q.shadowColor = 'rgba(20,24,32,0.45)'; q.shadowBlur = 40; q.shadowOffsetX = 16; pil(); gr = q.createLinearGradient(0, 0, 340, 0); gr.addColorStop(0, '#8E959F'); gr.addColorStop(0.8, '#A9AFB7'); gr.addColorStop(1, '#7C838C'); q.fillStyle = gr; q.fill(); q.restore();
  q.save(); pil(); q.clip(); q.fillStyle = GRAIN; q.fillRect(-220, -220, 1480, 2400); q.restore();
  q.strokeStyle = 'rgba(255,255,255,0.45)'; q.lineWidth = 3; q.beginPath(); q.moveTo(250, -20); q.bezierCurveTo(250, 600, 260, 1000, 345, 1980); q.stroke();
  return k;
}
const FOND_SIEGE = fond(true), FOND_VIDE = fond(false);

// ------------------------------------------------------------------ état du monde
// mou : sangle sortie (0 tendue sur le rehausseur, 1 sortie à fond) ; serre : sangle qui serre (traits rouges, tremblement) ;
// alr : cliquet « siège enfant » engagé (ne fait plus que rentrer) ; coupe0 : ciseaux ; vide : la place d'à côté, bouclée au geste
const P_TENDU = [[160, 352], [215, 520], [330, 700], [485, 806], [600, 900], [730, 1040], [840, 1200], [910, 1330], [935, 1460]];
const P_SORTI = [[160, 352], [205, 640], [255, 1000], [335, 1390], [470, 1760], [640, 1880], [800, 1770], [900, 1610], [935, 1460]];
const P_REPOS = [[160, 352], [215, 520], [320, 690], [470, 800], [590, 900], [725, 1045], [835, 1205], [905, 1335], [935, 1460]];
function monde(t, s) {
  const ph = s.phase; let mou = 0, serre = 0, alr = 1, tire = 0;
  if (ph === 'ouverture') {                                             // la sangle tirée à fond rentre, cran par cran, puis ne lâche plus
    const c0 = CLICS0.length ? CLICS0[0] : T_LACHE - 1;
    mou = lerp(1, 0.78, sm(T_WIND, c0 - 0.05, t));
    CLICS0.forEach((c, i) => { if (t >= c - 0.03) mou = Math.min(mou, 0.78 * (1 - (i + 1) / CLICS0.length) + 0.04 * Math.exp(-(t - c) * 12)); });
    if (CLICS0.length && t >= CLICS0[CLICS0.length - 1]) mou = Math.max(0, mou);
    serre = sm(T_LACHE - 0.1, T_LACHE + 0.6, t);
  }
  else if (ph === 'croyance') { serre = 0.8; tire = bump(cl((t - T_TUG0) / 0.9), 0.25, 0.6); }
  else if (ph === 'montee') {                                           // la scène : tirée à fond, elle revient cran par cran, puis serre
    alr = 0; mou = lerp(0.12, 1, sm(T_OUT, T_OUT + 0.85, t));
    if (t >= T_OUT + 0.85) alr = 1;
    CRANS.forEach((c, i) => { if (t >= c - 0.02) mou = Math.min(mou, 1 - (i + 1) / N_CRANS + 0.04 * Math.exp(-(t - c) * 12)); });
    if (t >= CRANS[N_CRANS - 1]) mou = Math.max(0, mou);
    serre = sm(PIC - 0.1, PIC + 0.6, t);
    if (t < T_OUT) { mou = 0.12; alr = 0; }
    tire = bump(cl((t - T_TUG + 0.15) / 0.9), 0.25, 0.6);
  }
  const vide = ph === 'geste';
  return { mou, serre, alr, tire, vide, res: vide && t >= T_CLAC };
}
function chemin(m, t) {                                                  // la sangle d'épaule, du renvoi à la languette
  const e = m.mou, P = P_TENDU.map((p, i) => { const r = P_REPOS[i], o = P_SORTI[i];
    let x = lerp(lerp(p[0], r[0], cl(1 - m.serre)), o[0], e), y = lerp(lerp(p[1], r[1], cl(1 - m.serre)), o[1], e);
    if (m.serre > 0 && i > 0 && i < 8) { const tr = Math.sin(t * 57 + i) * 2.2 * m.serre; x += tr; y -= tr * 0.6; }
    if (m.tire > 0 && (i === 2 || i === 3)) { x -= 70 * m.tire; y += 45 * m.tire; }
    return [x, y]; });
  return catmull(P);
}

// ------------------------------------------------------------------ coupe : l'enrouleur
const CX = 580, CY = 800, NT = 24;
// st : {unw (bobine vidée 0-1), sw (cliquet engagé 0-1), rentre (crans rentrés), fleches (0-1), tsw (instant de la bascule)}
function etatCoupe(t) { return { unw: sm(T_UNW - 0.05, T_UNW + 1.1, t), sw: sm(T_SW - 0.05, T_SW + 0.35, t), rentre: Math.floor(cl((t - (T_SW + 0.8)) / 0.32, 0, 6)), fleches: sm(T_ONE - 0.1, T_ONE + 0.3, t), tsw: T_SW }; }
function etatRemise(t) { return { unw: 1 - sm(T_ROLL, T_ROLL + 1.2, t), sw: 1 - sm(T_RESET - 0.05, T_RESET + 0.3, t), rentre: 0, fleches: 0, tsw: -9 }; }
function enrouleur(t, s, st) {
  const { unw, sw, rentre } = st;
  const RS = lerp(200, 128, unw) + rentre * 6, RO = RS + 34, RI = RS + 8;
  const rot = -unw * 9.5 + rentre * (TAU / NT) * 1 - (t >= T_SW + 0.8 ? 0 : 0);
  g.fillStyle = '#0B111A'; g.fillRect(-300, -300, 1680, 2520);
  g.fillStyle = rad(540, 900, 0, 1100, [[0, '#142033'], [1, '#070A10']]); g.fillRect(-300, -300, 1680, 2520);
  g.strokeStyle = 'rgba(120,160,210,0.07)'; g.lineWidth = 1; for (let x = -280; x < 1360; x += 40) { g.beginPath(); g.moveTo(x, -300); g.lineTo(x, 2220); g.stroke(); } for (let y = -280; y < 2220; y += 40) { g.beginPath(); g.moveTo(-300, y); g.lineTo(1380, y); g.stroke(); }
  const X = 540, Y = 860;
  g.save(); g.shadowColor = 'rgba(0,0,0,0.8)'; g.shadowBlur = 50; g.shadowOffsetY = 24;
  g.fillStyle = lin(X - 330, Y - 330, X + 330, Y + 330, [[0, '#4B5561'], [0.5, '#2A313A'], [1, '#171B21']]); g.beginPath(); g.roundRect(X - 330, Y - 330, 660, 680, 40); g.fill(); g.restore();
  g.fillStyle = '#0D1117'; g.beginPath(); g.roundRect(X - 300, Y - 300, 600, 620, 30); g.fill();
  for (const [x, y] of [[X - 300, Y - 300], [X + 270, Y - 300], [X - 300, Y + 290], [X + 270, Y + 290]]) { g.fillStyle = rad(x + 15, y + 15, 1, 16, [[0, '#DDE4EC'], [1, '#4B535D']]); g.beginPath(); g.arc(x + 15, y + 15, 12, 0, TAU); g.fill(); }
  g.strokeStyle = 'rgba(127,182,232,0.55)'; g.lineWidth = 5; g.beginPath(); for (let a = 0; a < 7 * TAU; a += 0.05) { const r = 40 + a * 9.5, aa = a + unw * 3; g.lineTo(X - 170 + Math.cos(aa) * r * 0.3, Y + 220 + Math.sin(aa) * r * 0.3); } g.stroke();
  // flasque = roue à rochet
  g.save(); g.translate(CX, CY); g.rotate(rot); g.shadowColor = 'rgba(0,0,0,0.75)'; g.shadowBlur = 30; g.beginPath();
  for (let i = 0; i < NT; i++) { const a0 = i / NT * TAU, a1 = (i + 0.8) / NT * TAU; g.lineTo(Math.cos(a0) * RI, Math.sin(a0) * RI); g.lineTo(Math.cos(a1) * RO, Math.sin(a1) * RO); g.lineTo(Math.cos(a1 + 0.02) * RI, Math.sin(a1 + 0.02) * RI); }
  g.closePath(); g.fillStyle = lin(-RO, -RO, RO, RO, [[0, '#EEF2F6'], [0.4, '#9CA6B1'], [1, '#3F4750']]); g.fill(); g.restore();
  // sangle enroulée
  g.save(); g.beginPath(); g.arc(CX, CY, RS, 0, TAU); g.clip(); g.fillStyle = SERGE; g.fillRect(CX - RS, CY - RS, 2 * RS, 2 * RS);
  for (let r = 60; r < RS; r += 13) { g.strokeStyle = 'rgba(0,0,0,0.45)'; g.lineWidth = 2.5; g.beginPath(); g.arc(CX, CY, r, 0, TAU); g.stroke(); g.strokeStyle = 'rgba(200,220,245,0.07)'; g.lineWidth = 2; g.beginPath(); g.arc(CX, CY, r + 3, 0, TAU); g.stroke(); }
  g.fillStyle = rad(CX - 80, CY - 100, 10, RS * 1.2, [[0, 'rgba(190,215,240,0.22)'], [1, 'rgba(0,0,0,0.35)']]); g.fillRect(CX - RS, CY - RS, 2 * RS, 2 * RS); g.restore();
  g.fillStyle = rad(CX - 8, CY - 8, 2, 30, [[0, '#2B3138'], [1, '#0B0E12']]); g.beginPath(); g.arc(CX, CY, 26, 0, TAU); g.fill();
  // la sangle quitte la bobine vers le haut ; coutures qui défilent (sortie puis rentrée cran par cran)
  const bx = CX + RS - 4;
  g.fillStyle = SERGE; g.fillRect(bx, -300, 110, CY + 300);
  g.strokeStyle = 'rgba(220,232,245,0.25)'; g.lineWidth = 5; g.beginPath(); g.moveTo(bx + 108, CY); g.lineTo(bx + 108, -300); g.stroke();
  const def = unw * 900 - rentre * 40; g.strokeStyle = 'rgba(225,235,245,0.32)'; g.lineWidth = 3;
  for (let k = 0; k < 12; k++) { const y = CY - 60 - ((k * 150 + def) % 1500 + 1500) % 1500; if (y > -300 && y < CY - 40) { g.beginPath(); g.moveTo(bx + 12, y); g.lineTo(bx + 98, y); g.stroke(); } }
  // le cliquet « siège enfant » : écarté, puis engagé dans une dent (rouge, lueur)
  const AT = (19 + 0.6) / NT * TAU, TIP = { x: CX + Math.cos(AT) * (RI + 6), y: CY + Math.sin(AT) * (RI + 6) };
  const PV = { x: CX + Math.cos(AT - 0.42) * (RO + 120), y: CY + Math.sin(AT - 0.42) * (RO + 120) };
  const pa = Math.atan2(TIP.y - PV.y, TIP.x - PV.x) - (1 - sw) * 0.55, pl = Math.hypot(TIP.x - PV.x, TIP.y - PV.y);
  if (sw > 0.5) glow(TIP.x, TIP.y, 150, 'rgba(255,70,70,1)', 0.5 * sw * (1 + 0.6 * Math.exp(-Math.abs(t - st.tsw - 0.3) * 4)));
  g.save(); g.translate(PV.x, PV.y); g.rotate(pa); g.shadowColor = `rgba(232,52,58,${0.7 * sw})`; g.shadowBlur = 30;
  g.fillStyle = sw > 0.5 ? lin(0, -24, 0, 24, [[0, '#FF6A6E'], [0.5, '#E8343A'], [1, '#8C1C21']]) : lin(0, -24, 0, 24, [[0, '#8A929C'], [1, '#3E454E']]);
  g.beginPath(); g.moveTo(0, -26); g.lineTo(pl - 30, -16); g.lineTo(pl + 4, 4); g.lineTo(pl - 34, 22); g.lineTo(0, 26); g.arc(0, 0, 26, Math.PI / 2, -Math.PI / 2); g.fill();
  g.shadowBlur = 0; g.fillStyle = 'rgba(255,255,255,0.35)'; g.fillRect(10, -20, pl - 50, 4); g.restore();
  // flèches : rentrer oui (IN), ressortir non (OUT barré), sur « it only goes one way. In. »
  const ka = st.fleches;
  if (ka > 0.01) { const fl = (x0, y0, x1, y1, col) => { g.strokeStyle = col; g.fillStyle = col; g.lineWidth = 12; g.lineCap = 'round'; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.stroke(); const a = Math.atan2(y1 - y0, x1 - x0); g.beginPath(); g.moveTo(x1 + Math.cos(a) * 22, y1 + Math.sin(a) * 22); g.lineTo(x1 + Math.cos(a + 2.5) * 36, y1 + Math.sin(a + 2.5) * 36); g.lineTo(x1 + Math.cos(a - 2.5) * 36, y1 + Math.sin(a - 2.5) * 36); g.fill(); };
    g.save(); g.globalAlpha = ka; const BX = CX + RS + 215, pz = 1 + 0.25 * Math.exp(-Math.max(0, t - T_IN) * 5) * (t >= T_IN ? 1 : 0);
    fl(BX, 320, BX, 520, '#6FD08C'); g.save(); g.translate(BX + 70, 420); g.scale(pz, pz); g.font = '900 54px Inter, Arial, sans-serif'; g.fillStyle = '#6FD08C'; g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillText('IN', 0, 0); g.restore();
    fl(BX, 800, BX, 610, 'rgba(232,52,58,0.9)'); g.strokeStyle = RED; g.lineWidth = 11; g.beginPath(); g.moveTo(BX - 32, 670); g.lineTo(BX + 32, 736); g.moveTo(BX + 32, 670); g.lineTo(BX - 32, 736); g.stroke();
    g.font = '900 54px Inter, Arial, sans-serif'; g.fillStyle = RED; g.textAlign = 'left'; g.fillText('OUT', BX + 70, 705); g.restore(); }
  return { PV, TIP, RS };
}

// ------------------------------------------------------------------ le manuel Toyota en médaillon (la preuve à 0 s, puis la boucle de la relance)
const MANU = { x: 800, y: 1180 };
function manuel(al) {
  if (al < 0.01) return; g.save(); g.globalAlpha = al; g.translate(MANU.x, MANU.y);
  g.fillStyle = 'rgba(10,14,20,0.82)'; g.beginPath(); g.arc(0, 0, 165, 0, TAU); g.fill(); g.strokeStyle = 'rgba(255,255,255,0.7)'; g.lineWidth = 4; g.stroke();
  g.save(); g.rotate(-0.06); g.scale(1.55, 1.55);
  g.fillStyle = '#1B2330'; g.beginPath(); g.roundRect(-74, -50, 148, 100, 8); g.fill();
  for (const d of [-1, 1]) { g.fillStyle = '#F2EEE4'; g.beginPath(); g.roundRect(d < 0 ? -68 : 2, -44, 66, 88, 4); g.fill();
    g.fillStyle = 'rgba(40,48,60,0.55)'; for (let i = 0; i < 6; i++) if (!(d > 0 && i > 1 && i < 5)) g.fillRect((d < 0 ? -60 : 10), -32 + i * 12, 50, 4); }
  g.fillStyle = 'rgba(232,52,58,0.95)'; g.beginPath(); g.moveTo(-34, -32); g.lineTo(-20, -8); g.lineTo(-48, -8); g.closePath(); g.fill();
  g.restore();
  g.save(); g.translate(48, 4); g.scale(0.36, 0.36); ciseaux(-60, 0, 0.8, -0.2); g.restore();        // le pictogramme : des ciseaux sur la page
  tagTxt("TOYOTA OWNER'S MANUAL", 0, 205, 30, '#FFFFFF', 1, 'center', 800);
  g.restore();
}

// ------------------------------------------------------------------ scène vue de dehors
function scene(t, s) {
  const m = monde(t, s);
  g.drawImage(m.vide ? FOND_VIDE : FOND_SIEGE, -200, -200);
  anneau(160, 335, 0.08);
  if (m.vide) {                                                          // la place vide d'à côté : la languette part du montant et va à la boucle
    const k = sm(T_BUCK, T_CLAC, t), H = [300, 1000];
    const lx = lerp(H[0], LANG.x, k), ly = lerp(H[1], LANG.y, k) - Math.sin(k * Math.PI) * 120, la = lerp(0.1, LANG.a, k);
    const Q = [[160, 352], [lerp(205, 215, k), lerp(560, 520, k)], [lerp(250, 330, k), lerp(780, 700, k)], [lerp(285, 600, k), lerp(900, 900, k)], [lx, ly - 70]];
    if (k > 0.5) ruban(catmull([[250, 1430], [440, 1405], [620, 1412], [780, 1422], [lx - 10, ly + 10]]), 64);
    ruban(catmull(Q), 66, { reperes: true });
    boucle(m.res ? Math.exp(-(t - T_CLAC) * 2.5) : 0);
    languette(lx, ly, la);
    if (t < T_CLAC + 0.5) { const al = 1 - sm(T_CLAC + 0.1, T_CLAC + 0.5, t); g.save(); g.globalAlpha = al; gant(lx - 20, ly - 95, la, 1.2, [-0.6, -1]); g.restore(); }
    if (m.res) { const a = sm(R0, R0 + 0.4, t); glow(BOUCLE.x - 20, BOUCLE.y - 60, 220, 'rgba(111,208,140,1)', 0.55 * a);     // la règle : la place vide est bouclée
      g.save(); g.globalAlpha = a; g.translate(BOUCLE.x - 150, BOUCLE.y - 210); g.fillStyle = '#2FA35A'; g.beginPath(); g.arc(0, 0, 54, 0, TAU); g.fill();
      g.strokeStyle = '#FFFFFF'; g.lineWidth = 13; g.lineCap = 'round'; g.lineJoin = 'round'; g.beginPath(); g.moveTo(-24, 2); g.lineTo(-6, 20); g.lineTo(26, -16); g.stroke(); g.restore(); }
    return m;
  }
  const C = chemin(m, t);
  ruban(catmull([[250, 1430], [440, 1402], [620, 1410], [780, 1420], [905, 1440]]), 64);
  ruban(C, 66, { reperes: true, tension: m.serre * (0.6 + 0.4 * Math.sin(t * 9)) });
  if (m.mou < 0.25) guides();
  boucle(0);
  languette(LANG.x, LANG.y, LANG.a);
  const tug = (t0, txt, col) => { if (t > t0 - 0.4 && t < t0 + 1.4) { const p = C[Math.floor(C.length * 0.28)]; gant(p[0] - 10, p[1] + 10, -0.6, 1.35, [-1, 0.5]);
      tagTxt(txt, 380, 1060, 40, col, sm(t0 + 0.1, t0 + 0.35, t) * (1 - sm(t0 + 1.1, t0 + 1.4, t)), 'center', 900); } };
  if (s.phase === 'croyance') { tug(T_TUG0, t < T_JOB - 0.05 ? 'NOT JAMMED' : 'BY DESIGN', t < T_JOB - 0.05 ? '#FFFFFF' : '#9CC8F0'); }
  if (s.phase === 'montee') tug(T_TUG, t < T_INCH ? 'PULL HARDER…' : "WON'T GIVE AN INCH", t < T_INCH ? '#FFFFFF' : RED);
  // les ciseaux : ouverts à côté de la sangle bloquée (la preuve), puis revenus à la relance
  const sci = (a0, a1) => { const al = sm(a0, a0 + 0.35, t) * (1 - sm(a1 - 0.3, a1, t)); if (al < 0.01) return; const p = C[Math.floor(C.length * 0.62)];
    const ouv = 1 - 0.45 * sm(T_SCI0 - 0.05, T_SCI0 + 0.15, t) * (s.phase === 'ouverture' ? 1 : 0) - 0.45 * sm(T_SCI1 - 0.05, T_SCI1 + 0.15, t) * (s.phase === 'montee' ? 1 : 0);
    g.save(); g.globalAlpha = al; ciseaux(p[0] + 230 - 60 * al, p[1] - 20, ouv, 2.9); g.restore(); };
  if (s.phase === 'ouverture') { sci(T_MANU - 0.5, PL[0].b + 0.3); manuel(sm(T_MANU - 0.15, T_MANU + 0.2, t)); }
  if (s.phase === 'montee') { sci(T_SCI1 - 0.6, P('montee').b + 0.3); manuel(sm(T_SCI1 - 0.8, T_SCI1 - 0.5, t)); }
  return m;
}

// ------------------------------------------------------------------ en écran : la remise à zéro en médaillon, puis la fin (s'abonner, envoyer)
function remise(t, s) {
  const a = sm(T_STUCK - 0.1, T_STUCK + 0.25, t) * (1 - sm(R0 - 0.3, R0, t)); if (a < 0.01) return;
  const cx = 540, cy = 1180, R = 250;
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = a;
  g.fillStyle = 'rgba(6,9,14,0.5)'; g.fillRect(0, 0, 1080, 1920);
  g.save(); g.beginPath(); g.arc(cx, cy, R, 0, TAU); g.clip(); g.translate(cx, cy); g.scale(0.5, 0.5); g.translate(-CX - 60, -CY - 40); enrouleur(t, s, etatRemise(t)); g.restore();
  g.strokeStyle = '#FFFFFF'; g.lineWidth = 6; g.beginPath(); g.arc(cx, cy, R + 6, 0, TAU); g.stroke();
  const ok = sm(T_RESET - 0.05, T_RESET + 0.2, t);
  tagTxt(ok > 0.5 ? 'RESET' : 'ALL THE WAY IN', cx, cy + R + 64, ok > 0.5 ? 64 : 44, ok > 0.5 ? '#6FD08C' : '#FFFFFF', 1, 'center', 900);
  g.restore();
}
function fin(t) {
  const a = sm(FIN_A, FIN_A + 0.25, t); if (a < 0.01) return;
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = a; g.fillStyle = 'rgba(8,12,18,0.82)'; g.fillRect(0, 0, 1080, 1920);
  // 1. s'abonner : le profil, le bouton touché sur « Follow »
  const T_SH = T_SEND - 0.2, up = sm(T_SH, T_SH + 0.35, t);              // la feuille de partage monte sur « send » et pousse le profil
  const y0 = 960 + 30 * (1 - sm(FIN_A, FIN_A + 0.35, t)) - 150 * up;
  g.save(); g.globalAlpha = a * (1 - up);                               // l'avatar s'efface quand la feuille monte (place des sous-titres)
  g.fillStyle = '#0E1621'; g.beginPath(); g.arc(540, y0 - 160, 92, 0, TAU); g.fill(); g.strokeStyle = ORANGE_; g.lineWidth = 9; g.stroke();
  g.save(); g.translate(540, y0 - 160); g.scale(0.42, 0.42); g.translate(-LANG.x, -LANG.y + 30); languette(LANG.x, LANG.y, 0); g.restore(); g.restore();
  tagTxt('@underthehood1.cars', 540, y0 - 20, 44, '#F4F1EA', 1, 'center', 800);
  const tapF = T_FOLLOW + 0.12, fo = t >= tapF + 0.08, pf = 1 - 0.06 * bump(cl((t - tapF) / 0.25));
  g.save(); g.translate(540, y0 + 98); g.scale(pf, pf); g.fillStyle = fo ? '#2A3340' : ORANGE_; g.beginPath(); g.roundRect(-250, -58, 500, 116, 58); g.fill(); g.restore();
  tagTxt(fo ? 'FOLLOWING ✓' : 'FOLLOW', 540, y0 + 98, 50, '#FFFFFF', 1, 'center', 900);
  const doigt = (x, y, t0) => { const k = cl((t - t0 + 0.35) / 0.35), al = sm(t0 - 0.35, t0 - 0.2, t) * (1 - sm(t0 + 0.25, t0 + 0.45, t)); if (al < 0.01) return;   // le doigt arrive, appuie, repart
    g.save(); g.globalAlpha = a * al; g.fillStyle = 'rgba(255,255,255,0.9)'; g.beginPath(); g.arc(x + 40 * (1 - k), y + 60 * (1 - k), t >= t0 ? 30 : 36, 0, TAU); g.fill(); g.restore();
    if (t >= t0 && t < t0 + 0.5) { const q = (t - t0) / 0.5; g.save(); g.globalAlpha = a * (1 - q) * 0.7; g.strokeStyle = '#FFFFFF'; g.lineWidth = 5; g.beginPath(); g.arc(x, y, 34 + 70 * q, 0, TAU); g.stroke(); g.restore(); } };
  doigt(720, y0 + 98, tapF);
  // 2. envoyer : la feuille de partage, un contact coché, puis SEND ; l'avion part du bouton
  if (up > 0.01) {
    const sy = 1920 - 760 * up;                                           // haut de la feuille (≈ 1160 une fois montée)
    g.fillStyle = '#F4F1EA'; g.beginPath(); g.roundRect(40, sy, 1000, 900, 44); g.fill();
    g.fillStyle = 'rgba(14,22,33,0.25)'; g.beginPath(); g.roundRect(480, sy + 22, 120, 10, 5); g.fill();
    g.font = '800 36px Inter, Arial, sans-serif'; g.fillStyle = '#0E1621'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('Send to', 540, sy + 80);
    const T_PICK = T_SH + 0.55, T_GO = T_PICK + 0.55, pris = t >= T_PICK;
    const COUL = ['#3B82A0', '#C7835F', '#6FA06A', '#8A6FB0'];
    for (let i = 0; i < 4; i++) { const x = 205 + i * 223, y = sy + 210, sel = i === 1 && pris;
      g.fillStyle = COUL[i]; g.beginPath(); g.arc(x, y, 70, 0, TAU); g.fill();
      g.fillStyle = 'rgba(255,255,255,0.85)'; g.beginPath(); g.arc(x, y - 16, 24, 0, TAU); g.fill(); g.beginPath(); g.ellipse(x, y + 38, 40, 26, 0, Math.PI, 0); g.fill();   // silhouette neutre
      g.fillStyle = 'rgba(14,22,33,0.18)'; g.beginPath(); g.roundRect(x - 60, y + 92, 120, 18, 9); g.fill();
      if (sel) { const k = sm(T_PICK, T_PICK + 0.15, t); g.strokeStyle = ORANGE_; g.lineWidth = 9; g.beginPath(); g.arc(x, y, 80, 0, TAU); g.stroke();
        g.save(); g.translate(x + 52, y - 52); g.scale(k, k); g.fillStyle = ORANGE_; g.beginPath(); g.arc(0, 0, 28, 0, TAU); g.fill();
        g.strokeStyle = '#FFFFFF'; g.lineWidth = 7; g.lineCap = 'round'; g.lineJoin = 'round'; g.beginPath(); g.moveTo(-12, 1); g.lineTo(-3, 10); g.lineTo(13, -8); g.stroke(); g.restore(); } }
    doigt(428, sy + 210, T_PICK);
    const env = t >= T_GO + 0.08, pb = 1 - 0.06 * bump(cl((t - T_GO) / 0.25)), by = sy + 410;
    g.save(); g.translate(540, by); g.scale(pb, pb); g.fillStyle = pris ? ORANGE_ : 'rgba(14,22,33,0.2)'; if (env) g.fillStyle = '#2A3340'; g.beginPath(); g.roundRect(-300, -60, 600, 120, 60); g.fill(); g.restore();
    const avion = (x, y, sc, col) => { g.save(); g.translate(x, y); g.rotate(-0.45); g.scale(sc, sc); g.fillStyle = col; g.beginPath(); g.moveTo(-26, -20); g.lineTo(30, 0); g.lineTo(-26, 20); g.lineTo(-15, 0); g.closePath(); g.fill(); g.restore(); };
    if (!env) { avion(445, by, 1, '#FFFFFF'); tagTxt('SEND', 575, by, 50, '#FFFFFF', 1, 'center', 900); }
    else { tagTxt('SENT ✓', 540, by, 50, '#FFFFFF', 1, 'center', 900);
      const f = sm(T_GO, T_GO + 0.7, t); if (f < 1) { g.save(); g.globalAlpha = a * (1 - sm(0.8, 1, f)); avion(445 + 560 * f, by - 600 * f + 120 * Math.sin(f * Math.PI), 1 + 0.6 * f, ORANGE_); g.restore(); } }
    doigt(700, by, T_GO);
  }
  g.restore();
}

const OBJET = {
  lumiere: s => s.phase === 'mecanisme' ? { x: CX, y: CY, r: 1200, couleur: 'rgba(255,230,220,0.85)' } : { x: LUM.x, y: LUM.y + 500, r: 1600, couleur: 'rgba(255,240,215,0.9)' },
  danger: { x: CX - 200, y: CY - 230 },
  cadres: { ouverture: [580, 1020], croyance: [480, 920], mecanisme: [620, 820], montee: [560, 1000], geste: [600, 1000] },
  inserts: {
    pic(t, s, R) {                                                      // la conséquence : la sangle ne fait plus que serrer
      g.fillStyle = '#05070A'; g.fillRect(-R, -R, 2 * R, 2 * R);
      const k = sm(-0.05, 0.6, s.depuisPic), y = lerp(-20, 25, k);
      ruban(catmull([[-R * 1.2, y - 40], [0, y + 10], [R * 1.2, y - 40]]), 70, { tension: 1 });
      g.strokeStyle = RED; g.lineWidth = 6; for (let i = 0; i < 3; i++) { const r = 40 + i * 24 + 16 * ((s.depuisPic * 3 + i / 3) % 1); g.globalAlpha = 0.85 - i * 0.25; g.beginPath(); g.arc(0, y + 70, r, -2.5, -0.65); g.stroke(); }
      g.globalAlpha = 1; tagTxt('ONLY TIGHTENS', 0, R - 62, 25, ICE, 1, 'center', 900);
    },
  },
  ancres: {
    belt: (s) => s.phase === 'mecanisme' ? [CX, CY + 140] : s.phase === 'montee' ? [300, 1250] : s.phase === 'geste' ? [330, 760] : null,
    mode: (s) => s.phase === 'mecanisme' ? [CX - 250, CY - 300] : null,
  },
  jauge(t, s, al) {                                                     // ce que fait la sangle, en permanence en haut
    if (t > FIN_A || (t >= PIC - 0.02 && t < GESTE)) return;            // l'insert du pic prend le haut ; la fin prend l'écran
    const ph = s.phase; let v = 0.3, txt = 'NORMAL', col = '#9CC8F0';
    if (ph === 'ouverture') { if (t < T_LACHE - 0.05) { v = lerp(0.3, 0.6, sm(T_WIND, T_LACHE, t)); txt = 'WINDING IN'; col = '#FFFFFF'; } else { v = 1; txt = 'WON\'T LET GO'; col = RED; } }
    else if (ph === 'croyance') { v = 0.9; txt = t < T_JOB - 0.05 ? 'NOT JAMMED' : 'LOCKED BY DESIGN'; col = '#FFFFFF'; }
    else if (ph === 'mecanisme') { if (t >= T_SW) { v = 0.8; txt = t >= T_ONE ? 'ONE WAY: IN' : 'CHILD-SEAT LOCK'; col = RED; } }
    else if (ph === 'montee') { if (t >= T_OUT + 0.85) { v = 0.65; txt = 'CHILD-SEAT LOCK'; col = RED; } }
    else if (ph === 'geste') { const res = t >= T_CLAC; v = res ? 0.12 : 0.45; txt = res ? 'BUCKLED' : 'EMPTY BELT'; col = res ? '#6FD08C' : '#FFFFFF'; }
    g.save(); g.globalAlpha = al;
    g.fillStyle = 'rgba(8,12,18,0.72)'; g.beginPath(); g.roundRect(150, 238, 780, 100, 18); g.fill();
    tagTxt('BELT', 190, 268, 28, LINE, 1, 'left', 700);
    g.fillStyle = 'rgba(220,230,242,0.16)'; g.beginPath(); g.roundRect(190, 294, 700, 24, 12); g.fill();
    g.fillStyle = lin(190, 0, 890, 0, [[0, BLUE], [0.55, '#E0A09A'], [1, RED]]); g.beginPath(); g.roundRect(190, 294, Math.max(24, 700 * cl(v)), 24, 12); g.fill();
    tagTxt(txt, 890, 268, 32, col, 1, 'right', 900);
    g.restore();
  },
  exterieur(t, s) {
    g.fillStyle = '#596170'; g.fillRect(-400, -400, 1880, 2720);
    scene(t, s);
    g.fillStyle = rad(560, 960, 560, 1300, [[0, 'rgba(0,0,0,0)'], [1, 'rgba(10,14,20,0.2)']]); g.fillRect(-400, -400, 1880, 2720);
    if (s.phase === 'geste') { remise(t, s); fin(t); }
  },
  coupe(t, s) {
    enrouleur(t, s, etatCoupe(t));
    if (s.pic > 0) { g.save(); g.globalCompositeOperation = 'lighter'; g.fillStyle = rad(CX, CY, 0, 1200, [[0, `rgba(255,120,110,${0.45 * s.pic})`], [1, 'rgba(255,80,80,0)']]); g.fillRect(-200, -200, 1480, 2320); g.restore(); }
  },
};
