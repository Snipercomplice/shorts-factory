// Objet du Reel « la ceinture tirée à fond qui ne fait plus que serrer » (en_ep80_childbelt), Reel 3 du gabarit « second frein »
// (editorial/gabarit_second_frein.md), pour le moteur réalisateur verrouillé (contrat : tête de tools/realisateur_canvas.js).
// Vue de la banquette arrière la nuit : montant, renvoi de sangle, rehausseur vide (l'enfant n'est jamais dessiné), sangle
// sortie à fond puis qui rentre cran par cran et serre ; en coupe, l'enrouleur : bobine, roue à rochet, cliquet « siège
// enfant » rouge qui ne laisse plus que rentrer. Images clés validées sur planche : essais/ceinture_enfant/images_cles.html.
// AUCUN temps écrit à la main : tout vient de l'état s et des événements du découpage (act_pull, act_wind, act_switch,
// act_cut, act_buckle, act_send = verbes du script posés par le chef sur leur mot).
const RED = '#E8343A', LINE = 'rgba(220,230,242,0.85)', ICE = '#DCE6F2', BLUE = '#7FB6E8';
const sm = (a, b, x) => { const u = cl((x - a) / (b - a)); return u * u * u * (u * (u * 6 - 15) + 10); };
const DK = window.DECOUPAGE;
const EVTS = n => DK.events.filter(e => e.name === n).map(e => e.t);
const EVT = (n, i = 0) => { const l = EVTS(n); return l.length > i ? l[i] : null; };
const R0 = DK.resultat[0], R1 = DK.resultat[1], PIC = DK.pic, GESTE = DK.geste[0];
const PL = DK.plans, COUPE_A = PL.find(p => p.type === 'mecanisme').a;
const T_OUT = EVT('act_pull') ?? 0.85;                                   // « pulls the seatbelt all the way out »
const T_W0 = EVT('act_wind') ?? 3.3;                                    // « winds back in »
const T_LOCK = EVT('appui_ouverture') ?? 5.5;                           // « won't let go »
const N_CRANS = 5, CRANS = Array.from({ length: N_CRANS }, (_, i) => T_W0 + i * (T_LOCK - 0.1 - T_W0) / (N_CRANS - 1));   // « click by click » (le son pose un cliquet sur chacun)
const T_TUG = EVTS('act_pull').find(x => x > PL[1].a - 0.1 && x < COUPE_A) ?? PL[1].a + 1.2;   // « pull harder »
const T_UNW = EVTS('act_pull').find(x => x >= COUPE_A - 0.1) ?? COUPE_A + 0.2;               // « pulled all the way out » (coupe)
const T_SW = EVT('act_switch') ?? COUPE_A + 2;                          // « switches to child-seat mode »
const T_CUT = EVT('act_cut') ?? GESTE + 4;                              // « cut it »
const T_BUCK = EVT('act_buckle') ?? GESTE + 5.5, T_CLAC = T_BUCK + 0.85;   // « Buckle the empty belts » : la languette entre, clac
const bump = (k, a = 0.2, b = 0.75) => ss(0, a, k) * (1 - ss(b, 1, k));
function glow(x, y, r, col, a) { if (a < 0.01) return; g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = Math.min(1, a); g.fillStyle = rad(x, y, 0, r, [[0, col], [1, 'rgba(0,0,0,0)']]); g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore(); }
function tagTxt(s, x, y, size, col = LINE, al = 1, align = 'center', w = 700) { if (al < 0.01) return; g.save(); g.globalAlpha = al; g.font = `${w} ${size}px Inter, Arial, sans-serif`; g.fillStyle = col; g.textAlign = align; g.textBaseline = 'middle'; g.fillText(s, x, y); g.restore(); }

