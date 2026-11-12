// commun.js : dessin du Reel narratif jasmin (essais/jasmin/cartoon/film.html, 12/11), recopié tel quel pour le Reel explicatif.
// Copie et non import : le film narratif est verrouillé (GO de h) ; ici seuls trois réglages changent, marqués « explicatif ».
// Fournit : g, W, H, TAU, outils (cl, lerp, ss, back, outC, inQ, spr, sprc, bump, mx, rgb, M, rnd, curve), glow, blob, leaf, star4, soft,
// finish (VIG, BLOOM réglables), hero (jasmin), moth (papillon), mothSil, path, closeBG, frameLeaves, drawStem, stemLeaf, garden, view,
// toScr, lv, ourStem, blurOver, dayBG, castShadow, bloomE, openState, OPENED, jas, mass. Repère : BUD = notre jasmin, HZ = horizon.
const cv = document.getElementById('c'), G = cv.getContext('2d');
const mk = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const LO = mk(270, 480), LG = LO.getContext('2d'), XF = mk(1080, 1920), XG = XF.getContext('2d');
let g = G;
const W = 1080, H = 1920, TAU = Math.PI * 2;

// ---------- outils ----------
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, t) => a + (b - a) * t;
const ss = (a, b, x) => { const t = cl((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const back = (x, s = 1.70158) => { x = cl(x); const y = x - 1; return 1 + (s + 1) * y * y * y + s * y * y; };
const outC = x => { x = cl(x); return 1 - Math.pow(1 - x, 3); };
const inQ = x => { x = cl(x); return x * x; };
const spr = (t, k, w) => t < 0 ? 0 : Math.exp(-k * t) * Math.sin(w * t);
const sprc = (t, k, w) => t < 0 ? 0 : Math.exp(-k * t) * Math.cos(w * t);
const bump = (a, b, t, e = 0.08) => ss(a, a + e, t) * (1 - ss(b - e, b, t));
const hx = h => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
const mx = (a, b, t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];
const rgb = (c, al = 1) => `rgba(${c[0] | 0},${c[1] | 0},${c[2] | 0},${al})`;
const M = (a, b, d) => mx(hx(a), hx(b), cl(d));                     // couleur du couchant → couleur de nuit
const rnd = i => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
function glow(x, y, r, col, al) { if (al <= 0.004) return; const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, `rgba(${col},${al})`); gr.addColorStop(1, `rgba(${col},0)`); g.fillStyle = gr; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); }
// contour organique : jamais un cercle parfait
function blob(cx, cy, rx, ry, seed, n = 11, irr = 0.2, rot = 0) {
  const p = []; for (let i = 0; i < n; i++) { const a = i / n * TAU + rot, r = 1 + irr * (rnd(seed + i * 1.7) - .5) * 2; p.push([cx + Math.cos(a) * rx * r, cy + Math.sin(a) * ry * r]); }
  g.beginPath(); g.moveTo((p[n - 1][0] + p[0][0]) / 2, (p[n - 1][1] + p[0][1]) / 2);
  for (let i = 0; i < n; i++) { const q = p[(i + 1) % n]; g.quadraticCurveTo(p[i][0], p[i][1], (p[i][0] + q[0]) / 2, (p[i][1] + q[1]) / 2); }
  g.closePath();
}
// feuille asymétrique, deux tons, nervure
function leaf(x, y, ang, len, wid, bend, c1, c2, rib) {
  g.save(); g.translate(x, y); g.rotate(ang); const bx = bend * len;
  g.beginPath(); g.moveTo(0, 0); g.bezierCurveTo(-wid, -len * 0.3, -wid * 0.7 + bx * 0.6, -len * 0.8, bx, -len); g.bezierCurveTo(wid * 0.9 + bx * 0.6, -len * 0.75, wid * 1.05, -len * 0.28, 0, 0); g.fillStyle = c1; g.fill();
  if (c2) { g.beginPath(); g.moveTo(0, 0); g.quadraticCurveTo(bx * 0.35, -len * 0.5, bx, -len); g.bezierCurveTo(wid * 0.9 + bx * 0.6, -len * 0.75, wid * 1.05, -len * 0.28, 0, 0); g.fillStyle = c2; g.fill(); }
  if (rib) { g.strokeStyle = rib; g.lineCap = 'round'; g.lineWidth = Math.max(1.5, wid * 0.045); g.beginPath(); g.moveTo(0, -len * 0.03); g.quadraticCurveTo(bx * 0.35, -len * 0.5, bx * 0.95, -len * 0.95); g.stroke();
    g.lineWidth = Math.max(1, wid * 0.025); for (let k = 1; k <= 3; k++) { const u = k * 0.22, px = bx * 0.5 * u, py = -len * u; g.beginPath(); g.moveTo(px, py); g.quadraticCurveTo(px + wid * 0.4, py - len * 0.1, px + wid * 0.72, py - len * 0.2); g.moveTo(px, py); g.quadraticCurveTo(px - wid * 0.4, py - len * 0.1, px - wid * 0.66, py - len * 0.2); g.stroke(); } }
  g.restore();
}
function star4(x, y, r, col) { g.beginPath(); for (let i = 0; i < 8; i++) { const rr = i % 2 ? r * 0.28 : r, a = i * TAU / 8; g.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } g.closePath(); g.fillStyle = col; g.fill(); }
// dessin doux : on peint en basse définition puis on agrandit (flou d'arrière-plan sans filtre coûteux)
function soft(fn, blur = 0) { const o = g; g = LG; g.setTransform(0.25, 0, 0, 0.25, 0, 0); fn(); g = o; g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high'; if (blur) g.filter = `blur(${blur}px)`; g.drawImage(LO, 0, 0, W, H); g.filter = 'none'; }
// matière : grain de papier et lavis irrégulier, préparés une fois
const grain = mk(540, 960); { const x = grain.getContext('2d'), im = x.createImageData(540, 960); for (let i = 0; i < 540 * 960; i++) { const v = 128 + (rnd(i * 0.37 + 5) - 0.5) * 120; im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = v; im.data[i * 4 + 3] = 255; } x.putImageData(im, 0, 0); }
const wash = mk(36, 64); { const x = wash.getContext('2d'), im = x.createImageData(36, 64); for (let i = 0; i < 36 * 64; i++) { const v = 128 + (rnd(i * 3.1 + 40) - 0.5) * 110; im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = v; im.data[i * 4 + 3] = 255; } x.putImageData(im, 0, 0); }
// un seul traitement d'image pour tout le film, fonction du temps réel (pas du plan) : aucune marche aux coupes
let TNOW = 0;
const curve = (pts, x) => { if (x <= pts[0][0]) return pts[0][1]; for (let i = 1; i < pts.length; i++) if (x <= pts[i][0]) return lerp(pts[i - 1][1], pts[i][1], ss(pts[i - 1][0], pts[i][0], x)); return pts[pts.length - 1][1]; };
let VIG = [[0, 0.22], [3.9, 0.26], [6.9, 0.33], [10, 0.38], [13.5, 0.42], [19, 0.42]], BLOOM = [[0, 0.12], [3.9, 0.15], [6.9, 0.3], [10, 0.6], [13.5, 0.62], [19, 0.7]];
function finish() {
  g.setTransform(1, 0, 0, 1, 0, 0);
  NUIT.bloom(g, g.canvas, curve(BLOOM, TNOW)); const vig = curve(VIG, TNOW);
  const vg = g.createRadialGradient(540, 940, 520, 540, 960, 1240); vg.addColorStop(0, 'rgba(3,6,28,0)'); vg.addColorStop(1, `rgba(3,6,28,${vig})`); g.fillStyle = vg; g.fillRect(0, 0, W, H);
  g.globalCompositeOperation = 'soft-light'; g.imageSmoothingEnabled = true; g.globalAlpha = 0.5; g.drawImage(wash, 0, 0, W, H); g.globalAlpha = 0.26; g.drawImage(grain, 0, 0, W, H);
  g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
}

// ---------- le jasmin héros : un seul modèle, du bouton torsadé à la fleur ouverte ----------
// D'après Jasminum sambac (botanybrisbane.com, PROSEA) : calice à lobes linéaires, tube de corolle court, 5 à 9 lobes
// oblongs à bout arrondi, souvent une deuxième rangée intérieure, étamines cachées dans le tube, bouton teinté de rose.
// Vue de trois quarts. Sept lobes extérieurs inégaux, quatre intérieurs plus courts et plus dressés.
// O[i] = ouverture du pétale i (0 enroulé dans le bouton, 1 ouvert), CU[i] = largeur et bout, en retard sur la base.
const NP = 7, NI = 3, NT = NP + NI;
const PH = [...Array(NT)].map((_, i) => i < NP ? i * TAU / NP + 0.3 + (rnd(i + 70) - .5) * 0.34 : (i - NP) * TAU / NI + 1.2 + (rnd(i + 70) - .5) * 0.3);
const PL = PH.map((_, i) => i < NP ? 0.9 + 0.22 * rnd(i + 80) : 0.5 + 0.08 * rnd(i + 80));
const PW = PH.map((_, i) => i < NP ? 0.3 + 0.07 * rnd(i + 90) : 0.26 + 0.04 * rnd(i + 90));
const PA = PH.map((_, i) => (rnd(i + 95) - .5) * 0.36), PT = PH.map((_, i) => (rnd(i + 99) - .5) * 0.5);   // asymétrie du flanc, biais du bout
const CUP = PH.map((_, i) => i < NP ? 0.12 + 0.07 * rnd(i + 60) : 0.26);
const DORD = [...Array(NP).keys()].sort((a, b) => Math.sin(PH[a]) - Math.sin(PH[b]));      // du fond vers l'avant
const IORD = [...Array(NI).keys()].map(i => i + NP).sort((a, b) => Math.sin(PH[a]) - Math.sin(PH[b]));
function petalPath(L, w, as, tx, tb) {                              // lobe obovale : étroit au tube, large et rond au bout
  g.beginPath(); g.moveTo(-w * 0.1, 0);
  g.bezierCurveTo(-w * 0.32, -L * 0.24, -w * (1.06 + as), -L * 0.48, -w * (0.96 + as * 0.5) + tx * 0.6, -L * 0.8);
  g.bezierCurveTo(-w * (0.7 - tb) + tx, -L * 1.06, w * (0.62 + tb) + tx, -L * 1.07, w * (0.96 - as * 0.5) + tx * 0.6, -L * 0.79);
  g.bezierCurveTo(w * (1.06 - as), -L * 0.47, w * 0.32, -L * 0.24, w * 0.1, 0);
  g.closePath();
}
function hero(cx, cy, S, tilt, O, CU, d, t, opt = {}) {
  const open = cl(O.reduce((s, v) => s + cl(v), 0) / NT), k = 0.6, T = S * 0.22;
  const stem = M('#4E9A62', '#1C6A62', d), stemD = M('#356F4C', '#0E4448', d);
  g.save(); g.translate(cx, cy); g.rotate(tilt); if (opt.sx) g.scale(opt.sx, opt.sy);
  g.lineCap = 'round';
  // tube de la corolle, puis calice à lobes fins qui l'enserrent
  let gr = g.createLinearGradient(-S * 0.05, 0, S * 0.05, 0); gr.addColorStop(0, rgb(M('#AFC39A', '#6F8FB8', d))); gr.addColorStop(0.6, rgb(M('#F2F0D6', '#D6E0F4', d))); gr.addColorStop(1, rgb(M('#D9DDBA', '#9FB2D8', d)));
  g.fillStyle = gr; g.beginPath(); g.moveTo(-S * 0.045, S * 0.1); g.bezierCurveTo(-S * 0.05, -T * 0.4, -S * 0.07, -T * 0.8, -S * 0.08, -T); g.lineTo(S * 0.08, -T); g.bezierCurveTo(S * 0.07, -T * 0.8, S * 0.05, -T * 0.4, S * 0.045, S * 0.1); g.fill();
  for (let i = 0; i < 7; i++) { const a = (i - 3) * 0.34 + 0.06 * Math.sin(t * 2 + i), L = S * (0.3 - 0.025 * Math.abs(i - 3)) * (0.85 + 0.3 * rnd(i + 40)); g.strokeStyle = rgb(i % 2 ? stem : stemD); g.lineWidth = S * 0.028; g.beginPath(); g.moveTo(Math.sin(a) * S * 0.04, S * 0.1); g.quadraticCurveTo(Math.sin(a) * L * 0.5, S * 0.06 - Math.cos(a) * L * 0.5, Math.sin(a * 1.5) * L * 0.75, S * 0.08 - Math.cos(a * 1.3) * L); g.stroke(); }
  g.fillStyle = rgb(stem); blob(0, S * 0.12, S * 0.085, S * 0.07, 3, 8, 0.12); g.fill();
  g.translate(0, -T);
  if (open > 0.02) glow(0, -S * 0.1, S * 1.5, '214,230,255', 0.22 * d * open * (opt.glow ?? 1));
  const base0 = M('#E2E8B6', '#B4C8D6', d), ivory = M('#FFF7E0', '#EEF2FF', d), shadow = M('#C4B48E', '#7A90D2', d);
  const drawPetal = i => {
    const o = O[i], oc = cl(o); if (oc < 0.01) return;
    const inner = i >= NP, tx1 = Math.cos(PH[i]) * PL[i] * S, ty1 = (k * Math.sin(PH[i]) - CUP[i]) * PL[i] * S;
    const a1 = Math.atan2(tx1, -ty1), l1 = Math.hypot(tx1, ty1);
    const a0 = ((inner ? i - NP - 1.5 : i - 3) * 0.05), a = lerp(a0, a1, o) + 0.02 * Math.sin(t * 1.7 + i * 2) * oc + (opt.flut || 0) * 0.05 * Math.sin(t * 9 + i * 1.3);
    const c = cl(CU[i]), L = lerp(S * (inner ? 0.7 : 0.94), l1, oc) * (1 + 0.05 * Math.sin(Math.PI * oc)), w = lerp(PW[i] * S * 0.36, PW[i] * S, c) * (inner ? 1 : 0.9 + 0.1 * Math.abs(Math.sin(PH[i])));
    const tx = Math.sign(a1 || 1) * (c - 0.3) * L * 0.12, tb = PT[i];
    g.save(); g.rotate(a);
    g.save(); g.translate(S * 0.025, S * 0.035); petalPath(L, w, PA[i], tx, tb); g.fillStyle = `rgba(24,40,110,${0.18 * oc})`; g.fill(); g.restore();   // ombre douce portée sur le voisin
    petalPath(L, w, PA[i], tx, tb);
    gr = g.createLinearGradient(0, 0, tx, -L); gr.addColorStop(0, rgb(base0)); gr.addColorStop(0.28, rgb(ivory)); gr.addColorStop(1, '#FFFFFF'); g.fillStyle = gr; g.fill();
    g.save(); petalPath(L, w, PA[i], tx, tb); g.clip();
    gr = g.createLinearGradient(-w, 0, w, 0); gr.addColorStop(0, rgb(shadow, 0.5)); gr.addColorStop(0.5, rgb(shadow, 0)); g.fillStyle = gr; g.fillRect(-w * 1.5, -L * 1.1, w * 3, L * 1.2);   // flanc à l'ombre
    gr = g.createRadialGradient(0, 0, 0, 0, 0, L * 0.42); gr.addColorStop(0, rgb(M('#A9A27C', '#5E70B8', d), 0.42)); gr.addColorStop(1, rgb(shadow, 0)); g.fillStyle = gr; g.fillRect(-w * 1.5, -L * 0.5, w * 3, L * 0.6);   // le cœur s'enfonce dans le tube
    gr = g.createLinearGradient(0, -L * 0.3, tx, -L); gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(1, `rgba(255,255,255,${0.9 * oc})`); g.strokeStyle = gr; g.lineWidth = Math.max(3, S * 0.03);
    g.beginPath(); g.moveTo(-w * 0.2 + tx, -L * 1.04); g.bezierCurveTo(w * (0.62 + tb) + tx, -L * 1.07, w * (0.96 - PA[i] * 0.5) + tx * 0.6, -L * 0.79, w * (1.06 - PA[i]), -L * 0.47); g.stroke();   // liseré de lune sur le bord
    if (Math.sin(PH[i]) < -0.1 && !inner) { g.fillStyle = rgb(M('#8E8AA0', '#3A4C98', d), 0.16 * oc); g.fillRect(-w * 1.5, -L * 1.1, w * 3, L * 1.2); }   // pétales du fond : un ton plus bas
    g.restore();
    g.strokeStyle = rgb(M('#B5A684', '#8DA2DA', d), 0.5); g.lineWidth = Math.max(1.4, S * 0.007); g.lineJoin = 'round'; petalPath(L, w, PA[i], tx, tb); g.stroke();
    g.strokeStyle = rgb(shadow, 0.28); g.lineWidth = Math.max(1, S * 0.006); g.beginPath(); g.moveTo(0, -L * 0.16); g.quadraticCurveTo(tx * 0.3 + w * 0.06, -L * 0.52, tx * 0.8, -L * 0.84); g.stroke();   // pli central, discret
    g.restore();
  };
  DORD.slice(0, 4).forEach(drawPetal);
  const left = cl(1 - O.reduce((s, v, i) => s + (i < NP ? cl(v) * 0.75 : cl(v) * 1.6), 0) / (NP * 0.75 + NI * 1.6));   // le cœur encore torsadé
  if (left > 0.03) {
    const Lb = S * lerp(0.42, 1.0, left), wb = S * 0.3 * lerp(0.42, 1, left);
    g.save(); g.rotate(-0.6 * (1 - left));
    const body = () => { g.beginPath(); g.moveTo(-wb * 0.2, S * 0.02); g.bezierCurveTo(-wb * 1.3, -Lb * 0.12, -wb * 1.15, -Lb * 0.66, -wb * 0.08, -Lb); g.quadraticCurveTo(wb * 0.06, -Lb * 1.04, wb * 0.2, -Lb * 0.96); g.bezierCurveTo(wb * 1.12, -Lb * 0.62, wb * 1.32, -Lb * 0.14, wb * 0.2, S * 0.02); g.closePath(); };
    body(); gr = g.createLinearGradient(-wb, 0, wb, 0); gr.addColorStop(0, rgb(M('#B2BC98', '#6A82C2', d))); gr.addColorStop(0.45, rgb(M('#F6EFD6', '#DCE5F8', d))); gr.addColorStop(0.82, rgb(M('#FFFBEA', '#FFFFFF', d))); gr.addColorStop(1, rgb(M('#FFE9BE', '#E8EEFF', d))); g.fillStyle = gr; g.fill();
    g.save(); body(); g.clip();
    gr = g.createLinearGradient(0, S * 0.04, 0, -Lb * 0.4); gr.addColorStop(0, rgb(M('#9CC27A', '#7FB0A0', d), 0.7)); gr.addColorStop(1, 'rgba(160,200,130,0)'); g.fillStyle = gr; g.fillRect(-S, -Lb * 1.1, 2 * S, Lb * 1.3);
    gr = g.createLinearGradient(0, -Lb, 0, -Lb * 0.5); gr.addColorStop(0, rgb(M('#E9A0B6', '#B29CE6', d), 0.7)); gr.addColorStop(1, 'rgba(236,160,186,0)'); g.fillStyle = gr; g.fillRect(-S, -Lb * 1.1, 2 * S, Lb * 1.3);   // pointe rosée
    [[-1.2, -0.12, 0.2, -0.4, 0.5, -0.97], [-0.9, -0.02, 0.7, -0.22, 0.95, -0.66], [-1.15, -0.5, -0.4, -0.78, -0.04, -1.0]].forEach((c, j) => {        // recouvrement des pétales en spirale
      g.fillStyle = rgb(M('#C9C6A6', '#8EA0D6', d), 0.22); g.beginPath(); g.moveTo(c[0] * wb, c[1] * Lb); g.quadraticCurveTo(c[2] * wb, c[3] * Lb, c[4] * wb, c[5] * Lb); g.quadraticCurveTo(c[2] * wb + wb * 0.18, c[3] * Lb + Lb * 0.05, c[0] * wb + wb * 0.1, c[1] * Lb + Lb * 0.06); g.fill();
      g.strokeStyle = 'rgba(255,255,255,0.55)'; g.lineWidth = S * 0.009; g.beginPath(); g.moveTo(c[0] * wb, c[1] * Lb - S * 0.01); g.quadraticCurveTo(c[2] * wb, c[3] * Lb - S * 0.01, c[4] * wb, c[5] * Lb - S * 0.01); g.stroke(); });
    g.fillStyle = 'rgba(255,255,255,0.45)'; g.beginPath(); g.ellipse(wb * 0.42, -Lb * 0.5, wb * 0.12, Lb * 0.2, -0.1, 0, TAU); g.fill();
    g.restore();
    body(); g.strokeStyle = rgb(M('#A79A76', '#8298D4', d), 0.55); g.lineWidth = Math.max(1.5, S * 0.007); g.stroke();
    g.restore();
  }
  DORD.slice(4).forEach(drawPetal);
  IORD.forEach(drawPetal);
  if (open > 0.2 && left < 0.1) {                                                // la gorge : un petit puits jaune-vert, les étamines restent dedans
    const al = ss(0.2, 0.6, open) * (1 - left / 0.1);
    g.fillStyle = rgb(M('#D7D48C', '#B8C890', d), al); blob(0, -S * 0.02, S * 0.075, S * 0.05, 9, 8, 0.14); g.fill();
    g.fillStyle = rgb(M('#8C8A4C', '#58689A', d), 0.8 * al); g.beginPath(); g.ellipse(0, -S * 0.015, S * 0.03, S * 0.02, 0, 0, TAU); g.fill();
    g.fillStyle = `rgba(250,226,120,${al})`; [[-0.016, -0.03], [0.014, -0.034]].forEach(p => { g.beginPath(); g.ellipse(p[0] * S, p[1] * S, S * 0.012, S * 0.018, p[0] * 9, 0, TAU); g.fill(); });
  }
  g.restore();
}

// ---------- le papillon de nuit ----------
// Repère local : il regarde vers la gauche. ps = pose (toutes les valeurs de 0 à 1 sauf flap −1…1).
function moth(x, y, sc, f, rot, ps, d) {
  const sil = ps.sil || 0;
  const col = mx(M('#FBEBC8', '#EDF1FF', d), hx('#0E1640'), sil * 0.94), col2 = mx(M('#EBCFA0', '#C6D0F2', d), hx('#0E1640'), sil * 0.94), dark = mx(M('#8A6648', '#4C5CA0', d), hx('#0A1030'), sil), wingC = mx(M('#FFF8E4', '#FBFCFF', d), hx('#17225A'), sil * 0.92), wingT = mx(M('#E9C79A', '#B9C6F0', d), hx('#101A4C'), sil * 0.92);
  const sad = ps.sad || 0, wide = ps.wide || 0, happy = ps.happy || 0, dizzy = ps.dizzy || 0, awe = ps.awe || 0, hit = ps.hit || 0, fl = ps.flap || 0;
  g.save(); g.translate(x, y); g.rotate(rot); g.scale(sc * f * (1 - 0.3 * hit), sc * (1 + 0.24 * hit)); g.lineJoin = 'round'; g.lineCap = 'round';
  const wing = (ang, al, back_) => {
    g.save(); g.translate(8, -12); g.rotate(ang);
    g.beginPath(); g.moveTo(0, 0); g.bezierCurveTo(-14, 30, 30, 62, 62, 34); g.bezierCurveTo(80, 14, 44, -8, 0, 0);          // aile postérieure
    g.fillStyle = rgb(mx(wingC, wingT, 0.55), al); g.fill(); g.strokeStyle = rgb(dark, 0.7); g.lineWidth = 2.5; g.stroke();
    g.beginPath(); g.moveTo(0, 0); g.bezierCurveTo(-62, -36, -46, -132, 20, -138); g.bezierCurveTo(84, -124, 66, -32, 0, 0);  // aile antérieure
    const gr = g.createLinearGradient(0, 0, 24, -138); gr.addColorStop(0, rgb(col, al)); gr.addColorStop(0.5, rgb(wingC, al)); gr.addColorStop(1, rgb(wingT, al)); g.fillStyle = gr; g.fill(); g.strokeStyle = rgb(dark, 0.75); g.lineWidth = 2.8; g.stroke();
    if (!back_) { g.fillStyle = rgb(dark, 0.3); g.beginPath(); g.ellipse(20, -86, 14, 11, 0.3, 0, TAU); g.fill(); g.strokeStyle = rgb(dark, 0.35); g.lineWidth = 3; g.beginPath(); g.arc(14, -60, 40, -1.9, -0.5); g.stroke(); [[-26, -98], [-4, -116], [22, -122], [46, -110]].forEach(p => { g.fillStyle = rgb(dark, 0.3); g.beginPath(); g.arc(p[0], p[1], 4, 0, TAU); g.fill(); }); }
    g.restore();
  };
  wing(0.75 + 0.75 * fl - 0.3 * sad, 0.8 + 0.2 * sil, true);
  g.save(); g.translate(28, 14); g.rotate(0.28 + 0.18 * sad);                              // abdomen duveteux
  g.beginPath(); g.ellipse(0, 0, 46, 28, 0, 0, TAU); const gb = g.createLinearGradient(0, -28, 0, 28); gb.addColorStop(0, rgb(col)); gb.addColorStop(1, rgb(col2)); g.fillStyle = gb; g.fill(); g.strokeStyle = rgb(dark); g.lineWidth = 3; g.stroke();
  g.strokeStyle = rgb(dark, 0.35); g.lineWidth = 4.5; [-6, 13, 30].forEach(xx => { g.beginPath(); g.moveTo(xx, -23); g.quadraticCurveTo(xx + 7, 0, xx, 23); g.stroke(); });
  g.restore();
  g.strokeStyle = rgb(dark); g.lineWidth = 4;                                              // petites pattes : elles jouent
  const arm = (bx, by, ex, ey) => { g.beginPath(); g.moveTo(bx, by); g.quadraticCurveTo((bx + ex) / 2 - 4, (by + ey) / 2 + 6, ex, ey); g.stroke(); g.fillStyle = rgb(dark); g.beginPath(); g.arc(ex, ey, 4.5, 0, TAU); g.fill(); };
  if (dizzy > 0.4) { arm(-8, 22, -40, -30); arm(8, 26, -6, -34); } else if (awe > 0.4) { arm(-8, 22, -30, 26); arm(8, 26, -22, 30); } else { arm(-8, 22, -14 - 6 * fl, 44 + 8 * sad); arm(8, 26, 8 + 4 * fl, 48 + 8 * sad); }
  wing(0.15 + 0.85 * fl - 0.3 * sad, 0.97, false);
  for (let i = 0; i < 9; i++) { const a = -1.9 + i * 0.5; g.fillStyle = rgb(i % 2 ? col : mx(col, [255, 255, 255], 0.5)); g.beginPath(); g.arc(-2 + Math.cos(a) * 20, 2 + Math.sin(a) * 24, 12, 0, TAU); g.fill(); }   // collerette
  const lagx = cl(ps.lagx || 0, -24, 24), lagy = cl(ps.lagy || 0, -24, 24) + 30 * sad - 8 * wide + 14 * dizzy;                // antennes plumeuses, en retard sur le corps
  [[-44, -30, -84, -92], [-20, -34, -26, -108]].forEach((a, i) => {
    const ex = a[2] + lagx + (ps.wig || 0) * 12 * Math.sin((ps.ph || 0) * 14 + i * 2), ey = a[3] + lagy, qx = a[0] - 10, qy = a[1] - 40;
    g.strokeStyle = rgb(dark); g.lineWidth = 4; g.beginPath(); g.moveTo(a[0], a[1]); g.quadraticCurveTo(qx, qy, ex, ey); g.stroke();
    g.lineWidth = 2.2; for (let k = 2; k <= 6; k++) { const u = k / 6.5, v = 1 - u, px = v * v * a[0] + 2 * v * u * qx + u * u * ex, py = v * v * a[1] + 2 * v * u * qy + u * u * ey, L = 13 * (1 - Math.abs(u - 0.6)); g.beginPath(); g.moveTo(px - L, py - 3); g.lineTo(px, py); g.lineTo(px + L * 0.9, py - 5); g.stroke(); }
  });
  g.beginPath(); g.arc(-30, -4, 35, 0, TAU); const gh = g.createRadialGradient(-22, -16, 4, -30, -4, 36); gh.addColorStop(0, rgb(mx(col, [255, 255, 255], 0.6 * (1 - sil)))); gh.addColorStop(1, rgb(col)); g.fillStyle = gh; g.fill(); g.strokeStyle = rgb(dark); g.lineWidth = 3; g.stroke();
  if (sil < 0.6) {
    g.fillStyle = `rgba(238,150,150,${0.38 * (1 - sil)})`; g.beginPath(); g.ellipse(-52, 12, 9, 6, 0, 0, TAU); g.fill(); g.beginPath(); g.ellipse(-12, 12, 9, 6, 0, 0, TAU); g.fill();   // joues
    const lx = cl(ps.lx || 0, -1, 1) * 6, ly = cl(ps.ly || 0, -1, 1) * 6;
    [[-46, -8, 14.5], [-18, -10, 16]].forEach((e, ei) => {
      const r = e[2] * (1 + 0.3 * wide);
      if (happy > 0.5) { g.strokeStyle = rgb(dark); g.lineWidth = 4.5; g.beginPath(); g.arc(e[0], e[1] + 5, r * 0.8, Math.PI * 1.12, Math.PI * 1.88); g.stroke(); return; }
      g.fillStyle = '#FFFFFF'; g.beginPath(); g.arc(e[0], e[1], r, 0, TAU); g.fill(); g.strokeStyle = rgb(dark); g.lineWidth = 2.5; g.stroke();
      if (dizzy > 0.4) { g.strokeStyle = '#2A2040'; g.lineWidth = 2.6; g.beginPath(); for (let k2 = 0; k2 < 22; k2++) { const a = k2 * 0.6 + (ps.ph || 0) * 9 * (ei ? 1 : -1), rr = k2 * r / 26; k2 ? g.lineTo(e[0] + Math.cos(a) * rr, e[1] + Math.sin(a) * rr) : g.moveTo(e[0], e[1]); } g.stroke(); return; }
      const st = wide * (1 - awe), pr = lerp(9, 4.5, st) + 2 * awe;
      g.fillStyle = '#241A36'; g.beginPath(); g.arc(e[0] + lx * (1 - st), e[1] + ly * (1 - st) + 3 * sad, pr, 0, TAU); g.fill();
      g.fillStyle = '#FFFFFF'; g.beginPath(); g.arc(e[0] + lx * (1 - st) - pr * 0.35, e[1] + ly * (1 - st) - pr * 0.35 + 3 * sad, pr * 0.36, 0, TAU); g.fill();
      if (awe > 0.3) { g.beginPath(); g.arc(e[0] + lx + pr * 0.4, e[1] + ly + pr * 0.35, pr * 0.2, 0, TAU); g.fill(); }
      const lid = Math.max(0.55 * sad, ps.blink || 0);
      if (lid > 0.02) { g.save(); g.beginPath(); g.arc(e[0], e[1], r + 1.5, 0, TAU); g.clip(); g.fillStyle = rgb(col); g.fillRect(e[0] - r - 2, e[1] - r - 2, 2 * r + 4, (2 * r + 4) * lid); g.restore(); g.strokeStyle = rgb(dark); g.lineWidth = 2.5; g.beginPath(); g.moveTo(e[0] - r, e[1] - r + 2 * r * lid); g.lineTo(e[0] + r, e[1] - r + 2 * r * lid); g.stroke(); }
    });
    g.strokeStyle = rgb(dark); g.lineWidth = 3.5; g.fillStyle = '#2A2040';
    if (dizzy > 0.4) { g.beginPath(); g.moveTo(-46, 18); g.quadraticCurveTo(-40, 12, -34, 18); g.quadraticCurveTo(-28, 24, -22, 18); g.stroke(); }
    else if (wide > 0.5) { g.beginPath(); g.ellipse(-34, 17, 5 + 2 * awe, 7 + 3 * awe, 0, 0, TAU); g.fill(); }
    else if (happy > 0.5) { g.beginPath(); g.arc(-33, 10, 10, 0.15 * Math.PI, 0.85 * Math.PI); g.stroke(); }
    else if (sad > 0.5) { g.beginPath(); g.arc(-33, 24, 8, 1.2 * Math.PI, 1.8 * Math.PI); g.stroke(); }
    else { g.beginPath(); g.arc(-33, 12, 6, 0.2 * Math.PI, 0.8 * Math.PI); g.stroke(); }
  }
  const tg = ps.tongue || 0;                                         // la trompe : enroulée sous la tête, elle se déroule vers une cible (coordonnées du plan)
  if (sil < 0.6) {
    const m0 = [-34, 16]; let ex = -60, ey = 40;
    if (ps.tx !== undefined) { const dx = ps.tx - x, dy = ps.ty - y, cr = Math.cos(-rot), sr = Math.sin(-rot); ex = (dx * cr - dy * sr) / (sc * f * (1 - 0.3 * hit)); ey = (dx * sr + dy * cr) / (sc * (1 + 0.24 * hit)); }
    g.strokeStyle = rgb(dark); g.lineCap = 'round'; g.lineWidth = 4.4;
    if (tg < 0.12) { g.beginPath(); for (let k = 0; k <= 20; k++) { const an = k * 0.6, r = 7 - k * 0.3; const px = m0[0] + 2 + Math.cos(an) * r, py = m0[1] + 8 + Math.sin(an) * r; k ? g.lineTo(px, py) : g.moveTo(px, py); } g.stroke(); }
    else { const e = cl((tg - 0.12) / 0.88), cx_ = m0[0] + (ex - m0[0]) * e, cy_ = m0[1] + (ey - m0[1]) * e, curl = (1 - e) * 10 + (ps.tcurl || 0) * 14;
      g.beginPath(); g.moveTo(m0[0], m0[1]); g.quadraticCurveTo((m0[0] + cx_) / 2 - 4, (m0[1] + cy_) / 2 + 12 + curl, cx_, cy_); g.stroke();
      if (curl > 3) { g.beginPath(); g.arc(cx_ + curl * 0.4, cy_, curl * 0.4, Math.PI, Math.PI * 2.6); g.stroke(); } }
  }
  g.restore();
}
// le même papillon vu de dos, ailes étalées : la silhouette du final (une forme qu'on reconnaît en ombre chinoise)
function mothSil(x, y, sc, fl, al) {
  g.save(); g.translate(x, y); g.scale(sc, sc); g.globalAlpha = al; g.fillStyle = '#0C1440'; g.strokeStyle = '#0C1440'; g.lineCap = 'round';
  [-1, 1].forEach(sd => { g.save(); g.scale(sd * (0.82 + 0.18 * fl), 1);
    g.beginPath(); g.moveTo(4, -14); g.bezierCurveTo(30, -74, 96, -96, 122, -64); g.bezierCurveTo(132, -30, 84, 0, 6, 6); g.fill();          // aile antérieure
    g.beginPath(); g.moveTo(5, 0); g.bezierCurveTo(60, 2, 92, 30, 78, 62); g.bezierCurveTo(52, 82, 16, 50, 4, 20); g.fill();                  // aile postérieure
    g.lineWidth = 3.5; g.beginPath(); g.moveTo(5, -36); g.quadraticCurveTo(14, -76, 40, -94); g.stroke();
    g.lineWidth = 2; for (let k = 1; k <= 4; k++) { const u = k / 5, px = 5 + 35 * u * u + 18 * u * (1 - u), py = -36 - 58 * u - 20 * u * (1 - u); g.beginPath(); g.moveTo(px - 8, py - 1); g.lineTo(px + 7, py + 6); g.stroke(); }
    g.restore(); });
  g.beginPath(); g.ellipse(0, 4, 13, 40, 0, 0, TAU); g.fill(); g.beginPath(); g.arc(0, -36, 15, 0, TAU); g.fill();
  g.restore();
}
// trajectoire par poses clés, en arcs
function path(K, t) {
  let i = 0; while (i < K.length - 2 && t >= K[i + 1][0]) i++;
  const A = K[i], B = K[i + 1]; let u = cl((t - A[0]) / (B[0] - A[0]));
  u = B[3] === 'lin' ? u : B[3] === 'in' ? inQ(u) : B[3] === 'out' ? outC(u) : u * u * (3 - 2 * u);
  const dx = B[1] - A[1], dy = B[2] - A[2], n = Math.hypot(dx, dy) || 1, arc = Math.sin(Math.PI * u) * (B[4] || 0);
  return [lerp(A[1], B[1], u) - dy / n * arc, lerp(A[2], B[2], u) + dx / n * arc];
}

// ---------- décor des plans rapprochés : masses floues, une trouée de lumière ----------
function closeBG(d, sd, sunX, sunY, t) {
  soft(() => {
    let gr = g.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, rgb(M('#FFE7B8', '#0A1648', d))); gr.addColorStop(0.5, rgb(M('#F9C489', '#16327A', d))); gr.addColorStop(1, rgb(M('#E9A77A', '#0C2050', d))); g.fillStyle = gr; g.fillRect(0, 0, W, H);
    glow(sunX, sunY, 620, d < 0.5 ? '255,244,214' : '170,200,255', lerp(0.95, 0.5, d));
    const cs = [['#3C8674', '#123A5C'], ['#2C6A62', '#0C2A4A'], ['#1C4C4E', '#081C3A'], ['#57A084', '#1C5070']];
    [[-80, 500, 420, 620, 0, 2], [150, 1500, 560, 520, 1, 1], [900, 1650, 520, 560, 2, 2], [1060, 950, 380, 560, 3, 0], [980, 180, 420, 300, 4, 1], [120, 60, 380, 260, 5, 3], [520, 1820, 600, 260, 6, 2], [330, 1050, 330, 430, 7, 1], [760, 1180, 300, 330, 8, 0]].forEach(b => {
      g.fillStyle = rgb(M(cs[b[5]][0], cs[b[5]][1], d)); blob(b[0] + 14 * Math.sin(t * 0.4 + b[4]), b[1], b[2], b[3], sd + b[4] * 13, 12, 0.22); g.fill(); });
    for (let i = 0; i < 16; i++) {                                  // des feuilles floues plutôt que des taches : on lit un feuillage, pas des formes
      const q = sd * 7 + i * 13, side = i % 2 ? 1 : -1, x = 540 + side * (330 + 260 * rnd(q)) , y = 120 + 1700 * rnd(q + 1), ang = side * (0.6 + 1.6 * rnd(q + 2)) + 0.04 * Math.sin(t * 0.7 + i), c = cs[i % 4];
      leaf(x + 10 * Math.sin(t * 0.5 + i), y, ang, 280 + 220 * rnd(q + 3), 90 + 60 * rnd(q + 4), (rnd(q + 5) - .5) * 0.3, rgb(M(c[0], c[1], d), 0.92), rgb(mx(M(c[0], c[1], d), [200, 235, 215], 0.2 + 0.08 * (1 - d)), 0.92), null); }
    for (let i = 0; i < 12; i++) { g.fillStyle = `rgba(255,250,225,${0.07 + 0.08 * rnd(i + sd)})`; g.beginPath(); g.arc(sunX + (rnd(i + sd + 5) - .5) * 900, sunY + (rnd(i + sd + 9) - .4) * 700, 26 + 60 * rnd(i + sd + 13), 0, TAU); g.fill(); }
  }, 7);
}
function frameLeaves(d, t, list) {                                  // feuilles sombres du tout premier plan : elles cadrent
  list.forEach((l, i) => leaf(l[0], l[1], l[2] + 0.03 * Math.sin(t * 0.9 + i), l[3], l[4], l[5], rgb(M('#1F5648', '#061830', d)), rgb(M('#2C7060', '#0A2444', d)), null));
}
function zzz(x, y, s, amt, t) {
  if (amt <= 0.01) return;
  for (let k = 0; k < 3; k++) { const ph = (t * 0.6 + k / 3 + 0.3) % 1, q = s * (0.5 + ph * 0.8), xx = x - ph * 3.2 * s + Math.sin(ph * 6) * 0.5 * s, yy = y - ph * 6.5 * s;
    g.strokeStyle = `rgba(255,255,255,${Math.sin(Math.PI * ph) * amt * 0.95})`; g.lineWidth = s * 0.26; g.lineCap = 'round'; g.lineJoin = 'round'; g.beginPath(); g.moveTo(xx - q, yy - q); g.lineTo(xx + q, yy - q); g.lineTo(xx - q, yy + q); g.lineTo(xx + q, yy + q); g.stroke(); }
}
const SHUT = Array(NT).fill(0);

// tige effilée : un ton, une ombre d'un côté, un reflet de l'autre (plus de trait uniforme)
function drawStem(x0, y0, ax, ay, bx, by, x1, y1, w0, w1, d) {
  const P = []; for (let i = 0; i <= 28; i++) { const u = i / 28, v = 1 - u, x = v * v * v * x0 + 3 * v * v * u * ax + 3 * v * u * u * bx + u * u * u * x1, y = v * v * v * y0 + 3 * v * v * u * ay + 3 * v * u * u * by + u * u * u * y1;
    const dx = 3 * (v * v * (ax - x0) + 2 * v * u * (bx - ax) + u * u * (x1 - bx)), dy = 3 * (v * v * (ay - y0) + 2 * v * u * (by - ay) + u * u * (y1 - by)), n = Math.hypot(dx, dy) || 1, w = lerp(w0, w1, u) / 2 * (1 + 0.06 * Math.sin(u * 17));
    P.push([x, y, -dy / n * w, dx / n * w]); }
  const band = (o0, o1, col) => { g.beginPath(); P.forEach((p, i) => { const X = p[0] + p[2] * o0, Y = p[1] + p[3] * o0; i ? g.lineTo(X, Y) : g.moveTo(X, Y); }); for (let i = P.length - 1; i >= 0; i--) g.lineTo(P[i][0] + P[i][2] * o1, P[i][1] + P[i][3] * o1); g.closePath(); g.fillStyle = col; g.fill(); };
  band(-1, 1, rgb(M('#4E9A62', '#1C6A62', d)));
  band(0.25, 1, rgb(M('#2F6F4A', '#0C4046', d), 0.6));
  band(-0.72, -0.42, rgb(M('#9AD39A', '#5FB0A8', d), 0.5));
}
function leafPath(len, wid, bx) { g.beginPath(); g.moveTo(0, 0); g.bezierCurveTo(-wid, -len * 0.3, -wid * 0.7 + bx * 0.6, -len * 0.8, bx, -len); g.bezierCurveTo(wid * 0.9 + bx * 0.6, -len * 0.75, wid * 1.05, -len * 0.28, 0, 0); }
// feuille de tige peinte : base plus sombre, reflet allongé côté lumière, nervures légères et irrégulières
function stemLeaf(x, y, a, L, w, b, d) {
  const c1 = M('#3F8A5C', '#125A5A', d), c2 = M('#5CA874', '#2A8A7E', d), rib = M('#2B6446', '#0A3E44', d), bx = b * L;
  leaf(x, y, a, L, w, b, rgb(c1), rgb(c2), null);
  g.save(); g.translate(x, y); g.rotate(a); leafPath(L, w, bx); g.clip();
  let gr = g.createLinearGradient(0, 0, bx, -L); gr.addColorStop(0, rgb(rib, 0.55)); gr.addColorStop(0.4, rgb(rib, 0)); gr.addColorStop(0.85, 'rgba(230,255,220,0)'); gr.addColorStop(1, `rgba(230,255,220,${0.18 - 0.08 * d})`); g.fillStyle = gr; g.fillRect(-w * 1.5, -L * 1.05, w * 3, L * 1.1);
  g.fillStyle = `rgba(225,255,235,${0.13 - 0.04 * d})`; g.beginPath(); g.ellipse(w * 0.42 + bx * 0.4, -L * 0.52, w * 0.18, L * 0.24, b * 0.6 + 0.12, 0, TAU); g.fill();
  g.strokeStyle = rgb(rib, 0.5); g.lineCap = 'round'; g.lineWidth = Math.max(1.5, w * 0.035); g.beginPath(); g.moveTo(0, -L * 0.02); g.quadraticCurveTo(bx * 0.35, -L * 0.5, bx * 0.95, -L * 0.95); g.stroke();
  g.lineWidth = Math.max(1, w * 0.018);
  for (let k = 0; k < 5; k++) { const u = 0.16 + k * 0.16 + 0.03 * Math.sin(k * 3.1), px = bx * 0.5 * u, py = -L * u, sd = k % 2 ? 1 : -1, ln = w * (0.55 + 0.15 * Math.sin(k * 2.3)); g.beginPath(); g.moveTo(px, py); g.quadraticCurveTo(px + sd * ln * 0.5, py - L * 0.06, px + sd * ln, py - L * 0.16); g.stroke(); }
  g.restore();
}

const mx3 = (a, b, c, x) => x < 0.5 ? mx(hx(a), hx(b), x * 2) : mx(hx(b), hx(c), x * 2 - 1);
// ================= LE JARDIN : un seul lieu, vu par tous les plans =================
// Coordonnées du monde = l'image du plan 2 au repos. La caméra regarde vers l'ouest : le soleil se couche derrière
// la ligne d'arbres, l'arche se tient au milieu de la pelouse, le bouton pousse au bord, à gauche, en BUD.
// Chaque plan est une vue de ce même jardin : view(V) avec V = [x écran du bouton, y écran du bouton, zoom].
const MOONW = [800, 1030, 54], BUD = [360, 1500], HZ = 1180, ARCHW = [800, 1215, 70, 130];   // l'arche lointaine : x, pied, demi-largeur, hauteur
const SHRUBS = [[120, 1330, 150, 150, 61], [940, 1350, 170, 165, 62], [740, 1270, 95, 95, 63], [1880, 1390, 210, 175, 64], [1460, 1300, 120, 110, 65]];   // explicatif : deux massifs à droite, où dort le papillon
function view(V) { g.translate(V[0], V[1]); g.scale(V[2], V[2]); g.translate(-BUD[0], -BUD[1]); }
const toScr = (V, w) => [V[0] + (w[0] - BUD[0]) * V[2], V[1] + (w[1] - BUD[1]) * V[2]];
const lv = (A, B, x) => [lerp(A[0], B[0], x), lerp(A[1], B[1], x), lerp(A[2], B[2], x)];
const V2G = [BUD[0], BUD[1], 1], V3G = [540, 1250, 1.05];               // cadrages du plan 2 (large) et du plan 3 (la fleur au centre)
const WL = [[-82, 550, 1.9, 533, 158, 0.1], [35, 233, 2.6, 467, 142, -0.1], [977, 1958, -0.75, 433, 150, 0]];   // les grandes feuilles du premier plan, dans le monde
const leavesAt = (V, d, t) => frameLeaves(d, t, WL.map(l => { const q = toScr(V, l); return [q[0], q[1], l[2], l[3] * V[2], l[4] * V[2], l[5]]; }));
function ourStem(nx, ny, a, lr, d) {                                    // notre tige et ses deux feuilles, les mêmes dans tous les plans (monde)
  drawStem(BUD[0] + 50, 2100, BUD[0] + 40, 1840, nx - Math.sin(a) * 200, ny + 40 + Math.cos(a) * 200, nx, ny + 36, 28, 19, d);
  stemLeaf(BUD[0] + 42, 1800, 1.15 - lr, 320, 112, 0.12, d); stemLeaf(BUD[0] + 38, 1720, -1.2 + lr, 300, 104, -0.1, d);
}
function blurOver(V, st, a, blur) { if (a < 0.01) return; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = a; soft(() => { g.save(); view(V); garden(st); g.restore(); }, blur); g.globalAlpha = 1; g.restore(); }   // mise au point : le même fond, flou
// st : sunX, sunY (monde), k (couchant → crépuscule violet), n (crépuscule → nuit), t
function garden(st) {
  const { sunX, sunY, t } = st, k = st.k || 0, n = st.n || 0, e = cl((HZ - 10 - sunY) / 410), gset = 1 - e;
  const sky = (a, b, c, dk, nt) => mx(mx(mx3(a, b, c, gset), hx(dk), k), hx(nt), n);
  const top = sky('#6A9FD6', '#7E8FD8', '#3B3A8C', '#1E1E60', '#02061A'), mid = sky('#D9D4B8', '#E6A3A0', '#8A5AA8', '#4A3C8C', '#0B2A7A'), hor = sky('#FFD48A', '#FFA060', '#E07898', '#B0609A', '#2A4AA0');
  let gr = g.createLinearGradient(0, -400, 0, HZ); gr.addColorStop(0, rgb(top)); gr.addColorStop(0.6, rgb(mid)); gr.addColorStop(1, rgb(hor)); g.fillStyle = gr; g.fillRect(-1200, -1200, 3600, HZ + 1220);
  const nn = cl(0.25 * k + n); NUIT.ciel(g, { rect: [-500, -600, 3100, HZ + 600], n: nn, t, light: [MOONW[0], MOONW[1]], seed: 1, clouds: 0.5, mw: st.mw == null ? 1 : st.mw });   // nuit (nuit.js) : les étoiles s'allument une à une, puis la Voie lactée ; même repère du monde dans tous les plans, donc coupes identiques
  const mr = st.moon || 0; if (mr > 0.001) { const my = lerp(HZ + 70, MOONW[1], outC(mr)), ma = ss(0, 0.25, mr);   // la lune se lève là où le soleil s'est couché, derrière l'arche
    glow(MOONW[0], my, 480, '150,185,255', 0.3 * ma); glow(MOONW[0], my, 170, '230,238,255', 0.4 * ma);
    g.fillStyle = `rgba(252,248,230,${ma})`; g.beginPath(); g.arc(MOONW[0], my, MOONW[2], 0, TAU); g.fill();
    g.fillStyle = `rgba(204,202,186,${0.45 * ma})`; [[-17, -13, 10], [18, 14, 7], [-24, 16, 6]].forEach(c => { g.beginPath(); g.arc(MOONW[0] + c[0], my + c[1], c[2], 0, TAU); g.fill(); }); }
  const sunC = mx(hx('#FFE7A0'), hx('#FF7A3A'), cl(gset * 1.2));
  if (sunY < HZ + 120) { glow(sunX, sunY, 900, `${sunC.map(v => v | 0).join(',')}`, (0.55 * (0.3 + 0.7 * e) + 0.25 * (1 - k)) * (1 - n)); glow(sunX, sunY, 260, '255,240,200', 0.8 * e + 0.1 * (1 - k));
    g.fillStyle = rgb(sunC); g.beginPath(); g.arc(sunX, sunY, 80, 0, TAU); g.fill(); g.fillStyle = 'rgba(255,255,240,0.6)'; g.beginPath(); g.arc(sunX, sunY, 56, 0, TAU); g.fill(); }
  [[260, 520, 300, 34], [820, 430, 260, 28], [520, 860, 380, 30], [940, 980, 240, 22]].forEach((c, i) => {   // nuages éclairés par en dessous
    const x = c[0] + t * 8 * (i % 2 ? 1 : -1); g.fillStyle = rgb(mx(mid, [255, 255, 255], 0.1 * e), 0.8 * (1 - nn)); blob(x, c[1], c[2], c[3], i * 7 + 3, 10, 0.3); g.fill();
    g.fillStyle = rgb(mx(hor, [255, 200, 150], 0.4 * (1 - k)), 0.85 * (1 - k * 0.7) * (1 - n) * (1 - nn)); blob(x + 10, c[1] + c[3] * 0.45, c[2] * 0.85, c[3] * 0.45, i * 7 + 5, 10, 0.3); g.fill(); });
  const treeC = mx(mx(mx3('#4E6A50', '#4A3C5C', '#2A2448', gset), hx('#14123A'), k), hx('#050C24'), n);   // ligne d'arbres : le soleil passe derrière
  g.fillStyle = rgb(treeC);
  for (let i = 0; i < 34; i++) { const x = -420 + i * 88   /* explicatif : la ligne d'arbres continue vers la droite (lieu du papillon) */ + 30 * rnd(i + 700), h = (110 + 120 * rnd(i + 710)) * (0.4 + 0.6 * cl(Math.abs(x - MOONW[0]) / 260));   /* trouée au bout du chemin */ if (i % 4 === 1) { g.beginPath(); g.moveTo(x - 40, HZ + 20); g.quadraticCurveTo(x - 20, HZ - h * 0.8, x, HZ - h * 1.4); g.quadraticCurveTo(x + 20, HZ - h * 0.8, x + 40, HZ + 20); g.fill(); } else { blob(x, HZ - h * 0.55, 70 + 30 * rnd(i + 720), h * 0.6, i + 730, 11, 0.24); g.fill(); } }
  g.fillRect(-1200, HZ - 10, 3600, 40);
  gr = g.createLinearGradient(0, HZ, 0, 2300); gr.addColorStop(0, rgb(mx(mx(mx3('#A8B060', '#A08A50', '#4A4A6A', gset), hx('#2A2A5A'), k), hx('#0A1A3C'), n))); gr.addColorStop(1, rgb(mx(mx(mx3('#4E7E44', '#3C5A3A', '#22304A', gset), hx('#141C40'), k), hx('#050E26'), n))); g.fillStyle = gr; g.fillRect(-1200, HZ + 20, 3600, 2000);
  glow(sunX, HZ + 40, 520, `${sunC.map(v => v | 0).join(',')}`, 0.35 * e);
  g.fillStyle = rgb(mx(hor, [255, 255, 255], 0.15), 0.14 + 0.1 * n); g.beginPath(); g.moveTo(560, 2100); g.bezierCurveTo(620, 1600, 760, 1400, ARCHW[0] - 18, ARCHW[1]); g.lineTo(ARCHW[0] + 18, ARCHW[1]); g.bezierCurveTo(820, 1400, 880, 1600, 1000, 2100); g.fill();   // le chemin vers l'arche
  { const [ax, ay, aw, ah] = ARCHW; g.strokeStyle = rgb(treeC); g.lineWidth = 9; g.lineCap = 'round'; g.beginPath(); g.moveTo(ax - aw, ay); g.lineTo(ax - aw, ay - ah * 0.55); g.bezierCurveTo(ax - aw, ay - ah * 1.15, ax + aw, ay - ah * 1.15, ax + aw, ay - ah * 0.55); g.lineTo(ax + aw, ay); g.stroke(); }   // l'arche : on la verra fleurir à la fin
  SHRUBS.forEach(m => {                                                 // massifs du milieu, liseré de contre-jour, ombres qui s'allongent
    const base = mx(mx(mx3('#3E5E40', '#40405A', '#2E2E5A', gset), hx('#24245A'), k), hx('#0A1A40'), n); blob(m[0], m[1], m[2], m[3], m[4], 12, 0.22); g.fillStyle = rgb(base); g.fill();
    g.save(); blob(m[0], m[1], m[2], m[3], m[4], 12, 0.22); g.clip(); g.strokeStyle = rgb(mx(mx(sunC, hor, gset), [120, 150, 220], n), 0.4 + 0.4 * e - 0.2 * k); g.lineWidth = 16; blob(m[0] + 4, m[1] + 10, m[2], m[3], m[4], 12, 0.22); g.stroke(); g.restore();
    const L = cl(60 / (e + 0.1), 0, 700); if (e > 0.02) { g.fillStyle = `rgba(10,20,40,${0.28 * e})`; g.beginPath(); g.ellipse(m[0] - (sunX - m[0]) * L / 1800, m[1] + m[3] * 0.6 + L * 0.45, m[2] * 0.85, L * 0.5 + 10, -(sunX - m[0]) * 0.0006, 0, TAU); g.fill(); } });   // ombre qui s'allonge vers nous
  return { sunC, hor, e, gset };
}

const bloomE = p => 1.06 * ss(0, 0.78, p) - 0.06 * ss(0.78, 1.3, p);      // montée douce, léger dépassement, stabilisation
function openState(u, t0 = 0.55, step = 0.17, dur = 1.0) {           // spirale : un pétale après l'autre, la base d'abord, la largeur et le bout ensuite ; la rangée intérieure en dernier
  const O = [], CU = [];
  for (let i = 0; i < NT; i++) { const st = i < NP ? t0 + i * step : t0 + (NP - 1) * step * 0.6 + 0.35 + (i - NP) * step * 0.85, dd = i < NP ? dur : dur * 0.85;
    O[i] = bloomE((u - st) / dd); CU[i] = bloomE((u - st - 0.24) / (dd + 0.12)); }
  return { O, CU };
}
const OPENED = openState(99);
// ---------- jardin : petite fleur vue de face, massifs, bouquets ----------
function jas(x, y, r, o, rot, d, seed, gl = 1) {
  g.save(); g.translate(x, y); g.rotate(rot); g.scale(1, 0.84);
  if (o <= 0.02) { g.fillStyle = rgb(M('#F4F1D2', '#93A9D2', d)); g.beginPath(); g.ellipse(0, 0, r * 0.26, r * 0.5, 0, 0, TAU); g.fill(); g.restore(); return; }
  const oo = Math.min(o, 1.15), n = 6 + (seed % 3);
  glow(0, 0, r * 2.6, '210,228,255', 0.2 * d * cl(o) * gl);
  for (let k2 = 0; k2 < n; k2++) { g.rotate(TAU / n); const L = r * oo * (0.9 + 0.25 * rnd(seed + k2)), w = r * 0.34;
    g.beginPath(); g.moveTo(0, 0); g.bezierCurveTo(-w * 0.5, -L * 0.2, -w * 1.25, -L * 0.75, -w * 0.1, -L); g.bezierCurveTo(w * 0.8, -L * 0.82, w * 0.6, -L * 0.25, 0, 0);
    const gr = g.createLinearGradient(-w, 0, w, 0); gr.addColorStop(0, rgb(M('#E2CFA6', '#94A9E4', d))); gr.addColorStop(0.6, rgb(M('#FFF6DE', '#EEF2FF', d))); gr.addColorStop(1, '#FFFFFF'); g.fillStyle = gr; g.fill(); }
  g.fillStyle = rgb(M('#EFD98A', '#F0E2A0', d)); g.beginPath(); g.arc(0, 0, r * 0.13, 0, TAU); g.fill();
  g.restore();
}
// massif : une forme organique, une lumière qui vient de la lune, peu de feuilles mais placées sur le bord éclairé
function mass(cx, cy, rx, ry, seed, base, light, rim, lit, nleaf, t, sw, mdir = -0.9) {
  blob(cx, cy, rx, ry, seed, 13, 0.2); g.fillStyle = rgb(base); g.fill();
  g.save(); blob(cx, cy, rx, ry, seed, 13, 0.2); g.clip();
  const lx = cx + Math.cos(mdir) * rx * 0.7, ly = cy + Math.sin(mdir) * ry * 0.9, gr = g.createRadialGradient(lx, ly, 0, lx, ly, Math.max(rx, ry) * 1.25);
  gr.addColorStop(0, rgb(light, 0.85 * lit)); gr.addColorStop(1, rgb(light, 0)); g.fillStyle = gr; g.fillRect(cx - rx * 1.5, cy - ry * 1.5, rx * 3, ry * 3);
  for (let i = 0; i < 4; i++) { g.fillStyle = `rgba(2,8,30,${0.16 + 0.1 * rnd(seed + i)})`; blob(cx + (rnd(seed + i * 3) - .6) * rx * 1.2, cy + (rnd(seed + i * 5) - .2) * ry, rx * 0.4, ry * 0.36, seed + i * 9, 8, 0.3); g.fill(); }
  g.restore();
  for (let i = 0; i < nleaf; i++) { const q = seed * 3 + i, an = mdir + (rnd(q) - .5) * 2.9, ex = cx + Math.cos(an) * rx * 0.93, ey = cy + Math.sin(an) * ry * 0.93, tw = 1 - Math.abs(an - mdir) / 1.5;
    leaf(ex, ey, an + Math.PI / 2 + (rnd(q + 2) - .5) * 0.9 + sw * (0.6 + rnd(q + 4)), Math.min(rx, ry) * (0.3 + 0.24 * rnd(q + 6)), Math.min(rx, ry) * 0.1, (rnd(q + 8) - .5) * 0.3, rgb(mx(base, rim, cl(tw) * lit * 0.6)), rgb(mx(base, rim, cl(tw + 0.25) * lit)), null); }
}

function castShadow(dx, dy, fn) { g.save(); g.translate(dx, dy); g.filter = 'blur(10px) brightness(0)'; g.globalAlpha = 0.22; fn(); g.restore(); g.filter = 'none'; g.globalAlpha = 1; }   // ombre portée : la lumière vient du soleil, en haut à droite
