// ÉLÉMENT « combine » : combiné d'instruments derrière le volant : deux cadrans, aiguilles orange.
// EL.combine(g, { x: 540, y: 1165, echelle: 1, vitesse: 0.62, regime: 0.35 }) : aiguilles 0-1 (début → fin de graduation).
// Extrait du Reel « main à midi » v4 (essais/main_midi, PR #604), paramétré pour tous les films. Statut : elements/registre.json
// (un film ne le prend comme héros qu'une fois validé par h : tools/elements.py verifier). Charger elements/_commun.js avant.
(function () {
  const EL = window.EL = window.EL || {};
  EL.combine = function (g, o = {}) {
  const { TAU, cl, lerp, rnd, lin, rad, glow, poly, smooth } = EL.aides(g);
  function cluster() {
    g.fillStyle = '#06080c'; g.beginPath(); g.roundRect(250, 1040, 580, 250, 110); g.fill();
    for (const [cx, v] of [[400, o.vitesse ?? 0.62], [680, o.regime ?? 0.35]]) { const cy = 1170, r = 100;
      g.fillStyle = rad(cx, cy, 10, r, [[0, '#121a28'], [1, '#070a10']]); g.beginPath(); g.arc(cx, cy, r, 0, TAU); g.fill();
      for (let k = 0; k <= 12; k++) { const a = Math.PI * 0.75 + k / 12 * Math.PI * 1.5, r0 = k % 3 ? 82 : 74;
        g.strokeStyle = `rgba(210,225,250,${k % 3 ? 0.5 : 0.85})`; g.lineWidth = k % 3 ? 2 : 4; g.beginPath(); g.moveTo(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0); g.lineTo(cx + Math.cos(a) * 92, cy + Math.sin(a) * 92); g.stroke(); }
      const a = Math.PI * 0.75 + v * Math.PI * 1.5; g.strokeStyle = '#FF6B1A'; g.lineWidth = 5; g.lineCap = 'round';
      g.beginPath(); g.moveTo(cx - Math.cos(a) * 14, cy - Math.sin(a) * 14); g.lineTo(cx + Math.cos(a) * 80, cy + Math.sin(a) * 80); g.stroke(); glow(cx + Math.cos(a) * 60, cy + Math.sin(a) * 60, 40, 'rgba(255,107,26,0.25)');
      g.fillStyle = '#1a2230'; g.beginPath(); g.arc(cx, cy, 12, 0, TAU); g.fill();
      g.strokeStyle = 'rgba(160,185,225,0.35)'; g.lineWidth = 2; g.beginPath(); g.arc(cx, cy, r, 0, TAU); g.stroke(); }
  }
    g.save(); EL.place(g, o, 540, 1165); cluster(); g.restore();
  };
  EL.combine.demo = function (g, t) { g.fillStyle = '#0a0e17'; g.fillRect(0, 0, 1080, 1920);
    const u = Math.min(1, t / 2.5), e = u * u * (3 - 2 * u); EL.combine(g, { x: 540, y: 960, echelle: 1.6, vitesse: 0.1 + 0.7 * e, regime: 0.15 + 0.6 * e }); };
})();