// ------------------------------------------------------------------ matières (motifs tirés une fois)
function motif(w, h, draw) { const k = document.createElement('canvas'); k.width = w; k.height = h; const q = k.getContext('2d'); draw(q, w, h); return g.createPattern(k, 'repeat'); }
const SERGE = motif(24, 24, (q, w, h) => { q.fillStyle = '#272C34'; q.fillRect(0, 0, w, h);
  for (let i = -h; i < w + h; i += 4) { q.strokeStyle = 'rgba(255,255,255,0.075)'; q.lineWidth = 1.5; q.beginPath(); q.moveTo(i, 0); q.lineTo(i + h, h); q.stroke();
    q.strokeStyle = 'rgba(0,0,0,0.28)'; q.lineWidth = 1; q.beginPath(); q.moveTo(i + 2, 0); q.lineTo(i + 2 + h, h); q.stroke(); } });
let gs = 7; const grnd = () => (gs = (gs * 16807) % 2147483647) / 2147483647;
const GRAIN = motif(160, 160, (q, w, h) => { for (let i = 0; i < 1400; i++) { const v = grnd() < 0.5 ? 255 : 0; q.fillStyle = `rgba(${v},${v},${v},${0.025 + grnd() * 0.03})`; q.fillRect(grnd() * w, grnd() * h, 1.5, 1.5); } });
const TISSU = motif(18, 18, (q, w, h) => { q.fillStyle = '#16191E'; q.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 3) { q.fillStyle = y % 6 ? 'rgba(255,255,255,0.03)' : 'rgba(0,0,0,0.25)'; q.fillRect(0, y, w, 1.5); } for (let x = 0; x < w; x += 3) { q.fillStyle = 'rgba(0,0,0,0.12)'; q.fillRect(x, 0, 1, h); } });
const LUM = { x: 980, y: 140, dx: -0.55, dy: 0.83 };                   // lampadaire LED par la lunette arrière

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
  g.save(); g.shadowColor = 'rgba(0,0,0,0.75)'; g.shadowBlur = 34; g.shadowOffsetX = 10; g.shadowOffsetY = 20; poly(); g.fillStyle = '#1E2229'; g.fill(); g.restore();
  g.save(); poly(); g.clip(); g.fillStyle = SERGE; g.fillRect(-200, -200, 1480, 2320);
  for (let i = 0; i < C.length - 1; i++) { const [, , tx, ty] = N[i]; const face = cl(0.5 + 0.5 * (tx * LUM.dx + ty * LUM.dy)), a = 0.32 * Math.pow(face, 3);
    if (a < 0.01) continue; g.beginPath(); g.moveTo(Lf[i][0], Lf[i][1]); g.lineTo(Lf[i + 1][0], Lf[i + 1][1]); g.lineTo(Rt[i + 1][0], Rt[i + 1][1]); g.lineTo(Rt[i][0], Rt[i][1]); g.closePath();
    g.fillStyle = `rgba(190,215,240,${a})`; g.fill(); }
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

