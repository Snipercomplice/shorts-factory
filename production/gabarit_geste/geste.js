// Gabarit « geste + coupe » (usine à Reels, h 4/12/2026 : « Oui, nouveau gabarit geste + coupe ») : moteur Canvas commun.
// Pourquoi : recherche/2026-12-04_pourquoi_elles_explosent.md. Les virales du créneau montrent un geste que le spectateur
// fait lui-même, puis l'intérieur de la machine qui lui donne tort ; la vue conducteur ne pouvait pas montrer l'intérieur.
//
// Usage (film.html écrit par tools/usine.py) :
//   <canvas id="c" width="1080" height="1920"></canvas>
//   <script src="voix.js"></script>       // const VOIX = {dur, mots: [[t0, t1, mot], ...]}
//   <script src="plan.js"></script>       // const PLAN = {menace, question, beats: {cle: [t0, t1]}, mots_cles: [...]}
//   <script src="../../../production/gabarit_geste/geste.js"></script>
// Rendu : node tools/rendu_html.mjs film.html muet.mp4 ; window.NOTXT = 1 : sans sous-titres (planches, test aveugle).
//
// Cinq plans, coupés franc sur les phrases du script (mêmes clés que le gabarit conducteur) :
//   A1 ouverture + croyance     la main ou le pied fait le geste ordinaire (le mauvais), plein cadre, question en tête
//   B1 contre_pied → relance2   coupe dans la machine : ce que ce geste y fait (l'erreur se voit)
//   A2 regle + geste            le bon geste, plein cadre, cerclé d'orange
//   B2 detail                   retour dans la machine : elle fait son travail
//   A3 fin                      le geste fini, calme
// Chaque geste (GESTES ci-dessous) donne : A(t, P) et B(t, P) (dessins), foyer (point d'action de l'image 0),
// evenements (lus par tools/son_geste.py), aveugle et instants (test à l'aveugle). Ajouter un geste = une entrée ici,
// sa ligne dans menaces.json (consignes d'écriture, source) et sa partition dans tools/son_geste.py.
(function () {
const W = 1080, H = 1920, x = document.getElementById('c').getContext('2d');
const C = { orange: '#FF6B1A', creme: '#F4F1EA', rouge: '#ff2a2a', vert: '#3ddc84', or: '#f2b134' };
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const sm = (a, b, t) => { const u = cl((t - a) / (b - a || 1e-6)); return u * u * (3 - 2 * u); };
const lerp = (a, b, u) => a + (b - a) * u;
const rnd = i => { const s = Math.sin(i * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
const MOTS = VOIX.mots, B = PLAN.beats, END = VOIX.dur;
const b0 = k => (B[k] || B.fin)[0], b1 = k => (B[k] || B.fin)[1];
const CUT = [b0('contre_pied'), b0('regle'), b0('detail'), b0('fin')];
const IDS = ['A1', 'B1', 'A2', 'B2', 'A3'];
function plan(t) { let k = 0; while (k < 4 && t >= CUT[k]) k++; return { id: IDS[k], k, t0: k ? CUT[k - 1] : 0, t1: k < 4 ? CUT[k] : END }; }

// ---------------- outils de dessin
function rr(px, py, w, h, r, fill) { x.fillStyle = fill; x.beginPath(); x.roundRect(px, py, w, h, r); x.fill(); }
function lin(x0, y0, x1, y1, stops) { const g = x.createLinearGradient(x0, y0, x1, y1); stops.forEach(([o, c]) => g.addColorStop(o, c)); return g; }
function rad(px, py, r0, r1, stops) { const g = x.createRadialGradient(px, py, r0, px, py, r1); stops.forEach(([o, c]) => g.addColorStop(o, c)); return g; }
function poly(pts, fill) { x.fillStyle = fill; x.beginPath(); x.moveTo(...pts[0]); pts.slice(1).forEach(p => x.lineTo(...p)); x.closePath(); x.fill(); }
function trait(pts, w, col, cap = 'round') { x.strokeStyle = col; x.lineWidth = w; x.lineCap = cap; x.lineJoin = 'round'; x.beginPath(); x.moveTo(...pts[0]); pts.slice(1).forEach(p => x.lineTo(...p)); x.stroke(); }
function texte(s, px, py, size, col = C.creme, a = 1) {
  x.save(); x.globalAlpha *= a; x.font = `900 ${size}px Inter, Arial, sans-serif`; x.textAlign = 'center'; x.textBaseline = 'middle';
  x.lineWidth = Math.max(6, size * 0.14); x.strokeStyle = 'rgba(5,8,12,0.9)'; x.lineJoin = 'round'; x.strokeText(s, px, py); x.fillStyle = col; x.fillText(s, px, py); x.restore();
}
function anneau(px, py, r, a, col = C.orange, w = 12) { if (a <= 0.01) return; x.save(); x.globalAlpha = a; x.strokeStyle = col; x.lineWidth = w; x.shadowColor = col; x.shadowBlur = 30; x.beginPath(); x.arc(px, py, r, 0, 7); x.stroke(); x.restore(); }
function fleche(x0, y0, x1, y1, a, col = C.orange, w = 22) {
  if (a <= 0.01) return; const an = Math.atan2(y1 - y0, x1 - x0);
  x.save(); x.globalAlpha = a; x.shadowColor = 'rgba(0,0,0,0.5)'; x.shadowBlur = 14; trait([[x0, y0], [x1 - 30 * Math.cos(an), y1 - 30 * Math.sin(an)]], w, col);
  x.translate(x1, y1); x.rotate(an); poly([[10, 0], [-46, -34], [-46, 34]], col); x.restore();
}
// matière : un motif de grain (moquette, béton) et une texture fine qui accroche le regard et le flux optique
const MOTIF = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'), im = g.createImageData(128, 128);
  for (let i = 0; i < 128 * 128; i++) { const v = 128 + (rnd(i * 0.731) - 0.5) * 120; im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = v; im.data[i * 4 + 3] = 255; } g.putImageData(im, 0, 0); return c; })();
function matiere(px, py, w, h, a, ox = 0, oy = 0) { x.save(); x.globalAlpha *= a; x.globalCompositeOperation = 'overlay'; x.beginPath(); x.rect(px, py, w, h); x.clip(); x.translate(ox % 128, oy % 128); x.fillStyle = x.createPattern(MOTIF, 'repeat'); x.fillRect(px - 128, py - 128, w + 256, h + 256); x.restore(); }
const GRAIN = (() => { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'), im = g.createImageData(256, 256);
  for (let i = 0; i < 256 * 256; i++) { const v = 128 + (rnd(i * 0.37) - 0.5) * 255; im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = v; im.data[i * 4 + 3] = 255; } g.putImageData(im, 0, 0); return c; })();
function ambiance(t) {
  const g = rad(540, 900, 520, 1250, [[0, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,0.30)']]); x.fillStyle = g; x.fillRect(0, 0, W, H);
  x.save(); x.globalAlpha = 0.06; x.globalCompositeOperation = 'overlay'; const ox = Math.floor(rnd(Math.floor(t * 30)) * 256), oy = Math.floor(rnd(Math.floor(t * 30) + 7) * 256);
  x.translate(-ox, -oy); x.fillStyle = x.createPattern(GRAIN, 'repeat'); x.fillRect(0, 0, W + 256, H + 256); x.restore();
}
// loupe ronde qui montre un autre plan en petit (le pied pendant qu'on est dans la roue)
function loupe(cx, cy, r, a, dessin, fx, fy, k) {
  if (a <= 0.01) return; const pop = 0.8 + 0.2 * sm(0, 1, a);
  x.save(); x.globalAlpha = a; x.translate(cx, cy); x.scale(pop, pop);
  x.shadowColor = 'rgba(0,0,0,0.55)'; x.shadowBlur = 40; x.fillStyle = '#111'; x.beginPath(); x.arc(0, 0, r, 0, 7); x.fill(); x.shadowBlur = 0;
  x.save(); x.beginPath(); x.arc(0, 0, r - 6, 0, 7); x.clip(); x.scale(k, k); x.translate(-fx, -fy); dessin(); x.restore();
  x.strokeStyle = C.creme; x.lineWidth = 10; x.beginPath(); x.arc(0, 0, r - 4, 0, 7); x.stroke(); x.restore();
}

// ---------------- GESTES
const GESTES = {};

// 1. Frein ABS : pomper (réflexe appris) contre appuyer et tenir (manuel Honda : « You should never pump the brake pedal »)
GESTES.freins_abs = (() => {
  const t1 = 0.35, tc = b0('croyance'), FP = 1.6;                      // coup de frein à 0,35 s ; pompes à 1,6 Hz
  const tStop = b0('fin') + 0.5;
  function press(t) {
    if (t < tc) return 0.85 * sm(t1 - 0.12, t1 + 0.08, t);
    if (t < CUT[1]) { const u = (t - tc) * FP; return lerp(0.85, 0.12 + 0.78 * (0.5 + 0.5 * Math.cos(2 * Math.PI * u)), sm(tc, tc + 0.25, t)); }
    const base = 0.12 + 0.78 * (0.5 + 0.5 * Math.cos(2 * Math.PI * (CUT[1] - tc) * FP));
    return lerp(base, 1, sm(CUT[1], CUT[1] + 0.35, t));
  }
  const absOn = t => t > t1 + 0.05 && t < tStop && press(t) > 0.55;
  const pulse = t => (t * 7) % 1 < 0.5;                                  // la valve ABS : 7 pressions par seconde à l'image
  const vib = t => absOn(t) ? Math.sin(t * 2 * Math.PI * 13) : 0;
  // vitesse (0..1) et distance à la voiture de devant, intégrées une fois pour toutes
  const DT = 0.01, N = Math.ceil(END / DT) + 2, V = new Float32Array(N), ANG = new Float32Array(N), D = new Float32Array(N);
  { let v = 1, a = 0, d = 1; for (let i = 0; i < N; i++) { const t = i * DT; const dec = t < t1 ? 0 : t < CUT[1] ? (absOn(t) ? 0.055 : 0.0) : t < tStop ? 0.22 : 0.6; v = Math.max(0, v - dec * DT); if (t > tStop) v = Math.max(0, v - 2 * DT);
    a += v * 9 * DT; d = Math.max(0.42, d - (v - 0.35 * (t < 0.2 ? 0 : 1)) * 0.16 * DT); V[i] = v; ANG[i] = a; D[i] = d; } }
  const at = (A, t) => A[cl(Math.round(t / DT), 0, N - 1)];
  const HX = 770, HY = 780, L = 620;
  const pedale = t => { const a = -0.30 + 0.33 * press(t) + 0.006 * vib(t); return { a, px: HX + L * Math.sin(a), py: HY + L * Math.cos(a) }; };

  function route(t) {                                                      // par le pare-brise : neige, route, la voiture qui pile
    x.save(); x.beginPath(); x.moveTo(250, -10); x.lineTo(1090, -10); x.lineTo(1090, 470); x.lineTo(380, 690); x.closePath(); x.clip();
    const hz = 330;
    x.fillStyle = lin(0, 0, 0, hz, [[0, '#4d5f7e'], [0.7, '#c8a9a0'], [1, '#f0d2bf']]); x.fillRect(200, -20, 900, hz + 20);
    for (let k = 0; k < 9; k++) { const bx = 230 + k * 110 + 20 * rnd(k), bh = 40 + 60 * rnd(k + 3); poly([[bx, hz], [bx + 45, hz - bh], [bx + 90, hz]], '#8fa2b4'); }
    x.fillStyle = '#f6f8fa'; x.fillRect(200, hz, 900, 500);
    const vx = 760; poly([[vx - 40, hz], [vx + 40, hz], [vx + 520, 760], [vx - 520, 760]], lin(0, hz, 0, 760, [[0, '#9aa5b1'], [1, '#6f7a86']]));
    const off = at(ANG, t) * 0.9;                                          // pointillés qui défilent avec la vitesse
    for (let k = 0; k < 8; k++) { const u = ((k + off) % 8) / 8, z0 = 0.06 + u * u, z1 = z0 + 0.035 * (1 + 3 * u); if (z1 > 1.1) continue; const y0 = hz + z0 * 430, y1 = hz + z1 * 430;
      poly([[vx - 3 - 9 * z0, y0], [vx + 3 + 9 * z0, y0], [vx + 3 + 9 * z1, y1], [vx - 3 - 9 * z1, y1]], 'rgba(255,255,255,0.85)'); }
    x.fillStyle = 'rgba(255,255,255,0.55)'; for (let k = 0; k < 14; k++) { const y = hz + 10 + rnd(k + 9) * 380, u = (y - hz) / 430; x.fillRect(vx - 520 * u + rnd(k) * 1040 * u, y, 40 * u + 6, 3); }   // glace qui brille
    // la voiture de devant, feux stop allumés
    const d = at(D, t), sc = 0.55 / d, cy = hz + 70 * sc, cw = 300 * sc, ch = 170 * sc;
    x.save(); x.translate(vx, cy);
    x.fillStyle = 'rgba(0,0,0,0.25)'; x.beginPath(); x.ellipse(0, ch * 0.5, cw * 0.6, 14 * sc, 0, 0, 7); x.fill();
    rr(-cw / 2, -ch * 0.55, cw, ch, 26 * sc, lin(0, -ch, 0, ch, [[0, '#4b5666'], [1, '#262d37']]));
    rr(-cw * 0.36, -ch * 0.95, cw * 0.72, ch * 0.5, 30 * sc, '#353e4b'); rr(-cw * 0.3, -ch * 0.88, cw * 0.6, ch * 0.36, 20 * sc, '#9fb4c8');
    rr(-cw * 0.13, ch * 0.05, cw * 0.26, ch * 0.16, 6 * sc, '#e8e8e0');
    const br = 1;
    for (const sx of [-1, 1]) { x.save(); x.shadowColor = '#ff2020'; x.shadowBlur = 50 * sc * br; rr(sx * cw * 0.42 - cw * 0.08, -ch * 0.3, cw * 0.16, ch * 0.18, 8 * sc, '#ff3030'); x.restore(); }
    x.save(); x.globalCompositeOperation = 'lighter'; x.fillStyle = rad(0, -ch * 0.2, 10, cw, [[0, 'rgba(255,40,30,0.25)'], [1, 'rgba(255,40,30,0)']]); x.fillRect(-cw * 1.2, -ch * 1.5, cw * 2.4, ch * 3); x.restore();
    x.restore();
    x.fillStyle = 'rgba(255,255,255,0.85)'; for (let k = 0; k < 40; k++) { const fy = (rnd(k) * 760 + t * (90 + 60 * rnd(k + 2))) % 760, fx = 250 + rnd(k + 5) * 840 + 20 * Math.sin(t + k); x.beginPath(); x.arc(fx, fy - 40, 2 + 3 * rnd(k + 1), 0, 7); x.fill(); }
    x.restore();
  }
  function jambe(t, P) {                                                   // jambe en deux segments (cinématique inverse), basket sur la pédale
    const a = P.a, u = [Math.sin(a), Math.cos(a)], n = [-Math.cos(a), Math.sin(a)];
    const A = [P.px + n[0] * 150 + u[0] * 40, P.py + n[1] * 150 + u[1] * 40];
    const Hh = [-90, 930], L1 = 470, L2 = 560, dx = A[0] - Hh[0], dy = A[1] - Hh[1], d = Math.min(L1 + L2 - 1, Math.hypot(dx, dy));
    const base = Math.atan2(dy, dx), k = Math.acos(cl((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d), -1, 1)), K = [Hh[0] + L1 * Math.cos(base - k), Hh[1] + L1 * Math.sin(base - k)];
    trait([Hh, K], 190, '#2f4669'); trait([K, A], 150, '#34507a');
    { const nx = (K[1] - A[1]), ny = -(K[0] - A[0]), l = Math.hypot(nx, ny); trait([[K[0] + nx / l * 55, K[1] + ny / l * 55], [A[0] + nx / l * 50, A[1] + ny / l * 50]], 34, 'rgba(10,18,32,0.35)'); }   // ombre du tibia
    x.save(); x.setLineDash([12, 10]); trait([[lerp(Hh[0], K[0], 0.2), lerp(Hh[1], K[1], 0.2) + 60], [K[0] + 20, K[1] + 70], [A[0] + 40, A[1] + 30]], 5, 'rgba(230,170,90,0.6)'); x.restore();   // couture trait([[Hh[0], Hh[1] - 40], [K[0], K[1] - 50]], 40, 'rgba(255,255,255,0.10)'); trait([[K[0] + 10, K[1] - 30], [A[0] + 30, A[1] - 40]], 30, 'rgba(255,255,255,0.10)');
    x.save(); x.translate(P.px, P.py); x.rotate(-a);                         // repère de la pédale : y le long du bras, x vers le conducteur = -
    // basket de profil : semelle contre la pédale (x = -26), pointe en haut (y < 0), talon vers le plancher
    x.fillStyle = '#f3f4f6'; x.beginPath(); x.moveTo(-30, -150); x.quadraticCurveTo(-34, -178, -70, -170); x.quadraticCurveTo(-100, -160, -112, -110);
    x.lineTo(-160, 30); x.quadraticCurveTo(-172, 70, -162, 110); x.lineTo(-150, 150); x.quadraticCurveTo(-110, 190, -30, 178); x.closePath(); x.fill();
    x.fillStyle = '#c9cdd3'; x.beginPath(); x.moveTo(-26, -150); x.lineTo(-48, -150); x.lineTo(-48, 182); x.quadraticCurveTo(-30, 182, -26, 170); x.closePath(); x.fill();   // semelle
    x.strokeStyle = '#8e949c'; x.lineWidth = 4; x.beginPath(); x.moveTo(-60, -130); x.quadraticCurveTo(-90, 20, -70, 175); x.stroke();          // couture de la semelle
    x.fillStyle = C.orange; x.beginPath(); x.moveTo(-70, -40); x.quadraticCurveTo(-130, 30, -118, 130); x.lineTo(-98, 126); x.quadraticCurveTo(-106, 40, -62, -30); x.closePath(); x.fill();
    x.strokeStyle = '#6d737b'; x.lineWidth = 6; for (let k = 0; k < 4; k++) { const yy = -95 + k * 30; x.beginPath(); x.moveTo(-108 - k * 11, yy); x.lineTo(-128 - k * 11, yy + 14); x.stroke(); }   // lacets
    x.fillStyle = '#e1e4e8'; x.beginPath(); x.ellipse(-150, 140, 22, 34, 0.3, 0, 7); x.fill();                                                    // talon
    x.restore();
  }
  function A(t, Pl, mini) {
    const P = pedale(t), on = absOn(t);
    if (!mini) { x.save(); x.translate(640, 1080); x.scale(1.22, 1.22); x.translate(-640, -1080); }   // cadrage serré sur le pied
    x.fillStyle = lin(0, 0, 0, H, [[0, '#9aa2ad'], [0.5, '#6f7783'], [1, '#454b55']]); x.fillRect(-200, -200, W + 400, H + 400);
    matiere(-200, 700, W + 400, 1300, 0.5);
    route(t);
    x.save(); x.strokeStyle = '#2a2f37'; x.lineWidth = 46; x.beginPath(); x.moveTo(380, 690); x.lineTo(1090, 470); x.stroke(); x.restore();   // bas du pare-brise
    poly([[-200, 560], [250, 520], [380, 690], [1090, 470], [1090, 760], [860, 820], [0, 820], [-200, 860]], lin(0, 520, 0, 860, [[0, '#4a515c'], [1, '#2c3139']]));   // planche de bord
    trait([[-200, 600], [380, 720], [1090, 500]], 6, 'rgba(255,255,255,0.18)');
    // témoin ABS
    { const lit = on ? 1 : 0.18; x.save(); x.translate(470, 640); x.shadowColor = '#ffb020'; x.shadowBlur = 40 * lit; rr(-80, -36, 160, 72, 18, lit > 0.5 ? '#ffb020' : '#5b5f66'); x.restore(); texte('ABS', 470, 642, 46, lit > 0.5 ? '#2a1a00' : '#8a8f96'); }
    trait([[120, 790], [-60, 1080]], 120, '#2a2f36');                        // colonne de direction
    x.save(); x.strokeStyle = '#1d2026'; x.lineWidth = 64; x.beginPath(); x.arc(-10, 520, 360, 0.15 * Math.PI, 0.62 * Math.PI); x.stroke();   // bas du volant
    x.strokeStyle = 'rgba(255,255,255,0.16)'; x.lineWidth = 8; x.beginPath(); x.arc(-10, 520, 380, 0.17 * Math.PI, 0.5 * Math.PI); x.stroke(); x.restore();
    poly([[880, 760], [1090, 740], [1090, 1920], [1010, 1920], [1040, 1560]], lin(880, 0, 1090, 0, [[0, '#6b717c'], [1, '#4e545e']]));   // tablier
    poly([[-200, 1700], [1040, 1560], [1090, 1560], [1090, 1920], [-200, 1920]], '#5d636e'); matiere(-200, 1560, 1300, 400, 0.9, 0, 0);   // plancher, moquette
    poly([[560, 1650], [1010, 1590], [1025, 1660], [580, 1720]], '#2f343c');   // tapis nervuré
    x.strokeStyle = 'rgba(255,255,255,0.08)'; x.lineWidth = 6; for (let k = 0; k < 9; k++) { const u = k / 8; x.beginPath(); x.moveTo(lerp(565, 1012, u), lerp(1655, 1595, u)); x.lineTo(lerp(585, 1025, u), lerp(1715, 1655, u)); x.stroke(); }
    x.strokeStyle = 'rgba(30,34,40,0.6)'; x.lineWidth = 5; for (let k = 0; k < 5; k++) { x.beginPath(); x.moveTo(905, 800 + k * 150); x.bezierCurveTo(960, 840 + k * 150, 990, 760 + k * 150, 1080, 800 + k * 150); x.stroke(); }   // isolant du tablier
    trait([[1000, 760], [960, 980], [1010, 1200]], 10, '#1a1d22'); trait([[1030, 760], [985, 990], [1040, 1210]], 8, C.orange);   // faisceaux
    // siège : bord avant du coussin, d'où sort la cuisse
    rr(-260, 900, 360, 360, 90, lin(0, 900, 0, 1260, [[0, '#3b4049'], [1, '#22262c']])); x.strokeStyle = 'rgba(255,255,255,0.12)'; x.lineWidth = 4; x.setLineDash([14, 12]); x.beginPath(); x.roundRect(-240, 920, 320, 320, 76); x.stroke(); x.setLineDash([]);
    // ombre de la jambe sur le plancher
    { x.save(); x.filter = 'blur(18px)'; x.fillStyle = 'rgba(0,0,0,0.35)'; x.beginPath(); x.ellipse(P.px - 140, 1650, 260, 40, -0.1, 0, 7); x.fill(); x.restore(); }
    // pédale d'accélérateur (au repos, derrière) puis pédale de frein
    trait([[960, 900], [935, 1380]], 22, '#7d848e'); rr(900, 1380, 70, 160, 14, '#30353d');
    x.save(); x.translate(HX, HY); x.rotate(-P.a);
    x.fillStyle = lin(-14, 0, 14, 0, [[0, '#d5dae0'], [1, '#7b838e']]); x.fillRect(-14, 0, 28, L - 20); x.restore();
    x.save(); x.translate(P.px, P.py); x.rotate(-P.a); rr(-26, -95, 40, 190, 14, '#24282e'); x.fillStyle = '#3c424b'; for (let k = 0; k < 6; k++) x.fillRect(-30, -80 + k * 30, 8, 16); x.restore();
    x.fillStyle = '#20242a'; x.beginPath(); x.arc(HX, HY, 30, 0, 7); x.fill();
    jambe(t, P);
    // lueur rouge des feux stop de devant, qui entre par le pare-brise et baigne l'habitacle
    x.save(); x.globalCompositeOperation = 'lighter'; x.fillStyle = rad(760, 380, 40, 800, [[0, 'rgba(255,40,20,0.22)'], [1, 'rgba(255,40,20,0)']]); x.fillRect(-200, -200, W + 400, H + 400); x.restore();
    // reflets nets sur le métal (bras de pédale, colonne) et l'ourlet de la semelle
    { const Q = pedale(t); x.save(); x.translate(HX, HY); x.rotate(-Q.a); x.fillStyle = 'rgba(255,255,255,0.55)'; x.fillRect(-10, 30, 5, L - 80); x.restore(); }
    // lumière du jour qui tombe du pare-brise sur la jambe
    x.save(); x.globalCompositeOperation = 'lighter'; x.fillStyle = lin(700, 600, 400, 1500, [[0, 'rgba(255,250,235,0.09)'], [1, 'rgba(255,250,235,0)']]);
    x.beginPath(); x.moveTo(420, 690); x.lineTo(1000, 520); x.lineTo(820, 1700); x.lineTo(150, 1700); x.closePath(); x.fill(); x.restore();
    // bon geste : pied enfoncé et tenu, cerclé ; la pédale vibre (ABS)
    if (Pl && (Pl.id === 'A2' || Pl.id === 'A3') && !mini) {
      const g = sm(b0('geste') - 0.1, b0('geste') + 0.4, t) * (1 - sm(b0('fin') + 0.6, b0('fin') + 1.2, t));
      anneau(P.px - 60, P.py, 230, g);
      fleche(P.px - 360, P.py - 120, P.px - 210, P.py - 50, g);
      if (on) { x.save(); x.globalAlpha = g * 0.8; x.strokeStyle = C.creme; x.lineWidth = 7; for (let k = 0; k < 3; k++) { const o = 250 + k * 26 + 8 * Math.sin(t * 40 + k); x.beginPath(); x.arc(P.px - 60, P.py, o, -0.5, 0.5); x.stroke(); } x.restore(); }
    }
    // mauvais geste (pompes) : flèches haut/bas au rythme
    if (Pl && Pl.id === 'A1' && !mini && t > tc + 0.2) { const a = 0.95 * sm(tc + 0.2, tc + 0.5, t), ph = (t - tc) * FP % 1, o = 30 * Math.sin(2 * Math.PI * ph);   // pompes : double flèche haut/bas
      fleche(P.px - 300, P.py - 10 + o, P.px - 300, P.py - 190 + o, a, C.creme, 22); fleche(P.px - 300, P.py + 10 + o, P.px - 300, P.py + 190 + o, a, C.creme, 22); }
    if (!mini) x.restore();
  }

  // --- intérieur : la roue, l'étrier, la valve ABS qui envoie des à-coups
  function B(t, Pl) {
    const on = absOn(t), p = press(t), clamp = on ? (pulse(t) ? 1 : 0.25) : p > 0.55 ? 1 : 0;
    x.fillStyle = lin(0, 0, 0, H, [[0, '#d7dee7'], [0.7, '#b5bfcb'], [1, '#e8f1f9']]); x.fillRect(-200, -200, W + 400, H + 400);
    // la voiture vue de dehors, à hauteur de roue : aile bleue, reflets, la neige au sol
    x.fillStyle = lin(0, 0, 0, 1200, [[0, '#2f6db3'], [0.45, '#1d4f8c'], [1, '#0f2c52']]); x.fillRect(-200, -200, W + 400, 1420);
    x.fillStyle = lin(0, 120, 0, 260, [[0, 'rgba(255,255,255,0)'], [0.5, 'rgba(255,255,255,0.28)'], [1, 'rgba(255,255,255,0)']]); x.fillRect(-200, 120, W + 400, 140);
    trait([[-200, 640], [1280, 600]], 5, 'rgba(0,0,0,0.25)'); trait([[-200, 646], [1280, 606]], 3, 'rgba(255,255,255,0.18)');
    x.fillStyle = 'rgba(255,255,255,0.10)'; x.beginPath(); x.moveTo(-200, 1000); x.quadraticCurveTo(540, 880, 1280, 980); x.lineTo(1280, 1010); x.quadraticCurveTo(540, 910, -200, 1030); x.closePath(); x.fill();
    matiere(-200, -200, W + 400, 1420, 0.25);
    x.fillStyle = lin(0, 1190, 0, 1260, [[0, '#0b1a30'], [1, 'rgba(11,26,48,0)']]); x.fillRect(-200, 1190, W + 400, 70);   // bas de caisse et son ombre
    // sol de glace qui défile
    const ang = at(ANG, t); x.fillStyle = lin(0, 1480, 0, H, [[0, '#dfeaf4'], [1, '#bcd2e4']]); x.fillRect(-200, 1480, W + 400, 600);
    x.fillStyle = 'rgba(255,255,255,0.8)'; for (let k = 0; k < 18; k++) { const sx = ((rnd(k) * 1400 - ang * 260) % 1400 + 1400) % 1400 - 200, sy = 1500 + rnd(k + 3) * 400; x.fillRect(sx, sy, 60 + 120 * rnd(k + 7), 5); }
    // passage de roue
    x.fillStyle = '#2b3038'; x.beginPath(); x.arc(540, 1080, 520, Math.PI, 0); x.lineTo(1060, 1100); x.lineTo(20, 1100); x.closePath(); x.fill();
    x.strokeStyle = 'rgba(255,255,255,0.05)'; x.lineWidth = 10; for (let k = 0; k < 8; k++) { x.beginPath(); x.arc(540, 1080, 450 + k * 9, Math.PI * 1.05, Math.PI * 1.95); x.stroke(); }
    matiere(20, 560, 1040, 540, 0.5);
    const cx = 540, cy = 1080;
    // reflet du pneu dans la glace
    x.save(); x.filter = 'blur(14px)'; x.globalAlpha = 0.45; x.fillStyle = '#1a1d22'; x.beginPath(); x.ellipse(cx, 1505, 380, 40, 0, 0, 7); x.fill(); x.restore();
    // neige projetée derrière le pneu tant qu'il tourne
    { const v = at(V, t); x.fillStyle = 'rgba(255,255,255,0.85)'; for (let k = 0; k < 26; k++) { const u = (t * 1.8 + rnd(k)) % 1; const px = cx - 380 - u * 420 * (0.6 + rnd(k + 1)), py = 1480 - 260 * u * (1 - u) * 2 * rnd(k + 2) - 20; x.globalAlpha = v * (1 - u); x.beginPath(); x.arc(px, py, 5 + 9 * rnd(k + 3), 0, 7); x.fill(); } x.globalAlpha = 1; }
    // pneu
    x.save(); x.translate(cx, cy); x.rotate(ang);
    x.fillStyle = '#17191d'; x.beginPath(); x.arc(0, 0, 420, 0, 7); x.fill();
    x.fillStyle = '#2a2d33'; for (let k = 0; k < 36; k++) { x.save(); x.rotate(k * Math.PI / 18); x.fillRect(372, -16, 48, 32); x.restore(); }
    x.fillStyle = '#23262b'; x.beginPath(); x.arc(0, 0, 330, 0, 7); x.fill();
    // disque (derrière les branches), chaud quand il est serré
    x.fillStyle = lin(-250, -250, 250, 250, [[0, '#c9ced4'], [1, '#7c848e']]); x.beginPath(); x.arc(0, 0, 250, 0, 7); x.fill();
    x.fillStyle = '#5c636c'; for (let k = 0; k < 24; k++) { const an = k * Math.PI / 12; x.beginPath(); x.arc(205 * Math.cos(an), 205 * Math.sin(an), 9, 0, 7); x.fill(); }
    x.restore();
    if (clamp > 0.5) { x.save(); x.globalCompositeOperation = 'lighter'; x.fillStyle = rad(cx + 150, cy - 150, 20, 260, [[0, 'rgba(255,120,40,0.55)'], [1, 'rgba(255,120,40,0)']]); x.fillRect(cx - 300, cy - 400, 700, 600); x.restore(); }
    x.save(); x.translate(cx, cy); x.rotate(ang);
    for (let k = 0; k < 5; k++) { x.save(); x.rotate(k * 2 * Math.PI / 5); poly([[-34, 60], [34, 60], [60, 320], [-60, 320]], lin(0, 60, 0, 320, [[0, '#eef1f4'], [1, '#9aa2ac']])); x.restore(); }
    x.fillStyle = '#d9dde2'; x.beginPath(); x.arc(0, 0, 90, 0, 7); x.fill(); x.fillStyle = '#7d858f'; for (let k = 0; k < 5; k++) { const an = k * 2 * Math.PI / 5 + 0.6; x.beginPath(); x.arc(52 * Math.cos(an), 52 * Math.sin(an), 12, 0, 7); x.fill(); }
    x.strokeStyle = '#b8bec6'; x.lineWidth = 16; x.beginPath(); x.arc(0, 0, 326, 0, 7); x.stroke();
    x.restore();
    // étrier rouge en haut à droite : les plaquettes serrent (clamp)
    x.save(); x.translate(cx, cy); x.rotate(-Math.PI / 4); x.translate(225, 0); x.scale(1.45, 1.45); x.translate(-225, 0);
    const gap = 26 * (1 - clamp);
    rr(195 - 18 - gap, -80, 22, 160, 6, '#3b3f45'); rr(255 - 4 + gap, -80, 22, 160, 6, '#3b3f45');
    x.shadowColor = 'rgba(0,0,0,0.5)'; x.shadowBlur = 24; rr(150 - gap, -105, 160 + 2 * gap, 210, 40, lin(0, -105, 0, 105, [[0, '#ff5a46'], [1, '#b8231b']])); x.shadowBlur = 0;
    rr(175 - gap, -70, 110 + 2 * gap, 30, 12, 'rgba(255,255,255,0.25)');
    x.fillStyle = '#7a1510'; for (const by of [-60, 60]) { x.beginPath(); x.arc(170 - gap, by, 13, 0, 7); x.fill(); x.fillStyle = '#d9dde2'; x.beginPath(); x.arc(170 - gap, by, 7, 0, 7); x.fill(); x.fillStyle = '#7a1510'; }
    texte('BRAKE', 230, 30, 30, C.creme, 0.9);
    x.restore();
    const kx = cx + 230 * Math.cos(-Math.PI / 4), ky = cy + 230 * Math.sin(-Math.PI / 4);
    // valve ABS (boîtier) et conduite jusqu'à l'étrier : un à-coup = un point qui descend
    const mx = 250, my = 340;
    x.strokeStyle = '#59606a'; x.lineWidth = 20; x.lineCap = 'round'; x.beginPath(); x.moveTo(mx + 110, my + 60); x.bezierCurveTo(560, 420, 820, 520, kx + 40, ky - 60); x.stroke();
    if (on) { for (let k = 0; k < 4; k++) { const u = ((t * 7 + k / 4) % 1); const bx = (s => { const a = [mx + 110, my + 60], b = [560, 420], c = [820, 520], d = [kx + 40, ky - 60], m = 1 - s; return [m * m * m * a[0] + 3 * m * m * s * b[0] + 3 * m * s * s * c[0] + s * s * s * d[0], m * m * m * a[1] + 3 * m * m * s * b[1] + 3 * m * s * s * c[1] + s * s * s * d[1]]; })(u);
      x.save(); x.fillStyle = C.orange; x.shadowColor = C.orange; x.shadowBlur = 24; x.beginPath(); x.arc(bx[0], bx[1], 16, 0, 7); x.fill(); x.restore(); } }
    // fenêtre d'écorché dans la carrosserie : on voit le bloc ABS qui est dedans
    x.save(); x.beginPath(); x.roundRect(mx - 190, my - 210, 380, 400, 40); x.fillStyle = '#20252c'; x.fill(); x.clip(); matiere(mx - 190, my - 210, 380, 400, 0.6); x.restore();
    x.save(); x.setLineDash([22, 14]); x.strokeStyle = C.orange; x.lineWidth = 8; x.beginPath(); x.roundRect(mx - 190, my - 210, 380, 400, 40); x.stroke(); x.restore();
    x.save(); x.shadowColor = 'rgba(0,0,0,0.45)'; x.shadowBlur = 30; rr(mx - 140, my - 110, 280, 220, 30, lin(0, my - 110, 0, my + 110, [[0, '#e3e7ec'], [1, '#9aa3ad']])); x.restore();
    for (let k = 0; k < 4; k++) rr(mx - 110 + k * 60, my - 80, 40, 30, 8, '#6a727c');
    const led = on && pulse(t); x.save(); x.shadowColor = led ? C.vert : 'transparent'; x.shadowBlur = 40; x.fillStyle = led ? C.vert : on ? '#2c6b46' : '#555b63'; x.beginPath(); x.arc(mx, my + 30, 34, 0, 7); x.fill(); x.restore();
    texte('ABS', mx, my - 150, 56, on ? C.creme : '#9aa1aa');
    if (on && pulse(t)) anneau(kx, ky, 120 + 160 * ((t * 7) % 0.5) * 2, 0.7 * (1 - ((t * 7) % 0.5) * 2), C.orange, 10);
    // pied relevé : la valve se tait, croix rouge sur la conduite
    if (!on && Pl.id === 'B1' && t > b0('relance2') - 0.2) { const a = sm(b0('relance2') - 0.2, b0('relance2'), t); x.save(); x.globalAlpha = a; x.strokeStyle = C.rouge; x.lineWidth = 26; x.lineCap = 'round'; x.beginPath(); x.moveTo(600, 380); x.lineTo(720, 500); x.moveTo(720, 380); x.lineTo(600, 500); x.stroke(); x.restore(); }
    // loupe : mon pied, en même temps (lent, contre la valve rapide)
    const la = Pl.id === 'B1' ? sm(b0('relance') - 0.2, b0('relance') + 0.2, t) : Pl.id === 'B2' ? 1 : 0;
    const P = pedale(t);
    loupe(830, 330, 230, la, () => A(t, Pl, true), P.px - 110 * Math.cos(P.a), P.py, 0.8);
  }
  return {
    foyer: t => { const P = pedale(t); return [P.px - 80, P.py - 40]; },
    sousTitres: Pl => Pl.id[0] === 'A' ? 860 : 1700,
    lumiere: (t, Pl) => { if (Pl.id[0] === 'B') return [700, 900, 700]; const P = pedale(t); return [640 + (P.px - 100 - 640) * 1.22, 1080 + (P.py - 1080) * 1.22, 650]; },
    A, B,
    evenements: () => {
      const ev = [['arret', 0.05], ['pedale', t1]];
      for (let t = tc + 0.25; t < CUT[1]; t += 1 / FP) ev.push(['pedale', t]);
      ev.push(['pedale', CUT[1] + 0.2], ['tension_pic', b0('relance') + 0.3], ['clac', b0('regle')], ['regard', b0('geste')]);
      let prev = false; for (let t = 0; t < END; t += 0.01) { const o = absOn(t); if (o !== prev) { ev.push([o ? 'abs_on' : 'abs_off', t]); prev = o; } }
      if (prev) ev.push(['abs_off', END]);
      return ev;
    },
    aveugle: ["a driver's foot | pressing the brake pedal hard (a question asks whether to pump or hold) | inside a car",
              "a car's brakes | a wheel's brake disc and red caliper, linked by a line to an ABS unit | a drawing of a car wheel and its brake",
              "a driver's foot | pressing the brake pedal down and holding it, circled in orange | inside a car"],
    instants: () => [b0('croyance') + 0.45 * (b1('croyance') - b0('croyance')), (() => { for (let t = b0('contre_pied') + 0.4; t < CUT[1]; t += 0.01) if (absOn(t) && (t * 7) % 1 < 0.15) return t; return b0('contre_pied') + 0.6; })(), b0('geste') + 0.6 * (b1('geste') - b0('geste'))],
  };
})();

// 2. Le plein après le déclic (EPA, 28/6/2004 : « If you continue clicking on the nozzle, that extra gasoline will either be
// sucked into the vapor recovery tube or overflow »)
GESTES.plein_apres_declic = (() => {
  const tDec = 0.45, tc = b0('croyance');
  const clics = []; { let t = tc + 0.25; while (t < CUT[0] - 0.2 && clics.length < 4) { clics.push(t); t += 0.55; } }
  // gâchette : 1 = serrée. Serrée au départ, lâchée au déclic, puis un petit coup par clic
  function gachette(t) {
    if (t < tDec) return 1;
    let g = 1 - sm(tDec, tDec + 0.06, t);
    for (const c of clics) g = Math.max(g, sm(c, c + 0.08, t) * (1 - sm(c + 0.3, c + 0.36, t)));
    if (t >= CUT[0] && t < CUT[1]) g = 0.6 + 0.4 * Math.sin(t * 9) ** 2;       // dans la coupe : je serre encore
    return t >= CUT[1] ? 0 : g;
  }
  const verse = t => t < tDec || clics.some(c => t > c && t < c + 0.33) || (t >= CUT[0] && t < CUT[1]);
  function compteur(t) {                                                     // le compteur tourne pendant que je serre (centimes)
    let c = 3812, dt = 0.005; for (let u = 0; u < t; u += dt) if (verse(u)) c += dt * (u < tDec ? 60 : 38);
    return c;
  }
  const NZ = { x: 610, y: 1015, a: -0.42 };                                   // bec dans la trappe (repère du pistolet)
  // pistolet : position et angle selon le temps (rangé sur la pompe pendant le bon geste)
  function pistolet(t) {
    const r = sm(b0('geste') - 0.2, b0('geste') + 0.9, t) * (IDS.indexOf(plan(t).id) >= 2 ? 1 : 0);
    const o = sm(b0('regle'), b0('regle') + 0.5, t) * (IDS.indexOf(plan(t).id) >= 2 ? 1 : 0);
    const sx = NZ.x - 120 * o * Math.cos(NZ.a), sy = NZ.y - 120 * o * Math.sin(NZ.a);
    return { x: lerp(sx, 330, r), y: lerp(sy, 1230, r), a: lerp(NZ.a, Math.PI / 2, r), main: 1 - sm(b0('geste') + 0.55, b0('geste') + 0.9, t) };
  }
  function pompe(t) {
    x.save(); x.shadowColor = 'rgba(0,0,0,0.35)'; x.shadowBlur = 40; rr(30, 470, 380, 1100, 30, lin(30, 0, 410, 0, [[0, '#f4f4f2'], [1, '#c9cac7']])); x.restore();
    rr(30, 470, 380, 120, 30, '#c8372d'); rr(80, 640, 280, 230, 18, '#1a2420');
    const c = compteur(t), dol = Math.floor(c / 100), cts = Math.floor(c % 100);
    x.save(); x.font = '900 92px "Courier New", monospace'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = '#7dff9e'; x.shadowColor = '#3ddc84'; x.shadowBlur = 24;
    x.fillText(`$${dol}.${String(cts).padStart(2, '0')}`, 220, 755); x.restore();
    rr(110, 920, 220, 60, 12, '#2a2f36'); rr(330, 900, 60, 140, 14, '#30353c');   // clavier, support du pistolet
    matiere(30, 470, 380, 1100, 0.25);
  }
  function main(t, P, g, mini) {                                              // pistolet + main, dans le repère du bec
    { const c = Math.cos(P.a), sn = Math.sin(P.a), S = [P.x - 350 * c + 20 * sn, P.y - 350 * sn - 20 * c], E = [150, 1560];   // tuyau, qui pend vers la pompe
      x.strokeStyle = '#15171a'; x.lineWidth = 52; x.lineCap = 'round'; x.beginPath(); x.moveTo(...S); x.bezierCurveTo(S[0] - 260 * c, S[1] - 260 * sn + 320, E[0] + 40, E[1] + 520, E[0], E[1]); x.stroke(); }
    x.save(); x.translate(P.x, P.y); x.rotate(P.a);
    // bec (entre dans la trappe vers +x)
    rr(-10, -16, 190, 32, 14, lin(0, -16, 0, 16, [[0, '#e5e8ec'], [1, '#8d959f']]));
    rr(-40, -26, 60, 52, 10, '#40464f');
    // corps du pistolet
    x.fillStyle = lin(0, -70, 0, 70, [[0, '#2b8a4a'], [1, '#155c2e']]); x.beginPath(); x.moveTo(-40, -50); x.lineTo(-300, -70); x.quadraticCurveTo(-360, -60, -360, 0); x.lineTo(-330, 40); x.lineTo(-40, 40); x.closePath(); x.fill();
    rr(-330, -10, 250, 90, 34, '#1d2126');                                       // poignée
    // gâchette sous la poignée : monte quand on serre
    x.save(); x.translate(-120, 80); x.rotate(-0.25 + 0.25 * g); rr(-200, -10, 200, 26, 12, '#9aa2ac'); x.restore();
    rr(-330, 70, 280, 20, 10, '#2a2f36');                                        // garde
    // tuyau
    // main : paume sur la poignée, doigts sur la gâchette
    if (P.main === undefined || P.main > 0.01) { x.save(); x.globalAlpha *= P.main === undefined ? 1 : P.main; x.translate(-60 * (1 - (P.main === undefined ? 1 : P.main)), 0);
      x.fillStyle = '#d7a27e'; x.beginPath(); x.moveTo(-330, -60); x.quadraticCurveTo(-230, -120, -110, -60); x.lineTo(-90, 30); x.lineTo(-330, 40); x.closePath(); x.fill();
      x.fillStyle = '#c48f6c'; for (let k = 0; k < 4; k++) { x.beginPath(); x.roundRect(-310 + k * 52, 40 - 22 * g, 46, 92 - 8 * k * 0.3, 22); x.fill(); x.strokeStyle = '#7d5a43'; x.lineWidth = 3; x.stroke(); }
      x.fillStyle = '#d7a27e'; x.beginPath(); x.ellipse(-96, -40, 60, 34, 0.5, 0, 7); x.fill();       // pouce
      x.fillStyle = '#3a4a6a'; x.beginPath(); x.moveTo(-330, -70); x.lineTo(-560, -150); x.lineTo(-600, 60); x.lineTo(-330, 50); x.closePath(); x.fill();   // manche
      x.restore();
    }
    x.restore();
  }
  function voiture(t, porte) {
    // carrosserie rouge, vue de côté, trappe ouverte
    x.fillStyle = lin(0, 560, 0, 1640, [[0, '#d8473f'], [0.35, '#b3262b'], [1, '#6d1216']]);
    x.beginPath(); x.moveTo(450, 760); x.quadraticCurveTo(470, 610, 640, 590); x.lineTo(1100, 560); x.lineTo(1100, 1640); x.lineTo(460, 1640); x.closePath(); x.fill();
    rr(560, 600, 560, 150, 40, lin(0, 600, 0, 750, [[0, '#2a3440'], [1, '#55687c']]));       // vitre
    x.fillStyle = 'rgba(255,255,255,0.35)'; x.beginPath(); x.moveTo(600, 830); x.lineTo(1100, 800); x.lineTo(1100, 840); x.lineTo(600, 870); x.closePath(); x.fill();   // reflet
    trait([[460, 1250], [1100, 1230]], 6, 'rgba(0,0,0,0.25)');
    x.fillStyle = '#111317'; x.beginPath(); x.arc(980, 1650, 270, Math.PI, 0); x.fill(); x.fillStyle = '#1b1d22'; x.beginPath(); x.arc(980, 1700, 210, 0, 7); x.fill();
    x.fillStyle = '#9aa2ac'; x.beginPath(); x.arc(980, 1700, 120, 0, 7); x.fill();
    // trappe : renfoncement, goulot, bouchon pendu
    rr(600, 920, 230, 200, 30, '#2b2e33'); x.fillStyle = '#121418'; x.beginPath(); x.arc(715, 1020, 62, 0, 7); x.fill();
    x.strokeStyle = '#5b6068'; x.lineWidth = 10; x.beginPath(); x.arc(715, 1020, 62, 0, 7); x.stroke();
    x.save(); x.translate(600, 920 + 200 * (1 - porte)); x.fillStyle = lin(0, 0, 0, 200, [[0, '#d0443c'], [1, '#8d1a1e']]);
    if (porte > 0.05) { x.beginPath(); x.moveTo(0, 0); x.lineTo(-150 * porte, -30 * porte); x.lineTo(-150 * porte, 200 * porte - 10); x.lineTo(0, 200 * porte); x.closePath(); x.fill(); }
    x.restore();
    if (porte < 0.95) { x.save(); x.globalAlpha = 1 - porte; rr(600, 920, 230, 200, 30, lin(0, 920, 0, 1120, [[0, '#cf433b'], [1, '#9a1f22']])); x.restore(); }
  }
  function A(t, Pl) {
    x.fillStyle = lin(0, 0, 0, H, [[0, '#2c3a6a'], [0.3, '#b9708a'], [0.45, '#f2a46a'], [0.46, '#8d8a86'], [1, '#55524f']]); x.fillRect(-200, -200, W + 400, H + 400);
    matiere(-200, 880, W + 400, 1300, 0.8);
    rr(-200, -200, W + 400, 380, 0, '#eeeeec'); x.fillStyle = '#fffbe8'; for (let k = 0; k < 4; k++) { x.save(); x.shadowColor = '#fff6c8'; x.shadowBlur = 40; rr(40 + k * 270, 40, 180, 40, 12, '#fffdf2'); x.restore(); }
    rr(-200, 170, W + 400, 80, 0, '#c8372d');
    pompe(t);
    { x.save(); x.globalCompositeOperation = 'lighter'; x.fillStyle = rad(220, 755, 30, 420, [[0, 'rgba(80,255,140,0.22)'], [1, 'rgba(80,255,140,0)']]); x.fillRect(-200, 300, 900, 900); x.restore(); }   // lueur verte du compteur
    const porte = IDS.indexOf(Pl.id) >= 4 ? 1 - sm(b0('fin') + 0.2, b0('fin') + 0.7, t) : 1;
    voiture(t, porte);
    const P = pistolet(t), g = gachette(t);
    main(t, P, g);
    // les néons de l'auvent : cônes de lumière qui tombent sur la pompe et la portière
    x.save(); x.globalCompositeOperation = 'lighter';
    for (const cx of [190, 760]) { x.fillStyle = lin(0, 250, 0, 1700, [[0, 'rgba(255,244,214,0.30)'], [1, 'rgba(255,244,214,0)']]); x.beginPath(); x.moveTo(cx - 90, 250); x.lineTo(cx + 90, 250); x.lineTo(cx + 420, 1750); x.lineTo(cx - 420, 1750); x.closePath(); x.fill(); }
    x.restore();
    // reflets de l'auvent dans la peinture
    x.save(); x.globalCompositeOperation = 'lighter'; x.fillStyle = 'rgba(255,240,210,0.22)'; for (let k = 0; k < 3; k++) rr(560 + k * 190, 790, 120, 16, 8, 'rgba(255,240,210,0.22)'); x.restore();
    // déclic : éclat au bec ; clics en trop : éclats rouges
    const pf = (t0, col) => { const u = (t - t0) / 0.35; if (u > 0 && u < 1) anneau(NZ.x + 40, NZ.y - 30, 60 + 120 * u, 1 - u, col, 10); };
    pf(tDec, C.creme); clics.forEach(c => pf(c + 0.3, C.rouge));
    if (Pl.id === 'A1' && t > tc) { const a = sm(tc, tc + 0.3, t); anneau(220, 755, 190, a * (0.6 + 0.4 * Math.sin(t * 8)), C.rouge, 10); }
    if (Pl.id === 'A2') { const a = sm(b0('geste'), b0('geste') + 0.4, t); rr(295, 1290, 70, 120, 14, '#30353c'); anneau(330, 1140, 210, a); }
  }
  // --- intérieur : réservoir plein, goulot, tube de vapeur ; l'essence en trop remonte au lieu d'entrer
  function B(t, Pl) {
    // la voiture rouge de côté (comme au plan A) ; une fenêtre d'écorché montre le réservoir dedans
    x.fillStyle = lin(0, 0, 0, H, [[0, '#2c3a6a'], [0.08, '#b9708a'], [0.13, '#f2a46a'], [0.131, '#8d8a86'], [1, '#55524f']]); x.fillRect(-200, -200, W + 400, H + 400);
    x.fillStyle = lin(0, 200, 0, 1780, [[0, '#d8473f'], [0.3, '#b3262b'], [1, '#6d1216']]); x.beginPath(); x.moveTo(-200, 330); x.quadraticCurveTo(300, 170, 1300, 200); x.lineTo(1300, 1780); x.lineTo(-200, 1780); x.closePath(); x.fill();
    rr(-200, 250, 760, 130, 40, lin(0, 250, 0, 380, [[0, '#2a3440'], [1, '#55687c']]));
    x.fillStyle = 'rgba(255,255,255,0.3)'; x.beginPath(); x.moveTo(-200, 420); x.lineTo(1300, 380); x.lineTo(1300, 410); x.lineTo(-200, 450); x.closePath(); x.fill();
    x.fillStyle = '#111317'; x.beginPath(); x.arc(240, 1800, 280, Math.PI, 0); x.fill(); x.fillStyle = '#1b1d22'; x.beginPath(); x.arc(240, 1850, 220, 0, 7); x.fill(); x.fillStyle = '#9aa2ac'; x.beginPath(); x.arc(240, 1850, 120, 0, 7); x.fill();
    rr(860, 420, 150, 110, 24, '#2b2e33');                                   // la trappe, ouverte
    x.save(); x.beginPath(); x.roundRect(70, 470, 940, 1210, 50); x.fillStyle = lin(0, 470, 0, 1680, [[0, '#59616c'], [1, '#2e333a']]); x.fill(); x.clip(); matiere(70, 470, 940, 1210, 0.6); x.restore();
    x.save(); x.setLineDash([26, 16]); x.strokeStyle = C.orange; x.lineWidth = 9; x.beginPath(); x.roundRect(70, 470, 940, 1210, 50); x.stroke(); x.restore();
    const ve = verse(t) && Pl.id === 'B1', rel = sm(b0('relance') - 0.1, b0('relance') + 0.5, t);
    // réservoir
    const TX = 110, TY = 1080, TW = 760, TH = 520;
    x.save(); x.shadowColor = 'rgba(0,0,0,0.35)'; x.shadowBlur = 40; rr(TX, TY, TW, TH, 70, '#8b949e'); x.restore();
    x.save(); x.beginPath(); x.roundRect(TX + 16, TY + 16, TW - 32, TH - 32, 56); x.clip();
    x.fillStyle = '#3a4048'; x.fillRect(TX, TY, TW, TH);
    const lv = TY + 34;                                                     // plein à ras
    x.fillStyle = lin(0, lv, 0, TY + TH, [[0, '#ffd166'], [0.4, '#f2a93b'], [1, '#c4721a']]);
    x.beginPath(); x.moveTo(TX, TY + TH); for (let px = TX; px <= TX + TW; px += 20) x.lineTo(px, lv + 6 * Math.sin(px * 0.03 + t * 5)); x.lineTo(TX + TW, TY + TH); x.closePath(); x.fill();
    x.fillStyle = 'rgba(255,255,255,0.55)'; for (let k = 0; k < 16; k++) { const by = TY + TH - ((t * 120 + rnd(k) * 500) % (TH - 60)), bx = TX + 60 + rnd(k + 4) * (TW - 120); x.beginPath(); x.arc(bx, by, 6 + 8 * rnd(k + 2), 0, 7); x.fill(); }
    x.restore();
    texte('GAS TANK', TX + TW / 2 - 60, TY + TH - 75, 78, C.creme, 0.95); texte('FULL', TX + 120, TY + 90, 52, '#2a1a00', 0); { x.save(); x.fillStyle = 'rgba(40,20,0,0.85)'; rr(TX + 40, TY + 60, 170, 70, 18, 'rgba(40,20,0,0.85)'); x.restore(); texte('FULL', TX + 125, TY + 96, 50, C.or); }
    { x.save(); x.globalCompositeOperation = 'lighter'; x.fillStyle = rad(560, 1150, 60, 700, [[0, 'rgba(255,190,70,0.30)'], [1, 'rgba(255,190,70,0)']]); x.fillRect(0, 400, W, 1400); x.restore(); }   // l'essence luit
    // goulot : du réservoir (haut droite) jusqu'à la trappe, en haut à droite
    const g0 = [780, TY + 20], g1 = [930, 470];
    trait([g0, g1], 150, '#8b949e'); trait([g0, g1], 118, '#3a4048');
    // essence dans le goulot : déjà jusqu'en haut
    const top = 560; trait([g0, [lerp(g0[0], g1[0], (g0[1] - top) / (g0[1] - g1[1])), top]], 118, '#f2a93b');
    trait([[g0[0] - 30, g0[1]], [lerp(g0[0], g1[0], (g0[1] - top) / (g0[1] - g1[1])) - 30, top + 10]], 20, 'rgba(255,255,255,0.35)');
    // tube de vapeur, à gauche du goulot
    const v0 = [600, TY + 10], v1 = [760, 430];
    trait([v0, v1], 52, '#8b949e'); trait([v0, v1], 32, '#3a4048');
    if (Pl.id === 'B1' || Pl.id === 'B2') {
      const hv = Pl.id === 'B1' ? rel : 1, yv = lerp(v0[1], v1[1] + 30, hv);
      trait([v0, [lerp(v0[0], v1[0], (v0[1] - yv) / (v0[1] - v1[1])), yv]], 32, '#f2a93b');
      if (Pl.id === 'B1' && rel > 0.05) { for (let k = 0; k < 5; k++) { const u = (t * 1.6 + k / 5) % 1, s = u * hv; const px = lerp(v0[0], v1[0], s), py = lerp(v0[1], v1[1], s); x.save(); x.fillStyle = '#fff1c4'; x.shadowColor = C.or; x.shadowBlur = 20; x.beginPath(); x.arc(px, py, 12, 0, 7); x.fill(); x.restore(); }
        fleche(v1[0] - 120, v1[1] + 260, v1[0] - 70, v1[1] + 80, 0.9 * rel, C.orange, 20); }
    }
    // pistolet dans le goulot (bec + trou de détection au bout)
    const tip = [902, 590];
    x.save(); x.translate(tip[0], tip[1]); x.rotate(-1.85);
    rr(0, -22, 330, 44, 16, lin(0, -22, 0, 22, [[0, '#e5e8ec'], [1, '#8d959f']]));
    x.fillStyle = '#1a1d22'; x.beginPath(); x.arc(30, 0, 9, 0, 7); x.fill();   // trou de détection
    rr(330, -60, 260, 120, 30, '#1f7a40'); x.restore();
    // le jet : l'essence qui sort du bec et ne trouve plus de place (bulles qui remontent)
    if (ve) { x.save(); x.fillStyle = '#ffd166'; for (let k = 0; k < 8; k++) { const u = (t * 3 + k / 8) % 1; x.globalAlpha = 1 - u; x.beginPath(); x.arc(tip[0] - 20 + 40 * rnd(k), tip[1] + 30 + u * 90, 10, 0, 7); x.fill(); } x.restore(); }
    // compteur : il tourne (je paie) pendant que l'essence remonte
    const cp = Pl.id === 'B1' ? sm(b0('relance2') - 0.2, b0('relance2') + 0.2, t) : 0;
    if (cp > 0.01) { const c = compteur(t); x.save(); x.globalAlpha = cp; x.shadowColor = 'rgba(0,0,0,0.4)'; x.shadowBlur = 30; rr(60, 430, 420, 200, 26, '#1a2420'); x.restore();
      x.save(); x.globalAlpha = cp; x.font = '900 104px "Courier New", monospace'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = '#7dff9e'; x.shadowColor = '#3ddc84'; x.shadowBlur = 24; x.fillText(`$${Math.floor(c / 100)}.${String(Math.floor(c % 100)).padStart(2, '0')}`, 270, 532); x.restore();
      anneau(270, 530, 250, cp * (0.5 + 0.5 * Math.sin(t * 8)), C.rouge, 10); }
    // detail : le trou au bout du bec, couvert par l'essence → la pompe coupe (éclat)
    if (Pl.id === 'B2') { const tt = b0('detail') + 0.55 * (b1('detail') - b0('detail')), u = (t - tt) / 0.4;
      anneau(tip[0] + 30 * Math.cos(-1.85), tip[1] + 30 * Math.sin(-1.85), 70, sm(b0('detail'), b0('detail') + 0.3, t) * (u < 0 ? 1 : 0.5));
      if (u > 0 && u < 1) anneau(tip[0], tip[1], 80 + 200 * u, 1 - u, C.creme, 12); }
  }
  return {
    foyer: () => [NZ.x - 120, NZ.y + 20],
    lumiere: (t, Pl) => Pl.id[0] === 'B' ? [700, 900, 760] : Pl.id === 'A2' ? [380, 1120, 600] : [480, 980, 700],
    focusA: (t, Pl) => Pl.id === 'A2' ? { k: 1 + 0.6 * sm(b0('geste') + 0.2, b0('geste') + 0.9, t), cx: 380, cy: 1120 } : null,
    focusB: (t, Pl) => Pl.id === 'B2' ? { k: 1 + 0.9 * sm(b0('detail'), b0('detail') + 0.8, t), cx: 900, cy: 600 } : null,
    A, B,
    evenements: () => {
      const ev = [['station', 0], ['remplir_on', 0], ['remplir_off', tDec], ['declic', tDec]];
      clics.forEach(c => ev.push(['verse', c], ['declic', c + 0.3]));
      ev.push(['remplir_on', CUT[0]], ['bulles', CUT[0] + 0.1], ['tension_pic', b0('relance') + 0.3], ['remplir_off', CUT[1]]);
      for (let t = b0('relance2'); t < CUT[1]; t += 0.12) ev.push(['tic', t]);
      ev.push(['clac', b0('regle')], ['regard', b0('geste')], ['raccroche', b0('geste') + 0.9]);
      ev.push(['declic', b0('detail') + 0.55 * (b1('detail') - b0('detail'))], ['clac', b0('fin') + 0.65]);
      return ev;
    },
    aveugle: ["a person's hand | holding a gas pump nozzle in a red car's open fuel filler, the pump's price display beside | at a gas station",
              "a car's fuel tank | a full gas tank and its filler neck with the nozzle in it, gas going up a thin side tube | a cutaway drawing of a car's fuel tank",
              "a gas pump nozzle | hung back in its holder on the pump, circled in orange | at a gas station"],
    instants: () => [b0('croyance') + 0.5 * (b1('croyance') - b0('croyance')), b0('relance') + 0.6 * (b1('relance') - b0('relance')), Math.min(CUT[2] - 0.12, b0('geste') + 1.0)],
  };
})();

// ---------------- texte : question en tête (plan A1), sous-titres
function sousTitres(t) {
  if (window.NOTXT) return;
  const lignes = []; let cur = [];
  MOTS.forEach((w) => { cur.push(w); const fin = /[.,?!]$/.test(w[2]) || cur.length >= 4; if (fin) { lignes.push(cur); cur = []; } });
  if (cur.length) lignes.push(cur);
  const fins = lignes.map((l, k) => lignes[k + 1] ? Math.min(lignes[k + 1][0][0] - 0.12, l[l.length - 1][1] + 0.6) : l[l.length - 1][1] + 1.2);
  const k0 = lignes.findIndex((l, k) => t >= l[0][0] - 0.12 && t < fins[k]);
  if (k0 < 0) return;
  const L = lignes[k0], fin = fins[k0], lo = 1 - sm(fin - 0.16, fin, t), li = sm(L[0][0] - 0.12, L[0][0] + 0.06, t);
  const cles = (PLAN.mots_cles || []).map(s => s.toLowerCase());
  x.save(); x.font = '900 84px Inter, Arial, sans-serif'; x.textBaseline = 'middle';
  const txt = L.map(w => w[2]), esp = 22, larg = txt.map(s => x.measureText(s).width);
  let tot = larg.reduce((a, b) => a + b, 0) + esp * (txt.length - 1), sc = Math.min(1, 960 / tot);
  x.translate(W / 2, G.sousTitres ? G.sousTitres(plan(t)) : 1420); x.scale(sc, sc); let px = -tot / 2;
  L.forEach((w, k) => {
    const dit = t >= w[0] - 0.02, a = dit ? 1 : 0.35, cle = cles.includes(w[2].toLowerCase().replace(/[^a-z0-9']/g, ''));
    const pop = 1 + 0.08 * (1 - sm(w[0], w[0] + 0.12, t)) * (dit ? 1 : 0);
    x.save(); x.translate(px + larg[k] / 2, 0); x.scale(pop, pop); x.globalAlpha = a * lo * li; x.textAlign = 'center';
    x.lineWidth = 14; x.strokeStyle = 'rgba(5,8,12,0.9)'; x.lineJoin = 'round'; x.strokeText(txt[k], 0, 0);
    x.fillStyle = cle && dit ? C.orange : C.creme; x.fillText(txt[k], 0, 0); x.restore();
    px += larg[k] + esp;
  });
  x.restore();
}
function question(t) {
  const q = PLAN.question; if (!q || t >= CUT[0]) return;
  const a = 1 - sm(CUT[0] - 0.25, CUT[0], t);
  x.save(); x.globalAlpha = a; x.font = '900 76px Inter, Arial, sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle';
  const w = x.measureText(q).width + 90, sc = Math.min(1, 1000 / w);
  x.translate(540, 300); x.scale(sc, sc);
  x.fillStyle = 'rgba(10,14,20,0.9)'; x.beginPath(); x.roundRect(-w / 2, -66, w, 132, 26); x.fill();
  x.strokeStyle = C.orange; x.lineWidth = 8; x.stroke();
  x.fillStyle = C.creme; x.fillText(q, 0, 4); x.restore();
}
const DEBUTS = (() => { const out = []; let cur = [];
  MOTS.forEach((w) => { cur.push(w); if (/[.,?!]$/.test(w[2]) || cur.length >= 4) { out.push(cur[0][0]); cur = []; } });
  if (cur.length) out.push(cur[0][0]); return out.filter(v => v > 0.3); })();
function poussee(t) { let d = 99; for (const v of DEBUTS) if (v <= t) d = t - v; return d < 1.2 ? 0.07 * Math.exp(-d / 0.3) : 0; }

// ---------------- boucle
const G = GESTES[PLAN.menace];
if (!G) throw new Error('geste inconnu : ' + PLAN.menace);
window.DUR = END;
window.draw = function (t) {
  const Pl = plan(t), e = t - Pl.t0;
  x.setTransform(1, 0, 0, 1, 0, 0); x.fillStyle = '#000'; x.fillRect(0, 0, W, H);
  let k = (1 + poussee(t)) * (1 + 0.025 * Math.sin(t * 0.7)), cx = 540, cy = 900;
  if (Pl.k > 0) k *= 1 + 0.12 * Math.exp(-e / 0.22);                          // chaque coupe entre en poussée
  if (Pl.k === 0) { const o = 1 - sm(0, 1.8, t), [fx, fy] = G.foyer(t); k *= 1 + 0.9 * o; cx = lerp(cx, fx, o); cy = lerp(cy, fy, o); }   // image 0 : le geste plein cadre, puis recul
  const f = Pl.id[0] === 'B' && G.focusB ? G.focusB(t, Pl) : Pl.id[0] === 'A' && G.focusA ? G.focusA(t, Pl) : null; if (f) { k *= f.k; cx = lerp(cx, f.cx, sm(1, 1.4, f.k)); cy = lerp(cy, f.cy, sm(1, 1.4, f.k)); }
  cx += 6 * Math.sin(t * 0.9); cy += 5 * Math.sin(t * 1.3);
  x.save(); x.translate(cx, cy); x.scale(k, k); x.translate(-cx, -cy);
  if (Pl.id[0] === 'A') G.A(t, Pl); else G.B(t, Pl);
  x.restore();
  if (G.lumiere) { const [lx, ly, lr] = G.lumiere(t, Pl); x.fillStyle = rad(lx, ly, lr * 0.35, lr * 1.6, [[0, 'rgba(8,10,16,0)'], [1, 'rgba(8,10,16,0.55)']]); x.fillRect(0, 0, W, H); }
  ambiance(t);
  question(t); sousTitres(t);
  const fo = sm(END - 0.25, END, t); if (fo > 0) { x.fillStyle = `rgba(0,0,0,${fo})`; x.fillRect(0, 0, W, H); }
};
window.timeline = () => ({ dur: END, menace: PLAN.menace, aveugle: window.AVEUGLE(),
  events: G.evenements().concat(CUT.map(c => ['coupe', c])).map(([name, t]) => ({ name, t: +t.toFixed(3) })).sort((a, b) => a.t - b.t).concat([{ name: 'end', t: END }]) });
window.AVEUGLE = () => ({ instants: G.instants().map(v => +v.toFixed(2)), attendu: G.aveugle });
})();
