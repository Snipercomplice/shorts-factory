// Moteur de mouvement commun (h 24/11 « pixel perfect tout le temps » ; plan validé par h : des pièces fixes, pas un mouvement
// refait à chaque film). Extrait du Reel « main à midi » v4 (essais/main_midi/film.html et ab/impact.html, PR #604), dont les
// corrections viennent de recherche/fluidite_mains_2026-11-24/analyse.md : le cerveau dit « amateur » quand un objet saute de
// 70 px par image sans flou, quand un ralenti s'arrête net, quand un bras tourne d'un bloc sans que le poignet et les doigts suivent.
// Tout est une fonction PURE du temps : draw(t) reste rendable image par image par tools/rendu_html.mjs.
//
// Usage, dans un film.html (chemin relatif depuis essais/<film>/) :
//   <script src="../../tools/mouvement.js"></script>
//   const M = Mouvement;
//   // 1. ralenti qui ne s'arrête jamais : vitesse de lecture 1 → 0,09 en rampe, puis dérive lente (jamais 0)
//   const tau = M.horloge(M.vitesse({ B: 8.2, lent: 0.09, pente: 0.05 }), DUR);   // tau(c) = temps de l'action au temps film c
//   // 2. ouverture en une image avec dépassement amorti, écrasement à volume constant
//   const k = M.ouvre(tau(c) - 8.2, 0.025);  const [sx, sy] = M.ecrase(M.ressort(tau(c) - 8.2 - 0.025));
//   // 3. articulations qui suivent : chaque doigt part avec un retard, le poignet casse puis revient
//   const doigt = i => M.retard(x, i, 0.025, 0.22);  const pli = M.poignet(x);
//   // 4. approche vers l'objectif : l'échelle vaut 1/z (le looming qui accélère), jamais une échelle linéaire
//   const s = M.approche(u, 1, 0.17);  const grossit = M.looming(c, t0, 1.6, 0.75);
//   // 5. tremblement en bruit (somme de sinus incommensurables) × trauma², qui s'éteint ; caméra qui pousse en continu
//   const cam = M.camera(c, DUR, { choc: 8.2, s: tau(c) - 8.2 });   // {x, y, r, s} à appliquer à tout le canevas
//   // 6. flou de mouvement : moyenne de N sous-images sur un demi-intervalle (obturateur 180°), seulement autour des gestes vifs
//   window.draw = t => M.flou(OUT, SCN, scene, t, { n: M.besoinFlou(t, [[7.9, 8.9]]) ? 10 : 1 });
// Contrôle : tools/controle_video.py mesure sur la vidéo rendue les à-coups, les sauts sans flou (> 24 px par image) et les
// plages figées ; tools/export.sh refuse le film si l'un échoue. Démo et test : essais/mouvement/demo.html.
// Règles : rien n'apparaît ni ne s'arrête sec (entrées et sorties par ressort, fondu ou poussée) ; un mouvement vif a toujours
// son flou ; un ralenti dérive toujours ; un choc par film au plus en tremblement « gros » (tools/impact_canvas.js pour le gel).
(function () {
  const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, t) => a + (b - a) * t;
  const sm = (a, b, x) => { const u = cl((x - a) / (b - a)); return u * u * (3 - 2 * u); };
  const ease = (a, b, x) => { const u = cl((x - a) / (b - a)); return u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; };
  const decel = (a, b, x) => 1 - Math.pow(1 - cl((x - a) / (b - a)), 3);
  // bruit doux : somme de sinus incommensurables (jamais Math.random() par image : le rendu doit être reproductible)
  const bruit = (x, s = 0) => Math.sin(x * 1.7 + s) * 0.5 + Math.sin(x * 2.9 + s * 2.3) * 0.3 + Math.sin(x * 5.3 + s * 0.7) * 0.2;

  // ---- 1. temps : vitesse de lecture et horloge de l'action ----
  // vitesse(c) : 1 jusqu'à B + attaque, rampe cubique vers `lent` en `rampe` s, puis dérive `pente` par seconde (jamais 0)
  function vitesse({ B, lent = 0.09, attaque = 0.09, rampe = 0.24, pente = 0.05, reprise = null }) {
    return c => {
      if (c < B + attaque) return 1;
      if (c < B + attaque + rampe) return lerp(1, lent, 1 - Math.pow(1 - (c - B - attaque) / rampe, 3));
      let v = lent + pente * (c - B - attaque - rampe);
      if (reprise) v = lerp(v, 1, ease(reprise[0], reprise[1], c));   // retour à vitesse normale, sans à-coup
      return v;
    };
  }
  // horloge(vitesse, DUR) : tau(c) = ∫ vitesse, tabulée à 600 pas par seconde (interpolée)
  function horloge(v, DUR, pas = 600) {
    const tab = []; let tau = 0;
    for (let i = 0; i <= DUR * pas + 60; i++) { tab.push(tau); tau += v(i / pas) / pas; }
    return c => { const f = cl(c, 0, DUR + 0.09) * pas, i = Math.floor(f); return lerp(tab[i], tab[Math.min(i + 1, tab.length - 1)], f - i); };
  }

  // ---- 2. ouverture, ressort, écrasement ----
  // ouvre(s, d) : 0 → 1 en d secondes d'action, attaque franche (puissance 0,6), 0 avant
  const ouvre = (s, d = 0.025, p = 0.6) => s <= 0 ? 0 : s >= d ? 1 : Math.pow(s / d, p);
  // ressort(s) : oscillation amortie qui part de 0 (dépassement), pour s ≥ 0 ; amorti 14 /s, pulsation 55 rad/s par défaut
  const ressort = (s, amorti = 14, puls = 55) => s <= 0 ? 0 : Math.exp(-s * amorti) * Math.sin(s * puls);
  // ecrase(o, a) : [sx, sy] à volume constant (squash & stretch ±a)
  const ecrase = (o, a = 0.07) => [1 + a * o, 1 - a * o];
  // arrive(t, t0, d, depasse) : entrée d'un objet 0 → 1 avec léger dépassement (jamais une apparition sèche)
  const arrive = (t, t0, d = 0.35, depasse = 0.08) => { const u = cl((t - t0) / d); return u <= 0 ? 0 : u >= 1 ? 1 + depasse * ressort(t - t0 - d, 9, 18) : 1 - Math.pow(1 - u, 3) * (1 - depasse * Math.sin(u * Math.PI)); };

  // ---- 3. articulations qui suivent (follow-through, overlap) ----
  // retard(x, i, pas, duree) : progression 0-1 du i-ème maillon, qui part `pas` après le précédent (doigts, mèches, câbles)
  const retard = (x, i, pas = 0.025, duree = 0.22) => cl((x - i * pas) / duree);
  // poignet(x) : angle (rad) du poignet qui traîne quand le bras part, puis revient (casse −0,85, retour lent)
  const poignet = (x, casse = -0.85, vif = 14, retour = 1.3) => casse * (1 - Math.exp(-x * vif)) * Math.exp(-x * retour);
  // doigt(y) : ouverture 0-1 avec dépassement doux (doigts qui lâchent une prise)
  const doigt = y => cl(1 + 2.2 * Math.pow(y - 1, 3) + 1.2 * Math.pow(y - 1, 2), 0, 1.15);
  // chaine(angles, x, raideur) : chaque segment hérite de l'angle du parent avec un retard croissant (queue, câble, bras)
  function chaine(base, angles, x, pas = 0.03, duree = 0.25) { let a = 0; return angles.map((cible, i) => (a += cible * retard(x, i, pas, duree), base + a)); }

  // ---- 4. trajets et profondeur ----
  const bezier2 = (p0, p1, p2, u) => [(1 - u) * (1 - u) * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0], (1 - u) * (1 - u) * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1]];
  // approche(u, z0, z1) : échelle à l'écran = z0 / z (u de 0 à 1 interpole la PROFONDEUR, l'objet accélère en grossissant)
  const approche = (u, z0 = 1, z1 = 0.17) => z0 / lerp(z0, z1, cl(u));
  // looming(c, t0, d, gain, p) : grossissement d'une menace qui arrive (voiture de devant), en puissance 2,2 sur d secondes
  const looming = (c, t0, d = 1.6, gain = 0.75, p = 2.2) => 1 + gain * Math.pow(cl((c - t0) / d), p);

  // ---- 5. caméra : poussée continue + tremblement qui s'éteint ----
  // camera(c, DUR, {pousse, choc, s, trauma, amp}) → {x, y, r, s} ; s = temps d'action depuis le choc (tau - B)
  function camera(c, DUR, o = {}) {
    const pousse = o.pousse ?? 0.035, s = o.s ?? (o.choc != null ? c - o.choc : -1), dec = o.decroissance ?? 7, amp = o.amp ?? 1;
    const tr = s > 0 ? (o.trauma ?? 1) * Math.exp(-s * dec) : 0, k = tr * tr;
    return { s: 1 + pousse * c / DUR, x: 26 * amp * k * bruit(s * 60, 1), y: 30 * amp * k * bruit(s * 60, 7), r: 0.02 * amp * k * bruit(s * 60, 3) };
  }
  // appliquer(ctx, cam) : pose la caméra sur tout le canevas (jamais sur un seul objet)
  function appliquer(ctx, cam, W = 1080, H = 1920) { ctx.translate(W / 2, H / 2); ctx.scale(cam.s, cam.s); ctx.rotate(cam.r); ctx.translate(-W / 2 + cam.x, -H / 2 + cam.y); }

  // ---- 6. flou de mouvement par accumulation ----
  // flou(out, scn, scene, t, {n, obturateur, fps}) : scene(t) dessine sur le canevas `scn` ; out reçoit la moyenne de n sous-images
  // réparties sur obturateur/fps secondes (0,5 = 180°). n = 1 : pas de flou (plans calmes, rendu 10× plus rapide).
  let ACC = null;
  function flou(out, scn, scene, t, o = {}) {
    const n = o.n ?? 10, ob = o.obturateur ?? 0.5, fps = o.fps ?? 30;
    if (n <= 1) { scene(t); out.setTransform(1, 0, 0, 1, 0, 0); out.globalAlpha = 1; out.drawImage(scn, 0, 0); return; }
    if (!ACC || ACC.width !== scn.width) { ACC = document.createElement('canvas'); ACC.width = scn.width; ACC.height = scn.height; }
    const A = ACC.getContext('2d'); A.setTransform(1, 0, 0, 1, 0, 0); A.globalCompositeOperation = 'source-over';
    for (let k = 0; k < n; k++) { scene(t + (k / n) * (ob / fps)); A.globalAlpha = 1 / (k + 1); A.drawImage(scn, 0, 0); }
    out.setTransform(1, 0, 0, 1, 0, 0); out.globalAlpha = 1; out.drawImage(ACC, 0, 0);
  }
  // besoinFlou(t, plages) : vrai dans les plages [t0, t1] des gestes vifs (le flou partout coûte 10× le temps de rendu)
  const besoinFlou = (t, plages) => plages.some(([a, b]) => t >= a && t <= b);

  window.Mouvement = { cl, lerp, sm, ease, decel, bruit, vitesse, horloge, ouvre, ressort, ecrase, arrive, retard, poignet, doigt,
    chaine, bezier2, approche, looming, camera, appliquer, flou, besoinFlou };
})();