// ------------------------------------------------------------------ décor fixe, tiré une fois (banquette, lunette, montant, rehausseur flou)
function rehausseur(q, X) {
  const shade = (x0, x1) => q.createLinearGradient(x0, 0, x1, 0);
  const part = (path, base, x0, x1) => { q.save(); q.shadowColor = 'rgba(0,0,0,0.75)'; q.shadowBlur = 40; q.shadowOffsetY = 18; path(); q.fillStyle = base; q.fill(); q.restore();
    q.save(); path(); q.clip(); q.globalAlpha = 0.9; q.fillStyle = TISSU; q.fillRect(0, 0, 1080, 1920); q.globalAlpha = 1;
    const s = shade(x0, x1); s.addColorStop(0, 'rgba(170,200,235,0.16)'); s.addColorStop(0.45, 'rgba(0,0,0,0)'); s.addColorStop(1, 'rgba(0,0,0,0.45)'); q.fillStyle = s; q.fillRect(0, 0, 1080, 1920); q.restore(); };
  part(() => { q.beginPath(); q.moveTo(X - 260, 1560); q.lineTo(X - 280, 760); q.bezierCurveTo(X - 290, 520, X - 200, 450, X, 450); q.bezierCurveTo(X + 200, 450, X + 290, 520, X + 280, 760); q.lineTo(X + 260, 1560); q.closePath(); }, '#20252D', X - 290, X + 290);
  part(() => { q.beginPath(); q.roundRect(X - 190, 500, 380, 280, 70); }, '#2A3039', X - 190, X + 190);
  part(() => { q.beginPath(); q.moveTo(X - 200, 840); q.lineTo(X + 200, 840); q.quadraticCurveTo(X + 225, 840, X + 228, 870); q.lineTo(X + 240, 1330); q.lineTo(X - 240, 1330); q.lineTo(X - 228, 870); q.quadraticCurveTo(X - 225, 840, X - 200, 840); q.closePath(); }, '#262B33', X - 240, X + 240);
  part(() => { q.beginPath(); q.roundRect(X - 250, 1330, 500, 230, 50); }, '#2A3039', X - 250, X + 250);
  for (const d of [-1, 1]) part(() => { q.beginPath(); q.roundRect(X + d * 250 - 70, 1250, 140, 180, 40); }, '#1D2128', X + d * 250 - 70, X + d * 250 + 70);
  q.strokeStyle = 'rgba(255,255,255,0.10)'; q.lineWidth = 2.5; q.setLineDash([9, 8]);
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
  const k = document.createElement('canvas'); k.width = 1480; k.height = 2320; const q = k.getContext('2d');   // marge de 200 px : la caméra peut reculer (zoom 0,9)
  q.fillStyle = '#0B111A'; q.fillRect(0, 0, 1480, 2320); q.translate(200, 200);
  q.save(); q.filter = 'blur(5px)';
  q.fillStyle = TISSU; q.beginPath(); q.moveTo(-250, 430); q.quadraticCurveTo(540, 360, 1330, 430); q.lineTo(1330, 2180); q.lineTo(-250, 2180); q.fill();
  let gr = q.createLinearGradient(0, 380, 0, 1980); gr.addColorStop(0, 'rgba(0,0,0,0.15)'); gr.addColorStop(1, 'rgba(0,0,0,0.6)'); q.fillStyle = gr; q.fillRect(-250, 360, 1580, 1840);
  gr = q.createLinearGradient(0, -20, 0, 420); gr.addColorStop(0, '#0F1A2A'); gr.addColorStop(1, '#0A1018'); q.fillStyle = gr; q.beginPath(); q.moveTo(-250, -220); q.lineTo(1330, -220); q.lineTo(1330, 410); q.quadraticCurveTo(540, 340, -250, 410); q.fill();
  q.restore();
  const halo = (r, col, a) => { const h = q.createRadialGradient(LUM.x, LUM.y, 0, LUM.x, LUM.y, r); h.addColorStop(0, col); h.addColorStop(1, 'rgba(0,0,0,0)'); q.save(); q.globalCompositeOperation = 'lighter'; q.globalAlpha = a; q.fillStyle = h; q.fillRect(-200, -200, 1480, 2320); q.restore(); };
  halo(600, 'rgba(170,205,255,1)', 0.3); halo(110, 'rgba(235,245,255,1)', 0.75);
  let s = 11; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 34; i++) { const x = 520 + r() * 560, y = r() * 380, rr_ = 3 + r() * 8; q.fillStyle = `rgba(200,225,255,${0.06 + r() * 0.12})`; q.beginPath(); q.ellipse(x, y, rr_ * 0.8, rr_, 0, 0, TAU); q.fill(); }
  if (avecSiege) { q.save(); q.filter = 'blur(3px) brightness(0.8)'; rehausseur(q, SIEGE_X); q.restore(); }
  const pil = () => { q.beginPath(); q.moveTo(-220, -220); q.lineTo(250, -220); q.lineTo(250, -20); q.bezierCurveTo(250, 600, 260, 1000, 345, 1980); q.lineTo(360, 2180); q.lineTo(-220, 2180); q.closePath(); };
  q.save(); q.shadowColor = 'rgba(0,0,0,0.8)'; q.shadowBlur = 50; q.shadowOffsetX = 18; pil(); gr = q.createLinearGradient(0, 0, 340, 0); gr.addColorStop(0, '#1A1F26'); gr.addColorStop(0.8, '#12161C'); gr.addColorStop(1, '#0D1015'); q.fillStyle = gr; q.fill(); q.restore();
  q.save(); pil(); q.clip(); q.fillStyle = GRAIN; q.fillRect(-220, -220, 1480, 2400); q.restore();
  q.strokeStyle = 'rgba(170,200,235,0.22)'; q.lineWidth = 3; q.beginPath(); q.moveTo(250, -20); q.bezierCurveTo(250, 600, 260, 1000, 345, 1980); q.stroke();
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
  const ph = s.phase; let mou = 0.12, serre = 0, alr = 0, tire = 0;
  if (ph === 'ouverture') {
    mou = lerp(0.12, 1, sm(T_OUT, T_OUT + 1.5, t));
    alr = t >= T_OUT + 1.5 ? 1 : 0;
    CRANS.forEach((c, i) => { if (t >= c - 0.02) mou = Math.min(mou, 1 - (i + 1) / N_CRANS + 0.04 * Math.exp(-(t - c) * 12)); });   // un cran à la fois, petit rebond
    if (t >= CRANS[N_CRANS - 1]) mou = Math.max(0, mou);
    serre = sm(T_LOCK - 0.1, T_LOCK + 0.8, t);
  } else if (ph === 'croyance') { mou = 0; alr = 1; serre = 0.8; tire = bump(cl((t - T_TUG + 0.15) / 0.9), 0.25, 0.6); }
  else if (ph === 'geste') { mou = 0; alr = 1; serre = t < T_CUT ? 1 : 0; }
  const vide = ph === 'geste' && t >= T_BUCK - 0.2;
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
function enrouleur(t, s) {
  const unw = sm(T_UNW - 0.05, T_UNW + 1.1, t);                         // « pulled all the way out » : la bobine se vide
  const sw = sm(T_SW - 0.05, T_SW + 0.35, t);                            // le cliquet bascule
  const rentre = CRANS.length ? Math.floor(cl((t - (T_SW + 0.8)) / 0.32, 0, 6)) : 0;   // « it only tightens » : cran par cran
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
  if (sw > 0.5) glow(TIP.x, TIP.y, 150, 'rgba(255,70,70,1)', 0.5 * sw * (1 + 0.6 * Math.exp(-(t - T_SW - 0.3) * 4)));
  g.save(); g.translate(PV.x, PV.y); g.rotate(pa); g.shadowColor = `rgba(232,52,58,${0.7 * sw})`; g.shadowBlur = 30;
  g.fillStyle = sw > 0.5 ? lin(0, -24, 0, 24, [[0, '#FF6A6E'], [0.5, '#E8343A'], [1, '#8C1C21']]) : lin(0, -24, 0, 24, [[0, '#8A929C'], [1, '#3E454E']]);
  g.beginPath(); g.moveTo(0, -26); g.lineTo(pl - 30, -16); g.lineTo(pl + 4, 4); g.lineTo(pl - 34, 22); g.lineTo(0, 26); g.arc(0, 0, 26, Math.PI / 2, -Math.PI / 2); g.fill();
  g.shadowBlur = 0; g.fillStyle = 'rgba(255,255,255,0.35)'; g.fillRect(10, -20, pl - 50, 4); g.restore();
  g.fillStyle = rad(PV.x - 4, PV.y - 4, 2, 22, [[0, '#E9EEF3'], [1, '#535B65']]); g.beginPath(); g.arc(PV.x, PV.y, 16, 0, TAU); g.fill();
  // flèches : rentrer oui, ressortir non (après la bascule)
  const ka = sm(T_SW + 0.5, T_SW + 0.9, t);
  if (ka > 0.01) { const fl = (x0, y0, x1, y1, col) => { g.strokeStyle = col; g.fillStyle = col; g.lineWidth = 9; g.lineCap = 'round'; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.stroke(); const a = Math.atan2(y1 - y0, x1 - x0); g.beginPath(); g.moveTo(x1 + Math.cos(a) * 18, y1 + Math.sin(a) * 18); g.lineTo(x1 + Math.cos(a + 2.5) * 30, y1 + Math.sin(a + 2.5) * 30); g.lineTo(x1 + Math.cos(a - 2.5) * 30, y1 + Math.sin(a - 2.5) * 30); g.fill(); };
    g.save(); g.globalAlpha = ka; const BX = CX + RS + 205;
    fl(BX, 330, BX, 500, BLUE);
    fl(BX, 760, BX, 590, 'rgba(232,52,58,0.9)'); g.strokeStyle = RED; g.lineWidth = 9; g.beginPath(); g.moveTo(BX - 28, 650); g.lineTo(BX + 28, 706); g.moveTo(BX + 28, 650); g.lineTo(BX - 28, 706); g.stroke(); g.restore(); }
  return { PV, TIP, RS };
}

