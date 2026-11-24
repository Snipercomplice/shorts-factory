// ÉLÉMENT « volant » : volant vu du conducteur : jante épaisse en cuir, branches, coussin central dont la couture d'airbag peut s'allumer.
// EL.volant(g, { x: 540, y: 1330, echelle: 1, couture: 0, eclat: 0, coussin: true, avant: true, arriere: true }) ; pour glisser une main ou un sac ENTRE les branches et la jante : arriere seul, puis le contenu, puis avant seul. EL.volant.JANTE = { centre, rx, ry, largeur } pour poser des mains sur la jante.
// Extrait du Reel « main à midi » v4 (essais/main_midi, PR #604), paramétré pour tous les films. Statut : elements/registre.json
// (un film ne le prend comme héros qu'une fois validé par h : tools/elements.py verifier). Charger elements/_commun.js avant.
(function () {
  const EL = window.EL = window.EL || {};
  const WC = [540, 1330], RX = 430, RY = 380, RW = 58;
  EL.volant = function (g, o = {}) {
  const { TAU, cl, lerp, rnd, lin, rad, glow, poly, smooth } = EL.aides(g);
  function wheel(front) {
    // jante en tore : on la dessine en anneau elliptique avec un dégradé radial (dessus clair, dessous sombre)
    const ring = (rx, ry) => { g.beginPath(); g.ellipse(WC[0], WC[1], rx, ry, 0, 0, TAU); };
    g.save();
    if (!front) {
      // branches et moyeu (derrière le sac)
      g.fillStyle = '#0d1016';
      for (const a of [Math.PI, 0, Math.PI / 2]) { g.save(); g.translate(WC[0], WC[1]); g.rotate(a); g.beginPath(); g.moveTo(80, -46); g.lineTo(RX - 20, -30); g.lineTo(RX - 20, 30); g.lineTo(80, 60); g.closePath(); g.fill(); g.restore(); }
      g.restore(); return;
    }
    g.beginPath(); g.ellipse(WC[0], WC[1], RX + RW / 2, RY + RW / 2, 0, 0, TAU); g.ellipse(WC[0], WC[1], RX - RW / 2, RY - RW / 2, 0, 0, TAU, true);
    g.fillStyle = '#14171d'; g.fill('evenodd');
    g.clip('evenodd');
    // modelé : lumière blanche du sac sur la face intérieure, lumière froide du dessus, ombre dessous
    g.fillStyle = rad(WC[0], WC[1] - 60, RX - RW, RX + RW, [[0, 'rgba(225,230,240,0.55)'], [0.35, 'rgba(120,130,150,0.18)'], [0.6, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,0.6)']]);
    g.fillRect(0, 800, 1080, 1100);
    g.fillStyle = lin(0, WC[1] - RY, 0, WC[1] + RY, [[0, 'rgba(160,180,215,0.28)'], [0.5, 'rgba(0,0,0,0)'], [1, 'rgba(0,0,0,0.5)']]); g.fillRect(0, 800, 1080, 1100);
    // grain du cuir et couture
    for (let i = 0; i < 1400; i++) { const a = rnd(i) * TAU, rr = (rnd(i + 9) - 0.5) * RW; g.fillStyle = `rgba(255,255,255,${0.02 + rnd(i + 4) * 0.03})`;
      g.fillRect(WC[0] + Math.cos(a) * (RX + rr), WC[1] + Math.sin(a) * (RY + rr), 2, 2); }
    g.setLineDash([7, 9]); g.strokeStyle = 'rgba(200,205,215,0.25)'; g.lineWidth = 2; ring(RX - RW * 0.28, RY - RW * 0.28); g.stroke(); g.setLineDash([]);
    g.restore();
    // liseré de lumière sur l'arête haute
    g.strokeStyle = 'rgba(200,215,240,0.35)'; g.lineWidth = 3; g.beginPath(); g.ellipse(WC[0], WC[1], RX + RW / 2 - 3, RY + RW / 2 - 3, 0, Math.PI * 1.1, Math.PI * 1.9); g.stroke();
  }
  function cover(seam, flash) {
    const x = 540 - 175, y = 1205 - 125, w = 350, h = 250;
    g.save(); g.fillStyle = lin(0, y, 0, y + h, [[0, '#2a2f38'], [1, '#14171d']]); g.beginPath(); g.roundRect(x, y, w, h, 70); g.fill();
    g.strokeStyle = 'rgba(190,205,230,0.25)'; g.lineWidth = 2; g.beginPath(); g.roundRect(x, y, w, h, 70); g.stroke();
    const path = []; for (let i = 0; i <= 60; i++) { const v = i / 60; let px, py;
      if (v < 0.3) { px = x + 40; py = y + h - 40 - (h - 110) * (v / 0.3); } else if (v < 0.7) { const a = Math.PI + Math.PI * (v - 0.3) / 0.4; px = x + w / 2 + Math.cos(a) * (w / 2 - 40); py = y + 70 + Math.sin(a) * 36; } else { px = x + w - 40; py = y + 70 + (h - 110) * ((v - 0.7) / 0.3); } path.push([px, py]); }
    g.lineCap = 'round'; g.lineWidth = 6; g.strokeStyle = 'rgba(255,107,26,0.22)'; g.beginPath(); path.forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.stroke();
    if (seam > 0) { const n = Math.floor(seam * 60); g.strokeStyle = '#FF6B1A'; g.shadowColor = '#FF6B1A'; g.shadowBlur = 22 + 30 * flash; g.lineWidth = 6 + 3 * flash;
      g.beginPath(); for (let i = 0; i <= n; i++) i ? g.lineTo(...path[i]) : g.moveTo(...path[i]); g.stroke(); }
    g.restore();
  }
    g.save(); EL.place(g, o, WC[0], WC[1]);
    if (o.arriere !== false) wheel(false);
    if (o.coussin !== false && o.arriere !== false) cover(o.couture || 0, o.eclat || 0);
    if (o.avant !== false) wheel(true);
    g.restore();
  };
  EL.volant.JANTE = { centre: WC, rx: RX, ry: RY, largeur: RW };
  EL.volant.demo = function (g, t) { g.fillStyle = '#0a0e17'; g.fillRect(0, 0, 1080, 1920); if (EL.combine) EL.combine(g, {});
    EL.volant(g, { couture: Math.min(1, Math.max(0, (t - 0.8) / 1.6)), eclat: Math.max(0, Math.min(1, (t - 2.4) / 0.3)) }); };
})();
