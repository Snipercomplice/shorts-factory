// ÉLÉMENT « airbag » : sac d'airbag plein (tissu, coutures, plis, poudre en suspension), qui s'ouvre en une image avec dépassement amorti.
// EL.airbag(g, { x: 540, y: 1235, k: 1, osc: 0, ampleur: 1.38, age: 0 }) : k = ouverture 0-1 (Mouvement.ouvre), osc = Mouvement.ressort, age = secondes depuis l'ouverture (poudre). Le dessiner APRÈS la jante avant du volant (test aveugle du 24/11 : derrière, il se lit comme un disque).
// Extrait du Reel « main à midi » v4 (essais/main_midi, PR #604), paramétré pour tous les films. Statut : elements/registre.json
// (un film ne le prend comme héros qu'une fois validé par h : tools/elements.py verifier). Charger elements/_commun.js avant.
(function () {
  const EL = window.EL = window.EL || {};
  EL.airbag = function (g, o = {}) {
  const { TAU, cl, lerp, rnd, lin, rad, glow, poly, smooth } = EL.aides(g);
  function airbag() {
    const cx = 560, cy = 1170, rx = 330, ry = 300;
    // ombre portée sur le volant
    g.fillStyle = 'rgba(0,0,0,0.45)'; g.beginPath(); g.ellipse(cx + 20, cy + 70, rx * 1.02, ry * 0.95, 0, 0, TAU); g.filter = 'blur(30px)'; g.fill(); g.filter = 'none';
    // forme : pas tout à fait ronde, gonflée vers le haut gauche (vers le bras)
    const pts = []; for (let i = 0; i < 18; i++) { const a = i / 18 * TAU, w = 1 + 0.025 * Math.sin(a * 3 + 1) + 0.015 * Math.sin(a * 5);
      pts.push([cx + Math.cos(a) * rx * w, cy + Math.sin(a) * ry * w]); }
    g.save(); smooth(pts); g.fillStyle = rad(cx - 90, cy - 110, 20, rx * 1.15, [[0, '#f6f7fa'], [0.45, '#dfe2e8'], [0.8, '#a9afbb'], [1, '#6c7381']]); g.fill();
    g.clip();
    // plis v2 (24/11, h : « boudins » refusés) : le tissu tendu se fronce au bord, là où il est cousu ; chaque pli est un coin
    // d'ombre qui part du bord et s'efface vers le centre, avec sa face éclairée à côté (aucun trait de contour)
    const NF = 13;
    for (let i = 0; i < NF; i++) {
      const a = i / NF * TAU + (rnd(i) - 0.5) * 0.35, L = 0.32 + rnd(i + 2) * 0.22, w = 0.05 + rnd(i + 4) * 0.05;
      const E = (aa, r) => [cx + Math.cos(aa) * rx * r, cy + Math.sin(aa) * ry * r];
      const bord1 = E(a - w, 1.04), bord2 = E(a + w, 1.04), pointe = E(a + (rnd(i + 6) - 0.5) * 0.12, 1 - L);
      const clair = Math.cos(a - (-2.3)) > 0;                                  // face tournée vers la lumière (haut gauche)
      g.filter = 'blur(7px)';
      g.fillStyle = lin(...E(a, 1.02), ...pointe, [[0, 'rgba(70,78,98,0.42)'], [1, 'rgba(70,78,98,0)']]);
      poly([bord1, E(a, 1.04), pointe]); g.fill();
      g.fillStyle = lin(...E(a, 1.02), ...pointe, [[0, `rgba(255,255,255,${clair ? 0.55 : 0.25})`], [1, 'rgba(255,255,255,0)']]);
      poly([E(a, 1.04), bord2, pointe]); g.fill();
      g.filter = 'none';
    }
    // volume : dôme clair au centre, haut gauche
    glow(cx - 70, cy - 80, rx * 0.7, 'rgba(255,255,255,0.35)', 'source-over');
    // couture circulaire du panneau avant + pli de pliage
    g.setLineDash([5, 7]); g.strokeStyle = 'rgba(90,96,110,0.45)'; g.lineWidth = 2.5; g.beginPath(); g.ellipse(cx - 6, cy - 4, 150, 135, -0.1, 0, TAU); g.stroke(); g.setLineDash([]);
    g.strokeStyle = 'rgba(255,255,255,0.5)'; g.lineWidth = 2; g.beginPath(); g.ellipse(cx - 8, cy - 7, 150, 135, -0.1, Math.PI * 1.05, Math.PI * 1.7); g.stroke();
    // lumière de bord (contre-jour bleu de la ville) et assombrissement du bas
    g.fillStyle = lin(0, cy - ry, 0, cy + ry, [[0, 'rgba(0,0,0,0)'], [0.7, 'rgba(0,0,0,0)'], [1, 'rgba(10,14,22,0.45)']]); g.fillRect(cx - rx * 1.2, cy - ry * 1.2, rx * 2.4, ry * 2.4);
    g.restore();
    g.strokeStyle = 'rgba(190,210,245,0.5)'; g.lineWidth = 3; smooth(pts); g.save(); g.clip(); g.lineWidth = 8; g.strokeStyle = 'rgba(190,210,245,0.25)'; g.stroke(); g.restore();
    // poudre de talc : nuage qui s'échappe des évents, en suspension (ralenti)
    for (let i = 0; i < 60; i++) { const a = rnd(i + 200) * TAU, d = ry * (0.95 + rnd(i + 300) * 0.5), x = cx + Math.cos(a) * d * 1.1, y = cy + Math.sin(a) * d, r = 20 + rnd(i + 400) * 60;
      glow(x, y, r, `rgba(230,234,242,${0.04 + rnd(i) * 0.06})`, 'source-over'); }
    for (let i = 0; i < 160; i++) { const a = rnd(i + 500) * TAU, d = ry * (0.9 + rnd(i + 600) * 0.9);
      g.fillStyle = `rgba(240,242,248,${0.15 + rnd(i) * 0.4})`; g.beginPath(); g.arc(cx + Math.cos(a) * d * 1.1, cy + Math.sin(a) * d, 1 + rnd(i + 700) * 2.5, 0, TAU); g.fill(); }
  }
    const k = o.k ?? 1, osc = o.osc || 0, K = o.ampleur ?? 1.38, C = [o.x ?? 540, o.y ?? 1235];
    if (k <= 0) return;
    g.save(); g.translate(C[0], C[1]); g.scale(K * k * (1 + 0.07 * osc), K * k * (1 - 0.07 * osc)); g.translate(-560, -1170); airbag(); g.restore();
    const age = o.age || 0;
    if (age > 0) for (let i = 0; i < 12; i++) { const a = -Math.PI * 0.95 + rnd(i + 70) * Math.PI * 1.9 * 1.05, r = 330 + rnd(i + 71) * 90 + 60 * Math.min(age, 3);
      const x = C[0] + Math.cos(a) * r * 1.15, y = C[1] + Math.sin(a) * r * 0.9 - age * 18, rr = 110 + rnd(i + 72) * 120 + 40 * Math.min(age, 3);
      const al = 0.26 * Math.min(1, age * 5) * (1 - cl((age - 1.8) / 3)); if (al > 0.005) glow(x, y, rr, `rgba(228,232,240,${al})`, 'source-over'); }
  };
  EL.airbag.demo = function (g, t) { g.fillStyle = '#0a0e17'; g.fillRect(0, 0, 1080, 1920); if (EL.volant) EL.volant(g, { avant: true });
    const s = t - 1, M = window.Mouvement; const k = s <= 0 ? 0 : s < 0.025 ? Math.pow(s / 0.025, 0.6) : 1, osc = s > 0.025 ? Math.exp(-(s - 0.025) * 14) * Math.sin((s - 0.025) * 55) : 0;
    EL.airbag(g, { k, osc, age: Math.max(0, s) }); };
})();