// ------------------------------------------------------------------ le manuel ouvert (autorité, pendant la phrase des manuels)
const MANU = { x: 860, y: 420 };
function manuel(t) {
  const k = sm(GESTE - 0.1, GESTE + 0.4, t) * (1 - sm(T_CUT - 0.4, T_CUT, t)); if (k < 0.01) return;
  g.save(); g.globalAlpha = k; g.translate(MANU.x, MANU.y); g.rotate(-0.08); g.scale(1.25, 1.25);
  g.fillStyle = '#1B2330'; g.beginPath(); g.roundRect(-74, -50, 148, 100, 8); g.fill();
  for (const d of [-1, 1]) { g.fillStyle = '#E9E4D8'; g.beginPath(); g.roundRect(d < 0 ? -68 : 2, -44, 66, 88, 4); g.fill();
    g.fillStyle = 'rgba(40,48,60,0.55)'; for (let i = 0; i < 6; i++) g.fillRect((d < 0 ? -60 : 10), -32 + i * 12, i === 2 && d > 0 ? 30 : 50, 4); }
  g.fillStyle = 'rgba(232,52,58,0.9)'; g.beginPath(); g.moveTo(-34, -30); g.lineTo(-22, -10); g.lineTo(-46, -10); g.closePath(); g.fill();     // pictogramme d'avertissement
  g.fillStyle = '#FF6B1A'; g.fillRect(10, -8, 50, 5);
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
    const P = [[160, 352], [lerp(205, 215, k), lerp(560, 520, k)], [lerp(250, 330, k), lerp(780, 700, k)], [lerp(285, 600, k), lerp(900, 900, k)], [lx, ly - 70]];
    if (k > 0.5) ruban(catmull([[250, 1430], [440, 1405], [620, 1412], [780, 1422], [lx - 10, ly + 10]]), 64);
    ruban(catmull(P), 66, { reperes: true });
    boucle(m.res ? Math.exp(-(t - T_CLAC) * 2.5) : 0);
    languette(lx, ly, la);
    if (t < T_CLAC + 0.5) { const al = 1 - sm(T_CLAC + 0.1, T_CLAC + 0.5, t); g.save(); g.globalAlpha = al; gant(lx - 20, ly - 95, la, 1.2, [-0.6, -1]); glow(lx - 20, ly - 95, 150, 'rgba(200,220,255,1)', 0.15); g.restore(); }
    return m;
  }
  const C = chemin(m, t);
  ruban(catmull([[250, 1430], [440, 1402], [620, 1410], [780, 1420], [905, 1440]]), 64);
  if (s.phase === 'geste' && t >= T_CUT) {                               // coupée : le haut file vers le renvoi, le bas retombe
    const k = sm(T_CUT, T_CUT + 0.4, t), cutF = 0.86;
    ruban(troncon(C, 0, lerp(cutF, 0.02, k)), 66, { reperes: true });
    const bas = troncon(C, cutF + 0.025, 1); if (bas) ruban(bas.map((p, i) => [p[0] + (1 - i / bas.length) * 40 * k, p[1] + (1 - i / bas.length) * 60 * k]), 66);
  } else ruban(C, 66, { reperes: true, tension: m.serre * (0.6 + 0.4 * Math.sin(t * 9)) });
  if (m.mou < 0.25) guides();
  boucle(0);
  languette(LANG.x, LANG.y, LANG.a);
  if (s.phase === 'croyance' && m.tire > 0.01 || s.phase === 'croyance' && t > T_TUG - 0.4 && t < T_TUG + 1.1) {   // « pull harder » : la main tire, la sangle ne vient pas
    const p = C[Math.floor(C.length * 0.28)]; gant(p[0] - 10, p[1] + 10, -0.6, 1.35, [-1, 0.5]); glow(p[0] - 10, p[1] + 10, 150, 'rgba(200,220,255,1)', 0.18);
    tagTxt("WON'T PULL OUT", 360, 1040, 30, RED, sm(T_TUG + 0.1, T_TUG + 0.35, t), 'center', 800);
  }
  if (s.phase === 'geste' && t > T_CUT - 0.7 && t < T_CUT + 0.9) {       // « cut it » : les ciseaux se ferment sur la sangle
    const p = C[Math.floor(C.length * 0.86)], ouv = 1 - sm(T_CUT - 0.1, T_CUT + 0.02, t), al = sm(T_CUT - 0.7, T_CUT - 0.45, t) * (1 - sm(T_CUT + 0.5, T_CUT + 0.9, t));
    g.save(); g.globalAlpha = al; ciseaux(p[0] - 150, p[1] - 70, ouv, 0.35); g.restore();
    if (t > T_CUT) glow(p[0], p[1], 120, 'rgba(255,245,230,1)', 0.8 * Math.exp(-(t - T_CUT) * 8));
  }
  if (s.phase === 'geste') manuel(t);
  return m;
}

