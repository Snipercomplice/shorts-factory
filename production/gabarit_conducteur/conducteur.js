// Gabarit « vue conducteur » (usine à Reels, 3/12/2026) : moteur Canvas commun à tous les films du gabarit.
// Deux plans : la place du conducteur (le regard est la caméra), puis un gros plan plein cadre de l'objet du geste
// pendant la règle et le geste (grosPlan, ajouté le 3/12 au soir). Base : le Reel des phares (en_ep111_glare,
// essais/phares_en_face/film.html), enrichi (arbres, glissière, panneaux, météo, tableau de bord détaillé) pour
// tenir la barre câbles-pince sur le décor.
//
// Usage (film.html écrit par tools/usine.py) :
//   <canvas id="c" width="1080" height="1920"></canvas>
//   <script src="voix.js"></script>       // const VOIX = {dur, mots: [[t0, t1, mot], ...]}
//   <script src="plan.js"></script>       // const PLAN = {menace, beats: {cle: [t0, t1]}, mots_cles: [...], vitesse_mph}
//   <script src="../../../production/gabarit_conducteur/conducteur.js"></script>
// Rendu : node tools/rendu_html.mjs film.html muet.mp4 ; window.NOTXT = 1 : sans sous-titres (planches, test aveugle).
//
// Le script suit toujours les mêmes temps (clés de PLAN.beats, une par phrase) :
//   ouverture  la menace est là dès l'image 0          croyance   le mauvais réflexe, en « je »
//   contre_pied ce qu'il produit (avant 5-6 s)          relance    on aggrave (40-55 % de la durée)
//   relance2   la conséquence de la relance             regle      ce qu'il ne faut pas faire
//   geste      le bon geste, montré                     detail     le détail du geste
//   fin        la phrase de certitude ; la menace passe
// Chaque menace (MENACES ci-dessous) traduit ces temps en état (etat), en dessin (monde, voile, tableau) et en
// événements sonores (evenements, lus par tools/son_conducteur.py). Ajouter une menace = ajouter une entrée ici,
// sa ligne dans production/gabarit_conducteur/menaces.json (consignes d'écriture) et sa partition dans son_conducteur.py.
(function () {
const W = 1080, H = 1920, x = document.getElementById('c').getContext('2d');
const C = { nuit: '#0E1621', orange: '#FF6B1A', creme: '#F4F1EA', bleu: '#2f7bff', vert: '#3ddc84', rouge: '#ff2a2a' };
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const sm = (a, b, t) => { const u = cl((t - a) / (b - a || 1e-6)); return u * u * (3 - 2 * u); };
const lerp = (a, b, u) => a + (b - a) * u;
const rnd = i => { const s = Math.sin(i * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
const mix = (c1, c2, u) => `rgb(${c1.map((v, i) => Math.round(lerp(v, c2[i], u))).join(',')})`;
const MOTS = VOIX.mots, B = PLAN.beats, END = VOIX.dur;
const b0 = k => (B[k] || B.fin)[0], b1 = k => (B[k] || B.fin)[1];
const F = 900, EYE = 1.2, HZ0 = 600, DY = 170, NC = PLAN.compte_secondes || 4;

// ---------------- décors : ciel, sol, couleurs selon l'heure
const DECORS = {
  nuit: { ciel: ['#0d1a33', '#2c4066'], sol: '#121a26', route: '#262d38', bas: '#1a202a', arbre: [16, 24, 40], etoiles: 1, phares: 1, lumCockpit: 0.3 },
  crepuscule: { ciel: ['#5a6a8c', '#b4bfd4'], sol: '#424a56', route: '#58606c', bas: '#474d57', arbre: [52, 64, 82], etoiles: 0, phares: 0.6, lumCockpit: 0.25 },
  jour: { ciel: ['#3f7cc4', '#b9d4ee'], sol: '#4a5a3c', route: '#4b5058', bas: '#5a5d55', arbre: [34, 46, 40], etoiles: 0, phares: 0, lumCockpit: 0.7 },
};

// ---------------- géométrie
const P = (R, X, Y, Z) => { const px = R.vx + X * F / Z, py = R.hz + (EYE - Y) * F / Z; return [px + (py - R.hz) * R.roll, py]; };
function quad(a, b, c, d, fill) { x.fillStyle = fill; x.beginPath(); x.moveTo(...a); x.lineTo(...b); x.lineTo(...c); x.lineTo(...d); x.closePath(); x.fill(); }
function bande(R, X0, X1, z0, z1, fill) { quad(P(R, X0, 0, z0), P(R, X1, 0, z0), P(R, X1, 0, z1), P(R, X0, 0, z1), fill); }
function boite(R, X, Y0, Y1, Z, w) { const [a, yb] = P(R, X - w / 2, Y0, Z), [b] = P(R, X + w / 2, Y0, Z), [, yt] = P(R, X, Y1, Z); return { x: a, y: yt, w: b - a, h: yb - yt }; }

// ---------------- MENACES
// Chaque etat(t, s) reçoit l'état commun s (déjà rempli des valeurs par défaut) et le complète.
const MENACES = {};

// 1. Phares d'en face qui aveuglent (repris du Reel des phares, 3/12)
MENACES.phares_en_face = {
  heure: 'nuit', meteo: 'clair',
  etat(t, s) {
    const T = { croy: b0('croyance'), croy1: b1('croyance'), rel1: b1('relance'), rel2: b0('relance2'), reg1: b1('regle'), geste: b0('geste'), geste1: b1('geste'), det: b0('detail') };
    T.pass = b0('fin') + 0.45 * (b1('fin') - b0('fin'));
    s.T = T;
    s.stare = sm(T.croy - 0.1, T.croy1, t) * (1 - sm(b0('regle') + 0.1, T.reg1 + 0.35, t));
    s.look = sm(T.geste - 0.1, T.geste + 0.8, t);
    s.ox = 1.35 * sm(T.croy1 - 0.2, T.rel2, t) * (1 - sm(T.geste, T.det + 0.2, t));
    s.hb = sm(T.rel1 - 0.05, T.rel1 + 0.03, t) * (1 - sm(T.reg1, T.reg1 + 0.08, t));
    s.his = 1.15 * sm(T.rel2 - 0.2, T.rel2 + 0.9, t) * (1 - sm(T.reg1 + 0.3, T.geste + 1.0, t));
    const u = cl(t / T.pass);
    s.zo = t < T.pass ? 2.2 + 110 * Math.pow(1 - u, 1.3) : 2.2 - (t - T.pass) * 30;
    s.xo = -3.6 + s.ox + s.his + 0.18 * Math.sin(t * 7.3) * sm(T.rel2, T.rel2 + 0.4, t) * (1 - sm(b0('regle'), T.geste, t));
    s.I = t < T.pass ? 0.22 + 0.78 * Math.pow(cl(1 - s.zo / 260), 1.6) : 0;
    s.veil = s.I * (0.22 + 0.78 * s.stare) * (1 - 0.55 * s.look);
    s.after = sm(T.pass - 0.05, T.pass + 0.5, t);
    s.lum = s.I * (0.4 + 0.6 * s.stare) * (1 - s.after);
    s.sway = 0.03 * sm(T.croy1, T.rel2, t) * (1 - sm(T.geste, T.geste1, t)) - 0.035 * s.look * (1 - sm(T.det, T.det + 0.8, t)) + 0.02 * Math.sin(t * 6.5) * sm(T.rel2, T.rel2 + 0.3, t) * (1 - sm(b0('regle'), T.geste, t));
    s.flou = s.look;                       // vu du coin de l'œil
    s.cast = { rgb: '225,235,255', a: 0.5 * s.veil };
    s.cible = (R) => { const z = Math.max(s.zo, 2.2); return P({ ...R, vx: 540, hz: HZ0, roll: 0 }, s.xo, 0.7, z); };
    s.ligne = s.look; s.ligneDebut = T.geste;
    s.pass = T.pass;
  },
  monde(R, s, t) {
    if (s.zo < 0.6) return;
    const z = Math.max(s.zo, 1.0), X = s.xo, bx = boite(R, X, 0.25, 1.45, z, 1.9);
    x.fillStyle = `rgba(20,24,32,${cl(1.6 - z / 60)})`; x.beginPath(); x.roundRect(bx.x, bx.y, bx.w, bx.h, bx.w * 0.12); x.fill();
    for (const sx of [-0.68, 0.68]) { const [hx, hy] = P(R, X + sx, 0.7, z), r = Math.max(2.5, 0.14 * F / z); x.fillStyle = '#fff'; x.beginPath(); x.ellipse(hx, hy, r * 1.3, r * 0.8, 0, 0, 7); x.fill(); }
  },
  voile(R, s, t) {
    if (s.I > 0.001) eblouir(R, s, t, s.xo, 0.7, Math.max(s.zo, 1.0), 0.68, [230, 240, 255]);
    const p = sm(s.pass - 0.25, s.pass, t) * (1 - sm(s.pass, s.pass + 0.35, t));
    if (p > 0) { x.save(); x.globalCompositeOperation = 'lighter'; const g = x.createLinearGradient(0, 0, 700, 0); g.addColorStop(0, `rgba(230,238,255,${0.7 * p})`); g.addColorStop(1, 'rgba(230,238,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 700, 1200); x.restore(); }
  },
  evenements: (s) => [['tension_pic', b0('contre_pied') + 0.5], ['clac', b1('relance') - 0.05], ['klaxon', b0('relance2') + 0.45], ['clac', b1('regle')], ['regard', b0('geste') + 0.45], ['passage', s.T ? b0('fin') + 0.45 * (b1('fin') - b0('fin')) : b0('fin')]],
  aveugle: ["a driver at night | blinding oncoming headlights on a dark two-lane road | inside a car, driver's seat, at night",
            "a driver at night | the oncoming headlights glare so bright the road disappears in white | inside a car at night",
            "a driver at night | close-up of the white line on the right edge of the lane, an orange arrow follows it; the oncoming headlights are blurred in the corner | on the road at night"],
  instants: (s) => [0.5, b0('contre_pied') + 0.6, b0('geste') + 0.6 * (b1('geste') - b0('geste'))],
};

// 2. Brouillard : les pleins phares font un mur blanc
MENACES.brouillard = {
  heure: 'nuit', meteo: 'brouillard',
  etat(t, s) {
    const T = { croy1: b1('croyance'), cp: b0('contre_pied'), rel: b0('relance'), rel2: b0('relance2'), reg1: b1('regle'), geste: b0('geste'), det: b0('detail'), fin: b0('fin') };
    s.T = T;
    s.hb = sm(T.croy1 - 0.25, T.croy1 - 0.17, t) * (1 - sm(T.reg1 - 0.1, T.reg1 - 0.02, t));
    s.fog = 0.8 + 0.08 * Math.sin(t * 0.7);
    s.mur = sm(T.croy1 - 0.2, T.cp + 0.6, t) * (1 - sm(T.reg1 - 0.15, T.reg1 + 0.6, t));    // le mur blanc des pleins phares (il retombe en 0,75 s)
    s.look = sm(T.geste - 0.1, T.geste + 0.8, t);
    s.V = lerp(26, 17, sm(T.det - 0.2, T.det + 1.2, t));                                   // je ralentis (détail du geste)
    s.vitesse = lerp(PLAN.vitesse_mph || 55, (PLAN.vitesse_mph || 55) - 20, sm(T.det - 0.2, T.det + 1.2, t));
    // feux arrière d'un camion qui surgissent du blanc (relance), puis restent loin devant une fois en croisement
    const zt = t < T.rel ? 45 : lerp(45, 12, sm(T.rel, T.rel2 + 0.6, t)) + lerp(0, 22, sm(T.reg1, T.fin, t));
    s.zt = zt; s.camion = sm(T.rel - 0.3, T.rel + 0.4, t);
    s.ox = -0.5 * sm(T.cp, T.rel, t) * (1 - sm(T.geste, T.geste + 1, t));
    s.sway = 0.025 * Math.sin(t * 5.1) * sm(T.rel2, T.rel2 + 0.3, t) * (1 - sm(T.reg1, T.geste, t)) - 0.03 * s.look * (1 - sm(T.det, T.det + 0.8, t));
    s.lum = 0.15 + 0.6 * s.mur;
    s.cast = { rgb: '235,238,245', a: 0.45 * s.mur };
    s.anneauTemoin = s.look * (1 - sm(T.fin, T.fin + 0.8, t));                                // le geste : feux de croisement (témoin vert cerclé)
    s.loupe = { a: sm(b0('croyance') + 0.1, b0('croyance') + 0.5, t) * (1 - sm(T.rel - 0.3, T.rel, t)) + sm(b0('regle') - 0.3, b0('regle') + 0.2, t) * (1 - sm(T.fin + 0.4, T.fin + 1.0, t)), type: 'manette', u: s.hb };   // ma main pousse la manette : ce sont MES pleins phares
    s.cible = (R) => P({ ...R, vx: 540, hz: HZ0, roll: 0 }, 0, 1.0, 30);
  },
  monde(R, s, t) {
    if (s.camion < 0.01) return;
    const z = s.zt, bx = boite(R, 0.1 + s.ox * 0, 0.4, 3.6, z, 2.5);
    x.save(); x.globalAlpha = s.camion * cl(1.4 - z / 70);
    x.fillStyle = '#1a1e25'; x.fillRect(bx.x, bx.y, bx.w, bx.h);
    x.strokeStyle = 'rgba(120,130,145,0.35)'; x.lineWidth = Math.max(1, bx.w * 0.01); for (let k = 1; k < 6; k++) { x.beginPath(); x.moveTo(bx.x + bx.w * k / 6, bx.y); x.lineTo(bx.x + bx.w * k / 6, bx.y + bx.h); x.stroke(); }
    x.fillStyle = '#0a0c10'; x.fillRect(bx.x - bx.w * 0.02, bx.y + bx.h * 0.88, bx.w * 1.04, bx.h * 0.08);
    x.restore();
  },
  voile(R, s, t) {
    // brouillard : voile laiteux qui épaissit vers l'horizon ; les pleins phares le rallument en mur blanc
    const [cx, cy] = [R.vx, R.hz + 120];
    x.save();
    // épaisseur : opaque à l'horizon, encore dense à 25 m, presque transparent à 6 m (on ne voit qu'à quelques poteaux)
    const [, y25] = P(R, 0, 0, 25), [, y6] = P(R, 0, 0, 6);
    let g = x.createLinearGradient(0, R.hz - 420, 0, y6);
    const fz = cl(s.fog * 1.25), u25 = cl((y25 - (R.hz - 420)) / (y6 - (R.hz - 420))), uh = cl(420 / (y6 - (R.hz - 420)));
    g.addColorStop(0, `rgba(105,113,126,${0.55 * fz})`); g.addColorStop(uh, `rgba(132,140,152,${0.97 * fz})`); g.addColorStop(Math.max(uh + 0.01, u25), `rgba(118,126,138,${0.7 * fz})`); g.addColorStop(1, `rgba(90,98,110,${0.08 * fz})`);
    x.fillStyle = g; x.fillRect(-300, -300, W + 600, y6 + 300);
    // nappes qui dérivent
    x.fillStyle = `rgba(160,166,176,${0.10 * fz})`; for (let k = 0; k < 7; k++) { x.beginPath(); x.ellipse(((rnd(k) * 1600 + t * (30 + 20 * rnd(k + 3))) % 1600) - 260, R.hz - 60 + rnd(k + 5) * 260, 300 + 200 * rnd(k + 1), 50 + 40 * rnd(k + 2), 0, 0, 7); x.fill(); }
    x.globalCompositeOperation = 'lighter';
    const L = 0.08 + 0.12 * (1 - s.hb);
    g = x.createRadialGradient(cx, cy + 200, 30, cx, cy + 200, 520); g.addColorStop(0, `rgba(255,240,215,${L})`); g.addColorStop(1, 'rgba(255,240,215,0)');
    x.fillStyle = g; x.fillRect(-300, -300, W + 600, 1500);
    // cônes des feux de croisement dans le brouillard (toujours là)
    x.fillStyle = `rgba(255,244,220,${0.07 * (1 - s.mur)})`;
    for (const sx of [-1, 1]) { x.beginPath(); x.moveTo(540 + sx * 330, 1250); x.lineTo(cx + sx * 30, cy + 90); x.lineTo(cx + sx * 260, cy + 160); x.closePath(); x.fill(); }
    if (s.mur > 0.01) {
      g = x.createRadialGradient(cx, cy, 40, cx, cy, 1100); g.addColorStop(0, `rgba(250,248,240,${0.9 * s.mur})`); g.addColorStop(0.5, `rgba(225,228,232,${0.75 * s.mur})`); g.addColorStop(1, `rgba(190,196,205,${0.35 * s.mur})`);
      x.fillStyle = g; x.fillRect(-300, -300, W + 600, 1500);
      // faisceaux visibles dans le brouillard
      x.fillStyle = `rgba(255,250,235,${0.18 * s.mur})`;
      for (const sx of [-1, 1]) { x.beginPath(); x.moveTo(540 + sx * 300, 1250); x.lineTo(cx + sx * 40, cy - 30); x.lineTo(cx + sx * 160, cy + 40); x.closePath(); x.fill(); }
      // la lumière renvoyée tourbillonne : nappes plus claires qui bougent
      for (let k = 0; k < 14; k++) { const bx = cx + Math.sin(t * 0.9 + k * 2.1) * 380 * rnd(k), by = cy - 200 + rnd(k + 4) * 600 + Math.cos(t * 0.7 + k) * 40, rr = 120 + 160 * rnd(k + 8);
        const gg = x.createRadialGradient(bx, by, 0, bx, by, rr); gg.addColorStop(0, `rgba(255,255,252,${0.22 * s.mur})`); gg.addColorStop(1, 'rgba(255,255,252,0)'); x.fillStyle = gg; x.fillRect(bx - rr, by - rr, 2 * rr, 2 * rr); }
    }
    x.restore();
    // ses feux arrière percent le blanc (dessinés après le brouillard)
    if (s.camion > 0.01) for (const sx of [-1.05, 1.05]) { const [hx, hy] = P(R, 0.1 + sx, 0.75, s.zt), r = Math.max(4, 0.16 * F / s.zt), k = s.camion, rr = r * (6 + 4 * s.fog);
      const gg = x.createRadialGradient(hx, hy, 0, hx, hy, rr); gg.addColorStop(0, `rgba(230,30,20,${0.85 * k})`); gg.addColorStop(0.3, `rgba(220,30,20,${0.35 * k})`); gg.addColorStop(1, 'rgba(220,30,20,0)');
      x.fillStyle = gg; x.beginPath(); x.arc(hx, hy, rr, 0, 7); x.fill(); x.fillStyle = `rgba(255,70,50,${k})`; x.fillRect(hx - r, hy - r * 0.6, 2 * r, 1.2 * r); }
  },
  evenements: (s) => [['clac', b1('croyance') - 0.21], ['tension_pic', b0('contre_pied') + 0.5], ['camion', b0('relance') + 0.2], ['klaxon', b0('relance2') + 0.3], ['clac', b1('regle') - 0.06], ['regard', b0('geste') + 0.45]],
  aveugle: ["a driver at night | driving into thick fog on a dark road | inside a car, driver's seat, at night",
            "a driver at night | high beams on in the fog: a bright white glare fills the windshield and the road disappears | inside a car in fog",
            "a driver at night | close-up of a hand pulling the headlight stalk, a big green low-beam symbol lit on the dashboard | inside a car in fog"],
  instants: (s) => [0.5, b0('contre_pied') + 0.6, b0('geste') + 0.6 * (b1('geste') - b0('geste'))],
};

// 3. Pluie et aquaplaning : freiner ou braquer aggrave la glisse
MENACES.aquaplaning = {
  heure: 'crepuscule', meteo: 'pluie',
  etat(t, s) {
    const T = { croy: b0('croyance'), cp: b0('contre_pied'), rel: b0('relance'), rel2: b0('relance2'), reg: b0('regle'), geste: b0('geste'), geste1: b1('geste'), det: b0('detail'), fin: b0('fin') };
    s.T = T;
    s.pluie = 1;
    s.eau = cl(1 - (t < T.fin ? 0 : (t - T.fin) / 2.5));                                    // la nappe devant
    s.zEau = lerp(60, 4, sm(0, T.cp, t));                                                   // elle arrive sous les roues
    s.frein = sm(T.croy + 0.4, T.croy + 0.6, t) * (1 - sm(T.reg, T.reg + 0.2, t));         // je freine (mauvais réflexe)
    s.braque = sm(T.rel + 0.3, T.rel + 0.6, t) * (1 - sm(T.reg, T.geste, t));             // je donne un coup de volant
    const glisse = sm(T.cp - 0.2, T.cp + 0.6, t) * (1 - sm(T.geste, T.geste1 + 0.8, t));
    s.yaw = glisse * (0.07 * Math.sin(t * 1.7) + 0.13) + s.braque * 0.16 * Math.sin((t - T.rel) * 2.3 + 0.3) * (1 - sm(T.reg, T.geste + 0.5, t));
    s.roll = -0.9 * s.yaw;
    s.ox = 0.9 * s.braque * Math.sin((t - T.rel) * 1.6) * (1 - sm(T.geste, T.geste1, t));
    s.sway = s.braque * 0.35 * Math.sin((t - T.rel) * 2.3) * (1 - sm(T.reg, T.geste, t)) + glisse * (0.22 + 0.04 * Math.sin(t * 9)) * (1 - s.braque);   // je contre-braque, en vain
    s.tenu = sm(T.geste, T.geste + 0.4, t);                                                  // mains fermes, volant droit
    s.look = s.tenu;
    s.V = 27 - 3 * s.tenu;
    s.vitesse = lerp(PLAN.vitesse_mph || 60, (PLAN.vitesse_mph || 60) - 12, sm(T.geste, T.det + 1.5, t)) + 4 * glisse;
    s.pied = sm(T.geste - 0.1, T.geste + 0.3, t);
    s.loupe = { a: sm(T.croy - 0.1, T.croy + 0.3, t) * (1 - sm(T.cp + 0.4, T.cp + 0.8, t)) + sm(T.reg - 0.2, T.reg + 0.2, t) * (1 - sm(T.fin + 0.4, T.fin + 1.0, t)), type: 'pedales', frein: s.frein, pied: s.pied };
    s.abs = s.frein * (Math.sin(t * 40) > 0 ? 1 : 0.3);
    s.bascule = 1.25 * s.yaw;                                                                        // la route tourne dans le pare-brise : on glisse
    s.zoom = { k: 1 + 0.12 * glisse, cx: 540, cy: 760 };
    s.cast = { rgb: '150,175,215', a: 0.18 };
    s.lum = 0.15;
    s.cible = (R) => P({ ...R, vx: 540, hz: HZ0, roll: 0 }, 0, 0, 15);
  },
  monde(R, s, t) {
    if (s.eau < 0.01) return;
    // la nappe d'eau : reflet du ciel sur la chaussée, de zEau à zEau + 35 m
    const z0 = Math.max(1.6, s.zEau), z1 = z0 + 35;
    x.save(); x.globalAlpha = s.eau;
    const [, ya] = P(R, 0, 0, z1), [, yb] = P(R, 0, 0, z0);
    const g = x.createLinearGradient(0, ya, 0, yb); g.addColorStop(0, 'rgba(120,140,170,0.55)'); g.addColorStop(1, 'rgba(70,85,110,0.35)');
    bande(R, -2.2 + s.ox, 2.2 + s.ox, z0, z1, g);
    x.strokeStyle = 'rgba(200,215,235,0.35)'; x.lineWidth = 2;
    for (let k = 0; k < 26; k++) { const z = z0 + rnd(k) * 35, X = -2 + rnd(k + 9) * 4 + s.ox, [px, py] = P(R, X, 0, z), w = 30 * F / z / 30; x.beginPath(); x.ellipse(px, py, w * (1 + 0.4 * Math.sin(t * 6 + k)), w * 0.18, 0, 0, 7); x.stroke(); }
    x.restore();
  },
  voile(R, s, t) {
    // gerbe d'eau soulevée par mes roues quand je glisse
    const g = sm(s.T.cp - 0.2, s.T.cp + 0.4, t) * (1 - sm(s.T.geste, s.T.det, t));
    if (g < 0.01) return;
    x.save(); x.globalAlpha = 0.7 * g; x.fillStyle = '#d5deea';
    for (let k = 0; k < 120; k++) { const u = (t * 2.2 + rnd(k)) % 1, sx = rnd(k + 3) > 0.5 ? 1 : -1; x.beginPath(); x.arc(540 + sx * (300 + 420 * u + 60 * rnd(k + 9)), 1150 - 520 * u * (1 - u) * 2, 5 + 16 * (1 - u), 0, 7); x.fill(); }
    const gg = x.createLinearGradient(0, 900, 0, 1200); gg.addColorStop(0, 'rgba(210,222,236,0)'); gg.addColorStop(1, `rgba(210,222,236,${0.45 * g})`); x.globalAlpha = 1; x.fillStyle = gg; x.fillRect(0, 900, W, 300);
    x.restore();
  },
  evenements: (s) => [['eclaboussure', b0('contre_pied') - 0.1], ['tension_pic', b0('contre_pied') + 0.5], ['abs', b0('croyance') + 0.45], ['klaxon', b0('relance2') + 0.2], ['regard', b0('geste') + 0.3]],
  aveugle: ["a driver | driving in heavy rain with water covering the road ahead | inside a car, driver's seat, rainy evening",
            "a driver | the car skids sideways on the flooded road: the view is tilted, the steering wheel is turned and water sprays up | inside a car in heavy rain",
            "a driver | close-up of the pedals: the foot is off the brake and eases off the gas, the speedometer needle goes down slowly | inside a car"],
  instants: (s) => [0.5, b0('contre_pied') + 0.8, b0('geste') + 0.6 * (b1('geste') - b0('geste'))],
};

// 4. La voiture de devant pile : la distance qui sauve, comptée en secondes
MENACES.freinage_devant = {
  heure: 'jour', meteo: 'clair',
  etat(t, s) {
    const T = { cp: b0('contre_pied'), rel: b0('relance'), rel2: b0('relance2'), reg: b0('regle'), geste: b0('geste'), geste1: b1('geste'), det: b0('detail'), det1: b1('detail'), fin: b0('fin') };
    s.T = T;
    s.stop = (sm(0.05, 0.25, t) * (1 - sm(T.reg, T.reg + 0.3, t))) + sm(T.fin, T.fin + 0.2, t);                // ses feux stop (il pile jusqu'à la règle)
    // distance à la voiture de devant (m) : trop près, elle pile, ça se resserre ; au geste, on recule (3 s)
    const proche = 7 - 4.2 * sm(0.2, T.cp + 0.4, t) + 1.6 * sm(T.cp + 0.4, T.rel, t);
    const loin = 24;
    s.zd = lerp(proche, loin, sm(T.geste - 0.5, T.geste + 0.6, t));
    s.zd -= 1.9 * sm(T.rel2 - 0.2, T.rel2 + 0.4, t) * (1 - sm(T.reg, T.geste, t));                                // la relance : encore plus près
    s.nez = 0.6 * sm(0.3, 0.7, t) * (1 - sm(T.cp + 0.6, T.rel, t)) + 0.4 * sm(T.rel2, T.rel2 + 0.3, t) * (1 - sm(T.reg, T.reg + 0.5, t)); // la caisse plonge
    s.V = 30 - 8 * s.nez;
    s.vitesse = (PLAN.vitesse_mph || 65) - 18 * s.nez;
    // le geste : un repère (poteau) passe à sa hauteur, je compte jusqu'à trois avant d'y arriver
    s.compte = sm(T.geste, T.geste + 0.2, t) * (1 - sm(T.det1 + 0.6, T.det1 + 1.0, t));
    s.tc0 = T.geste + 0.15; s.tc = Math.max(0.5, (T.det1 - T.geste) / NC);
    s.sway = 0.012 * Math.sin(t * 0.9) + 0.03 * Math.sin(t * 8) * s.nez;
    s.lum = 0.0;
    s.look = 0;
    const pres = cl((9 - s.zd) / 6.5);                                                                     // 0 à 9 m, 1 à 2,5 m
    s.zoom = { k: 1 + 0.32 * pres * (1 - sm(T.geste - 0.5, T.geste + 0.3, t)), cx: 540, cy: 700 };           // la caméra pousse vers son pare-chocs
    s.cast = { rgb: '255,60,40', a: 0.42 * pres * cl(s.stop) };                                             // ses feux stop rougissent l'habitacle
    s.cible = (R) => P({ ...R, vx: 540, hz: HZ0, roll: 0 }, 0, 0.9, Math.max(3, s.zd));
  },
  monde(R, s, t) {
    // voiture de devant, vue de derrière
    const z = Math.max(2.2, s.zd), X = 0.05, b = boite(R, X, 0.15, 1.45, z, 1.85), lum = s.stop;
    x.save();
    x.fillStyle = 'rgba(0,0,0,0.35)'; x.beginPath(); x.ellipse(b.x + b.w / 2, b.y + b.h, b.w * 0.6, b.h * 0.08, 0, 0, 7); x.fill();
    let g = x.createLinearGradient(0, b.y, 0, b.y + b.h); g.addColorStop(0, '#5d6878'); g.addColorStop(0.45, '#3b4452'); g.addColorStop(1, '#1d222a');
    x.fillStyle = g; x.beginPath(); x.roundRect(b.x, b.y + b.h * 0.32, b.w, b.h * 0.6, b.w * 0.06); x.fill();
    x.fillStyle = '#2a313c'; x.beginPath(); x.moveTo(b.x + b.w * 0.14, b.y + b.h * 0.34); x.lineTo(b.x + b.w * 0.24, b.y); x.lineTo(b.x + b.w * 0.76, b.y); x.lineTo(b.x + b.w * 0.86, b.y + b.h * 0.34); x.fill();
    g = x.createLinearGradient(0, b.y, 0, b.y + b.h * 0.3); g.addColorStop(0, '#8ea2bb'); g.addColorStop(1, '#3c4a5c');
    x.fillStyle = g; x.beginPath(); x.moveTo(b.x + b.w * 0.2, b.y + b.h * 0.3); x.lineTo(b.x + b.w * 0.27, b.y + b.h * 0.05); x.lineTo(b.x + b.w * 0.73, b.y + b.h * 0.05); x.lineTo(b.x + b.w * 0.8, b.y + b.h * 0.3); x.fill();
    x.fillStyle = '#e8e4d8'; x.fillRect(b.x + b.w * 0.39, b.y + b.h * 0.62, b.w * 0.22, b.h * 0.1);
    x.fillStyle = '#14181e'; x.fillRect(b.x, b.y + b.h * 0.82, b.w, b.h * 0.1);
    for (const sx of [0.09, 0.91]) { const hx = b.x + b.w * sx, hy = b.y + b.h * 0.45, r = b.w * 0.08; x.fillStyle = lum > 0.5 ? '#ff3b2f' : '#7a1d1a'; x.beginPath(); x.roundRect(hx - r, hy - r * 0.55, 2 * r, 1.1 * r, r * 0.3); x.fill(); if (lum > 0.01) halo(hx, hy, r * 6, [255, 40, 30], 0.8 * lum); }
    if (lum > 0.01) { const hx = b.x + b.w / 2, hy = b.y + b.h * 0.03; x.fillStyle = '#ff3b2f'; x.fillRect(hx - b.w * 0.12, hy, b.w * 0.24, b.h * 0.035); halo(hx, hy, b.w * 0.4, [255, 40, 30], 0.5 * lum); }
    x.restore();
  },
  voile(R, s, t) {
    if (s.compte < 0.01) return;
    // repère : le poteau qu'elle vient de passer (orange), et les trois secondes comptées
    const n = Math.floor(cl((t - s.tc0) / s.tc, 0, NC - 0.001)) + 1, u = ((t - s.tc0) / s.tc) % 1;
    const zp = lerp(s.zd, 2.6, cl((t - s.tc0) / (NC * s.tc))), [px, py] = P(R, 2.6, 0, zp), [, pt] = P(R, 2.6, 2.4, zp);
    x.save(); x.globalAlpha = s.compte; x.lineCap = 'round';
    x.strokeStyle = C.orange; x.shadowColor = C.orange; x.shadowBlur = 24; x.lineWidth = Math.max(9, 0.22 * F / zp); x.beginPath(); x.moveTo(px, py); x.lineTo(px, pt); x.stroke();
    x.shadowBlur = 0;
    for (let k = 0; k < NC; k++) { const on = k < n, cx = 540 + (k - (NC - 1) / 2) * 140, cy = 360, r = 42 * (on && k === n - 1 ? 1 + 0.15 * (1 - u) : 1);
      x.lineWidth = 7; x.strokeStyle = on ? C.orange : 'rgba(244,241,234,0.45)'; x.fillStyle = on ? 'rgba(255,107,26,0.25)' : 'rgba(0,0,0,0.25)'; x.beginPath(); x.arc(cx, cy, r, 0, 7); x.fill(); x.stroke();
      texte(String(k + 1), cx, cy + 2, 54, on ? C.creme : 'rgba(244,241,234,0.5)'); }
    x.restore();
  },
  evenements: (s) => [['stop_pic', 0.25], ['tension_pic', b0('contre_pied') + 0.5], ['klaxon', b0('relance2') + 0.25]].concat([...Array(NC).keys()].map(k => ['tic', b0('geste') + 0.15 + k * Math.max(0.5, (b1('detail') - b0('geste')) / NC)])),
  aveugle: ["a driver | the car right in front has its brake lights on, very close, on a road in daylight | inside a car, driver's seat, daytime",
            "a driver | the car in front is braking hard (red brake lights) and is very close, almost touching | inside a car, daytime road",
            "a driver | close-up of a roadside pole as the car ahead passes it; numbered circles count the seconds | on the road in daylight"],
  instants: (s) => [0.5, b0('contre_pied') + 0.5, b0('geste') + 0.6 * (b1('geste') - b0('geste'))],
};

// ---------------- dessin commun
function halo(hx, hy, r, rgb, a) {
  x.save(); x.globalCompositeOperation = 'lighter';
  const g = x.createRadialGradient(hx, hy, 0, hx, hy, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(0.25, `rgba(${rgb},${a * 0.35})`); g.addColorStop(1, `rgba(${rgb},0)`);
  x.fillStyle = g; x.beginPath(); x.arc(hx, hy, r, 0, 7); x.fill(); x.restore();
}
function eblouir(R, s, t, X, Y, z, ec, rgb) {
  const [l1x, ly] = P(R, X - ec, Y, z), [l2x] = P(R, X + ec, Y, z), cx = (l1x + l2x) / 2;
  const I = s.I * (1 - 0.45 * s.look), V_ = s.veil;
  x.save(); x.globalCompositeOperation = 'lighter'; if (s.flou > 0.02) x.filter = `blur(${(14 * s.flou).toFixed(1)}px)`;
  for (const hx of [l1x, l2x]) {
    const r = (40 + 260 * I * (0.5 + 0.8 * s.stare)) * (1 - 0.35 * s.look);
    let g = x.createRadialGradient(hx, ly, 0, hx, ly, r); g.addColorStop(0, 'rgba(255,255,255,0.9)'); g.addColorStop(0.2, `rgba(${rgb},${0.45 * I + 0.2})`); g.addColorStop(1, `rgba(${rgb},0)`);
    x.fillStyle = g; x.beginPath(); x.arc(hx, ly, r, 0, 7); x.fill();
    x.strokeStyle = `rgba(235,242,255,${0.12 + 0.35 * I * (0.4 + s.stare)})`; x.lineWidth = 3;
    for (let k = 0; k < 10; k++) { const an = k / 10 * Math.PI * 2 + 0.2 + 0.03 * Math.sin(t * 2), L = r * (1.2 + 1.1 * rnd(k)); x.beginPath(); x.moveTo(hx, ly); x.lineTo(hx + Math.cos(an) * L, ly + Math.sin(an) * L); x.stroke(); }
  }
  let g = x.createLinearGradient(cx - 700, 0, cx + 700, 0); g.addColorStop(0, 'rgba(200,215,255,0)'); g.addColorStop(0.5, `rgba(225,235,255,${0.35 * I})`); g.addColorStop(1, 'rgba(200,215,255,0)');
  x.fillStyle = g; x.fillRect(cx - 700, ly - 10 - 30 * I, 1400, 20 + 60 * I);
  if (V_ > 0.01) { g = x.createRadialGradient(cx, ly, 20, cx, ly, 500 + 1100 * V_); g.addColorStop(0, `rgba(240,244,255,${cl(V_ * 1.15)})`); g.addColorStop(0.45, `rgba(225,232,250,${cl(V_ * 0.85)})`); g.addColorStop(1, `rgba(200,210,235,${V_ * 0.3})`); x.fillStyle = g; x.fillRect(-300, -300, W + 600, 1500); }
  x.restore();
}
function texte(s, px, py, size, col = C.creme, a = 1) {
  x.save(); x.globalAlpha *= a; x.font = `900 ${size}px Inter, Arial, sans-serif`; x.textAlign = 'center'; x.textBaseline = 'middle';
  x.lineWidth = Math.max(6, size * 0.14); x.strokeStyle = 'rgba(5,8,12,0.9)'; x.lineJoin = 'round'; x.strokeText(s, px, py); x.fillStyle = col; x.fillText(s, px, py); x.restore();
}

function ciel(R, s, D, t) {
  let g = x.createLinearGradient(0, R.hz - 600, 0, R.hz); g.addColorStop(0, D.ciel[0]); g.addColorStop(1, D.ciel[1]);
  x.fillStyle = g; x.fillRect(-400, -400, W + 800, R.hz + 400);
  if (D.etoiles) { x.fillStyle = 'rgba(244,241,234,0.35)'; for (let k = 0; k < 40; k++) x.fillRect(rnd(k) * (W + 400) - 200 + (R.vx - 540) * 0.9, R.hz - 40 - rnd(k + 50) * 520, 2, 2); }
  if (!D.etoiles) { x.fillStyle = 'rgba(255,255,255,0.05)'; for (let k = 0; k < 6; k++) { x.beginPath(); x.ellipse(rnd(k + 7) * W + (R.vx - 540) * 0.9 + t * 4, R.hz - 120 - rnd(k + 2) * 380, 260 + 200 * rnd(k), 40 + 30 * rnd(k + 4), 0, 0, 7); x.fill(); } }
  // collines lointaines, puis lueur d'une ville à l'horizon
  x.fillStyle = mix(D.arbre, [0, 0, 0], 0.3); x.beginPath(); x.moveTo(-400, R.hz + 2);
  for (let k = 0; k <= 60; k++) { const px = -400 + k / 60 * (W + 800) + (R.vx - 540); x.lineTo(px, R.hz - 14 - 30 * Math.abs(Math.sin(k * 1.9)) - 18 * rnd(k)); }
  x.lineTo(W + 400, R.hz + 2); x.fill();
  if (D.etoiles) halo(R.vx + 380, R.hz - 10, 260, [255, 190, 120], 0.08);
  x.fillStyle = D.sol; x.fillRect(-400, R.hz, W + 800, 1000);
}
function route(R, s, t, D) {
  const ox = s.ox, V = s.V, scroll = (t * V) % 14;
  bande(R, -7.5 + ox, 4.2 + ox, 1.5, 400, D.bas);
  bande(R, -5.5 + ox, 2.0 + ox, 1.5, 400, D.route);
  // traces d'usure (deux bandes plus sombres)
  for (const X of [-0.9, 0.9]) bande(R, X - 0.35 + ox, X + 0.35 + ox, 1.5, 400, 'rgba(0,0,0,0.12)');
  if (D.phares) {
    const L = lerp(38, 140, s.hb); x.save(); x.globalCompositeOperation = 'lighter';
    for (let k = 0; k < 14; k++) { const z0 = 1.5 + k / 14 * L, z1 = 1.5 + (k + 1) / 14 * L, a = D.phares * (0.075 + 0.03 * s.hb) * Math.pow(1 - k / 14, 1.2); bande(R, -2.3 + 0.9 * s.hb, 2.6, z0, z1, `rgba(255,232,190,${a})`); }
    x.restore();
  }
  const vis = 1 - 0.85 * cl(s.veil * 1.25) - 0.6 * (s.mur || 0);
  const eclaire = z => D.phares ? cl(1.25 - z / lerp(45, 150, s.hb)) * 0.55 + 0.25 : 0.85;
  for (let k = 0; k < 30; k++) { const z0 = 2.0 + k * 14 - scroll, z1 = z0 + 4.5; if (z1 < 2.0) continue; bande(R, -1.85 + ox, -1.72 + ox, Math.max(2.0, z0), z1, `rgba(236,200,96,${eclaire(z0) * vis})`); }
  for (let k = 0; k < 40; k++) { const z0 = 1.5 + k * 10, z1 = z0 + 10; bande(R, 1.75 + ox, 1.9 + ox, z0, z1, `rgba(240,240,236,${eclaire(z0) * 1.05 * vis})`); }
  // glissière à droite : poteaux tous les 4 m, lisse
  const gs = (t * V) % 4;
  for (let k = 40; k >= 0; k--) { const z = 2.5 + k * 4 - gs; if (z < 2.2) continue; const [px, py] = P(R, 4.6 + ox, 0, z), [, pt] = P(R, 4.6 + ox, 0.75, z), w = Math.max(1, 0.1 * F / z); x.fillStyle = `rgba(${D.phares ? 70 : 120},${D.phares ? 76 : 126},${D.phares ? 86 : 132},${vis * cl(1.4 - z / 160)})`; x.fillRect(px - w / 2, pt, w, py - pt); }
  x.strokeStyle = `rgba(${D.phares ? 120 : 175},${D.phares ? 128 : 180},${D.phares ? 140 : 186},${0.8 * vis})`; x.lineWidth = 1; x.beginPath();
  for (let k = 0; k <= 40; k++) { const z = 2.3 + k * 4, [px, py] = P(R, 4.6 + ox, 0.7, z); x.lineWidth = Math.max(1, 0.25 * F / z); k ? x.lineTo(px, py) : x.moveTo(px, py); } x.stroke();
  // poteaux réfléchissants tous les 25 m
  const ps = (t * V) % 25;
  for (let k = 0; k < 12; k++) { const z = 3 + k * 25 - ps; if (z < 2.4) continue; const [px, py] = P(R, 3.4 + ox, 0, z), [, pt] = P(R, 3.4 + ox, 1.0, z), w = Math.max(1.5, 0.12 * F / z); x.fillStyle = `rgba(${D.phares ? 60 : 225},${D.phares ? 66 : 225},${D.phares ? 76 : 220},${vis})`; x.fillRect(px - w / 2, pt, w, py - pt); const lit = D.phares ? cl(1.2 - z / lerp(50, 160, s.hb)) : 0.6; x.fillStyle = `rgba(255,${150 + 60 * lit | 0},60,${(0.25 + 0.75 * lit) * vis})`; x.fillRect(px - w / 2, pt + w * 0.3, w, Math.max(2, w * 1.3)); }
  // arbres de part et d'autre, du plus loin au plus près
  const as = (t * V) % 9;
  for (let k = 26; k >= 0; k--) for (const cote of [-1, 1]) {
    const z = 3 + k * 9 - as + (cote > 0 ? 4 : 0); if (z < 2.6) continue;
    const id = k * 2 + (cote > 0 ? 1 : 0) + Math.floor((t * V) / 9) * 2, X = cote * (8.5 + 5 * rnd(id)) + ox, h = 6 + 6 * rnd(id + 3);
    const [bx, by] = P(R, X, 0, z), [, ty] = P(R, X, h, z), wd = 2.6 * F / z * (0.8 + 0.4 * rnd(id + 5));
    const near = D.phares ? D.phares * cl(1.2 - z / 45) * (cote > 0 ? 1 : 0.5) : 0;
    const col = mix(D.arbre, [70, 78, 70], near * 0.6), a = vis * cl(1.6 - z / 220);
    x.globalAlpha = a; x.fillStyle = col;
    x.fillRect(bx - wd * 0.05, by - (by - ty) * 0.3, wd * 0.1, (by - ty) * 0.3);
    for (let j = 0; j < 3; j++) { const yy = by - (by - ty) * (0.25 + j * 0.25), ww = wd * (0.55 - j * 0.14); x.beginPath(); x.moveTo(bx - ww, yy); x.lineTo(bx, yy - (by - ty) * 0.42); x.lineTo(bx + ww, yy); x.closePath(); x.fill(); }
    x.globalAlpha = 1;
  }
  // panneau vert d'autoroute de temps en temps
  const zs = 160 - ((t * V) % 180); if (zs > 6) { const b = boite(R, 6.2 + ox, 3.2, 5.6, zs, 4.2), [sx, sy] = P(R, 6.2 + ox, 0, zs); x.globalAlpha = vis * cl(1.5 - zs / 160); x.fillStyle = '#3a4048'; x.fillRect(sx - 2, b.y + b.h, 4, sy - b.y - b.h); x.fillStyle = '#1f5a3a'; x.fillRect(b.x, b.y, b.w, b.h); x.strokeStyle = 'rgba(240,240,236,0.8)'; x.lineWidth = Math.max(1, b.w * 0.02); x.strokeRect(b.x + b.w * 0.05, b.y + b.h * 0.08, b.w * 0.9, b.h * 0.84); x.fillStyle = 'rgba(240,240,236,0.75)'; x.fillRect(b.x + b.w * 0.2, b.y + b.h * 0.35, b.w * 0.6, b.h * 0.1); x.fillRect(b.x + b.w * 0.3, b.y + b.h * 0.58, b.w * 0.4, b.h * 0.1); x.globalAlpha = 1; }
}
function ligneNette(R, s, t) {                // la ligne blanche du bord droit, nette et soulignée d'orange quand je la regarde
  const a = s.ligne || 0; if (a < 0.01) return;
  const ox = s.ox;
  x.save();
  { const [fx, fy] = P(R, 1.83 + ox, 0, 11); const g = x.createRadialGradient(fx, fy, 120, fx, fy, 900); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(2,4,8,${0.5 * a * (1 - (s.after || 0))})`); x.fillStyle = g; x.fillRect(-300, -300, W + 600, 1500); }
  for (let k = 0; k < 24; k++) { const z0 = 2.0 + k * 3.5, z1 = z0 + 3.5, f = cl(1 - z0 / 80); bande(R, 1.75 + ox, 1.9 + ox, z0, z1, `rgba(250,250,246,${a * (0.35 + 0.65 * f)})`); }
  const run = sm(s.ligneDebut - 0.1, s.ligneDebut + 0.7, t), zf = lerp(2.2, 70, run);
  x.globalCompositeOperation = 'lighter'; x.lineCap = 'round';
  for (const [lw, al] of [[34, 0.18], [16, 0.45], [6, 0.95]]) { x.strokeStyle = `rgba(255,107,26,${al * a * (1 - 0.6 * (s.after || 0))})`; x.lineWidth = lw; x.beginPath(); for (let k = 0; k <= 30; k++) { const z = lerp(2.2, zf, k / 30), [px, py] = P(R, 1.95 + ox, 0, z); k ? x.lineTo(px, py) : x.moveTo(px, py); } x.stroke(); }
  const ring = a * (1 - sm(b0('detail') + 0.6, b0('detail') + 1.2, t));
  if (ring > 0.01) { const zr = 11, [rx, ry] = P(R, 1.83 + ox, 0, zr), rw = 1.4 * F / zr, rh = rw * 0.42, pu = 1 + 0.05 * Math.sin(t * 6); x.globalCompositeOperation = 'source-over'; x.strokeStyle = `rgba(255,107,26,${0.95 * ring})`; x.lineWidth = 9; x.shadowColor = C.orange; x.shadowBlur = 24; x.beginPath(); x.ellipse(rx, ry, rw * pu * (0.6 + 0.4 * sm(s.ligneDebut - 0.1, s.ligneDebut + 0.3, t)), rh * pu, -0.42, 0, 7); x.stroke(); }
  x.restore();
}
function regardLoin(R, s, t) {                // aquaplaning : un point orange loin devant, là où vont les yeux
  const a = s.loin || 0; if (a < 0.01) return;
  const [px, py] = P(R, 0 + s.ox, 0, 70);
  x.save(); x.strokeStyle = `rgba(255,107,26,${0.95 * a})`; x.lineWidth = 8; x.shadowColor = C.orange; x.shadowBlur = 24;
  const pu = 1 + 0.06 * Math.sin(t * 6); x.beginPath(); x.ellipse(px, py, 90 * pu, 34 * pu, 0, 0, 7); x.stroke();
  x.globalCompositeOperation = 'lighter'; x.lineCap = 'round';
  for (const [lw, al] of [[26, 0.2], [8, 0.8]]) { x.strokeStyle = `rgba(255,107,26,${al * a})`; x.lineWidth = lw; x.beginPath(); x.moveTo(540, 1010); x.lineTo(px, py + 40); x.stroke(); }
  x.restore();
}
function pluie(R, s, t, D) {
  const p = s.pluie || 0; if (p < 0.01) return;
  // filets de pluie dans l'air
  x.save(); x.strokeStyle = 'rgba(200,210,225,0.28)'; x.lineWidth = 2;
  for (let k = 0; k < 140; k++) { const u = (t * 2.6 + rnd(k)) % 1, px = rnd(k + 11) * (W + 200) - 100, py = -100 + u * 1250; x.beginPath(); x.moveTo(px, py); x.lineTo(px - 10, py + 46); x.stroke(); }
  x.restore();
}
function pareBrise(s, t, D) {
  // gouttes sur la vitre, effacées par le passage des essuie-glaces
  const p = s.pluie || 0;
  const per = 1.15, ph = (t % per) / per, ang = Math.PI * (0.08 + 0.84 * (ph < 0.5 ? sm(0, 0.5, ph) : 1 - sm(0.5, 1, ph)));
  if (p > 0.01) {
    x.save();
    for (let k = 0; k < 120; k++) {
      const gx = rnd(k + 300) * W, gy = 120 + rnd(k + 500) * (900 + DY), apparu = (t * 1.6 + rnd(k + 700)) % 1;
      const angG = Math.atan2(1100 - gy, gx - (gx < 540 ? 260 : 820)), r = 4 + 9 * rnd(k + 900);
      x.globalAlpha = 0.55 * apparu * p; x.fillStyle = 'rgba(210,222,240,0.5)'; x.beginPath(); x.arc(gx, gy + 18 * apparu, r, 0, 7); x.fill();
      x.fillStyle = 'rgba(255,255,255,0.7)'; x.beginPath(); x.arc(gx - r * 0.3, gy + 18 * apparu - r * 0.3, r * 0.3, 0, 7); x.fill();
    }
    x.restore();
    // les deux balais
    x.save(); x.lineCap = 'round';
    for (const [cx, cy, L] of [[260, 1110 + DY, 600], [760, 1110 + DY, 560]]) { x.save(); x.translate(cx, cy); x.rotate(-ang); x.strokeStyle = '#06080b'; x.lineWidth = 14; x.beginPath(); x.moveTo(0, 0); x.lineTo(L, 0); x.stroke(); x.lineWidth = 6; x.strokeStyle = '#1b2028'; x.beginPath(); x.moveTo(L * 0.25, -8); x.lineTo(L, -8); x.stroke(); x.restore(); }
    x.restore();
  }
  // reflet discret du tableau de bord dans le pare-brise
  const g = x.createLinearGradient(0, 760 + DY, 0, 1090 + DY); g.addColorStop(0, 'rgba(140,160,200,0)'); g.addColorStop(1, `rgba(140,160,200,${0.05 + 0.04 * D.lumCockpit})`);
  x.fillStyle = g; x.fillRect(0, 760 + DY, W, 330);
}
function mainAt(cx, cy, rot, cote, lum, D, cast) {
  // main gantée de peau, manche de blouson à revers ; éclairée par la scène (cast) et par le combiné
  x.save(); x.lineCap = 'round';
  let g = x.createLinearGradient(cx, cy, cx + cote * 200, cy + 640); g.addColorStop(0, '#3d4a5e'); g.addColorStop(0.5, '#222a36'); g.addColorStop(1, '#0c0f14');
  x.strokeStyle = g; x.lineWidth = 170; x.beginPath(); x.moveTo(cx + cote * 30, cy + 80); x.lineTo(cx + cote * 210, cy + 660); x.stroke();
  x.strokeStyle = 'rgba(255,255,255,0.10)'; x.lineWidth = 10; x.beginPath(); x.moveTo(cx + cote * 85, cy + 100); x.lineTo(cx + cote * 250, cy + 600); x.stroke();
  x.strokeStyle = 'rgba(0,0,0,0.35)'; x.lineWidth = 6; for (let k = 0; k < 3; k++) { x.beginPath(); x.moveTo(cx + cote * (-10 + k * 14), cy + 210 + k * 120); x.quadraticCurveTo(cx + cote * (60 + k * 20), cy + 190 + k * 120, cx + cote * (120 + k * 26), cy + 230 + k * 120); x.stroke(); }
  x.strokeStyle = '#4e5d74'; x.lineWidth = 178; x.beginPath(); x.moveTo(cx + cote * 34, cy + 92); x.lineTo(cx + cote * 50, cy + 140); x.stroke();   // revers de manche
  x.translate(cx, cy); x.rotate(rot);
  const peau = lum > 0.3 || D.lumCockpit > 0.5 ? ['#f3d9c4', '#b88a6a', '#5a4030'] : ['#e2b796', '#a37a5c', '#4a3428'];
  x.fillStyle = peau[2]; x.beginPath(); x.ellipse(0, 22, 104, 72, 0, 0, 7); x.fill();
  g = x.createLinearGradient(0, -20, 0, 80); g.addColorStop(0, peau[1]); g.addColorStop(1, peau[2]); x.fillStyle = g; x.beginPath(); x.ellipse(0, 26, 96, 62, 0, 0, 7); x.fill();
  for (let k = 0; k < 4; k++) { const fx = -70 + k * 47, fg = x.createLinearGradient(0, -70, 0, 14); fg.addColorStop(0, peau[0]); fg.addColorStop(0.5, peau[1]); fg.addColorStop(1, peau[2]);
    x.fillStyle = fg; x.beginPath(); x.roundRect(fx - 22, -66, 44, 82, 22); x.fill(); x.strokeStyle = '#2a1a10'; x.lineWidth = 4; x.stroke();
    x.fillStyle = 'rgba(255,255,255,0.28)'; x.beginPath(); x.ellipse(fx - 6, -46, 8, 12, 0, 0, 7); x.fill();                 // reflet de l'ongle
    x.strokeStyle = 'rgba(60,35,20,0.5)'; x.lineWidth = 3; x.beginPath(); x.moveTo(fx - 14, -18); x.lineTo(fx + 12, -18); x.stroke(); }   // pli de la phalange
  const tg = x.createLinearGradient(0, 10, 0, 80); tg.addColorStop(0, peau[1]); tg.addColorStop(1, peau[2]);
  x.fillStyle = tg; x.beginPath(); x.ellipse(-cote * 70, 48, 56, 26, cote * 0.45, 0, 7); x.fill(); x.strokeStyle = '#2a1a10'; x.lineWidth = 4; x.stroke();
  if (cast && cast.a > 0.01) { x.globalCompositeOperation = 'lighter'; x.fillStyle = `rgba(${cast.rgb},${0.35 * cast.a})`; x.beginPath(); x.ellipse(0, -10, 110, 70, 0, 0, 7); x.fill(); }
  x.restore();
}
function cadran(cx, cy, r, v, max, lab, unit, D, alerte) {
  x.save(); x.translate(cx, cy);
  // couronne chromée, fond noir, graduations rétroéclairées ambre
  let g = x.createLinearGradient(0, -r * 1.2, 0, r * 1.2); g.addColorStop(0, '#9aa3ae'); g.addColorStop(0.5, '#3a414b'); g.addColorStop(1, '#7c858f');
  x.fillStyle = g; x.beginPath(); x.arc(0, 0, r * 1.14, 0, 7); x.fill();
  g = x.createRadialGradient(0, -r * 0.3, r * 0.1, 0, 0, r * 1.05); g.addColorStop(0, '#141a22'); g.addColorStop(1, '#05070a'); x.fillStyle = g; x.beginPath(); x.arc(0, 0, r * 1.06, 0, 7); x.fill();
  const a0 = Math.PI * 0.75, a1 = Math.PI * 2.25;
  x.strokeStyle = 'rgba(255,190,110,0.18)'; x.lineWidth = r * 0.16; x.beginPath(); x.arc(0, 0, r * 0.9, a0, a1); x.stroke();
  for (let k = 0; k <= 24; k++) { const an = lerp(a0, a1, k / 24), L = k % 4 ? 0.88 : 0.76; x.strokeStyle = k >= 20 && alerte ? 'rgba(255,70,50,0.9)' : (k % 4 ? 'rgba(255,214,160,0.55)' : 'rgba(255,226,180,0.95)'); x.lineWidth = k % 4 ? 2.5 : 5; x.beginPath(); x.moveTo(Math.cos(an) * r * L, Math.sin(an) * r * L); x.lineTo(Math.cos(an) * r * 0.97, Math.sin(an) * r * 0.97); x.stroke(); }
  const an = lerp(a0, a1, cl(v / max)); x.strokeStyle = '#ff5a3c'; x.lineWidth = 7; x.shadowColor = 'rgba(255,90,60,0.8)'; x.shadowBlur = 14; x.beginPath(); x.moveTo(-Math.cos(an) * r * 0.18, -Math.sin(an) * r * 0.18); x.lineTo(Math.cos(an) * r * 0.9, Math.sin(an) * r * 0.9); x.stroke();
  x.shadowBlur = 0; g = x.createRadialGradient(-3, -3, 1, 0, 0, r * 0.13); g.addColorStop(0, '#8d96a1'); g.addColorStop(1, '#20262f'); x.fillStyle = g; x.beginPath(); x.arc(0, 0, r * 0.13, 0, 7); x.fill();
  x.restore(); texte(lab, cx, cy + r * 0.45, r * 0.32, 'rgba(255,236,210,0.95)'); texte(unit, cx, cy + r * 0.74, r * 0.17, 'rgba(255,226,190,0.6)');
}
function interieur(t, s, R, D) {
  const dx = (R.vx - 540) * 0.25, dy = (R.hz - HZ0) * 0.2 + (s.nez || 0) * 26;
  const cast = s.cast || { rgb: '150,170,220', a: 0 };
  x.save(); x.translate(dx, dy);
  const cab = D.lumCockpit;
  // montants, pavillon : garnissage tissu, arête éclairée
  const mont = cab > 0.5 ? '#2a2724' : '#0d0c0b';
  let g = x.createLinearGradient(0, -300, 0, 160); g.addColorStop(0, '#050505'); g.addColorStop(1, mont);
  x.fillStyle = g; x.beginPath(); x.moveTo(-300, -300); x.lineTo(W + 300, -300); x.lineTo(W + 300, 70); x.quadraticCurveTo(W / 2, 150, -300, 70); x.fill();
  for (const sd of [-1, 1]) { const x0 = sd < 0 ? 0 : W; g = x.createLinearGradient(x0, 0, x0 - sd * 160, 0); g.addColorStop(0, '#060606'); g.addColorStop(1, mont);
    x.fillStyle = g; x.beginPath(); x.moveTo(x0 - sd * 300, 40); x.lineTo(x0 + sd * 40 * -1, 110); x.lineTo(x0 + sd * 90, 1200); x.lineTo(x0 + sd * 300, 1200); x.fill();
    x.strokeStyle = `rgba(255,230,200,${0.10 + 0.06 * cab})`; x.lineWidth = 5; x.beginPath(); x.moveTo(x0 - sd * 38, 118); x.lineTo(x0 + sd * 80, 1150); x.stroke(); }
  x.strokeStyle = `rgba(255,230,200,0.08)`; x.lineWidth = 4; x.beginPath(); x.moveTo(-300, 74); x.quadraticCurveTo(W / 2, 154, W + 300, 74); x.stroke();
  // rétroviseur intérieur
  x.fillStyle = '#121214'; x.beginPath(); x.roundRect(400, 146, 280, 82, 32); x.fill(); x.fillRect(530, 96, 20, 56);
  g = x.createLinearGradient(0, 158, 0, 218); g.addColorStop(0, D.etoiles ? 'rgba(60,75,105,0.6)' : 'rgba(170,185,205,0.6)'); g.addColorStop(1, 'rgba(20,25,35,0.7)');
  x.fillStyle = g; x.beginPath(); x.roundRect(412, 156, 256, 62, 26); x.fill(); x.strokeStyle = 'rgba(255,255,255,0.12)'; x.lineWidth = 3; x.stroke();
  x.translate(0, DY);
  // capot : tôle laquée, reflet de la scène
  const I = (s.I || 0) * (1 - (s.after || 0)) + 0.6 * (s.mur || 0);
  const capot = cab > 0.5 ? [86, 96, 112] : [38, 42, 52];
  g = x.createLinearGradient(0, 1000, 0, 1120); g.addColorStop(0, `rgb(${capot[0] + 70 * I | 0},${capot[1] + 70 * I | 0},${capot[2] + 80 * I | 0})`); g.addColorStop(1, '#090b0f');
  x.fillStyle = g; x.beginPath(); x.moveTo(-300, 1120); x.quadraticCurveTo(W / 2, 900, W + 300, 1120); x.lineTo(W + 300, 1200); x.lineTo(-300, 1200); x.fill();
  x.strokeStyle = `rgba(200,210,230,${0.25 + 0.5 * I + 0.2 * cab})`; x.lineWidth = 5; x.beginPath(); x.moveTo(-300, 1120); x.quadraticCurveTo(W / 2, 900, W + 300, 1120); x.stroke();
  if (cast.a > 0.01) { x.save(); x.globalCompositeOperation = 'lighter'; x.fillStyle = `rgba(${cast.rgb},${0.25 * cast.a})`; x.beginPath(); x.moveTo(-300, 1120); x.quadraticCurveTo(W / 2, 900, W + 300, 1120); x.lineTo(W + 300, 1200); x.lineTo(-300, 1200); x.fill(); x.restore(); }
  // planche de bord : cuir grainé brun chaud, couture crème, grille de dégivrage
  const pb = cab > 0.5 ? ['#5a4c40', '#3a3029', '#1a1512'] : ['#3a3029', '#241d18', '#0e0b09'];
  g = x.createLinearGradient(0, 1080, 0, 1500); g.addColorStop(0, pb[0]); g.addColorStop(0.35, pb[1]); g.addColorStop(1, pb[2]);
  x.fillStyle = g; x.beginPath(); x.moveTo(-300, 1170); x.quadraticCurveTo(W / 2, 1080, W + 300, 1170); x.lineTo(W + 300, H + 300); x.lineTo(-300, H + 300); x.fill();
  x.strokeStyle = 'rgba(255,225,190,0.22)'; x.lineWidth = 5; x.beginPath(); x.moveTo(-300, 1174); x.quadraticCurveTo(W / 2, 1084, W + 300, 1174); x.stroke();
  x.setLineDash([12, 10]); x.strokeStyle = 'rgba(235,215,180,0.35)'; x.lineWidth = 3; x.beginPath(); x.moveTo(-300, 1214); x.quadraticCurveTo(W / 2, 1124, W + 300, 1214); x.stroke(); x.setLineDash([]);
  x.fillStyle = 'rgba(0,0,0,0.5)'; for (let k = 0; k < 26; k++) { const px = 140 + k * 31; x.beginPath(); x.roundRect(px, 1132 + 0.00028 * (px - 540) ** 2, 18, 6, 3); x.fill(); }
  // aérateurs ronds chromés
  for (const vx of [86, 994]) { x.save(); x.translate(vx, 1300); g = x.createLinearGradient(0, -64, 0, 64); g.addColorStop(0, '#a5adb8'); g.addColorStop(1, '#3a414b'); x.fillStyle = g; x.beginPath(); x.arc(0, 0, 64, 0, 7); x.fill(); x.fillStyle = '#07090c'; x.beginPath(); x.arc(0, 0, 52, 0, 7); x.fill(); x.strokeStyle = 'rgba(160,170,180,0.6)'; x.lineWidth = 5; for (let k = -2; k <= 2; k++) { x.beginPath(); x.moveTo(-46, k * 18); x.lineTo(46, k * 18); x.stroke(); } x.restore(); }
  // casquette du combiné, lèvre éclairée de l'intérieur
  g = x.createLinearGradient(0, 1150, 0, 1240); g.addColorStop(0, pb[0]); g.addColorStop(1, pb[2]);
  x.fillStyle = g; x.beginPath(); x.moveTo(190, 1250); x.quadraticCurveTo(540, 1110, 890, 1250); x.lineTo(870, 1270); x.quadraticCurveTo(540, 1150, 210, 1270); x.fill();
  x.fillStyle = '#06080b'; x.beginPath(); x.roundRect(214, 1200, 652, 290, 80); x.fill();
  g = x.createLinearGradient(0, 1200, 0, 1490); g.addColorStop(0, 'rgba(255,190,120,0.16)'); g.addColorStop(0.3, 'rgba(255,190,120,0.03)'); g.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g; x.beginPath(); x.roundRect(214, 1200, 652, 290, 80); x.fill();
  x.strokeStyle = 'rgba(160,170,180,0.35)'; x.lineWidth = 4; x.beginPath(); x.roundRect(214, 1200, 652, 290, 80); x.stroke();
  const v = s.vitesse != null ? s.vitesse : (PLAN.vitesse_mph || 58);
  cadran(372, 1345, 118, v + 0.6 * Math.sin(t * 1.3), 140, String(Math.round(v)), 'mph', D);
  cadran(708, 1345, 104, 2.3 + 0.1 * Math.sin(t * 2.1) - 0.8 * (s.pied || 0), 8, 'x1000', 'rpm', D, true);
  // écran central et témoins
  g = x.createLinearGradient(0, 1236, 0, 1450); g.addColorStop(0, '#0c1726'); g.addColorStop(1, '#060a12'); x.fillStyle = g; x.beginPath(); x.roundRect(490, 1236, 100, 214, 16); x.fill();
  x.strokeStyle = 'rgba(120,170,230,0.35)'; x.lineWidth = 2; x.stroke();
  const temoin = (px, py, on, col, dessin) => { x.save(); x.translate(px, py); x.globalAlpha = 0.25 + 0.75 * on; if (on > 0.1) { x.shadowColor = col; x.shadowBlur = 26; } x.fillStyle = on > 0.1 ? col : '#3a4250'; x.strokeStyle = x.fillStyle; dessin(); x.restore(); };
  temoin(532, 1280, s.hb || 0, C.bleu, () => { x.beginPath(); x.arc(0, 0, 18, Math.PI * 0.5, Math.PI * 1.5); x.closePath(); x.fill(); x.fillRect(-22, -18, 4, 36); for (let k = 0; k < 5; k++) x.fillRect(6, -16 + k * 7.5, 28, 4); });
  temoin(532, 1342, (D.phares ? 1 : 0) * (1 - (s.hb || 0)), C.vert, () => { x.beginPath(); x.arc(0, 0, 16, Math.PI * 0.5, Math.PI * 1.5); x.closePath(); x.fill(); x.lineWidth = 4; for (let k = 0; k < 4; k++) { x.beginPath(); x.moveTo(6, -12 + k * 8); x.lineTo(30, -6 + k * 8); x.stroke(); } });
  if ((s.anneauTemoin || 0) > 0.01) { x.save(); x.strokeStyle = `rgba(255,107,26,${0.95 * s.anneauTemoin})`; x.lineWidth = 7; x.shadowColor = C.orange; x.shadowBlur = 22; x.beginPath(); x.arc(552, 1342, 46 * (1 + 0.06 * Math.sin(t * 6)), 0, 7); x.stroke(); x.restore(); }
  temoin(540, 1404, s.abs || 0, '#ffb000', () => { x.lineWidth = 4; x.beginPath(); x.arc(0, 0, 18, 0, 7); x.stroke(); x.font = '900 14px Arial'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('ABS', 0, 1); });
  // volant : cuir noir, couture crème, branches gainées d'alu, moyeu à logo
  const sway = s.sway || 0, lum = (s.lum || 0);
  x.save(); x.translate(W / 2, 2050); x.rotate(sway); x.translate(-W / 2, -2050); x.lineCap = 'round';
  for (const k of [-1, 1]) { g = x.createLinearGradient(W / 2, 2100, W / 2 + k * 470, 1720); g.addColorStop(0, '#15171b'); g.addColorStop(1, '#2a2e35'); x.strokeStyle = g; x.lineWidth = 120; x.beginPath(); x.moveTo(W / 2, 2130); x.lineTo(W / 2 + k * 470, 1720); x.stroke();
    x.strokeStyle = 'rgba(200,208,218,0.35)'; x.lineWidth = 8; x.beginPath(); x.moveTo(W / 2 + k * 120, 1990); x.lineTo(W / 2 + k * 430, 1745); x.stroke(); }
  const jante = [44, 46, 52];
  g = x.createLinearGradient(0, 1380, 0, 1660); g.addColorStop(0, `rgb(${jante[0] + 140 * lum | 0},${jante[1] + 140 * lum | 0},${jante[2] + 150 * lum | 0})`); g.addColorStop(0.25, '#1d1f24'); g.addColorStop(1, '#0b0c0f');
  x.strokeStyle = g; x.lineWidth = 104; x.beginPath(); x.arc(W / 2, 2050, 640, Math.PI * 1.12, Math.PI * 1.88); x.stroke();
  x.strokeStyle = `rgba(255,236,210,${0.16 + 0.3 * lum})`; x.lineWidth = 7; x.beginPath(); x.arc(W / 2, 2050, 684, Math.PI * 1.14, Math.PI * 1.86); x.stroke();
  x.setLineDash([12, 10]); x.strokeStyle = 'rgba(235,215,180,0.45)'; x.lineWidth = 3; x.beginPath(); x.arc(W / 2, 2050, 600, Math.PI * 1.13, Math.PI * 1.87); x.stroke(); x.setLineDash([]);
  if (cast.a > 0.01) { x.save(); x.globalCompositeOperation = 'lighter'; x.strokeStyle = `rgba(${cast.rgb},${0.35 * cast.a})`; x.lineWidth = 60; x.beginPath(); x.arc(W / 2, 2030, 650, Math.PI * 1.2, Math.PI * 1.8); x.stroke(); x.restore(); }
  g = x.createRadialGradient(W / 2, 2120, 40, W / 2, 2170, 280); g.addColorStop(0, '#2b2f36'); g.addColorStop(1, '#0d0f12'); x.fillStyle = g; x.beginPath(); x.arc(W / 2, 2170, 270, 0, 7); x.fill();
  x.strokeStyle = 'rgba(200,208,218,0.4)'; x.lineWidth = 6; x.beginPath(); x.arc(W / 2, 2170, 270, Math.PI * 1.15, Math.PI * 1.85); x.stroke();
  x.fillStyle = '#9aa3ae'; x.beginPath(); x.ellipse(W / 2, 1960, 46, 26, 0, 0, 7); x.fill(); x.fillStyle = '#20252c'; x.beginPath(); x.ellipse(W / 2, 1960, 34, 17, 0, 0, 7); x.fill();
  const serre = (s.tenu || 0) * 10;
  const aR = Math.PI * 1.73, aL = Math.PI * 1.27;
  mainAt(W / 2 + (640 - serre) * Math.cos(aR), 2050 + (640 - serre) * Math.sin(aR), aR + Math.PI / 2, 1, lum, D, cast);
  mainAt(W / 2 + (640 - serre) * Math.cos(aL), 2050 + (640 - serre) * Math.sin(aL), aL + Math.PI / 2 - 2 * Math.PI, -1, lum, D, cast);
  if ((s.tenu || 0) > 0.01 && (s.T && t < (s.T.det || 0) + 1.2)) { x.strokeStyle = `rgba(255,107,26,${0.9 * s.tenu * (1 - sm(s.T.det + 0.6, s.T.det + 1.2, t))})`; x.lineWidth = 12; x.shadowColor = C.orange; x.shadowBlur = 26; x.beginPath(); x.arc(W / 2, 2050, 640, Math.PI * 1.2, Math.PI * 1.8); x.stroke(); x.shadowBlur = 0; }
  x.restore();
  // manette des phares (gauche, derrière le volant)
  const m = s.hb || 0; x.save(); x.translate(240, 1610); x.rotate(-0.5 - 0.14 * m); g = x.createLinearGradient(0, -20, 0, 20); g.addColorStop(0, '#79828e'); g.addColorStop(1, '#2b3139'); x.fillStyle = g; x.beginPath(); x.roundRect(-200, -20, 210, 40, 20); x.fill(); x.fillStyle = '#1b2028'; x.fillRect(-180, -18, 50, 36); x.restore();
  if (lum > 0.01) { x.save(); x.globalCompositeOperation = 'lighter'; x.fillStyle = `rgba(150,170,220,${0.10 * lum})`; x.fillRect(-300, 1000, W + 600, 1200); x.restore(); }
  if (cast.a > 0.01) { x.save(); x.globalCompositeOperation = 'lighter'; g = x.createLinearGradient(0, 1100, 0, 1920); g.addColorStop(0, `rgba(${cast.rgb},${0.22 * cast.a})`); g.addColorStop(1, `rgba(${cast.rgb},0)`); x.fillStyle = g; x.fillRect(-300, 1100, W + 600, 900); x.restore(); }
  x.restore();
}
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
  x.translate(W / 2, 1290); x.scale(sc, sc); let px = -tot / 2;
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

// ---------------- ambiance : lueur du combiné, vignette, grain (matière du dessin)
const GRAIN = (() => { const c = document.createElement('canvas'); c.width = c.height = 256; const g = c.getContext('2d'), im = g.createImageData(256, 256);
  for (let i = 0; i < 256 * 256; i++) { const v = 128 + (rnd(i * 0.37) - 0.5) * 255; im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = v; im.data[i * 4 + 3] = 255; } g.putImageData(im, 0, 0); return c; })();
function ambiance(s, t, D) {
  x.save(); x.globalCompositeOperation = 'lighter';
  let g = x.createRadialGradient(540, 1330 + DY, 40, 540, 1330 + DY, 520); g.addColorStop(0, 'rgba(255,214,160,0.10)'); g.addColorStop(1, 'rgba(255,214,160,0)');
  x.fillStyle = g; x.fillRect(0, 900, W, 1020); x.restore();
  g = x.createRadialGradient(540, 820, 500, 540, 900, 1250); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.35)');
  x.fillStyle = g; x.fillRect(0, 0, W, H);
  x.save(); x.globalAlpha = 0.07; x.globalCompositeOperation = 'overlay'; const ox = Math.floor(rnd(Math.floor(t * 30)) * 256), oy = Math.floor(rnd(Math.floor(t * 30) + 7) * 256);
  x.translate(-ox, -oy); x.fillStyle = x.createPattern(GRAIN, 'repeat'); x.fillRect(0, 0, W + 256, H + 256); x.restore();
}
// ---------------- loupe : le geste en gros plan (manette des phares, pédales), cerclée d'orange
function loupe(s, t) {
  const L = s.loupe, cx = 800, cy = 560, r = 180, a = L.a, pop = 0.85 + 0.15 * sm(0, 1, a);
  x.save(); x.globalAlpha = a; x.translate(cx, cy); x.scale(pop, pop);
  x.shadowColor = 'rgba(0,0,0,0.6)'; x.shadowBlur = 40; x.fillStyle = '#0b0f15'; x.beginPath(); x.arc(0, 0, r, 0, 7); x.fill(); x.shadowBlur = 0;
  x.save(); x.beginPath(); x.arc(0, 0, r - 4, 0, 7); x.clip();
  let g = x.createRadialGradient(0, -40, 20, 0, 0, r); g.addColorStop(0, '#2a3240'); g.addColorStop(1, '#0a0d12'); x.fillStyle = g; x.fillRect(-r, -r, 2 * r, 2 * r);
  if (L.type === 'manette') {
    // la manette, poussée (pleins phares) puis ramenée (croisement) ; au-dessus, le témoin qui change
    const u = L.u; x.save(); x.translate(-150, 70); x.rotate(-0.25 - 0.22 * u);
    g = x.createLinearGradient(0, -30, 0, 30); g.addColorStop(0, '#6b7480'); g.addColorStop(1, '#2b3139'); x.fillStyle = g; x.beginPath(); x.roundRect(0, -30, 300, 60, 30); x.fill();
    x.fillStyle = '#1b2028'; x.beginPath(); x.roundRect(210, -26, 70, 52, 20); x.fill(); x.strokeStyle = 'rgba(255,255,255,0.2)'; x.lineWidth = 3; x.beginPath(); x.moveTo(230, -10); x.lineTo(262, -10); x.stroke();
    x.restore();
    // doigts sur la manette
    x.fillStyle = '#c99b78'; for (let k = 0; k < 3; k++) { x.beginPath(); x.roundRect(60 + k * 34 - 10 * u, 34 - 8 * u, 30, 70, 15); x.fill(); x.strokeStyle = '#4a382c'; x.lineWidth = 3; x.stroke(); }
    const col = u > 0.5 ? C.bleu : C.vert; x.save(); x.translate(0, -70); x.shadowColor = col; x.shadowBlur = 40; x.fillStyle = col; x.strokeStyle = col;
    x.beginPath(); x.arc(-20, 0, 46, Math.PI * 0.5, Math.PI * 1.5); x.closePath(); x.fill();
    if (u > 0.5) { x.fillRect(-76, -46, 10, 92); for (let k = 0; k < 5; k++) x.fillRect(36, -40 + k * 19, 70, 9); }
    else { x.lineWidth = 9; for (let k = 0; k < 4; k++) { x.beginPath(); x.moveTo(36, -34 + k * 22); x.lineTo(104, -16 + k * 22); x.stroke(); } }
    x.restore();
  } else if (L.type === 'pedales') {
    // pédale de frein vue de côté, étiquetée ; la semelle l'écrase (erreur, croix rouge) puis se lève (flèche orange)
    g = x.createLinearGradient(0, 80, 0, r); g.addColorStop(0, '#20262f'); g.addColorStop(1, '#0c0f14'); x.fillStyle = g; x.fillRect(-r, 110, 2 * r, r);   // plancher
    const ap = 0.55 * L.frein * (1 - L.pied);                                    // course de la pédale
    x.save(); x.translate(40, -r + 10); x.rotate(0.12 + ap * 0.5);
    x.strokeStyle = '#9aa3ae'; x.lineWidth = 16; x.lineCap = 'round'; x.beginPath(); x.moveTo(0, 0); x.lineTo(0, 200); x.stroke();
    x.fillStyle = '#c3cad3'; x.beginPath(); x.roundRect(-70, 190, 120, 40, 10); x.fill();
    x.fillStyle = '#2a3038'; for (let k = 0; k < 4; k++) x.fillRect(-60 + k * 28, 196, 14, 28);
    x.restore();
    if (L.pied < 0.5) texte('BRAKE', -10, -120, 40, C.creme, 1 - 2 * L.pied);   // l'étiquette part quand le pied se lève (sinon on lit « freine »)
    const lev = 110 * L.pied, ox = -40 - 30 * ap - 20 * L.pied;
    x.save(); x.translate(ox, 120 - lev); x.rotate(-0.55 - 0.25 * L.pied);
    g = x.createLinearGradient(-160, 0, 60, 0); g.addColorStop(0, '#2c3442'); g.addColorStop(1, '#4a5466'); x.fillStyle = g;
    x.beginPath(); x.moveTo(-200, -60); x.lineTo(30, -50); x.quadraticCurveTo(80, -40, 80, 0); x.lineTo(80, 20); x.lineTo(-200, 30); x.closePath(); x.fill();   // chaussure
    x.fillStyle = '#111419'; x.fillRect(-200, 20, 285, 16);                       // semelle
    x.restore();
    if (L.frein > 0.5 && L.pied < 0.3) { x.strokeStyle = '#ff3b2f'; x.lineWidth = 16; x.lineCap = 'round'; x.beginPath(); x.moveTo(-100, -60); x.lineTo(100, 120); x.moveTo(100, -60); x.lineTo(-100, 120); x.stroke(); }
    if (L.pied > 0.3) { x.globalAlpha *= cl((L.pied - 0.3) / 0.4); x.strokeStyle = C.orange; x.lineWidth = 12; x.lineCap = 'round'; x.beginPath(); x.moveTo(110, 120); x.lineTo(110, -10); x.moveTo(80, 25); x.lineTo(110, -10); x.lineTo(140, 25); x.stroke(); }
  }
  x.restore();
  x.strokeStyle = C.orange; x.lineWidth = 9; x.shadowColor = C.orange; x.shadowBlur = 26; x.beginPath(); x.arc(0, 0, r, 0, 7); x.stroke();
  x.restore();
}

// ---------------- second plan : gros plan plein cadre de l'objet du geste (règle → fin du geste)
// Décision du 3/12 au soir : la pince et les câbles gagnent avec un objet qui remplit l'écran ; la vue conducteur seule
// laisse un tiers d'asphalte vide. Pendant la règle et le geste, on coupe sur l'objet ; chaque menace dessine le sien (grosPlan).
const GP = { a: b0('regle'), b: b1('geste') };
const enGrosPlan = t => t >= GP.a && t < GP.b;
function fondGP(c0, c1, lum) {
  let g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, c0); g.addColorStop(1, c1); x.fillStyle = g; x.fillRect(0, 0, W, H);
  if (lum) { g = x.createRadialGradient(lum[0], lum[1], 20, lum[0], lum[1], lum[2]); g.addColorStop(0, `rgba(${lum[3]},0.35)`); g.addColorStop(1, `rgba(${lum[3]},0)`); x.fillStyle = g; x.fillRect(0, 0, W, H); }
}
function cuir(y0, y1, base, couture) {
  let g = x.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, base[0]); g.addColorStop(1, base[1]); x.fillStyle = g; x.fillRect(0, y0, W, y1 - y0);
  x.fillStyle = 'rgba(0,0,0,0.12)'; for (let k = 0; k < 260; k++) x.fillRect(rnd(k * 3.1) * W, y0 + rnd(k * 1.7) * (y1 - y0), 3, 2);
  if (couture) { x.setLineDash([16, 12]); x.strokeStyle = couture; x.lineWidth = 4; x.beginPath(); x.moveTo(0, y0 + 26); x.lineTo(W, y0 + 26); x.stroke(); x.setLineDash([]); }
}
function fleche(x0, y0, x1, y1, col, w) {
  const an = Math.atan2(y1 - y0, x1 - x0); x.save(); x.strokeStyle = col; x.fillStyle = col; x.lineWidth = w; x.lineCap = 'round'; x.shadowColor = col; x.shadowBlur = 24;
  x.beginPath(); x.moveTo(x0, y0); x.lineTo(x1 - Math.cos(an) * w * 1.5, y1 - Math.sin(an) * w * 1.5); x.stroke();
  x.beginPath(); x.moveTo(x1, y1); x.lineTo(x1 - Math.cos(an - 0.5) * w * 3.2, y1 - Math.sin(an - 0.5) * w * 3.2); x.lineTo(x1 - Math.cos(an + 0.5) * w * 3.2, y1 - Math.sin(an + 0.5) * w * 3.2); x.closePath(); x.fill(); x.restore();
}
function croix(cx, cy, r, a) { x.save(); x.globalAlpha *= a; x.strokeStyle = '#ff3b2f'; x.lineWidth = r * 0.16; x.lineCap = 'round'; x.shadowColor = '#ff3b2f'; x.shadowBlur = 30;
  x.beginPath(); x.moveTo(cx - r, cy - r); x.lineTo(cx + r, cy + r); x.moveTo(cx + r, cy - r); x.lineTo(cx - r, cy + r); x.stroke(); x.restore(); }
function anneau(cx, cy, r, a) { x.save(); x.globalAlpha *= a; x.strokeStyle = C.orange; x.lineWidth = 12; x.shadowColor = C.orange; x.shadowBlur = 30; x.beginPath(); x.arc(cx, cy, r, 0, 7); x.stroke(); x.restore(); }
function semelle(cx, cy, rot, sc) {
  x.save(); x.translate(cx, cy); x.rotate(rot); x.scale(sc, sc);
  let g = x.createLinearGradient(-60, -420, 60, 0); g.addColorStop(0, '#3a4150'); g.addColorStop(1, '#232934'); x.fillStyle = g;   // jambe de pantalon
  x.beginPath(); x.moveTo(-110, -700); x.lineTo(110, -700); x.lineTo(95, -150); x.lineTo(-95, -150); x.closePath(); x.fill();
  x.strokeStyle = 'rgba(255,255,255,0.08)'; x.lineWidth = 6; x.beginPath(); x.moveTo(-40, -680); x.lineTo(-30, -170); x.stroke();
  g = x.createLinearGradient(-120, -180, 160, 60); g.addColorStop(0, '#5a3b26'); g.addColorStop(1, '#2e1d12'); x.fillStyle = g;        // chaussure de cuir
  x.beginPath(); x.moveTo(-105, -190); x.lineTo(100, -190); x.quadraticCurveTo(130, -40, 120, 60); x.quadraticCurveTo(0, 120, -120, 60); x.quadraticCurveTo(-130, -40, -105, -190); x.fill();
  x.strokeStyle = 'rgba(255,220,180,0.25)'; x.lineWidth = 5; x.beginPath(); x.moveTo(-70, -150); x.quadraticCurveTo(0, -120, 70, -150); x.stroke();
  x.fillStyle = '#16100b'; x.beginPath(); x.ellipse(0, 70, 122, 34, 0, 0, 7); x.fill();
  x.restore();
}
function pedale(cx, cy, w, h, appui, lum, etiquette) {
  x.save(); x.translate(cx, cy);
  x.strokeStyle = '#7d8691'; x.lineWidth = w * 0.16; x.lineCap = 'round'; x.beginPath(); x.moveTo(0, -h * 2.4); x.lineTo(0, -h * 0.4 + appui); x.stroke();
  x.translate(0, appui);
  let g = x.createLinearGradient(0, -h / 2, 0, h / 2); g.addColorStop(0, lum ? '#d9dee5' : '#9aa3ae'); g.addColorStop(1, '#4b535e'); x.fillStyle = g;
  x.beginPath(); x.roundRect(-w / 2, -h / 2, w, h, h * 0.18); x.fill();
  x.fillStyle = '#20252c'; for (let k = 0; k < 5; k++) x.fillRect(-w / 2 + w * 0.1, -h / 2 + h * (0.14 + k * 0.16), w * 0.8, h * 0.08);
  if (etiquette) texte(etiquette, 0, -h / 2 - 60, 56, C.creme);
  x.restore();
}

MENACES.brouillard.grosPlan = function (t, s) {
  // la manette des phares en gros plan, la main dessus ; au-dessus, le témoin géant (bleu pleins phares → vert croisement)
  const g1 = sm(b0('geste') - 0.1, b0('geste') + 0.35, t);
  fondGP('#d8dde3', '#2a2018', [540, 260, 900, '255,255,255']);                  // le pare-brise blanc de brouillard en haut
  cuir(520, H, ['#5a3a26', '#1c120c'], 'rgba(244,226,196,0.5)');
  // combiné : témoin géant
  x.save(); x.fillStyle = '#0c0f14'; x.beginPath(); x.roundRect(250, 600, 580, 440, 60); x.fill();
  x.strokeStyle = '#8c939c'; x.lineWidth = 10; x.stroke();
  const col = g1 > 0.5 ? C.vert : C.bleu; x.translate(540, 820); x.shadowColor = col; x.shadowBlur = 70; x.fillStyle = col; x.strokeStyle = col;
  x.beginPath(); x.arc(-40, 0, 120, Math.PI * 0.5, Math.PI * 1.5); x.closePath(); x.fill();
  if (g1 <= 0.5) { x.fillRect(-190, -120, 24, 240); for (let k = 0; k < 5; k++) x.fillRect(110, -110 + k * 50, 170, 24); }
  else { x.lineWidth = 24; x.lineCap = 'round'; for (let k = 0; k < 4; k++) { x.beginPath(); x.moveTo(110, -90 + k * 60); x.lineTo(280, -40 + k * 60); x.stroke(); } }
  x.restore();
  // la manette, qui part de la colonne de direction (bas gauche) ; poussée (pleins phares) puis tirée vers moi
  const an = lerp(-0.42, -0.2, g1);
  x.save(); x.translate(-60, 1640); x.rotate(an);
  let g = x.createLinearGradient(0, -80, 0, 80); g.addColorStop(0, '#9aa2ad'); g.addColorStop(0.5, '#4d5560'); g.addColorStop(1, '#1d2229'); x.fillStyle = g;
  x.beginPath(); x.roundRect(0, -75, 900, 150, 75); x.fill();
  x.fillStyle = '#15191f'; x.beginPath(); x.roundRect(640, -70, 240, 140, 60); x.fill();
  x.strokeStyle = 'rgba(255,255,255,0.25)'; x.lineWidth = 6; for (let k = 0; k < 9; k++) { x.beginPath(); x.moveTo(660 + k * 24, -60); x.lineTo(660 + k * 24, 60); x.stroke(); }
  x.restore();
  g = x.createLinearGradient(0, 1500, 0, H); g.addColorStop(0, '#2a2f37'); g.addColorStop(1, '#0d1014'); x.fillStyle = g; x.beginPath(); x.ellipse(40, 1800, 340, 260, 0, 0, 7); x.fill();   // colonne
  // doigts qui tiennent la manette
  x.save(); x.translate(-60, 1640); x.rotate(an);
  for (let k = 0; k < 4; k++) { const px = 380 + k * 78; g = x.createLinearGradient(px, 40, px + 60, 200); g.addColorStop(0, '#d8a982'); g.addColorStop(1, '#8a5d40'); x.fillStyle = g;
    x.beginPath(); x.roundRect(px, 30, 66, 230 - k * 18, 33); x.fill(); x.fillStyle = 'rgba(255,230,210,0.5)'; x.beginPath(); x.ellipse(px + 33, 60, 16, 10, 0, 0, 7); x.fill(); }
  x.restore();
  if (g1 > 0.05) fleche(860, 1230, 700, 1420, C.orange, 22 * g1 + 0.1);
  if (g1 < 0.95) croix(540, 820, 230, 1 - g1);
};

MENACES.aquaplaning.grosPlan = function (t, s) {
  // le plancher : pédales en gros plan, la chaussure ; en haut, le compteur qui descend doucement
  const g1 = sm(b0('geste') - 0.1, b0('geste') + 0.4, t), lent = sm(b0('geste'), b1('geste'), t);
  fondGP('#3a4a66', '#161c26', [540, 300, 900, '150,180,230']);
  // compteur
  x.save(); x.translate(540, 520); const r = 330;
  let g = x.createRadialGradient(0, -60, 40, 0, 0, r); g.addColorStop(0, '#1d2633'); g.addColorStop(1, '#06080b'); x.fillStyle = g; x.beginPath(); x.arc(0, 0, r, 0, 7); x.fill();
  x.strokeStyle = '#c7ccd3'; x.lineWidth = 16; x.stroke();
  for (let k = 0; k <= 12; k++) { const a = Math.PI * (0.75 + 1.5 * k / 12); x.strokeStyle = k > 9 ? '#ff5a3c' : '#f2d7a8'; x.lineWidth = k % 2 ? 6 : 12;
    x.beginPath(); x.moveTo(Math.cos(a) * (r - 30), Math.sin(a) * (r - 30)); x.lineTo(Math.cos(a) * (r - (k % 2 ? 60 : 85)), Math.sin(a) * (r - (k % 2 ? 60 : 85))); x.stroke();
    if (k % 2 === 0) texte(String(k * 10), Math.cos(a) * (r - 135), Math.sin(a) * (r - 135), 44, '#f4f1ea'); }
  const v = lerp(62, 40, lent) + 1.5 * Math.sin(t * 13) * (1 - g1), a = Math.PI * (0.75 + 1.5 * v / 120);
  x.strokeStyle = '#ff3b2f'; x.lineWidth = 14; x.lineCap = 'round'; x.shadowColor = '#ff3b2f'; x.shadowBlur = 20; x.beginPath(); x.moveTo(0, 0); x.lineTo(Math.cos(a) * (r - 60), Math.sin(a) * (r - 60)); x.stroke();
  x.shadowBlur = 0; x.fillStyle = '#c7ccd3'; x.beginPath(); x.arc(0, 0, 30, 0, 7); x.fill();
  x.restore();
  if (g1 > 0.05) { x.save(); x.globalAlpha = g1; x.strokeStyle = C.orange; x.lineWidth = 18; x.lineCap = 'round'; x.shadowColor = C.orange; x.shadowBlur = 24; x.beginPath(); x.arc(540, 520, 370, Math.PI * (0.75 + 1.5 * 62 / 120), Math.PI * (0.75 + 1.5 * lerp(62, 40, lent) / 120), true); x.stroke(); x.restore(); }
  // plancher et pédales
  g = x.createLinearGradient(0, 960, 0, H); g.addColorStop(0, '#3a414c'); g.addColorStop(1, '#1a1e25'); x.fillStyle = g; x.fillRect(0, 960, W, H - 960);
  x.fillStyle = 'rgba(255,255,255,0.03)'; for (let k = 0; k < 400; k++) x.fillRect(rnd(k * 2.3) * W, 960 + rnd(k * 4.1) * 960, 3, 3);
  const frein = 1 - g1;
  pedale(380, 1430, 330, 190, 40 * frein, frein > 0.5, 'BRAKE');
  pedale(800, 1400, 150, 300, 0, false, '');
  // chaussure : écrase le frein (règle), puis se pose légère sur l'accélérateur et se lève doucement (geste)
  const sx = lerp(400, 790, g1), sy = lerp(1500, 1440, g1) - 90 * lent * g1, rot = lerp(-0.12, 0.08, g1);
  semelle(sx, sy, rot, 1.05);
  if (frein > 0.05) croix(380, 1380, 200, frein);
  if (g1 > 0.3) fleche(960, 1500, 960, 1240, C.orange, 20);
};

MENACES.freinage_devant.grosPlan = function (t, s) {
  // le bas-côté en gros plan : le poteau orange remplit la hauteur, son pare-chocs le passe, je compte
  const g1 = sm(b0('geste') - 0.1, b0('geste') + 0.3, t), passe = sm(b0('geste'), b0('geste') + 0.9, t);
  fondGP('#4f8fd6', '#cfe2f3', [880, 200, 700, '255,240,210']);
  x.fillStyle = '#566b45'; x.fillRect(0, 760, W, 300);                                  // talus
  for (let k = 0; k < 14; k++) { const px = rnd(k) * W, hh = 140 + 120 * rnd(k + 3); x.fillStyle = mix([40, 64, 44], [20, 34, 26], rnd(k + 5)); x.beginPath(); x.moveTo(px - 60, 780); x.lineTo(px, 780 - hh); x.lineTo(px + 60, 780); x.fill(); }
  let g = x.createLinearGradient(0, 1000, 0, H); g.addColorStop(0, '#5a5f66'); g.addColorStop(1, '#2d3036'); x.fillStyle = g; x.fillRect(0, 1000, W, H - 1000);   // chaussée
  x.fillStyle = 'rgba(255,255,255,0.07)'; for (let k = 0; k < 600; k++) x.fillRect(rnd(k * 1.3) * W, 1000 + rnd(k * 2.9) * 920, 4, 3);
  x.fillStyle = '#f2f0ea'; x.beginPath(); x.moveTo(620, 1000); x.lineTo(700, 1000); x.lineTo(1080, 1500); x.lineTo(1080, 1640); x.closePath(); x.fill();   // ligne de rive
  // l'arrière de la voiture de devant, qui file et passe derrière le poteau
  const px = 820;
  const cx = lerp(300, 1020, passe), cy = 900, w = 520, h = 300;
  x.save(); x.translate(cx, cy);
  x.fillStyle = 'rgba(0,0,0,0.35)'; x.beginPath(); x.ellipse(0, h * 0.55, w * 0.55, 30, 0, 0, 7); x.fill();
  g = x.createLinearGradient(0, -h / 2, 0, h / 2); g.addColorStop(0, '#6b7686'); g.addColorStop(1, '#262c35'); x.fillStyle = g; x.beginPath(); x.roundRect(-w / 2, -h * 0.2, w, h * 0.7, 30); x.fill();
  x.fillStyle = '#323a46'; x.beginPath(); x.moveTo(-w * 0.36, -h * 0.2); x.lineTo(-w * 0.26, -h * 0.6); x.lineTo(w * 0.26, -h * 0.6); x.lineTo(w * 0.36, -h * 0.2); x.fill();
  g = x.createLinearGradient(0, -h * 0.6, 0, -h * 0.2); g.addColorStop(0, '#a9bdd4'); g.addColorStop(1, '#4b5b6f'); x.fillStyle = g; x.beginPath(); x.moveTo(-w * 0.3, -h * 0.24); x.lineTo(-w * 0.23, -h * 0.55); x.lineTo(w * 0.23, -h * 0.55); x.lineTo(w * 0.3, -h * 0.24); x.fill();
  for (const sx of [-0.4, 0.4]) { x.fillStyle = '#7a1d1a'; x.beginPath(); x.roundRect(w * sx - 50, -h * 0.08, 100, 44, 12); x.fill(); }
  x.fillStyle = '#e8e4d8'; x.fillRect(-70, h * 0.12, 140, 40); x.fillStyle = '#14181e'; x.fillRect(-w / 2, h * 0.36, w, 40);
  x.restore();
  // le poteau (balise), au premier plan à droite
  const pt = 260, pb = 1240;
  g = x.createLinearGradient(px - 60, 0, px + 60, 0); g.addColorStop(0, '#d9d4c8'); g.addColorStop(0.5, '#ffffff'); g.addColorStop(1, '#a9a49a'); x.fillStyle = g; x.fillRect(px - 55, pt, 110, pb - pt);
  x.fillStyle = '#1c1c1c'; x.fillRect(px - 55, pt + 60, 110, 70);
  x.fillStyle = C.orange; x.shadowColor = C.orange; x.shadowBlur = 40 * g1; x.fillRect(px - 50, pt + 72, 100, 46); x.shadowBlur = 0;
  x.fillStyle = 'rgba(0,0,0,0.3)'; x.beginPath(); x.ellipse(px + 30, pb + 8, 130, 22, 0, 0, 7); x.fill();
  if (g1 > 0.05) fleche(cx + w / 2 + 20, 1080, px - 70, 1080, C.orange, 14 * g1 + 0.1);
  // compte : cercles 1..NC, cadencés comme dans le plan large
  if (g1 > 0.05) { const n = Math.floor(cl((t - s.tc0) / s.tc, 0, NC - 0.001)) + 1;
    x.save(); x.globalAlpha = g1; for (let k = 0; k < NC; k++) { const on = k < n && t >= s.tc0, ccx = 540 + (k - (NC - 1) / 2) * 190, r = 70;
      x.lineWidth = 10; x.strokeStyle = on ? C.orange : 'rgba(244,241,234,0.6)'; x.fillStyle = on ? 'rgba(255,107,26,0.35)' : 'rgba(10,14,20,0.45)'; x.beginPath(); x.arc(ccx, 1560, r, 0, 7); x.fill(); x.stroke();
      texte(String(k + 1), ccx, 1563, 84, on ? C.creme : 'rgba(244,241,234,0.6)'); } x.restore(); }
  else { // règle : les longueurs de voiture barrées, le chronomètre à la place
    x.save(); for (let k = 0; k < 3; k++) { x.strokeStyle = 'rgba(244,241,234,0.8)'; x.lineWidth = 8; x.strokeRect(150 + k * 180, 1500, 150, 70); }
    croix(390, 1535, 140, 1); x.restore();
    x.save(); x.translate(540, 1720); x.strokeStyle = C.orange; x.lineWidth = 12; x.beginPath(); x.arc(0, 0, 80, 0, 7); x.stroke(); x.beginPath(); x.moveTo(0, 0); x.lineTo(0, -60); x.stroke(); x.fillStyle = C.orange; x.fillRect(-18, -112, 36, 22); x.restore(); }
};

MENACES.phares_en_face.grosPlan = function (t, s) {
  // la ligne blanche de droite, à ras de la route ; ses phares en haut à gauche : nets (règle, barrés) puis flous (geste)
  const g1 = sm(b0('geste') - 0.1, b0('geste') + 0.5, t);
  fondGP('#05070c', '#141821', null);
  // asphalte en perspective, granulats
  let g = x.createLinearGradient(0, 500, 0, H); g.addColorStop(0, '#15181e'); g.addColorStop(1, '#2b2f36'); x.fillStyle = g; x.fillRect(0, 500, W, H - 500);
  for (let k = 0; k < 900; k++) { const yy = 500 + Math.pow(rnd(k * 1.9), 0.7) * 1420, sz = 1 + 6 * (yy - 500) / 1420; x.fillStyle = `rgba(${150 + 80 * rnd(k)},${150 + 80 * rnd(k)},${160 + 80 * rnd(k)},${0.12 + 0.12 * rnd(k + 2)})`; x.fillRect(rnd(k * 3.3) * W, yy, sz, sz * 0.7); }
  // la ligne de rive, épaisse au premier plan, qui file vers l'horizon à droite
  const lum = 0.6 + 0.4 * g1;
  x.save(); x.shadowColor = g1 > 0.3 ? C.orange : '#ffffff'; x.shadowBlur = 40 * g1;
  x.fillStyle = `rgba(242,240,234,${lum})`; x.beginPath(); x.moveTo(260, H); x.lineTo(760, H); x.lineTo(1000, 520); x.lineTo(960, 520); x.closePath(); x.fill(); x.restore();
  x.fillStyle = 'rgba(0,0,0,0.18)'; for (let k = 0; k < 160; k++) { const u = rnd(k * 5.1), yy = 520 + u * u * 1400; x.fillRect(lerp(975, 510, u * u) + rnd(k) * lerp(30, 400, u * u), yy, 6 * u + 1, 4 * u + 1); }
  // plots rétroréfléchissants
  for (let k = 0; k < 5; k++) { const u = Math.pow((k + 1) / 6, 1.6), yy = lerp(520, H, u), xx = lerp(940, 230, u), r = lerp(6, 40, u); halo(xx, yy, r * 4, [255, 200, 120], 0.6); x.fillStyle = '#ffd38a'; x.beginPath(); x.ellipse(xx, yy, r, r * 0.5, 0, 0, 7); x.fill(); }
  // ses phares, en haut à gauche
  const I = 1 - 0.6 * g1;
  x.save(); if (g1 > 0.02) x.filter = `blur(${(26 * g1).toFixed(1)}px)`;
  for (const hx of [170, 330]) halo(hx, 470, 420 * I, [230, 240, 255], 0.95 * I);
  x.fillStyle = `rgba(255,255,255,${0.9 * I})`; for (const hx of [170, 330]) { x.beginPath(); x.ellipse(hx, 470, 46, 30, 0, 0, 7); x.fill(); }
  x.restore();
  if (g1 < 0.95) croix(250, 470, 200, 1 - g1);
  if (g1 > 0.05) { x.save(); x.globalAlpha = g1; fleche(600, 1760, 900, 760, C.orange, 22); x.restore(); }
};

// ---------------- forme des 3 premières secondes (h 4/12 : « pas le level face à la concurrence » sur Instagram)
// Comparaison image par image des virales du même créneau (planches 0-3 s, essais_2026-12-03.md) : question en titre
// en haut dès l'image 0 (4 virales sur 6, et la pince), objet plein cadre à l'image 0, un changement net à chaque phrase.
const QUESTIONS = { phares_en_face: 'LOOK AT HIS LIGHTS OR AWAY?', brouillard: 'HIGH BEAMS IN FOG?', aquaplaning: 'BRAKE OR NOT?', freinage_devant: 'HOW CLOSE IS TOO CLOSE?' };
const DEBUTS = (() => {                                     // une poussée par ligne de sous-titres (2 à 4 mots), comme les virales
  const out = []; let cur = [];
  MOTS.forEach((w) => { cur.push(w); if (/[.,?!]$/.test(w[2]) || cur.length >= 4) { out.push(cur[0][0]); cur = []; } });
  if (cur.length) out.push(cur[0][0]);
  return out.filter(v => v > 0.3);
})();
function poussee(t) {                                       // poussée de 7 % au début de chaque phrase, relâchée en 0,35 s
  let d = 99; for (const v of DEBUTS) if (v <= t) d = t - v;
  return d < 1.2 ? 0.10 * Math.exp(-d / 0.3) : 0;
}
function question(t) {
  const q = PLAN.question || QUESTIONS[PLAN.menace]; if (!q || enGrosPlan(t)) return;
  const a = 1 - sm(b0('regle') - 0.3, b0('regle'), t); if (a <= 0) return;
  x.save(); x.globalAlpha = a; x.font = '900 70px Inter, Arial, sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle';
  const w = Math.min(1000, x.measureText(q).width + 80), sc = Math.min(1, 1000 / (x.measureText(q).width + 80));
  x.translate(540, 250); x.scale(sc, sc);
  x.fillStyle = 'rgba(10,14,20,0.88)'; x.beginPath(); x.roundRect(-w / sc / 2, -62, w / sc, 124, 24); x.fill();
  x.strokeStyle = C.orange; x.lineWidth = 7; x.stroke();
  x.fillStyle = C.creme; x.fillText(q, 0, 4); x.restore();
}

// ---------------- boucle
const M = MENACES[PLAN.menace];
if (!M) throw new Error('menace inconnue : ' + PLAN.menace);
const D = DECORS[PLAN.heure || M.heure];
function etat(t) {
  const s = { V: 26, ox: 0, yaw: 0, roll: 0, stare: 0, look: 0, hb: 0, I: 0, veil: 0, sway: 0, lum: 0, after: 0, flou: 0 };
  M.etat(t, s); return s;
}
function regard(t, s) {
  let gx = 0, gy = 0;
  if (s.cible && (s.stare > 0.001)) { const [lx, ly] = s.cible({ vx: 540, hz: HZ0, roll: 0 }); gx += s.stare * cl(540 - lx, -260, 260) * 0.75; gy += s.stare * cl(700 - ly, -40, 200) * 0.6; }
  gx -= 170 * (s.ligne || 0); gy -= 70 * (s.ligne || 0);
  gy += 40 * (s.loin || 0);
  gx += (s.yaw || 0) * F;
  const tremble = 1.6 * Math.sin(t * 3.7) + 0.8 * Math.sin(t * 6.1);
  return { vx: 540 + gx, hz: HZ0 + gy + tremble - 30 * (s.nez || 0), roll: s.roll || 0 };
}
window.DUR = END;
window.draw = function (t) {
  const s = etat(t), R = regard(t, s);
  x.setTransform(1, 0, 0, 1, 0, 0); x.fillStyle = '#000'; x.fillRect(0, 0, W, H);
  if (enGrosPlan(t) && M.grosPlan) {                       // second plan : l'objet du geste plein cadre, entrée en poussée
    const k = (1.07 - 0.07 * sm(GP.a, GP.a + 0.35, t)) * (1 + poussee(t));
    x.save(); x.translate(540, 960); x.scale(k, k); x.translate(-540, -960); M.grosPlan(t, s); x.restore();
    ambiance(s, t, D); sousTitres(t);
    const f = sm(END - 0.25, END, t); if (f > 0) { x.fillStyle = `rgba(0,0,0,${f})`; x.fillRect(0, 0, W, H); }
    return;
  }
  let Z = s.zoom || { k: 1, cx: 540, cy: 900 };
  const o = 1 - sm(0, 1.6, t);                              // image 0 : la menace plein cadre, puis recul (virales : mouvement 0-3 s)
  if (o > 0 && s.cible) { const [tx, ty] = s.cible(R); Z = { k: Z.k * (1 + 0.9 * o), cx: lerp(Z.cx, cl(tx, 200, 880), o), cy: lerp(Z.cy, cl(ty, 300, 1100), o) }; }
  Z = { ...Z, k: Z.k * (1 + poussee(t)) };          // la caméra pousse vers l'objet du moment
  x.save(); x.translate(Z.cx, Z.cy); x.scale(Z.k, Z.k); x.translate(-Z.cx, -Z.cy);
  x.save(); x.translate(540, R.hz); x.rotate(s.bascule || 0); x.translate(-540, -R.hz);   // la route bascule quand la voiture glisse
  ciel(R, s, D, t); route(R, s, t, D); if (M.monde) M.monde(R, s, t); pluie(R, s, t, D); if (M.voile) M.voile(R, s, t); ligneNette(R, s, t); regardLoin(R, s, t);
  x.restore();
  pareBrise(s, t, D); interieur(t, s, R, D);
  x.restore();
  ambiance(s, t, D);
  if (s.loupe && s.loupe.a > 0.01) loupe(s, t);
  question(t); sousTitres(t);
  const f = sm(END - 0.25, END, t); if (f > 0) { x.fillStyle = `rgba(0,0,0,${f})`; x.fillRect(0, 0, W, H); }
};
const s0 = etat(0);
window.timeline = () => ({ dur: END, menace: PLAN.menace, aveugle: window.AVEUGLE(), events: M.evenements(etat(b0('fin'))).concat(M.grosPlan ? [['coupe', GP.a], ['coupe', GP.b]] : []).map(([name, t]) => ({ name, t: +t.toFixed(3) })).concat([{ name: 'end', t: END }]) });
window.AVEUGLE = () => ({ instants: M.instants(s0).map(v => +v.toFixed(2)), attendu: M.aveugle });
})();
