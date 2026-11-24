// ÉLÉMENT « habitacle » : vue du conducteur de nuit : ville à travers le pare-brise, montants, rétroviseur, planche de bord.
// EL.habitacle(g, { rapproche: 1, voiture: true }) : plein cadre 1080×1920 ; rapproche > 1 = la voiture de devant arrive (looming, Mouvement.looming).
// Extrait du Reel « main à midi » v4 (essais/main_midi, PR #604), paramétré pour tous les films. Statut : elements/registre.json
// (un film ne le prend comme héros qu'une fois validé par h : tools/elements.py verifier). Charger elements/_commun.js avant.
(function () {
  const EL = window.EL = window.EL || {};
  EL.habitacle = function (g, o = {}) {
  const { TAU, cl, lerp, rnd, lin, rad, glow, poly, smooth } = EL.aides(g);
  function outside() {
    g.fillStyle = lin(0, 0, 0, 900, [[0, '#060a14'], [0.55, '#0d1526'], [1, '#1a2133']]); g.fillRect(0, 0, 1080, 1000);
    // immeubles lointains : silhouettes, fenêtres éteintes et allumées
    for (let i = 0; i < 16; i++) { const x = -40 + i * 72 + rnd(i) * 30, w = 60 + rnd(i + 3) * 50, h = 120 + rnd(i + 7) * 260, y = 640 - h;
      g.fillStyle = `rgba(${14 + rnd(i) * 8},${19 + rnd(i) * 8},${32 + rnd(i) * 10},1)`; g.fillRect(x, y, w, h + 200);
      for (let k = 0; k < 40; k++) if (rnd(i * 50 + k) > 0.72) { g.fillStyle = `rgba(255,${190 + rnd(k) * 50},${120 + rnd(k + 1) * 60},${0.25 + rnd(i + k) * 0.35})`;
        g.fillRect(x + 6 + (k % 4) * (w - 12) / 4, y + 10 + Math.floor(k / 4) * 22, 7, 9); } }
    // route mouillée et reflets
    g.fillStyle = lin(0, 640, 0, 980, [[0, '#121826'], [1, '#07090f']]); g.fillRect(0, 640, 1080, 360);
    // feux de la voiture de devant, tout près (elle a freiné) + reflets sur l'asphalte
    { const CZ = o.rapproche || 1; if (o.voiture !== false) EL.voiture_arriere(g, { x: 720 - 120 * (CZ - 1), y: 700 + 90 * (CZ - 1), echelle: 1.15 * CZ }); }   // CARZ > 1 : la voiture de devant se rapproche (film v4)
    // bokeh : lampadaires et feux flous
    for (let i = 0; i < 22; i++) { const x = rnd(i + 90) * 1080, y = 380 + rnd(i + 40) * 330, r = 14 + rnd(i + 5) * 34, warm = rnd(i + 12) > 0.35;
      glow(x, y, r * 2.2, warm ? `rgba(255,170,80,${0.10 + rnd(i) * 0.12})` : `rgba(150,190,255,${0.08 + rnd(i) * 0.1})`);
    }
  }
  function cabin() {
    // cadre du pare-brise : pavillon en haut, montants A obliques
    g.fillStyle = lin(0, 0, 0, 260, [[0, '#0a0c11'], [1, '#171b24']]);
    g.beginPath(); g.moveTo(0, 0); g.lineTo(1080, 0); g.lineTo(1080, 250); g.quadraticCurveTo(540, 175, 0, 250); g.closePath(); g.fill();
    g.strokeStyle = 'rgba(120,140,175,0.22)'; g.lineWidth = 3; g.beginPath(); g.moveTo(0, 250); g.quadraticCurveTo(540, 175, 1080, 250); g.stroke();
    for (const sd of [-1, 1]) { const x0 = sd < 0 ? 0 : 1080;
      g.fillStyle = lin(x0, 0, x0 - sd * 260, 0, [[0, '#06080c'], [0.8, '#151a23'], [1, '#232a36']]);
      g.beginPath(); g.moveTo(x0, 220); g.lineTo(x0 + sd * -0, 1100); g.lineTo(x0 - sd * 120, 1100); g.quadraticCurveTo(x0 - sd * 210, 600, x0 - sd * 175, 230); g.closePath(); g.fill();
      g.strokeStyle = 'rgba(160,185,225,0.28)'; g.lineWidth = 3; g.beginPath(); g.moveTo(x0 - sd * 175, 232); g.quadraticCurveTo(x0 - sd * 210, 600, x0 - sd * 120, 1100); g.stroke(); }
    // rétroviseur intérieur
    g.fillStyle = '#0b0d12'; g.fillRect(526, 190, 28, 70);
    g.fillStyle = lin(0, 250, 0, 340, [[0, '#1d222c'], [1, '#0c0f15']]); g.beginPath(); g.roundRect(360, 250, 360, 96, 30); g.fill();
    g.fillStyle = lin(0, 262, 0, 334, [[0, '#2a3446'], [1, '#121824']]); g.beginPath(); g.roundRect(374, 262, 332, 72, 22); g.fill();
    glow(450, 300, 60, 'rgba(255,170,90,0.18)'); glow(640, 296, 40, 'rgba(160,190,255,0.14)');
    g.strokeStyle = 'rgba(200,215,240,0.25)'; g.lineWidth = 2; g.beginPath(); g.roundRect(374, 262, 332, 72, 22); g.stroke();
    // reflet sur le pare-brise : une diagonale très douce
    g.save(); g.globalCompositeOperation = 'lighter'; g.fillStyle = lin(200, 300, 520, 700, [[0, 'rgba(120,150,200,0)'], [0.5, 'rgba(120,150,200,0.05)'], [1, 'rgba(120,150,200,0)']]);
    poly([[180, 260], [330, 260], [700, 980], [550, 980]]); g.fill(); g.restore();
    // planche de bord : masse sombre en haut, arête éclairée, grain
    g.fillStyle = lin(0, 900, 0, 1920, [[0, '#191e28'], [0.08, '#11151d'], [1, '#05070a']]);
    g.beginPath(); g.moveTo(0, 1010); g.bezierCurveTo(260, 930, 820, 930, 1080, 1010); g.lineTo(1080, 1920); g.lineTo(0, 1920); g.closePath(); g.fill();
    g.strokeStyle = 'rgba(170,190,225,0.30)'; g.lineWidth = 3; g.beginPath(); g.moveTo(0, 1010); g.bezierCurveTo(260, 930, 820, 930, 1080, 1010); g.stroke();
    for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(255,255,255,${rnd(i) * 0.025})`; g.fillRect(rnd(i + 1) * 1080, 960 + rnd(i + 2) * 960, 2, 2); }
    // aérateurs aux deux bouts
    for (const x of [70, 1010]) { g.fillStyle = '#07090d'; g.beginPath(); g.roundRect(x - 60, 1060, 120, 70, 18); g.fill();
      g.strokeStyle = 'rgba(150,170,205,0.25)'; g.lineWidth = 2; for (let k = 0; k < 4; k++) { g.beginPath(); g.moveTo(x - 48, 1074 + k * 15); g.lineTo(x + 48, 1074 + k * 15); g.stroke(); } }
  }
    g.save(); EL.place(g, o, 540, 960); outside(); cabin(); g.restore();
  };
  EL.habitacle.demo = function (g, t) { EL.habitacle(g, { rapproche: 1 + 0.75 * Math.pow(Math.min(1, t / 3), 2.2) }); if (EL.combine) EL.combine(g, {}); if (EL.volant) EL.volant(g, {}); };
})();
