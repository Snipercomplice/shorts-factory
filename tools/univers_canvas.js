// Univers Under the Hood en Canvas : personnages et décors communs aux Reels film-canvas (h 14/11 15:37 : « avoir les bases mais
// pas uniquement les mêmes plans, on reste dans un univers sans faire de copier-coller »).
// Usage, dans un film.html (rendu par tools/rendu_html.mjs, chemin relatif depuis essais/<film>/) :
//   <canvas id="c" width="1080" height="1920"></canvas>
//   <script>const cv = document.getElementById('c'); let g = cv.getContext('2d'); const TAU = Math.PI * 2;</script>
//   <script src="../../tools/univers_canvas.js"></script>
//   <script> ... window.DUR, window.draw(t) du film, qui COMPOSE des plans neufs avec ces pièces ... </script>
// Les pièces se dessinent sur le contexte global `g` ; chacune prend des options (expression, regard, échelle, position).
// RÈGLE : la bibliothèque donne les acteurs et les décors ; chaque film invente ses propres plans (cadrage, lieu, action, lumière).
// Ne pas reprendre tels quels les plans d'un film précédent (P1 « voiture de face qui pousse », coupe marine + carton…) :
// au moins un lieu ou un angle jamais vu, et des actions propres au sujet. Pièces :
//   aides : cl, lerp, ss, curve, spline (caméra sans arrêt), rnd, jolt, lin, rad, rr, shadow, noShadow, txt, label, pill, caption, cam, ridgeOn, canopyOn
//   raccoon(t, o)        tête + épaules du raton (o.isDad = papa : casquette, lunettes, barbe) ; eyes open|closed|squeeze, wink (-1 ou 1 : cet œil-là fermé en clin d'œil, l'autre ouvert), mouth smile|flat|grit|puff|o, brow, browUp (un sourcil levé), ears, lookX/Y, tilt, headS
//   ratonRegard(u, o), ratonErreur(u, o), ratonPause(u, dur, o)   recette V2, R10 : les trois moments du raton, en poses à
//                        passer à raccoon() ; ratonMoment(t, o, moments) choisit la pose à l'instant t, ratonEvenements(moments)
//                        rend les événements à déclarer dans window.timeline(). Planche et essai : tools/planche_raton.mjs
//   standing(x, hy, o, shirt)  raton en buste debout, de face (sweat bleu ; shirt 'plaid' = chemise à carreaux de papa)
//   car(t, o)            la berline crème vue de FACE avec raton au volant (o.dad = papa passager), ceinture, rétroviseur
//   carSide()            flanc arrière de la berline, trappe à carburant ouverte (FD)
//   carRear(t, o)        arrière de la berline vu de derrière, à plat (lit = éclairée par les phares du suiveur, tail = feux arrière, win = lunette) — Reel phares fantômes
//   road(scroll)         route en perspective (horizon HZ = 800) ; station(t), pump(prix, flash), nozzle(gâchette, choc)
//   sleeve(de, à, couleur), handPaw(x, y), paw(x, y, from)   bras et pattes ; engineIcon(x, y, s, couleur)
// Extraites de essais/retro/film.html et essais/essence/film.html (14/11). Couleurs de la série : NAVY, ORANGE, CREAM.
const NAVY = '#0E1621', ORANGE = '#FF6B1A', CREAM = '#F4F1EA';
const FUR = '#8E939C', FUR_D = '#6E737C', FUR_L = '#C4C8CE', MASK = '#25282E';
const STRAP = '#5E646D', STRAP_L = '#8F959D';
const HZ = 800;
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, t) => a + (b - a) * t;
const ss = (a, b, x) => { const t = cl((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const curve = (pts, x) => { if (x <= pts[0][0]) return pts[0][1]; for (let i = 1; i < pts.length; i++) if (x <= pts[i][0]) return lerp(pts[i - 1][1], pts[i][1], ss(pts[i - 1][0], pts[i][0], x)); return pts[pts.length - 1][1]; };
// spline(pts, x) : comme curve() mais sans arrêt à chaque clé (Hermite monotone, Fritsch-Carlson) : la vitesse ne tombe à zéro
// qu'aux extrémités et aux demi-tours ; à préférer pour toute caméra (fil fluidité 22/11, recherche/reel_De167Hmhesj/analyse.md).
const spline = (pts, x) => { const n = pts.length; if (x <= pts[0][0]) return pts[0][1]; if (x >= pts[n - 1][0]) return pts[n - 1][1];
  const d = [], m = [0]; for (let i = 0; i < n - 1; i++) d.push((pts[i + 1][1] - pts[i][1]) / (pts[i + 1][0] - pts[i][0]));
  for (let i = 1; i < n - 1; i++) m.push(d[i - 1] * d[i] <= 0 ? 0 : 3 * (pts[i + 1][0] - pts[i - 1][0]) / ((2 * pts[i + 1][0] - pts[i][0] - pts[i - 1][0]) / d[i - 1] + (pts[i + 1][0] + pts[i][0] - 2 * pts[i - 1][0]) / d[i])); m.push(0);
  let i = 0; while (x > pts[i + 1][0]) i++; const h = pts[i + 1][0] - pts[i][0], u = (x - pts[i][0]) / h, u2 = u * u, u3 = u2 * u;
  return (2 * u3 - 3 * u2 + 1) * pts[i][1] + (u3 - 2 * u2 + u) * h * m[i] + (-2 * u3 + 3 * u2) * pts[i + 1][1] + (u3 - u2) * h * m[i + 1]; };
const rnd = i => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const jolt = (t, t0, amp = 1, f = 38, d = 9) => t < t0 ? 0 : amp * Math.exp(-(t - t0) * d) * Math.sin((t - t0) * f);   // ressort amorti après un choc


function lin(x0, y0, x1, y1, stops) { const gr = g.createLinearGradient(x0, y0, x1, y1); stops.forEach(([o, c]) => gr.addColorStop(o, c)); return gr; }
function rad(x, y, r0, r1, stops) { const gr = g.createRadialGradient(x, y, r0, x, y, r1); stops.forEach(([o, c]) => gr.addColorStop(o, c)); return gr; }
function rr(x, y, w, h, r, fill) { g.beginPath(); g.roundRect(x, y, w, h, r); g.fillStyle = fill; g.fill(); }
function shadow(blur, col = 'rgba(0,0,0,0.35)', dx = 0, dy = 0) { g.shadowBlur = blur; g.shadowColor = col; g.shadowOffsetX = dx; g.shadowOffsetY = dy; }
function noShadow() { g.shadowBlur = 0; g.shadowColor = 'transparent'; g.shadowOffsetX = 0; g.shadowOffsetY = 0; }
function txt(s, x, y, size, col = CREAM, al = 1, weight = 800) {
  g.save(); g.globalAlpha = al; g.font = `${weight} ${size}px Inter, Arial, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.lineWidth = size * 0.16; g.strokeStyle = NAVY; g.lineJoin = 'round'; g.strokeText(s, x, y); g.fillStyle = col; g.fillText(s, x, y); g.restore();
}
function label(s, y, a) { if (a < 0.01) return; g.save(); g.globalAlpha = a; g.font = '800 46px Inter, Arial, sans-serif'; const w = g.measureText(s).width + 70; rr(540 - w / 2, y - 40, w, 80, 40, 'rgba(14,22,33,0.82)'); g.restore(); txt(s, 540, y + 2, 46, CREAM, a); }
function ridgeOn(x, y, amp, seed, col, step = 14) {
  x.fillStyle = col; x.beginPath(); x.moveTo(-20, 1920);
  for (let px = -20; px <= 1100; px += step) x.lineTo(px, y - amp * (0.55 * Math.sin(px * 0.006 + seed) + 0.3 * Math.sin(px * 0.017 + seed * 2.1) + 0.15 * Math.sin(px * 0.041 + seed * 3.7)));
  x.lineTo(1100, 1920); x.fill();
}
function canopyOn(x, cx, by, w, h, dark, mid, light, seed) {     // houppier organique : grappes de disques, ombre en bas, lumière en haut à gauche
  for (let i = 0; i < 26; i++) { const a = rnd(seed + i) * TAU, r = Math.sqrt(rnd(seed + i * 3)) ; const px = cx + Math.cos(a) * r * w * 0.5, py = by - h * 0.5 + Math.sin(a) * r * h * 0.45;
    x.fillStyle = py > by - h * 0.45 ? dark : mid; x.beginPath(); x.arc(px, py, (0.16 + 0.12 * rnd(seed + i * 7)) * w, 0, TAU); x.fill(); }
  for (let i = 0; i < 9; i++) { const px = cx - w * 0.22 + w * 0.3 * rnd(seed + i * 11), py = by - h * 0.78 + h * 0.3 * rnd(seed + i * 13);
    x.fillStyle = light; x.beginPath(); x.arc(px, py, (0.08 + 0.07 * rnd(seed + i * 5)) * w, 0, TAU); x.fill(); }
}
const VP = [540, HZ - 8];
const ROAD_TOP = HZ + 22;                          // la route passe une légère bosse : on ne la voit pas filer jusqu'à l'horizon
const roadX = (sx, y) => { const u = cl((y - VP[1]) / (1920 - VP[1])); return VP[0] + sx * 1500 * u; };
function road(scroll) {
  const wB = 1500;                                   // demi-largeur au bas de l'image
  const X = (sx, y) => roadX(sx, y);
  g.fillStyle = lin(0, HZ, 0, 1920, [[0, '#A39E95'], [0.3, '#7F7C78'], [1, '#55565A']]);
  g.beginPath(); g.moveTo(X(-0.55, ROAD_TOP), ROAD_TOP); g.quadraticCurveTo(540, ROAD_TOP - 10, X(0.55, ROAD_TOP), ROAD_TOP); g.lineTo(X(0.55, 1920), 1920); g.lineTo(X(-0.55, 1920), 1920); g.fill();
  for (let i = 0; i < 300; i++) { const y = HZ + (1920 - HZ) * Math.pow(rnd(i * 5), 1.5), sx = (rnd(i * 3) - 0.5) * 1.05; g.fillStyle = `rgba(255,255,255,${0.03 + 0.05 * rnd(i)})`; g.fillRect(X(sx, y), y, 2 + 3 * rnd(i) * (y - HZ) / 1100, 2); }
  g.strokeStyle = 'rgba(240,236,224,0.85)';
  for (const sx of [-0.5, 0.5]) { g.beginPath(); g.moveTo(X(sx, ROAD_TOP + 2), ROAD_TOP + 2); g.lineTo(X(sx, 1920), 1920); g.lineWidth = 10; g.stroke(); }
  // tirets centraux : profondeur z (1 = bas de l'image), y = VP + (1920-VP)/z
  for (let i = 0; i < 14; i++) {
    const z0 = 1 + ((i * 2.2 + scroll) % 30.8), z1 = z0 + 1.1;
    const y0 = VP[1] + (1920 - VP[1]) / z0, y1 = Math.max(ROAD_TOP + 3, VP[1] + (1920 - VP[1]) / z1); if (y0 < ROAD_TOP + 4) continue;
    const w0 = 0.012 * wB / z0 * 1.2, w1 = 0.012 * wB / z1 * 1.2;
    const c0 = roadX(0, y0), c1 = roadX(0, y1);
    g.fillStyle = '#F2D36B'; g.beginPath(); g.moveTo(c0 - w0, y0); g.lineTo(c0 + w0, y0); g.lineTo(c1 + w1, y1); g.lineTo(c1 - w1, y1); g.fill();
  }
}
function car(t, o) {
  const bob = (o.bob || 0) * Math.sin(t * 11) * 3 + (o.dip || 0);
  g.save(); g.translate(o.cx || 540, (o.cy || 1180) + bob); g.scale(o.s, o.s);
  g.fillStyle = rad(0, 345 - bob, 40, 520, [[0, 'rgba(0,0,0,0.45)'], [1, 'rgba(0,0,0,0)']]); g.beginPath(); g.ellipse(0, 345 - bob, 520, 70, 0, 0, TAU); g.fill();
  for (const sd of [-1, 1]) { rr(sd * 345 - 60, 220 - bob, 120, 140, 26, lin(0, 220, 0, 360, [[0, '#2A2A2C'], [1, '#111']])); g.fillStyle = 'rgba(255,255,255,0.08)'; g.fillRect(sd * 345 - 48, 236 - bob, 14, 110); }
  g.save(); g.translate(0, o.pitch || 0);           // la caisse plonge au freinage, les roues restent au sol
  g.beginPath(); g.moveTo(-430, 30); g.quadraticCurveTo(-440, 270, -400, 300); g.lineTo(400, 300); g.quadraticCurveTo(440, 270, 430, 30); g.closePath();
  g.fillStyle = lin(-440, 0, 440, 0, [[0, '#CFC8B8'], [0.18, '#F3EEE2'], [0.5, '#FBF8F0'], [0.82, '#F3EEE2'], [1, '#C8C1B1']]); g.fill();
  g.beginPath(); g.moveTo(-330, -70); g.lineTo(330, -70); g.quadraticCurveTo(420, -20, 432, 40); g.lineTo(-432, 40); g.quadraticCurveTo(-420, -20, -330, -70); g.closePath();
  g.fillStyle = lin(0, -70, 0, 40, [[0, '#FFFDF7'], [1, '#E9E3D5']]); g.fill();
  g.fillStyle = 'rgba(255,214,160,0.18)'; g.fill();                                                  // reflet chaud du matin sur le capot
  g.strokeStyle = 'rgba(160,150,130,0.45)'; g.lineWidth = 3; g.beginPath(); g.moveTo(-120, -60); g.quadraticCurveTo(-140, 0, -170, 36); g.moveTo(120, -60); g.quadraticCurveTo(140, 0, 170, 36); g.stroke();
  g.beginPath(); g.moveTo(-262, -300); g.quadraticCurveTo(0, -330, 262, -300); g.lineTo(312, -80); g.lineTo(-312, -80); g.closePath();
  g.fillStyle = '#EDE7DA'; g.fill();
  for (const sd of [-1, 1]) { g.save(); g.translate(sd * 335, -110); g.rotate(sd * 0.15); rr(-40, -26, 80, 52, 18, '#E2DBCC'); rr(sd > 0 ? -2 : -36, -20, 38, 40, 12, '#3B4A57'); g.restore(); }
  const ws = new Path2D(); ws.moveTo(-248, -288); ws.quadraticCurveTo(0, -314, 248, -288); ws.lineTo(296, -92); ws.lineTo(-296, -92); ws.closePath();
  g.fillStyle = lin(0, -310, 0, -92, [[0, '#33465A'], [1, '#1A2532']]); g.fill(ws);
  g.save(); g.clip(ws);
  if (o.dad) raccoon(t, { ...o.dad, baseX: -140, isDad: true }); else rr(-200, -250, 110, 90, 30, '#2A3644');   // papa sur le siège passager
  g.fillStyle = '#26313D'; g.fillRect(222, -300, 80, 220);                    // montant de porte côté conducteur (là d'où sort la ceinture)
  rr(222, -266, 34, 40, 10, '#6A7280');                                       // boucle de renvoi (D-ring)
  raccoon(t, o);
  belt(o);
  g.strokeStyle = '#11161C'; g.lineWidth = 16; g.beginPath(); g.ellipse(130, -60 + (o.wheelDy || 0), 105, 40, 0, Math.PI * 1.05, Math.PI * 1.95); g.stroke();   // volant
  if (!o.noHands) for (const sd of [-1, 1]) { g.fillStyle = FUR_D; g.beginPath(); g.ellipse(130 + sd * 92, -88 + (o.wheelDy || 0), 22, 16, sd * 0.4, 0, TAU); g.fill(); }
  rr(-56, -296, 112, 30, 10, '#1E2630');                                      // rétroviseur intérieur
  if (o.paw) paw(o.paw.x, o.paw.y, o.paw.from);
  g.fillStyle = 'rgba(255,255,255,0.16)'; g.beginPath(); g.moveTo(-210, -300); g.lineTo(-140, -300); g.lineTo(-250, -92); g.lineTo(-320, -92); g.fill();
  g.fillStyle = 'rgba(255,255,255,0.08)'; g.beginPath(); g.moveTo(-90, -300); g.lineTo(-60, -300); g.lineTo(-150, -92); g.lineTo(-180, -92); g.fill();
  g.fillStyle = 'rgba(255,226,180,0.10)'; g.fill(ws);                         // le matin dans la vitre
  g.restore();
  g.strokeStyle = '#D6CFC0'; g.lineWidth = 10; g.stroke(ws);
  for (const sd of [-1, 1]) {
    g.save(); g.translate(sd * 300, 70);
    g.beginPath(); g.moveTo(-95, -30); g.quadraticCurveTo(0, -55, 95, -30); g.quadraticCurveTo(100, 30, 60, 40); g.lineTo(-60, 40); g.quadraticCurveTo(-100, 30, -95, -30);
    g.fillStyle = '#B9C3CC'; g.fill(); g.fillStyle = rad(sd * -20, 0, 4, 80, [[0, '#FFFFFF'], [0.5, '#F2F6FA'], [1, '#9AA7B3']]); g.fill();
    g.fillStyle = 'rgba(255,255,255,0.9)'; g.beginPath(); g.ellipse(sd * -30, -6, 26, 18, 0, 0, TAU); g.fill();
    if (o.lights) { g.fillStyle = rad(sd * -20, 0, 10, 160, [[0, `rgba(255,250,225,${0.55 * o.lights})`], [1, 'rgba(255,250,225,0)']]); g.fillRect(-200, -160, 400, 320); }
    g.restore();
  }
  g.beginPath(); g.moveTo(-180, 50); g.lineTo(180, 50); g.quadraticCurveTo(200, 120, 160, 150); g.lineTo(-160, 150); g.quadraticCurveTo(-200, 120, -180, 50);
  g.fillStyle = lin(0, 50, 0, 150, [[0, '#3A4049'], [1, '#1C2026']]); g.fill();
  g.strokeStyle = 'rgba(255,255,255,0.12)'; g.lineWidth = 3; for (let i = 0; i < 5; i++) { g.beginPath(); g.moveTo(-165, 68 + i * 18); g.lineTo(165, 68 + i * 18); g.stroke(); }
  g.beginPath(); g.moveTo(-420, 180); g.quadraticCurveTo(0, 168, 420, 180); g.lineTo(410, 260); g.quadraticCurveTo(0, 276, -410, 260); g.closePath();
  g.fillStyle = lin(0, 170, 0, 270, [[0, '#F6F2E8'], [1, '#D3CCBC']]); g.fill();
  rr(-90, 196, 180, 58, 8, '#FAFAF7'); g.strokeStyle = '#9BA3AB'; g.lineWidth = 3; g.strokeRect(-84, 202, 168, 46);
  for (const sd of [-1, 1]) { g.fillStyle = '#2B3036'; g.beginPath(); g.ellipse(sd * 300, 222, 46, 18, 0, 0, TAU); g.fill(); }
  g.restore();
  g.restore();
}
// la ceinture : du renvoi (montant, à droite de l'image = épaule gauche du conducteur) jusqu'à la patte ou en travers du torse
const D_RING = [238, -246];
function belt(o) {
  const b = o.belt; if (!b) return;
  const hx = 130 + (o.headDx || 0), hy = -175 + (o.headDy || 0);
  let pts;
  if (b.mode === 'hang') pts = [D_RING, [250, -150], [254, -80]];
  else if (b.mode === 'pull') pts = [D_RING, [lerp(250, b.x, 0.35), lerp(-200, b.y, 0.35)], [b.x, b.y]];
  else { const sh = [hx + 74, hy + 72]; pts = [D_RING, sh, [hx - 30, hy + 140], [hx - 120, hy + 210]]; }    // bouclée : passe sur l'épaule, descend en travers du torse
  g.save(); g.lineJoin = 'round'; g.lineCap = 'butt';
  const path = () => { g.beginPath(); g.moveTo(pts[0][0], pts[0][1]); if (pts.length === 3) g.quadraticCurveTo(pts[1][0], pts[1][1], pts[2][0], pts[2][1]); else { g.lineTo(pts[1][0], pts[1][1]); g.quadraticCurveTo(pts[2][0], pts[2][1], pts[3][0], pts[3][1]); } };
  shadow(8, 'rgba(0,0,0,0.45)', -3, 4); g.strokeStyle = STRAP; g.lineWidth = 36; path(); g.stroke(); noShadow();
  g.strokeStyle = STRAP_L; g.lineWidth = 27; path(); g.stroke();
  g.setLineDash([7, 9]); g.lineDashOffset = -(b.slide || 0); g.strokeStyle = 'rgba(30,33,38,0.7)'; g.lineWidth = 2; g.save(); g.translate(0, 0); path(); g.stroke(); g.restore(); g.setLineDash([]);   // couture qui glisse avec la sangle
  if (b.taut) { g.strokeStyle = `rgba(255,214,170,${0.55 * b.taut})`; g.lineWidth = 4; path(); g.stroke(); }    // sangle tendue : un liseré de lumière
  g.restore();
}
// patte du raton (vue de face) : avant-bras qui part du bas du cadre, main sombre qui tient la sangle
function paw(x, y, from = [40, -20]) {
  g.save(); g.translate(x, y); g.scale(1.35, 1.35); g.translate(-x, -y);
  g.strokeStyle = FUR_D; g.lineWidth = 30; g.lineCap = 'round'; g.beginPath(); g.moveTo(from[0], from[1]); g.quadraticCurveTo((from[0] + x) / 2 + 20, Math.max(from[1], y) + 30, x + 6, y + 18); g.stroke();
  g.strokeStyle = 'rgba(255,255,255,0.10)'; g.lineWidth = 6; g.beginPath(); g.moveTo(from[0] + 10, from[1] - 8); g.quadraticCurveTo((from[0] + x) / 2 + 30, Math.max(from[1], y) + 24, x + 14, y + 22); g.stroke();
  g.fillStyle = '#3A3E45'; g.beginPath(); g.ellipse(x, y + 6, 21, 18, -0.3, 0, TAU); g.fill();
  for (let i = 0; i < 4; i++) { g.save(); g.translate(x - 13 + i * 8.5, y - 6); g.rotate(-0.25 + i * 0.16); rr(-4, -12, 8, 15, 4, '#3A3E45'); g.restore(); }
  g.restore();
}
function raccoon(t, o) {
  const hx = (o.baseX ?? 130) + (o.headDx || 0), hy = -175 + (o.headDy || 0), ears = o.ears || 0, hs = o.headS || 1;
  g.save(); g.translate(hx, hy); g.rotate(o.tilt || 0); g.scale(hs, hs);
  g.fillStyle = lin(0, 40, 0, 160, [[0, FUR_D], [1, '#565B63']]); g.beginPath(); g.ellipse(0, 150, 150, 90, 0, Math.PI, TAU); g.fill();
  for (const sd of [-1, 1]) { g.save(); g.translate(sd * 58, -62); g.rotate(sd * (0.25 + 1.0 * ears));
    g.fillStyle = FUR; g.beginPath(); g.moveTo(-30, 18); g.quadraticCurveTo(-8, -50, 6, -52); g.quadraticCurveTo(26, -30, 30, 18); g.fill();
    g.fillStyle = '#4A4E56'; g.beginPath(); g.moveTo(-16, 10); g.quadraticCurveTo(-4, -30, 4, -32); g.quadraticCurveTo(16, -16, 16, 10); g.fill();
    g.fillStyle = FUR_L; g.beginPath(); g.moveTo(-30, 18); g.quadraticCurveTo(-26, 4, -20, 0); g.lineTo(-14, 16); g.fill(); g.restore(); }
  g.beginPath(); g.moveTo(-88, -10);
  g.quadraticCurveTo(-86, -78, 0, -80); g.quadraticCurveTo(86, -78, 88, -10);
  g.lineTo(104, 14); g.lineTo(86, 22); g.lineTo(98, 40); g.lineTo(70, 44); g.quadraticCurveTo(40, 74, 0, 76); g.quadraticCurveTo(-40, 74, -70, 44);
  g.lineTo(-98, 40); g.lineTo(-86, 22); g.lineTo(-104, 14); g.closePath();
  g.fillStyle = rad(-20, -40, 10, 130, [[0, '#A7ACB4'], [1, FUR]]); g.fill();
  g.fillStyle = 'rgba(255,220,170,0.10)'; g.fill();                          // lumière chaude du matin sur le pelage
  g.fillStyle = FUR_D; g.beginPath(); g.moveTo(-14, -78); g.quadraticCurveTo(0, -30, 14, -78); g.fill();
  g.beginPath(); g.moveTo(-92, -4); g.quadraticCurveTo(-60, -40, -12, -18); g.quadraticCurveTo(0, -10, 12, -18); g.quadraticCurveTo(60, -40, 92, -4); g.quadraticCurveTo(60, 20, 20, 8); g.quadraticCurveTo(0, 16, -20, 8); g.quadraticCurveTo(-60, 20, -92, -4);
  g.fillStyle = lin(0, -40, 0, 20, [[0, '#33373E'], [1, MASK]]); g.fill();
  const worry = o.worry || 0, eyes = o.eyes || 'open', brow = o.brow || 0;     // brow > 0 : sourcils froncés (agacement)
  const browUp = o.browUp || 0;                                                // browUp > 0 : un seul sourcil levé (question), celui de droite à l'image
  for (const sd of [-1, 1]) { g.save(); g.translate(sd * 40, -40 + (eyes === 'squeeze' ? 6 : 0) + 6 * brow - (sd === 1 ? 13 * browUp : -3 * browUp)); g.rotate(sd * (-0.15 + 0.45 * worry - 0.55 * brow + (eyes === 'squeeze' ? 0.35 : 0)) - (sd === 1 ? 0.22 * browUp : 0)); g.fillStyle = FUR_L; g.beginPath(); g.ellipse(0, 0, 26, 7, 0, 0, TAU); g.fill(); g.restore(); }
  g.fillStyle = rad(0, 30, 4, 60, [[0, '#FAF9F6'], [1, '#DCDAD5']]); g.beginPath(); g.ellipse(0, 34, 46, 34, 0, 0, TAU); g.fill();
  if (eyes === 'open') for (const sd of [-1, 1]) {
    if (o.wink === sd) { g.strokeStyle = '#F4F2EE'; g.lineWidth = 5.5; g.lineCap = 'round'; g.beginPath(); g.moveTo(sd * 53, -3); g.quadraticCurveTo(sd * 38, -17, sd * 23, -3); g.stroke(); continue; }      // clin d'œil : cet œil est fermé, en arc
    const eo = (o.eyeO || 1) * (1 - 0.35 * brow);
    g.fillStyle = '#FFFFFF'; g.beginPath(); g.ellipse(sd * 38, -6, 15 * (o.eyeW || 1), 15 * eo * (o.eyeW || 1), 0, 0, TAU); g.fill();
    g.fillStyle = '#1A1C20'; g.beginPath(); g.arc(sd * 38 + (o.lookX || 0), -6 + (o.lookY || 0), 9 * (o.pupil || 1), 0, TAU); g.fill();
    g.fillStyle = '#FFFFFF'; g.beginPath(); g.arc(sd * 38 + (o.lookX || 0) + 3, -10 + (o.lookY || 0), 3.2, 0, TAU); g.fill();
    if (brow > 0.05) { g.fillStyle = MASK; g.beginPath(); g.ellipse(sd * 38, -6 - 15 * eo - 2, 18, 9 * brow, sd * -0.35, 0, TAU); g.fill(); }   // paupière qui tombe
  } else {
    g.strokeStyle = '#F4F2EE'; g.lineWidth = 5; g.lineCap = 'round';
    for (const sd of [-1, 1]) { g.beginPath();
      if (eyes === 'squeeze') { g.moveTo(sd * 50, -14); g.lineTo(sd * 32, -6); g.lineTo(sd * 50, 2); }
      else { g.moveTo(sd * 52, -4); g.quadraticCurveTo(sd * 38, -18, sd * 24, -4); }
      g.stroke(); }
  }
  if (o.isDad) {
    g.fillStyle = 'rgba(235,232,226,0.55)'; for (let i = 0; i < 9; i++) { g.beginPath(); g.ellipse(-30 + i * 7.5, 58 + 4 * Math.sin(i), 4, 7, 0, 0, TAU); g.fill(); }        // barbe grise
    g.strokeStyle = '#C9A25C'; g.lineWidth = 4.5; for (const sd of [-1, 1]) { g.beginPath(); g.arc(sd * 38, -6, 22, 0, TAU); g.stroke(); }                   // lunettes rondes dorées
    g.beginPath(); g.moveTo(-16, -8); g.quadraticCurveTo(0, -16, 16, -8); g.stroke();
    g.fillStyle = 'rgba(255,255,255,0.18)'; for (const sd of [-1, 1]) { g.beginPath(); g.ellipse(sd * 38 - 8, -14, 8, 4, -0.5, 0, TAU); g.fill(); }
    g.fillStyle = '#E3E1DC'; for (const sd of [-1, 1]) { g.save(); g.translate(sd * 40, -38 + 6 * (o.brow || 0)); g.rotate(sd * (-0.1 - 0.5 * (o.brow || 0))); g.beginPath(); g.ellipse(0, 0, 28, 9, 0, 0, TAU); g.fill(); g.restore(); }   // sourcils broussailleux
    g.fillStyle = lin(0, -110, 0, -60, [[0, '#6B5640'], [1, '#4E3E2E']]); g.beginPath(); g.moveTo(-84, -56); g.quadraticCurveTo(-80, -112, 0, -114); g.quadraticCurveTo(80, -112, 86, -60); g.quadraticCurveTo(110, -52, 112, -44); g.quadraticCurveTo(0, -60, -84, -56); g.fill();   // casquette plate
    g.strokeStyle = 'rgba(40,30,20,0.4)'; g.lineWidth = 2; for (let i = 0; i < 6; i++) { g.beginPath(); g.moveTo(-70 + i * 26, -100); g.lineTo(-60 + i * 26, -62); g.stroke(); }
  }
  g.fillStyle = lin(0, 12, 0, 34, [[0, '#3A3D44'], [1, '#121316']]); g.beginPath(); g.ellipse(0, 22, 15, 11, 0, 0, TAU); g.fill();
  g.fillStyle = 'rgba(255,255,255,0.5)'; g.beginPath(); g.ellipse(-4, 18, 5, 3, 0, 0, TAU); g.fill();
  g.strokeStyle = '#2A2C31'; g.lineWidth = 4; g.lineCap = 'round'; g.beginPath();
  const m = o.mouth || 'smile';
  if (m === 'smile') { g.moveTo(0, 33); g.lineTo(0, 40); g.moveTo(-22, 40); g.quadraticCurveTo(-10, 54, 0, 42); g.quadraticCurveTo(10, 54, 22, 40); g.stroke(); }
  else if (m === 'flat') { g.moveTo(0, 33); g.lineTo(0, 42); g.moveTo(-16, 48); g.quadraticCurveTo(0, 44, 16, 48); g.stroke(); }
  else if (m === 'grit') { g.moveTo(0, 33); g.lineTo(0, 40); g.stroke(); rr(-20, 42, 40, 14, 5, '#F6F4EF'); g.strokeStyle = '#2A2C31'; g.lineWidth = 2.5; g.beginPath(); g.roundRect(-20, 42, 40, 14, 5); g.moveTo(-20, 49); g.lineTo(20, 49); for (const x of [-10, 0, 10]) { g.moveTo(x, 42); g.lineTo(x, 56); } g.stroke(); }
  else if (m === 'puff') { g.moveTo(0, 33); g.lineTo(0, 40); g.stroke(); g.fillStyle = '#3A2226'; g.beginPath(); g.ellipse(0, 50, 6, 5, 0, 0, TAU); g.fill(); }
  else { g.moveTo(0, 33); g.lineTo(0, 40); g.ellipse(0, 52, 9 * (o.mouthO || 1), 11 * (o.mouthO || 1), 0, 0, TAU); g.stroke(); g.fillStyle = '#3A2226'; g.fill(); }
  g.restore();
}

// =====================================================================================================
// RATON, recette V2 (R10, h 8/12/2026) : il se trompe une fois à l'image, il regarde le spectateur à la question de
// prédiction et au payoff, et l'image ne s'arrête pas pendant la pause. Trois poses qui se composent avec la pose du
// plan `o` (ce que le raton faisait : il regardait l'objet, o.lookX ≠ 0). u = secondes depuis le début du moment.
// Aucune ne dessine : le résultat se passe à raccoon(), standing() ou car(). Ton adulte (h 6/12 02:12 « faut être
// subtil ») : ni goutte de sueur, ni bouche béante, ni yeux exorbités.
// Dans un film, écrire les moments une seule fois et s'en servir pour l'image et pour la déclaration :
//   const RATON = [{ type: 'erreur', t: 9.4, fin: 11.0 }, { type: 'pause', t: 20.6, fin: 21.3 }, { type: 'regard', t: 22.4, fin: 24.6 }];
//   raccoon(t, ratonMoment(t, posePlan, RATON));          window.timeline = () => ({ events: [...ratonEvenements(RATON), ...] });
// =====================================================================================================
const mixN = (a, b, k) => (a ?? 0) + ((b ?? 0) - (a ?? 0)) * k;
function ratonRegard(u, o = {}) {
  // Regard vers le spectateur. Un vrai changement de regard passe par un clignement : paupières fermées de 0,04 à 0,14 s,
  // puis les yeux rouvrent déjà tournés vers la caméra, un peu plus ouverts, tête redressée, oreilles dressées.
  if (u < 0) return o;
  const k = ss(0.04, 0.22, u), cligne = u >= 0.04 && u < 0.14;
  return { ...o, eyes: cligne ? 'closed' : 'open', lookX: mixN(o.lookX, 0, k), lookY: mixN(o.lookY, 0, k),
    eyeO: mixN(o.eyeO ?? 1, 1.12, k), pupil: mixN(o.pupil ?? 1, 1.1, k), brow: mixN(o.brow, 0, k), worry: mixN(o.worry, (o.worry || 0) * 0.3, k),
    tilt: mixN(o.tilt, (o.tilt || 0) * 0.3, k), ears: mixN(o.ears, -0.06, k), headDy: (o.headDy || 0) - 6 * k };
}
function ratonErreur(u, o = {}) {
  // L'erreur (la fausse solution échoue) : sursaut bref (yeux plus ouverts, pupilles serrées, oreilles couchées, tête qui
  // recule), puis grimace retenue qui tient (sourcils inquiets, bouche droite, tête penchée, regard qui tombe sur l'objet).
  if (u < 0) return o;
  const sursaut = ss(0, 0.08, u) * (1 - ss(0.14, 0.4, u)), grimace = ss(0.14, 0.45, u);
  return { ...o, eyes: 'open', eyeO: (o.eyeO ?? 1) * (1 + 0.28 * sursaut - 0.12 * grimace), pupil: (o.pupil ?? 1) * (1 - 0.25 * sursaut),
    ears: (o.ears || 0) + 0.32 * Math.max(sursaut, 0.85 * grimace), worry: Math.max(o.worry || 0, grimace), brow: (o.brow || 0) * (1 - grimace),
    mouth: grimace > 0.5 ? 'flat' : sursaut > 0.3 ? 'o' : (o.mouth || 'smile'), mouthO: 0.55,
    headDy: (o.headDy || 0) - 9 * sursaut + 5 * grimace, tilt: (o.tilt || 0) + 0.07 * grimace, lookY: (o.lookY || 0) + 3 * grimace };
}
function ratonPause(u, dur, o = {}) {
  // Le geste pendant la pause de prédiction (0,5 à 1 s) : le raton regarde le spectateur, penche la tête de 10°, lève un
  // sourcil et s'avance vers lui. La pose change à chaque image du début à la fin de la pause : aucun arrêt sur image
  // (R26 mesure le mouvement pendant les pauses déclarées).
  // Limite connue (juge à l'aveugle, 9/12, trois passages sur une image seule) : ce geste se lit « il regarde devant
  // lui », pas « il attend une réponse » ; c'est la voix qui pose la question. Une patte levée à côté de l'épaule a été
  // essayée puis retirée : fermée elle se lisait « poing levé », ouverte « il dit bonjour ». Si un film veut une patte
  // pendant la pause, elle montre l'objet de la question, pas le spectateur.
  if (u < 0) return o;
  const r = ratonRegard(u, o), p = cl(u / dur), arche = Math.sin(Math.PI * p), avance = ss(0, 1, p), tenue = ss(0, 0.35, p);
  return { ...r, headS: (o.headS || 1) * (1 + 0.06 * avance), headDy: (r.headDy || 0) + 10 * avance, tilt: (r.tilt || 0) + 0.17 * tenue + 0.03 * arche,
    ears: (r.ears || 0) - 0.07 * arche, eyeO: (r.eyeO || 1) + 0.05 * arche, browUp: tenue };
}
function mixPose(a, b, k) {      // passe de la pose a à la pose b : les nombres glissent, le reste bascule à mi-chemin
  const out = { ...a, ...b };
  for (const c of new Set([...Object.keys(a), ...Object.keys(b)])) {
    const x = a[c], y = b[c];
    if (typeof x === 'number' || typeof y === 'number') out[c] = mixN(typeof x === 'number' ? x : (c === 'headS' || c === 'eyeO' || c === 'pupil' ? 1 : 0), typeof y === 'number' ? y : (c === 'headS' || c === 'eyeO' || c === 'pupil' ? 1 : 0), k);
    else out[c] = k < 0.5 ? (x ?? y) : (y ?? x);
  }
  return out;
}
function ratonMoment(t, o, moments, retour = 0.25) {
  // La pose du plan `o`, modifiée par le moment en cours ; après la fin d'un moment, retour à la pose du plan en `retour` s.
  for (const m of moments) {
    const fin = m.fin ?? m.t + 1, f = (u) => m.type === 'pause' ? ratonPause(u, fin - m.t, o) : m.type === 'erreur' ? ratonErreur(u, o) : ratonRegard(u, o);
    if (t >= m.t && t <= fin) return f(t - m.t);
    if (t > fin && t < fin + retour) return mixPose(f(fin - m.t), o, ss(0, retour, t - fin));
  }
  return o;
}
function ratonEvenements(moments) {
  // Ce que le verrou lit dans timeline.json : un raton_regard par regard et par pause, la pause de prédiction avec sa fin.
  const ev = [];
  for (const m of moments) {
    if (m.type === 'regard' || m.type === 'pause') ev.push({ name: 'raton_regard', t: m.t + (m.type === 'pause' ? 0.1 : 0) });
    if (m.type === 'pause') ev.push({ name: 'pause_prediction', t: m.t, fin: m.fin });
  }
  return ev;
}

// =====================================================================================================
// NUIT : ciel, lune, lisière en silhouettes ; la route reprise du décor de la série, assombrie
// =====================================================================================================
function cam(z, cx, cy) { g.translate(540, 1000); g.scale(z, z); g.translate(-cx, -cy); }
function pill(s, x, y, a, col) { g.save(); g.globalAlpha = a; g.font = '800 44px Inter, Arial, sans-serif'; const w = g.measureText(s).width + 56; rr(x - w / 2, y - 36, w, 72, 36, 'rgba(14,22,33,0.88)'); g.restore(); txt(s, x, y + 2, 44, col, a); }
function caption(lines, t, a, b, y = 1500, size = 54) {   // sous-titre bas (≈ 78 %), bandeau sombre léger, au-dessus de la zone masquée par Instagram
  const al = ss(a - 0.06, a + 0.06, t) * (1 - ss(b - 0.08, b, t)); if (al < 0.01) return;
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-over'; g.font = `700 ${size}px Inter, Arial, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle';
  lines.forEach((l, i) => { const w = g.measureText(l).width + 56, yy = y + i * size * 1.18 - 10 * (1 - al);
    g.fillStyle = `rgba(10,14,24,${0.6 * al})`; g.beginPath(); g.roundRect(540 - w / 2, yy - size * 0.72, w, size * 1.44, size * 0.4); g.fill(); });
  g.shadowColor = 'rgba(8,10,20,0.75)'; g.shadowBlur = 18; g.fillStyle = `rgba(255,255,255,${al})`;
  lines.forEach((l, i) => g.fillText(l, 540, y + i * size * 1.18 - 10 * (1 - al)));
  g.restore();
}
const FD = [548, 1012];                         // trappe à carburant (entrée du bec)
const NZA = -0.32;                              // angle du pistolet
const nz = (x, y) => [FD[0] + x * Math.cos(NZA) - y * Math.sin(NZA), FD[1] + x * Math.sin(NZA) + y * Math.cos(NZA)];
function station(t) {
  g.fillStyle = lin(0, 0, 0, 900, [[0, '#9DC4E0'], [1, '#E4ECEE']]); g.fillRect(0, 0, 1080, 1400);
  g.fillStyle = '#D8D1C3'; g.fillRect(0, 720, 1080, 200);                                   // la boutique au fond
  for (let i = 0; i < 6; i++) rr(30 + i * 180, 760, 130, 90, 6, 'rgba(70,95,115,0.55)');
  g.fillStyle = '#C9C1B1'; g.fillRect(0, 900, 1080, 24);
  g.fillStyle = lin(0, 0, 0, 220, [[0, '#2A333F'], [1, '#38424F']]); g.fillRect(0, 0, 1080, 215);   // auvent
  g.fillStyle = ORANGE; g.fillRect(0, 196, 1080, 14);
  for (let i = 0; i < 4; i++) { rr(70 + i * 270, 214, 180, 18, 8, '#FFF8E6'); g.fillStyle = rad(160 + i * 270, 224, 10, 240, [[0, 'rgba(255,248,225,0.35)'], [1, 'rgba(255,248,225,0)']]); g.fillRect(i * 270 - 80, 214, 480, 300); }
  g.fillStyle = lin(0, 1380, 0, 1920, [[0, '#B9B5AD'], [1, '#8F8B83']]); g.fillRect(0, 1380, 1080, 540);   // dalle de béton
  g.strokeStyle = 'rgba(80,76,70,0.35)'; g.lineWidth = 4; g.beginPath(); g.moveTo(0, 1640); g.lineTo(1080, 1600); g.moveTo(520, 1380); g.lineTo(380, 1920); g.stroke();
}
function carSide() {                            // flanc arrière de la berline crème (vue de côté, à plat)
  g.fillStyle = 'rgba(0,0,0,0.25)'; g.beginPath(); g.ellipse(760, 1420, 420, 40, 0, 0, TAU); g.fill();
  g.beginPath(); g.moveTo(330, 700); g.lineTo(760, 690); g.quadraticCurveTo(900, 700, 1000, 860); g.lineTo(1100, 880); g.lineTo(1100, 1360); g.lineTo(330, 1360); g.closePath();
  g.fillStyle = lin(0, 690, 0, 1360, [[0, '#F7F2E7'], [0.45, '#FBF8F0'], [1, '#D9D1C0']]); g.fill();
  g.beginPath(); g.moveTo(360, 730); g.lineTo(740, 722); g.quadraticCurveTo(860, 730, 940, 850); g.lineTo(360, 850); g.closePath();   // vitre arrière
  g.fillStyle = lin(0, 720, 0, 850, [[0, '#42566A'], [1, '#22303E']]); g.fill();
  g.fillStyle = 'rgba(255,255,255,0.18)'; g.beginPath(); g.moveTo(450, 728); g.lineTo(520, 726); g.lineTo(470, 850); g.lineTo(400, 850); g.fill();
  g.strokeStyle = 'rgba(150,140,120,0.5)'; g.lineWidth = 4; g.beginPath(); g.moveTo(330, 900); g.lineTo(1100, 905); g.moveTo(345, 860); g.lineTo(345, 1340); g.stroke();
  g.fillStyle = '#2B2F35'; g.beginPath(); g.arc(880, 1380, 185, Math.PI, TAU); g.fill();                // passage de roue
  g.fillStyle = lin(0, 1240, 0, 1520, [[0, '#2A2A2C'], [1, '#111']]); g.beginPath(); g.arc(880, 1385, 160, 0, TAU); g.fill();
  g.fillStyle = rad(880, 1385, 10, 95, [[0, '#E8EAEC'], [1, '#9DA4AB']]); g.beginPath(); g.arc(880, 1385, 92, 0, TAU); g.fill();
  g.strokeStyle = '#7E868E'; g.lineWidth = 8; for (let i = 0; i < 5; i++) { const a = i * TAU / 5 - 0.3; g.beginPath(); g.moveTo(880 + Math.cos(a) * 22, 1385 + Math.sin(a) * 22); g.lineTo(880 + Math.cos(a) * 84, 1385 + Math.sin(a) * 84); g.stroke(); }
  g.save(); g.translate(FD[0] - 70, FD[1]); g.rotate(-0.9); rr(-8, -62, 16, 124, 8, '#E6DFD0'); g.restore();   // volet ouvert
  g.fillStyle = '#E2DACB'; g.beginPath(); g.arc(FD[0], FD[1], 66, 0, TAU); g.fill();
  g.fillStyle = rad(FD[0], FD[1], 4, 56, [[0, '#0D0F12'], [1, '#2C3036']]); g.beginPath(); g.arc(FD[0], FD[1], 54, 0, TAU); g.fill();
}
function pump(price, flash) {
  g.fillStyle = 'rgba(0,0,0,0.22)'; g.beginPath(); g.ellipse(180, 1442, 190, 26, 0, 0, TAU); g.fill();
  rr(30, 470, 300, 970, 30, lin(30, 0, 330, 0, [[0, '#E9E4DA'], [0.5, '#FAF7F0'], [1, '#D8D2C6']]));
  rr(30, 470, 300, 70, 30, ORANGE); g.fillStyle = ORANGE; g.fillRect(30, 505, 300, 35);
  txt('GAS', 180, 506, 40, CREAM);
  rr(55, 565, 250, 245, 18, '#1B232C');
  g.save(); g.font = '700 30px DejaVu Sans Mono, monospace'; g.textAlign = 'left'; g.fillStyle = '#8FA3B3'; g.fillText('TOTAL $', 80, 610); g.fillText('GALLONS', 80, 730); g.restore();
  g.save(); g.shadowColor = flash ? 'rgba(140,255,170,0.9)' : 'rgba(255,190,90,0.7)'; g.shadowBlur = 18; g.font = '700 74px DejaVu Sans Mono, monospace'; g.textAlign = 'right';
  g.fillStyle = flash ? '#B6FFC6' : '#FFC46B'; g.fillText(price.toFixed(2), 292, 692);
  g.font = '700 50px DejaVu Sans Mono, monospace'; g.fillText((price / 3.559).toFixed(3), 290, 790); g.restore();
  rr(85, 850, 190, 120, 12, '#C9C3B7'); for (let i = 0; i < 3; i++) rr(100 + i * 60, 875, 40, 70, 8, ['#3A3F46', '#F2B33D', '#3A3F46'][i]);   // choix du carburant
  rr(250, 1000, 80, 150, 12, '#BDB7AA'); rr(262, 1020, 56, 40, 8, '#8D877C');           // support du pistolet (vide)
  g.strokeStyle = '#141619'; g.lineWidth = 30; g.lineCap = 'round'; g.beginPath(); g.moveTo(300, 1100);
  const h = nz(-330, 0); g.bezierCurveTo(330, 1420, 330, 1440, h[0] - 40, h[1] + 260); g.quadraticCurveTo(h[0] - 70, h[1] + 80, h[0], h[1]); g.stroke();   // tuyau
}
function nozzle(lever, jolt) {                    // le pistolet : poignée, gâchette (lever 1 = serrée), arceau, bec dans la trappe
  g.save(); g.translate(FD[0], FD[1]); g.rotate(NZA + 0.03 * jolt);
  rr(-140, -12, 150, 24, 10, lin(0, -12, 0, 12, [[0, '#B9C0C7'], [1, '#6E767E']]));          // bec
  g.beginPath(); g.moveTo(-340, -40); g.quadraticCurveTo(-330, -64, -250, -62); g.lineTo(-150, -34); g.quadraticCurveTo(-128, -26, -130, 0); g.lineTo(-136, 26); g.lineTo(-330, 24); g.quadraticCurveTo(-352, 0, -340, -40); g.closePath();
  g.fillStyle = lin(0, -64, 0, 26, [[0, '#4A5059'], [1, '#22262B']]); g.fill();
  g.fillStyle = ORANGE; g.fillRect(-300, -50, 120, 12);
  g.strokeStyle = '#2A2E34'; g.lineWidth = 12; g.beginPath(); g.moveTo(-325, 22); g.quadraticCurveTo(-240, 120, -150, 24); g.stroke();   // arceau
  g.save(); g.translate(-160, 24); g.rotate(0.38 * (1 - lever)); rr(-150, -4, 150, 22, 10, '#6D747C'); g.restore();   // gâchette, pivot côté bec
  g.restore();
}
function sleeve(from, to, col) {
  g.strokeStyle = col; g.lineWidth = 64; g.lineCap = 'round'; g.beginPath(); g.moveTo(from[0], from[1]); g.quadraticCurveTo((from[0] + to[0]) / 2, Math.max(from[1], to[1]) + 50, to[0], to[1]); g.stroke();
  g.strokeStyle = 'rgba(255,255,255,0.10)'; g.lineWidth = 14; g.beginPath(); g.moveTo(from[0], from[1] - 18); g.quadraticCurveTo((from[0] + to[0]) / 2, Math.max(from[1], to[1]) + 28, to[0], to[1] - 20); g.stroke();
}
function handPaw(x, y, s = 1.6) {
  g.save(); g.translate(x, y); g.scale(s, s);
  g.fillStyle = FUR_D; g.beginPath(); g.ellipse(0, 0, 26, 22, -0.3, 0, TAU); g.fill();
  for (let i = 0; i < 4; i++) { g.save(); g.translate(-15 + i * 10, 14); g.rotate(0.2 - i * 0.12); rr(-5, -4, 10, 18, 5, '#3A3E45'); g.restore(); }
  g.restore();
}
const HOOD = '#3E5A73', HOOD_D = '#2E465C';
function standing(x, hy, o, shirt) {             // un raton en buste debout (de face) : torse, épaules, tête de la série
  const s = o.s || 1.5;
  g.save(); g.translate(x, hy);
  g.save(); g.translate(0, 175); raccoon(0, { ...o, baseX: 0, headS: s }); g.restore();
  const w = 128 * s;
  g.beginPath(); g.moveTo(-w, 210); g.quadraticCurveTo(-w * 0.95, 140, -w * 0.55, 128); g.quadraticCurveTo(0, 112, w * 0.55, 128); g.quadraticCurveTo(w * 0.95, 140, w, 210); g.quadraticCurveTo(w * 1.08, 500, w * 0.95, 800); g.lineTo(-w * 0.95, 800); g.quadraticCurveTo(-w * 1.08, 500, -w, 210); g.closePath();
  if (shirt === 'plaid') { g.fillStyle = '#9A4A3A'; g.fill(); g.save(); g.clip(); g.strokeStyle = 'rgba(40,20,15,0.45)'; g.lineWidth = 14; for (let i = -6; i < 7; i++) { g.beginPath(); g.moveTo(i * 60, 100); g.lineTo(i * 60, 820); g.moveTo(-300, 160 + (i + 6) * 60); g.lineTo(300, 160 + (i + 6) * 60); g.stroke(); } g.strokeStyle = 'rgba(240,200,120,0.25)'; g.lineWidth = 4; for (let i = -6; i < 7; i++) { g.beginPath(); g.moveTo(i * 60 + 20, 100); g.lineTo(i * 60 + 20, 820); g.stroke(); } g.restore();
    g.fillStyle = '#7E3A2D'; for (const sd of [-1, 1]) { g.beginPath(); g.moveTo(0, 122); g.lineTo(sd * 60, 118); g.lineTo(sd * 30, 175); g.closePath(); g.fill(); } }
  else { g.fillStyle = lin(0, 110, 0, 800, [[0, HOOD], [1, HOOD_D]]); g.fill();
    g.fillStyle = HOOD_D; g.beginPath(); g.ellipse(0, 128, w * 0.5, 26, 0, 0, TAU); g.fill();                         // col de la capuche
    g.strokeStyle = 'rgba(0,0,0,0.25)'; g.lineWidth = 5; g.beginPath(); g.moveTo(0, 150); g.lineTo(0, 800); g.stroke();
    g.strokeStyle = '#D9D4C8'; g.lineWidth = 6; for (const sd of [-1, 1]) { g.beginPath(); g.moveTo(sd * 40, 145); g.quadraticCurveTo(sd * 46, 230, sd * 36, 300); g.stroke(); } }
  g.restore();
}
function pumpShot(t, o) {
  g.save(); cam(o.z, o.cx, o.cy);
  station(t); carSide(); pump(o.price, o.flash);
  if (o.dad) standing(o.dad.x, 690, { ...o.dad, isDad: true, s: 1.35 }, 'plaid');
  const grip = nz(-235, 30 - 20 * o.lever), sh = [o.rx - 160, 840];
  standing(o.rx, 640, o.r);
  nozzle(o.lever, o.jolt);
  const pw = o.pawAt || grip;
  sleeve(sh, [pw[0] + 30, pw[1] + 20], HOOD); handPaw(pw[0], pw[1]);
  if (o.lines > 0.01) { g.strokeStyle = `rgba(30,34,40,${o.lines})`; g.lineWidth = 7; g.lineCap = 'round'; const c = nz(-230, 80);
    for (const a of [-0.5, 0, 0.5]) { g.beginPath(); g.moveTo(c[0] + Math.cos(a + 1.7) * 60, c[1] + Math.sin(a + 1.7) * 60); g.lineTo(c[0] + Math.cos(a + 1.7) * 95, c[1] + Math.sin(a + 1.7) * 95); g.stroke(); } }
  g.restore();
}

function engineIcon(x, y, s, col) {
  g.save(); g.translate(x, y); g.scale(s, s); g.fillStyle = col;
  g.beginPath(); g.moveTo(-60, -20); g.lineTo(-30, -20); g.lineTo(-30, -36); g.lineTo(-44, -36); g.lineTo(-44, -48); g.lineTo(10, -48); g.lineTo(10, -36); g.lineTo(-4, -36); g.lineTo(-4, -20); g.lineTo(30, -20);
  g.lineTo(44, -6); g.lineTo(56, -6); g.lineTo(56, -24); g.lineTo(70, -24); g.lineTo(70, 30); g.lineTo(56, 30); g.lineTo(56, 14); g.lineTo(44, 14); g.lineTo(30, 40); g.lineTo(-40, 40); g.lineTo(-60, 20);
  g.lineTo(-74, 20); g.lineTo(-74, 34); g.lineTo(-86, 34); g.lineTo(-86, -24); g.lineTo(-74, -24); g.lineTo(-74, -8); g.lineTo(-60, -8); g.closePath(); g.fill();
  g.restore();
}

// ---- arrière de la berline crème, vue de derrière à plat (phares fantômes, 15/11) : origine au centre de la plaque, sol à +290, lunette x ±270 y −350..−130
function carRear(t, o) {                          // o = { lit 0..1 (éclairée par les phares de celui qui suit), tail 0..1 (feux arrière), ring (cadre autour des feux), plate, wobble [dx, dy], win {x0,x1,y0,y1}, ground }
  const lit = o.lit ?? 1, [wx, wy] = o.wobble || [0, 0], W = o.win || { x0: -270, x1: 270, y0: -350, y1: -130 }, GRD = o.ground ?? 290, ring = o.ring || 0, tail = o.tail || 0; g.save(); g.translate(wx, wy);
  g.fillStyle = `rgba(0,0,0,${0.6 * lit})`; g.beginPath(); g.ellipse(0, GRD + 4, 420, 30, 0, 0, TAU); g.fill();
  for (const s of [-1, 1]) { rr(s * 310 - 62, 120, 124, 172, 28, '#15171B'); g.fillStyle = `rgba(255,255,255,${0.08 * lit})`; g.fillRect(s * 310 - 50, 136, 100, 8); }
  const L = c => `rgba(${c},${lit})`;
  // caisse : pavillon, lunette, malle, pare-chocs ; la lumière vient du bas (nos phares) : bas clair, haut sombre
  g.fillStyle = lin(0, -430, 0, 230, [[0, `rgba(80,76,70,${lit})`], [0.35, `rgba(150,143,130,${lit})`], [0.7, `rgba(233,226,210,${lit})`], [1, `rgba(214,206,190,${lit})`]]);
  g.beginPath(); g.moveTo(-390, 230); g.lineTo(-390, -60); g.quadraticCurveTo(-392, -150, -330, -170); g.lineTo(-300, -360); g.quadraticCurveTo(-290, -420, -230, -425); g.lineTo(230, -425); g.quadraticCurveTo(290, -420, 300, -360); g.lineTo(330, -170); g.quadraticCurveTo(392, -150, 390, -60); g.lineTo(390, 230); g.closePath(); g.fill();
  g.fillStyle = `rgba(0,0,0,${0.08 * lit})`; g.fillRect(-392, -165, 784, 10);                                             // arête de la malle
  g.fillStyle = lin(0, 60, 0, 230, [[0, `rgba(60,58,56,${lit})`], [1, `rgba(40,39,38,${lit})`]]); g.beginPath(); g.roundRect(-400, 60, 800, 170, 26); g.fill();   // pare-chocs
  g.fillStyle = `rgba(255,255,255,${0.12 * lit})`; g.fillRect(-380, 70, 760, 6);
  // lunette : vitre sombre où l'on voit l'habitacle (dessiné à part, par cabin) ; ici seulement son cadre
  g.fillStyle = `rgba(20,24,34,${lit})`; g.beginPath(); g.roundRect(W.x0 - 14, W.y0 - 12, W.x1 - W.x0 + 28, W.y1 - W.y0 + 24, 36); g.fill();
  // feux arrière : éteints = plastique grenat sombre ; allumés = rouge vif, halo, reflet au sol
  for (const s of [-1, 1]) { const x = s * 270; g.save(); g.translate(x, -15);
    g.fillStyle = `rgba(74,32,38,${lit})`; g.beginPath(); g.roundRect(-100, -42, 200, 84, 18); g.fill();
    g.fillStyle = `rgba(255,255,255,${0.10 * lit})`; g.beginPath(); g.roundRect(-90, -34, 180, 16, 8); g.fill();
    if (ring > 0.01) { g.strokeStyle = `rgba(255,150,120,${ring})`; g.lineWidth = 6 + 4 * ring; shadow(18 * ring, 'rgba(255,120,90,0.9)'); g.beginPath(); g.roundRect(-108, -50, 216, 100, 22); g.stroke(); noShadow(); }
    if (tail > 0.01) { shadow(70 * tail, `rgba(255,40,40,${0.95 * tail})`); g.fillStyle = `rgba(${Math.round(255)},${Math.round(50 + 30 * (1 - tail))},${Math.round(50)},${tail})`; g.beginPath(); g.roundRect(-96, -38, 192, 76, 16); g.fill(); noShadow();
      g.fillStyle = `rgba(255,220,220,${0.5 * tail})`; g.beginPath(); g.roundRect(-80, -28, 160, 18, 8); g.fill(); }
    g.restore(); }
  if (tail > 0.01) { g.save(); g.globalCompositeOperation = 'screen'; g.fillStyle = rad(0, GRD + 30, 50, 700, [[0, `rgba(255,40,40,${0.35 * tail})`], [1, 'rgba(255,40,40,0)']]); g.beginPath(); g.ellipse(0, GRD + 30, 820, 330, 0, 0, TAU); g.fill(); g.restore(); }
  // plaque
  g.fillStyle = `rgba(232,230,220,${lit})`; g.beginPath(); g.roundRect(-115, -55, 230, 100, 10); g.fill();
  if (tail > 0.01) { shadow(24 * tail, 'rgba(255,255,255,0.8)'); g.fillStyle = `rgba(255,255,255,${0.5 * tail})`; g.beginPath(); g.roundRect(-115, -55, 230, 100, 10); g.fill(); noShadow(); }
  g.fillStyle = `rgba(30,40,70,${lit})`; g.font = '900 54px Inter, Arial, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(o.plate || 'UH 4820', 0, -3);
  g.fillStyle = `rgba(0,0,0,${0.25 * lit})`; g.beginPath(); g.ellipse(300, 252, 40, 16, 0, 0, TAU); g.fill();                 // échappement
  g.restore();
}
