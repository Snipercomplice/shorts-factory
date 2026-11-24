// ÉLÉMENT « habitacle » : vue du conducteur à l'heure bleue, en ville : ciel encore clair, immeubles allumés, route mouillée
// qui reflète les feux, montants et planche de bord éclairés par la ville et par les feux de la voiture de devant.
// v3 (24/11, calage sur les gagnants) : ville floue, fenêtres moins nombreuses, lampadaires en bokeh : le décor ne dispute plus
// l'œil à la voiture de devant. v2 (24/11) : la v1 (reprise du Reel main à midi v4) a été refusée par h, « trop sombre » à côté du garage (mesure : p95 64,
// 2,6 % de surface claire, contre 213 et 52 % pour le garage). Ici la nuit garde ses sources : ciel, fenêtres, lampadaires,
// feux ; chaque surface de l'habitacle prend la lumière de l'une d'elles (bord de montant, arête de planche, reflet rouge).
// EL.habitacle(g, { rapproche: 1, voiture: true, feux: 1, pluie: 0 }) : plein cadre 1080×1920 ; rapproche > 1 = la voiture de
// devant arrive (Mouvement.looming) et rougit l'habitacle ; dessiner ensuite EL.combine puis EL.volant (validés).
// Statut : elements/registre.json. Charger elements/_commun.js et elements/voiture_arriere.js avant.
(function () {
  const EL = window.EL = window.EL || {};
  EL.habitacle = function (g, o = {}) {
    const { TAU, cl, lerp, rnd, lin, rad, glow, poly, smooth } = EL.aides(g);
    const CZ = o.rapproche || 1, F = o.feux ?? 1, rouge = cl((CZ - 1) / 0.75) * F;
    const HZ = 640;                                         // horizon
    g.save(); EL.place(g, o, 540, 960);
    // ---- ciel de l'heure bleue : bleu profond en haut, orange de la ville à l'horizon ----
    g.fillStyle = lin(0, 120, 0, HZ, [[0, '#14244a'], [0.55, '#2c4373'], [0.85, '#5b5f86'], [1, '#c07a5a']]); g.fillRect(0, 0, 1080, HZ + 10);
    glow(540, HZ, 620, 'rgba(255,150,80,0.22)');
    // ---- immeubles en deux plans, fenêtres allumées chaudes et froides, FLOUS (v3, calage du 24/11 : dans les gagnants le décor
    //      est hors mise au point, quelques boules de lumière ; seul le héros est net — buée 43 k, passager 13,6 k, rétro 41 k) ----
    g.save(); g.filter = 'blur(5px)';
    for (const [plan, n, hmin, hmax, col, alpha] of [[0, 14, 140, 300, [38, 50, 84], 1], [1, 11, 220, 430, [22, 30, 54], 1]]) {
      for (let i = 0; i < n; i++) {
        const w = (plan ? 110 : 80) + rnd(i + plan * 40) * 50, x = -60 + i * (1200 / n) + rnd(i + 7 + plan) * 30, h = hmin + rnd(i + 13 + plan * 9) * (hmax - hmin), y = HZ - h;
        g.fillStyle = `rgb(${col[0]},${col[1]},${col[2]})`; g.fillRect(x, y, w, h + 4);
        g.fillStyle = 'rgba(140,170,230,0.10)'; g.fillRect(x, y, 3, h);                      // arête éclairée par le ciel
        const cols = plan ? 5 : 4, rows = Math.floor(h / (plan ? 26 : 22));
        for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
          const k = i * 97 + r * 13 + c + plan * 500; if (rnd(k) < 0.66) continue;
          const chaud = rnd(k + 3) > 0.3, a = (plan ? 0.55 : 0.32) * (0.5 + rnd(k + 5) * 0.5);
          g.fillStyle = chaud ? `rgba(255,${200 + rnd(k) * 40 | 0},${130 + rnd(k + 1) * 60 | 0},${a})` : `rgba(170,210,255,${a * 0.8})`;
          g.fillRect(x + 8 + c * (w - 16) / cols, y + 12 + r * (plan ? 26 : 22), (w - 16) / cols - 6, plan ? 12 : 10);
        }
      }
    }
    g.restore();
    // ---- lampadaires : boules de lumière hors mise au point (bokeh), plus de tête nette ----
    for (const [x, y, s] of [[90, 380, 1], [330, 520, 0.6], [860, 470, 0.75], [1010, 330, 1.1]]) {
      g.strokeStyle = 'rgba(20,26,40,0.55)'; g.lineWidth = 6 * s; g.beginPath(); g.moveTo(x, y); g.lineTo(x, HZ + 30 * s); g.stroke();
      glow(x, y, 170 * s, 'rgba(255,190,110,0.26)'); glow(x, y, 46 * s, 'rgba(255,225,180,0.55)');
    }
    // ---- route mouillée : asphalte, lignes, reflets verticaux des lumières ----
    g.fillStyle = lin(0, HZ, 0, 1060, [[0, '#2a3046'], [1, '#121624']]); g.fillRect(0, HZ, 1080, 420);
    g.save(); g.filter = 'blur(10px)';
    for (const [x, c, a] of [[90, '255,190,110', 0.28], [330, '255,190,110', 0.18], [860, '255,190,110', 0.22], [1010, '255,190,110', 0.3], [200, '170,210,255', 0.12], [700, '255,210,150', 0.14]]) {
      g.fillStyle = lin(0, HZ, 0, 1040, [[0, `rgba(${c},${a})`], [1, `rgba(${c},0)`]]); g.fillRect(x - 14, HZ, 28, 400); }
    g.restore();
    g.strokeStyle = 'rgba(235,230,215,0.55)'; g.lineWidth = 6; g.setLineDash([46, 56]);
    g.beginPath(); g.moveTo(540, HZ + 4); g.lineTo(560, 1060); g.stroke(); g.setLineDash([]);
    for (const sx of [-1, 1]) { g.strokeStyle = 'rgba(235,230,215,0.35)'; g.lineWidth = 4; g.beginPath(); g.moveTo(540 + sx * 70, HZ + 4); g.lineTo(540 + sx * 640, 1060); g.stroke(); }
    // ---- la voiture de devant (élément validé) ----
    if (o.voiture !== false && EL.voiture_arriere) EL.voiture_arriere(g, { x: 700 - 120 * (CZ - 1), y: 780 + 90 * (CZ - 1), echelle: 0.95 * CZ, feux: F });
    // ---- reflet sur le pare-brise : une diagonale douce ----
    g.save(); g.globalCompositeOperation = 'lighter';
    g.fillStyle = lin(200, 300, 560, 760, [[0, 'rgba(150,180,230,0)'], [0.5, 'rgba(150,180,230,0.07)'], [1, 'rgba(150,180,230,0)']]);
    poly([[160, 240], [320, 240], [720, 1000], [560, 1000]]); g.fill(); g.restore();
    // ---- pavillon et montants : sombres, mais avec une arête qui prend la lumière de la ville ----
    g.fillStyle = lin(0, 0, 0, 240, [[0, '#0b0f19'], [1, '#1d2436']]);
    g.beginPath(); g.moveTo(0, 0); g.lineTo(1080, 0); g.lineTo(1080, 220); g.quadraticCurveTo(540, 160, 0, 220); g.closePath(); g.fill();
    g.strokeStyle = 'rgba(190,210,245,0.45)'; g.lineWidth = 3; g.beginPath(); g.moveTo(0, 220); g.quadraticCurveTo(540, 160, 1080, 220); g.stroke();
    for (const sd of [-1, 1]) { const x0 = sd < 0 ? 0 : 1080;
      g.fillStyle = lin(x0, 0, x0 - sd * 200, 0, [[0, '#0a0d16'], [0.75, '#1a2133'], [1, '#2c3650']]);
      g.beginPath(); g.moveTo(x0, 190); g.lineTo(x0, 1100); g.lineTo(x0 - sd * 70, 1100); g.quadraticCurveTo(x0 - sd * 150, 600, x0 - sd * 120, 205); g.closePath(); g.fill();
      g.strokeStyle = sd < 0 ? 'rgba(255,190,130,0.55)' : 'rgba(190,210,245,0.5)'; g.lineWidth = 4;
      g.beginPath(); g.moveTo(x0 - sd * 120, 207); g.quadraticCurveTo(x0 - sd * 150, 600, x0 - sd * 70, 1100); g.stroke(); }
    // ---- rétroviseur intérieur : il reflète la route éclairée derrière ----
    g.fillStyle = '#0d111b'; g.fillRect(527, 160, 26, 70);
    g.fillStyle = '#1a2030'; g.beginPath(); g.roundRect(370, 222, 340, 92, 30); g.fill();
    g.fillStyle = lin(0, 234, 0, 302, [[0, '#4a5f8a'], [0.6, '#2a3550'], [1, '#c58058']]); g.beginPath(); g.roundRect(384, 234, 312, 68, 22); g.fill();
    glow(460, 292, 34, 'rgba(255,230,190,0.8)'); glow(620, 292, 34, 'rgba(255,230,190,0.8)');
    g.strokeStyle = 'rgba(210,225,250,0.55)'; g.lineWidth = 2; g.beginPath(); g.roundRect(384, 234, 312, 68, 22); g.stroke();
    // ---- planche de bord : masse sombre, arête vive, lumière d'ambiance orange, reflet rouge de la voiture de devant ----
    g.fillStyle = lin(0, 960, 0, 1920, [[0, '#273046'], [0.07, '#171d2c'], [1, '#07090f']]);
    g.beginPath(); g.moveTo(0, 1030); g.bezierCurveTo(260, 950, 820, 950, 1080, 1030); g.lineTo(1080, 1920); g.lineTo(0, 1920); g.closePath(); g.fill();
    g.save(); g.beginPath(); g.moveTo(0, 1030); g.bezierCurveTo(260, 950, 820, 950, 1080, 1030); g.lineTo(1080, 1920); g.lineTo(0, 1920); g.closePath(); g.clip();
    glow(540, 990, 520, `rgba(120,150,210,0.16)`);                                    // la ville sur le dessus de la planche
    if (rouge > 0) glow(620, 1000, 600, `rgba(255,50,35,${0.30 * rouge})`);          // feux stop qui approchent
    for (let i = 0; i < 700; i++) { g.fillStyle = `rgba(255,255,255,${rnd(i) * 0.03})`; g.fillRect(rnd(i + 1) * 1080, 980 + rnd(i + 2) * 940, 2, 2); }
    g.restore();
    g.strokeStyle = 'rgba(205,220,250,0.6)'; g.lineWidth = 3; g.beginPath(); g.moveTo(0, 1030); g.bezierCurveTo(260, 950, 820, 950, 1080, 1030); g.stroke();
    g.strokeStyle = 'rgba(255,107,26,0.55)'; g.lineWidth = 3; g.shadowColor = '#FF6B1A'; g.shadowBlur = 14;             // filet d'ambiance
    g.beginPath(); g.moveTo(40, 1120); g.bezierCurveTo(280, 1060, 800, 1060, 1040, 1120); g.stroke(); g.shadowBlur = 0;
    // aérateurs : lames éclairées
    for (const x of [80, 1000]) { g.fillStyle = '#0a0d15'; g.beginPath(); g.roundRect(x - 62, 1150, 124, 74, 20); g.fill();
      g.strokeStyle = 'rgba(190,210,245,0.35)'; g.lineWidth = 3; for (let k = 0; k < 4; k++) { g.beginPath(); g.moveTo(x - 48, 1166 + k * 15); g.lineTo(x + 48, 1166 + k * 15); g.stroke(); }
      g.strokeStyle = 'rgba(190,210,245,0.45)'; g.lineWidth = 2; g.beginPath(); g.roundRect(x - 62, 1150, 124, 74, 20); g.stroke(); }
    // pluie fine sur le pare-brise (facultatif)
    if (o.pluie) for (let i = 0; i < 120 * o.pluie; i++) { const x = 140 + rnd(i + 900) * 800, y = 230 + rnd(i + 901) * 760, r = 2 + rnd(i + 902) * 5;
      g.fillStyle = 'rgba(220,235,255,0.25)'; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); g.fillStyle = 'rgba(255,255,255,0.5)'; g.beginPath(); g.arc(x - r * 0.3, y - r * 0.3, r * 0.3, 0, TAU); g.fill(); }
    g.restore();
  };
  EL.habitacle.demo = function (g, t) {
    EL.habitacle(g, { rapproche: 1 + 0.75 * Math.pow(Math.min(1, t / 3), 2.2), pluie: 0.6 });
    if (EL.combine) EL.combine(g, { y: 1270 }); if (EL.volant) EL.volant(g, { y: 1430 });
  };
})();
