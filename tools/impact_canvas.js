// Impact en Canvas : arrêt sur image, secousse de caméra, enfoncement du receveur, éclat, débris. Tout est une fonction PURE
// du temps (draw(t) reste rendable image par image). Valeurs tirées du skill « game-feel » (gamedev-skills/awesome-gamedev-agent-skills,
// Apache 2.0, lu le 16/11/2026) et adaptées à un film 1080×1920 à 30 i/s. Mode d'emploi et calibrage : film-canvas, techniques_canvas.md § Impact.
// Usage, dans un film.html, après univers_canvas.js :
//   <script src="../../tools/impact_canvas.js"></script>
//   const I = Impact.tier('gros');                       // 'petit' | 'moyen' | 'gros' (tableau TIERS)
//   const ts = Impact.gel(t, T.hit, I.gel);              // temps de l'OBJET qui frappe : figé I.gel s sur la pose de contact
//   const s = Impact.secousse(t, T.hit, I);              // {x, y, rot} en temps réel (continue pendant le gel)
//   g.save(); g.translate(540 + s.x, 960 + s.y); g.rotate(s.rot); g.translate(-540, -960);  // caméra = tout le canevas
//   ... décor, receveur avec dip: Impact.enfonce(t, T.hit, I.dip) ...
//   g.restore();
//   Impact.eclat(g, t, T.hit, I.eclat);                  // voile blanc 1-3 images, après le restore (plein cadre)
//   Impact.debris(t, T.hit, I.debris).forEach(p => ...); // morceaux déterministes {x, y, r, a} autour de (0,0), à translater au contact
// Règles : secousse sur la caméra, jamais sur un seul objet ; somme de sinus, jamais random() par image ; au repos exact à la fin ;
// ≤ 3 éclats par seconde (WCAG 2.3.1) ; un gros impact par film, les autres en « petit » ou rien.
(function () {
  const TIERS = {
    //        trauma  gel (s)  dip (part de hauteur)  éclat (images)  débris
    petit: { trauma: 0.15, gel: 0, dip: 0.01, eclat: 0, debris: 4 },
    moyen: { trauma: 0.4, gel: 0.05, dip: 0.03, eclat: 1, debris: 10 },
    gros: { trauma: 0.8, gel: 0.12, dip: 0.05, eclat: 2, debris: 30 },
  };
  const BASE = { decay: 1.2, maxX: 28, maxY: 20, maxRot: 0.03, fps: 30 };   // 28 px ≈ 2,6 % de 1080 ; rotation basse pour le téléphone
  const tier = (nom, o = {}) => Object.assign({}, BASE, TIERS[nom] || TIERS.moyen, o);
  // Temps de l'objet : avance normalement, se fige `gel` s à tc, puis repart (décalé) ; la caméra et le son ne gèlent pas.
  const gel = (t, tc, d) => (t < tc ? t : t < tc + d ? tc : t - d);
  // Secousse « trauma » : trauma injecté à tc, décroît linéairement (decay/s), amplitude = trauma² ; sinus à fréquences sans rapport.
  function secousse(t, tc, o) {
    if (t < tc) return { x: 0, y: 0, rot: 0 };
    const tr = Math.max(0, o.trauma - o.decay * (t - tc)), a = tr * tr, u = (t - tc) * 30;
    if (a <= 0) return { x: 0, y: 0, rot: 0 };
    return { x: o.maxX * a * Math.sin(u * 1.7), y: o.maxY * a * Math.sin(u * 2.3 + 1), rot: o.maxRot * a * Math.sin(u * 1.1 + 2) };
  }
  // Enfoncement du receveur (suspension, objet heurté) : descend vite (1-2 images), remonte avec un dépassement (ease-out-back), repos exact.
  function enfonce(t, tc, prof, dur = 0.24) {
    if (t < tc || prof <= 0) return 0;
    const k = (t - tc) / dur; if (k >= 1) return 0;
    if (k < 0.15) return prof * (k / 0.15);
    const m = (k - 0.15) / 0.85, c1 = 1.70158, c3 = c1 + 1, e = 1 + c3 * (m - 1) ** 3 + c1 * (m - 1) ** 2;   // 0 → 1 en dépassant ~10 %
    return prof * (1 - e);
  }
  // Voile blanc sur `n` images à partir de tc (n = 0 : rien).
  function eclat(ctx, t, tc, n, fps = 30, couleur = '255,255,255', W = 1080, H = 1920) {
    const k = (t - tc) * fps; if (n <= 0 || k < 0 || k >= n + 1) return;
    ctx.save(); ctx.fillStyle = `rgba(${couleur},${0.75 * (1 - k / (n + 1))})`; ctx.fillRect(0, 0, W, H); ctx.restore();
  }
  // Débris déterministes : projetés en éventail vers le haut, gravité, fondu ; coordonnées relatives au point de contact.
  function debris(t, tc, n, o = {}) {
    const v = o.vitesse || 900, gr = o.gravite || 2600, vie = o.vie || 0.9, out = [];
    if (t < tc) return out;
    const dt = t - tc; if (dt > vie) return out;
    const h = i => { const s = Math.sin(i * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
    for (let i = 0; i < n; i++) {
      const ang = -Math.PI / 2 + (h(i) - 0.5) * (o.ouverture || 2.4), sp = v * (0.35 + 0.65 * h(i + 50));
      out.push({ x: Math.cos(ang) * sp * dt, y: Math.sin(ang) * sp * dt + 0.5 * gr * dt * dt, r: 5 + 14 * h(i + 99), a: 1 - dt / vie });
    }
    return out;
  }
  window.Impact = { TIERS, BASE, tier, gel, secousse, enfonce, eclat, debris };
})();
