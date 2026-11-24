// ÉLÉMENT « voiture_arriere » : berline sombre vue de l'arrière, feux stop allumés, reflets sur route mouillée (nuit).
// EL.voiture_arriere(g, { x, y, echelle, feux: 1 }) : (x, y) = centre du pare-chocs ; feux 0-1 (stop éteints → allumés).
// Extrait du Reel « main à midi » v4 (essais/main_midi, PR #604), paramétré pour tous les films. Statut : elements/registre.json
// (un film ne le prend comme héros qu'une fois validé par h : tools/elements.py verifier). Charger elements/_commun.js avant.
(function () {
  const EL = window.EL = window.EL || {};
  EL.voiture_arriere = function (g, o = {}) {
  const { TAU, cl, lerp, rnd, lin, rad, glow, poly, smooth } = EL.aides(g);
    const F = o.feux ?? 1;
    const car = (cx, cy, s) => {   // berline vue de l'arrière, feux stop allumés, reflets sur la route mouillée
      const X = v => cx + v * s, Y = v => cy + v * s;
      // reflets des feux sur la route mouillée : traînées floues qui s'effacent (un rectangle net se lisait comme deux piliers rouges)
      g.save(); g.filter = `blur(${Math.round(16 * s)}px)`; for (const sx of [-1, 1]) { g.fillStyle = lin(0, Y(55), 0, Y(250), [[0, `rgba(255,40,30,${0.30 * F})`], [1, 'rgba(255,40,30,0)']]); g.beginPath(); g.ellipse(X(sx * 160), Y(150), 34 * s, 100 * s, 0, 0, Math.PI * 2); g.fill(); } g.restore();
      g.fillStyle = 'rgba(0,0,0,0.6)'; g.beginPath(); g.ellipse(X(0), Y(62), 230 * s, 22 * s, 0, 0, TAU); g.fill();
      // carrosserie
      g.fillStyle = lin(0, Y(-150), 0, Y(60), [[0, '#1b1f27'], [0.45, '#2a2f3a'], [0.5, '#14171d'], [1, '#0a0b0f']]);
      smooth([[X(-215), Y(40)], [X(-222), Y(-30)], [X(-200), Y(-62)], [X(-150), Y(-80)], [X(-120), Y(-150)], [X(120), Y(-150)], [X(150), Y(-80)], [X(200), Y(-62)], [X(222), Y(-30)], [X(215), Y(40)], [X(0), Y(48)]]); g.fill();
      // lunette arrière
      g.fillStyle = lin(0, Y(-145), 0, Y(-86), [[0, '#2b3a55'], [1, '#0d121c']]); smooth([[X(-108), Y(-142)], [X(108), Y(-142)], [X(138), Y(-88)], [X(-138), Y(-88)]]); g.fill();
      g.strokeStyle = 'rgba(190,210,240,0.25)'; g.lineWidth = 2 * s; g.beginPath(); g.moveTo(X(-150), Y(-80)); g.lineTo(X(150), Y(-80)); g.stroke();
      // feux arrière : barres qui s'enroulent sur les ailes, troisième feu en haut
      for (const sx of [-1, 1]) { g.fillStyle = '#ff2b20'; smooth([[X(sx * 205), Y(-52)], [X(sx * 120), Y(-60)], [X(sx * 118), Y(-34)], [X(sx * 210), Y(-26)]]); g.fill();
        glow(X(sx * 165), Y(-44), 170 * s, 'rgba(255,40,30,0.45)'); glow(X(sx * 165), Y(-44), 45 * s, 'rgba(255,190,170,0.8)'); }
      g.fillStyle = '#ff2b20'; g.fillRect(X(-40), Y(-150), 80 * s, 6 * s); glow(X(0), Y(-147), 80 * s, 'rgba(255,40,30,0.35)');
      // plaque éclairée, pare-chocs
      g.fillStyle = '#c9ccd2'; g.fillRect(X(-48), Y(-6), 96 * s, 26 * s); glow(X(0), Y(6), 60 * s, 'rgba(255,240,220,0.15)');
      g.strokeStyle = 'rgba(160,180,215,0.2)'; g.lineWidth = 2 * s; g.beginPath(); g.moveTo(X(-212), Y(26)); g.lineTo(X(212), Y(26)); g.stroke();
    };
    car(o.x ?? 720, o.y ?? 700, o.echelle ?? 1.15);
  };
  EL.voiture_arriere.demo = function (g, t) {
    g.fillStyle = '#0a0e17'; g.fillRect(0, 0, 1080, 1920); g.fillStyle = '#10151f'; g.fillRect(0, 1000, 1080, 920);
    const z = 1 + 0.9 * Math.pow(Math.min(1, t / 3), 2.2);
    EL.voiture_arriere(g, { x: 540, y: 1000, echelle: 1.5 * z });
  };
})();
