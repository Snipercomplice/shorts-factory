// Moteur réalisateur, côté image : monte un film Canvas à partir d'un découpage (tools/moteur_realisateur.py) et d'un
// module OBJET propre au sujet. Le moteur décide QUAND et COMMENT on voit (plans, caméra, coupe, nuit éclairée par
// l'objet, jauge, creux puis pic, textes, carton) ; le module OBJET décide seulement À QUOI l'objet ressemble dans
// chaque état. Usage : film_moteur.html, écrit par `python3 tools/moteur_realisateur.py film fiche.json`, inclut dans
// l'ordre univers_canvas.js (aides de dessin), window.DECOUPAGE (JSON), ce fichier, puis objet.js du sujet, puis
// `REALISATEUR.demarrer()` (window.DECOUPAGE est posé AVANT ce fichier). Rendu : node tools/rendu_html.mjs film_moteur.html muet.mp4 --timeline timeline.json.
//
// Contrat du module (objet.js définit `const OBJET = {...}`), coordonnées monde 1080×1920 :
//   exterieur(t, s)   l'objet vu de dehors, gros plan (obligatoire) ; la caméra et la nuit sont posées par le moteur
//   coupe(t, s)       l'intérieur de l'objet, le mécanisme caché (obligatoire : coupe de l'objet, 7/7 Reels percés)
//   lumiere(s)        {x, y, r, couleur} : la source de lumière, qui EST l'objet ou le danger (nuit éclairée par l'objet)
//   danger            {x, y} : d'où part l'éclat du pic (facultatif, défaut = lumiere)
//   cadres            {ouverture, croyance, montee, geste, coupe} : [cx, cy] où regarde la caméra (facultatif)
//   etiquettes        [{texte, ax, ay, lx, ly, phase}] étiquettes fines en coordonnées monde (facultatif)
//   ancres            {nom: (s, phase) => [x, y] | null} : où est chaque chose nommée, pour les étiquettes du chef
//   jauge(t, s, a)    la jauge propre au sujet (vue de dessus + %, …), en coordonnées écran, alpha a (facultatif)
//   points            {resultat: [x, y]} : point du geste qui conclut (loupe ou poussée de caméra) (facultatif)
//   inserts           {pic(t, s, R), resultat(t, s, R), resultatTexte(s)} : la CONSÉQUENCE au pic (compte-tours qui
//                     s'emballe…) et le détail du résultat (goupille qui se verrouille), dessinés en (0, 0) dans un
//                     cercle de rayon R ; le moteur décide où et quand (insert du pic en haut, loupe du résultat)
// L'état `s` passé aux deux fonctions (tout est calculé par le moteur à partir du découpage) :
//   s.phase  'ouverture' | 'croyance' | 'mecanisme' | 'montee' | 'geste'
//   s.menace 0 (sûr) → 1 (le danger est arrivé) ; monte par crans calés sur les mots appuyés, retombe au résultat
//   s.pas, s.depuisPas   nombre de crans passés et secondes depuis le dernier (pour un ressort à chaque cran)
//   s.croyance 0→1 (la croyance jouée, plan B) · s.revele 0→1 (le mécanisme montré, plan C)
//   s.geste 0→1 (le geste, plan E) · s.resultat 0→1 (l'état sûr) · s.pic 0→1 (éclat du temps fort, décroît)
//   s.lumiere 0→1 (creux : baisse) · s.k(nom) progression 0→1 d'un événement nommé du découpage (ressort compris)
// Fiche « jour » / « sous_titres_y » (facultatives, nouvelle forme h 19/11) : pas de nuit, vignette légère, sous-titres à y donné.
// RÈGLES tenues ici, pas dans chaque film (recette du 17/11) : aucun décor de jour (la nuit recouvre tout sauf la lumière de l'objet),
// aucune mascotte dessinée par le moteur, jauge visible de 0,1 s au résultat, orange seulement sur le mot appuyé,
// textes hors du cinquième bas (y < 1536), au plus deux choses à lire à la fois.
(function () {
  const D = window.DECOUPAGE, W = 1080, H = 1920;
  const RED = '#E8343A', ICE = '#DCE6F2', LINE = 'rgba(220,230,242,0.85)';
  const MUET = !!window.MUET || /muet/.test(location.search);
  const sm = (a, b, x) => { const u = cl((x - a) / (b - a)); return u * u * u * (u * (u * 6 - 15) + 10); };
  const ev = {}; D.events.forEach(e => { (ev[e.name] = ev[e.name] || []).push(e.t); });
  const plan = t => D.plans.find(p => t >= p.a && t < p.b) || D.plans[D.plans.length - 1];
  const ressort = (t, t0, d = 8, f = 18) => t < t0 ? 0 : Math.exp(-(t - t0) * d) * Math.cos((t - t0) * f);

  function menace(t) {
    let m = D.menace.depart;
    for (const p of D.menace.crans) m += p.d * sm(p.t - 0.04, p.t + 0.28, t);
    const [r0, r1] = D.resultat;
    const ra = D.resultat_anim || [r1 - 0.45, r1];
    return cl(m) * (1 - sm(ra[0], ra[1], t));
  }
  function etat(t) {
    const p = plan(t), passes = D.menace.crans.filter(c => c.t <= t);
    const last = passes.length ? passes[passes.length - 1].t : -9;
    const span = (k, a, b) => D[k] ? sm(D[k][0], D[k][1], t) : 0;
    const picK = t < D.pic - 0.02 || t >= D.apres_pic ? 0 : Math.exp(-(t - D.pic) * 1.6) * 0.8 + 0.2 * (0.5 + 0.5 * Math.sin((t - D.pic) * 9));
    return {
      t, phase: p.type, plan: p.id, menace: menace(t), pas: passes.length, depuisPas: t - last, ressortPas: ressort(t, last),
      croyance: span('croyance'), revele: span('revele'), geste: span('geste'), resultat: sm(...(D.resultat_anim || [D.resultat[1] - 0.4, D.resultat[1]]), t),
      pic: picK, depuisPic: t - D.pic, lumiere: courbe(D.lumiere, t),
      k: (nom, i = 0, d = 0.3) => ev[nom] ? sm(ev[nom][i] - 0.04, ev[nom][i] + d, t) : 0,
      ressort: (nom, i = 0) => ev[nom] ? ressort(t, ev[nom][i]) : 0,
    };
  }
  function courbe(pts, t) { return curve(pts, t); }

  // ---------------------------------------------------------------- caméra
  function camera(t, p, s) {
    let c = (OBJET.cadres && OBJET.cadres[p.type]) || [540, 960];
    let z = courbe(p.zoom, t);
    // le résultat se voit en gros plan : la caméra va au point du résultat (OBJET.points.resultat) pendant qu'il se fait
    const pr = OBJET.points && OBJET.points.resultat;
    if (pr && p.type === 'geste' && !(OBJET.inserts && OBJET.inserts.resultat)) { const k = sm(D.resultat[1] - 0.9, D.resultat[1] - 0.1, t) * (1 - sm(D.textes.carton ? D.textes.carton.a : D.dur, D.dur, t) * 0.6);
      c = [lerp(c[0], pr[0], k), lerp(c[1], pr[1], k)]; z = z * (1 + 0.32 * k); }
    // accent de caméra sur chaque cran (mot appuyé) : 2 % de poussée qui retombe, l'image « tape » avec la voix
    const accent = 0.02 * Math.exp(-s.depuisPas * 7) * (s.phase === 'mecanisme' ? 0.5 : 1);
    let sx = 0, sy = 0, punch = 0;
    if (s.pic > 0) { sx = Math.sin(t * 91) * s.pic * 16; sy = Math.cos(t * 77) * s.pic * 11; punch = 0.07 * Math.exp(-(t - D.pic) * 5); }
    const zz = z * (1 + accent) + punch;
    g.translate(540 + sx, 960 + sy); g.scale(zz, zz); g.translate(-c[0], -c[1]);
  }

  // ---------------------------------------------------------------- nuit éclairée par l'objet
  let nuitCv = null;
  function nuit(s, fort = 1) {
    if (D.jour) return;                                     // fiche « jour » : décor de jour, l'objet n'éclaire plus la nuit (nouvelle forme, h 19/11)
    const L = OBJET.lumiere(s); if (!nuitCv) { nuitCv = document.createElement('canvas'); nuitCv.width = W; nuitCv.height = H; }
    const n = nuitCv.getContext('2d'), m = g.getTransform();
    const p = m.transformPoint(new DOMPoint(L.x, L.y)), r = L.r * Math.hypot(m.a, m.b);
    const lum = s.lumiere, k = (D.nuit_forte ? (0.78 - 0.18 * lum) : 0.5 * (1 - lum)) * fort;   // h 17:07 « pas assez éveillé » : on n'assombrit plus le dessin, seul le creux baisse la lumière
    n.setTransform(1, 0, 0, 1, 0, 0); n.globalCompositeOperation = 'source-over'; n.clearRect(0, 0, W, H);
    n.fillStyle = `rgba(2,3,6,${k})`; n.fillRect(0, 0, W, H);
    n.globalCompositeOperation = 'destination-out';
    const gr = n.createRadialGradient(p.x, p.y, 0, p.x, p.y, r * (0.75 + 0.35 * lum));
    gr.addColorStop(0, 'rgba(0,0,0,1)'); gr.addColorStop(0.45, 'rgba(0,0,0,0.75)'); gr.addColorStop(1, 'rgba(0,0,0,0)');
    n.fillStyle = gr; n.fillRect(0, 0, W, H);
    g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(nuitCv, 0, 0);
    g.globalCompositeOperation = 'lighter'; g.globalAlpha = 0.22 * lum;
    g.fillStyle = rad(p.x, p.y, 0, r * 0.6, [[0, L.couleur], [1, 'rgba(0,0,0,0)']]); g.fillRect(0, 0, W, H); g.restore();
  }
  function vignette(k = 0.6) { g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = rad(540, 820, 380, 1250, [[0, 'rgba(3,5,8,0)'], [1, `rgba(3,5,8,${k})`]]); g.fillRect(0, 0, W, H); g.restore(); }
  function grain(seed, a = 0.045) { g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = a; for (let i = 0; i < 700; i++) { g.fillStyle = i % 2 ? '#FFFFFF' : '#000000'; g.fillRect(rnd(seed * 7 + i) * W, rnd(seed * 13 + i * 3) * H, 2, 2); } g.restore(); }

  // ---------------------------------------------------------------- temps fort : le cadre casse
  function pic(t, s) {
    if (s.pic <= 0) return;
    const d = OBJET.danger || OBJET.lumiere(s), m = g.getTransform(), p = m.transformPoint(new DOMPoint(d.x, d.y));
    g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'lighter';
    g.fillStyle = rad(p.x, p.y, 0, 1500, [[0, `rgba(255,60,50,${0.95 * s.pic})`], [0.5, `rgba(200,30,30,${0.55 * s.pic})`], [1, 'rgba(120,0,0,0)']]); g.fillRect(0, 0, W, H);
    const fl = Math.max(0, 1 - (t - D.pic) / 0.12); g.fillStyle = `rgba(255,240,235,${0.85 * fl})`; g.fillRect(0, 0, W, H);
    g.restore();
  }

  // ---------------------------------------------------------------- inserts : la conséquence au pic, la loupe du résultat
  function cercle(cx, cy, R, a, f, texte) {
    if (a < 0.01) return; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = a;
    g.fillStyle = 'rgba(8,6,6,0.88)'; g.beginPath(); g.arc(cx, cy, R + 14, 0, TAU); g.fill();
    g.save(); g.beginPath(); g.arc(cx, cy, R, 0, TAU); g.clip(); g.translate(cx, cy); f(R); g.restore();
    g.strokeStyle = LINE; g.lineWidth = 3; g.beginPath(); g.arc(cx, cy, R + 14, 0, TAU); g.stroke();
    if (texte) { g.font = '600 28px Inter, Arial, sans-serif'; g.fillStyle = LINE; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(texte, cx, cy + R + 46); }
    g.restore();
  }
  function inserts(t, s) {
    const I = OBJET.inserts; if (!I) return;
    if (I.pic) cercle(540, 250, 150, sm(D.pic - 0.02, D.pic + 0.06, t) * (t < D.apres_pic ? 1 : 0), R => I.pic(t, s, R));
    if (I.resultat) { const fin = D.textes.carton ? D.textes.carton.a : D.dur;
      cercle(800, 1110, 140, sm(D.resultat[1] - 0.75, D.resultat[1] - 0.45, t) * (1 - sm(fin - 0.1, fin + 0.2, t)), R => I.resultat(t, s, R), I.resultatTexte && I.resultatTexte(s)); }
  }

  // ---------------------------------------------------------------- jauge de menace (T2)
  function jauge(t, s) {
    const J = D.jauge, a = sm(J.a, J.a + 0.35, t) * (1 - sm(J.b, J.b + 0.4, t)); if (a < 0.01) return;
    if (OBJET.jauge) { g.save(); g.setTransform(1, 0, 0, 1, 0, 0); OBJET.jauge(t, s, a); g.restore(); return; }   // l'objet dessine sa jauge, le moteur décide quand
    const ins = OBJET.inserts && OBJET.inserts.pic ? sm(D.pic - 0.02, D.pic + 0.06, t) * (t < D.apres_pic ? 1 : 0) : 0;   // l'insert du pic prend le haut : la jauge descend sous lui
    const marge = 1 - s.menace, x = 300, y = 330 + 160 * ins, w = 480, rouge = marge < J.seuil;
    g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = a;
    g.font = '600 28px Inter, Arial, sans-serif'; g.fillStyle = LINE; g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillText(J.nom, x, y - 40);
    g.strokeStyle = 'rgba(220,230,242,0.4)'; g.lineWidth = 2; g.strokeRect(x, y, w, 18);
    g.fillStyle = rouge ? RED : ICE; g.fillRect(x + 3, y + 3, (w - 6) * cl(marge), 12);
    if (rouge) { g.globalAlpha = a * (0.5 + 0.5 * Math.sin(t * 14)); g.strokeStyle = RED; g.strokeRect(x - 4, y - 4, w + 8, 26); }
    g.restore();
  }

  // ---------------------------------------------------------------- textes
  function tag(e, a) {
    if (a < 0.01 || MUET) return; g.save(); g.globalAlpha = a; g.strokeStyle = LINE; g.fillStyle = LINE; g.lineWidth = 2.5;
    g.beginPath(); g.arc(e.ax, e.ay, 7, 0, TAU); g.fill(); g.beginPath(); g.moveTo(e.ax, e.ay); g.lineTo(e.lx, e.ly); g.stroke();
    g.font = '600 30px Inter, Arial, sans-serif'; g.textBaseline = 'middle'; g.textAlign = e.lx < e.ax ? 'right' : 'left';
    g.fillText(e.texte, e.lx + (e.lx < e.ax ? -12 : 12), e.ly); g.restore();
  }
  function question(t) {
    const Q = D.textes.question; if (!Q || MUET) return; const a = sm(Q.a, Q.a + 0.3, t) * (1 - sm(Q.b - 0.4, Q.b, t)); if (a < 0.01) return;
    g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = a; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.font = '700 50px Inter, Arial, sans-serif'; if (D.jour) { g.lineJoin = 'round'; g.strokeStyle = 'rgba(5,8,12,0.8)'; g.lineWidth = 11; g.strokeText(Q.texte, 540, 190); }   // de jour, sur le ciel : contour sombre
    g.fillStyle = ICE; g.fillText(Q.texte, 540, 190);
    g.strokeStyle = 'rgba(220,230,242,0.4)'; g.lineWidth = 2; g.beginPath(); g.moveTo(300, 236); g.lineTo(780, 236); g.stroke(); g.restore();
  }
  function autorite(t) {
    const A = D.textes.autorite; if (!A || MUET) return; const a = sm(A.a, A.a + 0.4, t) * (1 - sm(A.b - 0.3, A.b, t)) * 0.75; if (a < 0.01) return;
    g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = a; g.font = '600 26px Inter, Arial, sans-serif'; g.fillStyle = LINE; g.textAlign = 'center';
    g.fillText(A.texte, 540, 1340); g.restore();
  }
  function carton(t) {
    const C = D.textes.carton; if (!C || MUET) return; const a = sm(C.a, C.a + 0.3, t); if (a < 0.01) return;
    const sc = 0.94 + 0.06 * sm(C.a, C.a + 0.4, t);
    g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = `rgba(4,6,9,${0.45 * a})`; g.fillRect(0, 0, W, H); g.globalAlpha = a; g.translate(540, 1000); g.scale(sc, sc);
    g.strokeStyle = 'rgba(220,230,242,0.55)'; g.lineWidth = 2.5; g.beginPath(); g.moveTo(-400, -170); g.lineTo(400, -170); g.moveTo(-400, 170); g.lineTo(400, 170); g.stroke();
    g.textAlign = 'center'; g.textBaseline = 'middle';
    C.lignes.forEach((l, i) => { g.fillStyle = i ? '#FFFFFF' : CREAM; let px = i ? 116 : 110; g.font = `${i ? 900 : 800} ${px}px Inter, Arial, sans-serif`;
      const w = g.measureText(l).width; if (w > 880) { px = Math.floor(px * 880 / w); g.font = `${i ? 900 : 800} ${px}px Inter, Arial, sans-serif`; }   // une ligne longue rapetisse, elle ne sort jamais du cadre
      g.fillText(l, 0, C.lignes.length === 1 ? 0 : (i ? 78 : -70)); });
    g.restore();
  }
  function sousTitre(str, t, a, b) {
    const al = sm(a, a + 0.05, t) * (1 - sm(b - 0.05, b, t)); if (al < 0.01) return;
    const pp = 1 + 0.10 * (1 - sm(a, a + 0.16, t)), size = 76, y = D.sous_titres_y || 1440, gap = size * 0.3;
    const words = []; str.split('*').forEach((p, i) => p.split(' ').forEach(w => { if (w) words.push([w, i % 2 === 1]); }));
    g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.font = `800 ${size}px Inter, Arial, sans-serif`; g.textBaseline = 'middle'; g.textAlign = 'left'; g.lineJoin = 'round';
    const ws = words.map(([w]) => g.measureText(w).width), Wd = ws.reduce((s, v) => s + v, 0) + gap * (words.length - 1), sc = Math.min(pp, 960 / Wd);
    g.translate(540, y); g.scale(sc, sc); g.globalAlpha = al;
    const each = f => { let x = -Wd / 2; words.forEach(([w, hi], k) => { f(w, hi, x); x += ws[k] + gap; }); };
    g.shadowColor = 'rgba(0,0,0,0.5)'; g.shadowBlur = 20; g.shadowOffsetY = 5; g.strokeStyle = '#05080C'; g.lineWidth = 12;
    each((w, hi, x) => g.strokeText(w, x, 0)); g.shadowColor = 'transparent';
    each((w, hi, x) => { g.fillStyle = hi ? ORANGE : '#FFFFFF'; g.fillText(w, x, 0); });
    g.restore();
  }

  // ---------------------------------------------------------------- un plan
  function vue(t, p, s, quoi) {
    g.save(); camera(t, p, s);
    if (quoi === 'coupe') OBJET.coupe(t, s); else OBJET.exterieur(t, s);
    (OBJET.etiquettes || []).filter(e => e.phase === p.type).forEach(e => tag(e, sm(p.a + 0.5, p.a + 0.9, t) * (1 - sm(p.b - 0.35, p.b, t))));
    // étiquettes décidées par le chef : sur la chose, au mot qui la nomme (OBJET.ancres[nom](s) → [x, y] ou null)
    (D.textes.etiquettes || []).forEach(e => {
      if (t < e.a - 0.01 || t > e.b + 0.3) return;
      const f = OBJET.ancres && OBJET.ancres[e.ancre]; if (!f) throw new Error(`ancre manquante : ${e.ancre}`);
      const xy = f(s, p.type); if (!xy) return;
      // côté de l'étiquette : celui où le texte tient dans l'écran (la caméra peut zoomer : on mesure en coordonnées écran)
      const m = g.getTransform(), z = Math.hypot(m.a, m.b); g.save(); g.font = '600 30px Inter, Arial, sans-serif'; const tw = (g.measureText(e.texte).width + 12) * z; g.restore();
      const tient = dx => { const q = m.transformPoint(new DOMPoint(xy[0] + dx, xy[1])); return dx > 0 ? q.x + tw < 1040 : q.x - tw > 40; };
      let gauche = xy[0] > 560; if (!tient(gauche ? -170 : 170) && tient(gauche ? 170 : -170)) gauche = !gauche;
      const lx = xy[0] + (gauche ? -170 : 170);
      // l'étiquette évite le haut (question, jauge, insert : y < 520) et la bande des sous-titres et le cinquième bas (y > 1330)
      const haut = D.sous_titres_y ? D.sous_titres_y + 100 : 520;   // sous-titres en haut : les étiquettes passent dessous
      let ly = xy[1] - 130; if (ly < haut) ly = xy[1] + 130; if (ly > 1330) ly = Math.min(1300, xy[1] - 60);
      const carton = D.textes.carton ? sm(D.textes.carton.a - 0.1, D.textes.carton.a + 0.1, t) : 0;
      tag({ texte: e.texte, ax: xy[0], ay: xy[1], lx, ly }, sm(e.a, e.a + 0.2, t) * (1 - sm(e.b - 0.2, e.b, t)) * (1 - carton));
    });
    nuit(s, quoi === 'coupe' ? 0.7 : 1);
    pic(t, s);
    g.restore();
  }
  function draw(t) {
    g.setTransform(1, 0, 0, 1, 0, 0); g.filter = 'none'; g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.fillStyle = '#000'; g.fillRect(0, 0, W, H);
    const p = plan(t), s = etat(t);
    if (p.type === 'mecanisme') {
      const w = sm(p.a, p.a + 0.45, t);                       // la coupe entre par un volet (l'objet s'ouvre), pas par un fondu
      if (w < 1) vue(t, D.plans[D.plans.indexOf(p) - 1] || p, s, 'exterieur');
      g.save(); g.beginPath(); g.rect(0, 0, W * w + 2, H); g.clip(); g.fillStyle = '#06080B'; g.fillRect(0, 0, W, H); vue(t, p, s, 'coupe'); g.restore();
      if (w > 0 && w < 1) { g.save(); g.fillStyle = 'rgba(230,240,255,0.55)'; g.fillRect(W * w - 2, 0, 4, H); g.restore(); }
    } else vue(t, p, s, 'exterieur');
    inserts(t, s); jauge(t, s); question(t); autorite(t); carton(t);
    vignette(D.jour ? 0.25 : 0.6); grain(Math.floor(t * 12));
    if (!MUET) D.textes.sous_titres.forEach(([a, b, l]) => sousTitre(l, t, a, b));
  }

  window.REALISATEUR = {
    etat, demarrer() {
      window.DUR = D.dur; window.SHOTS = D.plans.map(p => p.a).concat([D.dur]); window.COUPES = D.coupes;
      window.timeline = () => ({ dur: D.dur, events: D.events.map(e => ({ name: e.name, t: Math.max(0, e.t) })).sort((a, b) => a.t - b.t) });
      window.draw = draw; draw(0);
    }
  };
})();