const OBJET = {
  lumiere: s => s.phase === 'mecanisme' ? { x: CX, y: CY, r: 1200, couleur: 'rgba(255,230,220,0.85)' }
                                         : { x: LUM.x, y: LUM.y + 500, r: 1600, couleur: 'rgba(210,228,255,0.9)' },
  danger: { x: CX - 200, y: CY - 230 },
  cadres: { ouverture: [560, 1000], croyance: [480, 900], mecanisme: [600, 820], geste: [600, 1000] },
  inserts: {
    pic(t, s, R) {                                                      // la conséquence : la sangle ne fait plus que serrer
      g.fillStyle = '#05070A'; g.fillRect(-R, -R, 2 * R, 2 * R);
      const k = sm(-0.05, 0.6, s.depuisPic), y = lerp(-20, 25, k);
      ruban(catmull([[-R * 1.2, y - 40], [0, y + 10], [R * 1.2, y - 40]]), 70, { tension: 1 });
      g.strokeStyle = RED; g.lineWidth = 6; for (let i = 0; i < 3; i++) { const r = 40 + i * 24 + 16 * ((s.depuisPic * 3 + i / 3) % 1); g.globalAlpha = 0.85 - i * 0.25; g.beginPath(); g.arc(0, y + 70, r, -2.5, -0.65); g.stroke(); }
      g.globalAlpha = 1; tagTxt('ONLY TIGHTENS', 0, R - 34, 26, ICE, 1, 'center', 800);
    },
    resultat(t, s, R) {                                                 // le détail : la languette dans la boucle, clac
      g.fillStyle = '#0B0D10'; g.fillRect(-R, -R, 2 * R, 2 * R);
      g.save(); g.scale(1.5, 1.5); g.translate(-BOUCLE.x + 10, -BOUCLE.y + 40);
      ruban(catmull([[LANG.x - 160, LANG.y - 260], [LANG.x - 40, LANG.y - 120], [LANG.x, LANG.y - 40]]), 66);
      boucle(0.6); languette(LANG.x, LANG.y, LANG.a); g.restore();
    },
    resultatTexte: () => 'BUCKLED',
  },
  points: { resultat: [BOUCLE.x - 40, BOUCLE.y - 60] },
  ancres: {                                                             // où est chaque chose nommée (le chef y pose l'étiquette, au mot)
    seatbelt: (s) => s.phase === 'ouverture' ? [300, 1300] : null,
    belt: (s) => s.phase === 'mecanisme' ? [CX, CY + 140] : s.phase === 'geste' ? [330, 760] : null,
    mode: (s) => s.phase === 'mecanisme' ? [CX - 250, CY - 300] : null,
    manual: (s) => s.phase === 'geste' ? [MANU.x - 80, MANU.y] : null,
    buckle: (s) => s.phase === 'geste' ? [BOUCLE.x - 30, BOUCLE.y - 40] : null,
  },
  jauge(t, s, al) {                                                     // T2 : ce que fait la sangle, sans chiffre
    const m = s.phase === 'mecanisme' ? { alr: t >= T_SW ? 1 : 0, serre: t >= T_SW + 0.8 ? 0.8 : 0, res: false } : monde(t, s);
    let v = m.res ? 0.12 : m.alr ? Math.max(0.62, 0.62 + 0.38 * m.serre) : 0.3;
    if (s.phase === 'geste' && t >= T_CUT && !m.res) v = lerp(1, 0.3, sm(T_CUT, T_CUT + 0.6, t));
    v = Math.max(v, cl(s.menace) * (m.res ? 0 : 1));
    if (m.vide && !m.res) v = 0.45;                                     // la place d'à côté : sangle vide, pas encore bouclée
    const txt = m.res ? 'BUCKLED' : m.vide ? 'EMPTY BELT' : s.phase === 'geste' && t >= T_CUT ? 'CUT FREE' : m.alr ? 'ONLY TIGHTENS' : 'NORMAL', rouge = !m.res && !m.vide && !(s.phase === 'geste' && t >= T_CUT) && m.alr;
    g.save(); g.globalAlpha = al;
    g.fillStyle = 'rgba(4,6,9,0.78)'; g.beginPath(); g.roundRect(150, 70, 780, 120, 18); g.fill();
    g.strokeStyle = 'rgba(220,230,242,0.28)'; g.lineWidth = 2; g.stroke();
    tagTxt('BELT', 190, 108, 28, LINE, 1, 'left', 600);
    g.fillStyle = 'rgba(220,230,242,0.12)'; g.beginPath(); g.roundRect(190, 136, 700, 26, 13); g.fill();
    g.fillStyle = lin(190, 0, 890, 0, [[0, BLUE], [0.55, '#C9A0A0'], [1, RED]]); g.beginPath(); g.roundRect(190, 136, Math.max(26, 700 * cl(v)), 26, 13); g.fill();
    tagTxt(txt, 890, 108, 30, rouge ? RED : '#9CC8F0', 1, 'right', 800);
    g.restore();
  },
  exterieur(t, s) {
    g.fillStyle = '#04060A'; g.fillRect(-400, -400, 1880, 2720);
    scene(t, s);
    if (s.phase === 'ouverture' && t > T_OUT + 1.45 && t < T_OUT + 1.9) glow(160, 360, 160, 'rgba(255,90,80,1)', 0.35 * (1 - (t - T_OUT - 1.45) / 0.45));   // butée : la sangle est sortie à fond
    g.fillStyle = rad(560, 960, 520, 1300, [[0, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,0.55)']]); g.fillRect(-400, -400, 1880, 2720);
  },
  coupe(t, s) {
    enrouleur(t, s);
    if (s.pic > 0) { g.save(); g.globalCompositeOperation = 'lighter'; g.fillStyle = rad(CX, CY, 0, 1200, [[0, `rgba(255,120,110,${0.45 * s.pic})`], [1, 'rgba(255,80,80,0)']]); g.fillRect(-200, -200, 1480, 2320); g.restore(); }
  },
};
