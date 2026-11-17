// Simulation du trafic de « l'autre file » (essais/file/film.html) : deux files IDENTIQUES (même champ de vitesse, même vitesse moyenne),
// décalées d'une demi-onde, comme la simulation de Redelmeier & Tibshirani (Nature 401:35, 1999 : « two lanes of traffic with identical characteristics »).
// Champ : v(X, t) = VM + A·cos(2π(X − C·t)/LAM + φ_file) ; l'onde de bouchon recule (C < 0). Chaque voiture suit dX/dt = v(X, t) : elle ralentit et se
// tasse dans la zone lente, accélère et s'espace dans la zone rapide (espacement ∝ v − C, débit conservé dans le repère de l'onde). Rien n'est truqué :
// les compteurs et les chronos du film sont relevés sur cette simulation (croisements et chevauchements entre ta voiture et l'autre file).
// Unités : px du monde (voiture 190 px ≈ 4,5 m), s. X croît vers l'avant (vers le haut de l'écran).
(function (G) {
  const S = G.SIM = {};
  S.VM = 345; S.A = 290; S.C = -300; S.LAM = 4900; S.L = 190; S.GAP0 = 20; S.DT = 1 / 240;
  S.PH = [0, Math.PI];                      // file gauche (la tienne au départ), file droite (« l'autre »)
  S.v = (lane, X, t) => S.VM + S.A * Math.cos(2 * Math.PI * (X - S.C * t) / S.LAM + S.PH[lane]);
  // init : espacement ∝ (v − C) à t0, la file s'étend de X0 − 5000 à X0 + 30000 (assez pour 70 s de film)
  S.build = function (o) {
    const t0 = o.t0 || 0, T1 = o.T1, k = (S.L + S.GAP0) / (S.VM - S.A - S.C);
    const lanes = [[], []];
    for (const lane of [0, 1]) { let X = (o.Xstart || 0) - 5000 + (lane ? o.off1 || 0 : 0);
      while (X < (o.Xstart || 0) + 30000) { lanes[lane].push(X); X += k * (S.v(lane, X, t0) - S.C); } }
    // ta voiture : la voiture de la file 0 la plus proche de Xstart
    let you = 0, best = 1e9; lanes[0].forEach((X, i) => { if (Math.abs(X - (o.Xstart || 0)) < best) { best = Math.abs(X - (o.Xstart || 0)); you = i; } });
    const n = Math.ceil((T1 - t0) / S.DT) + 1, cars = [];
    for (const lane of [0, 1]) lanes[lane].forEach((X, i) => cars.push({ lane, X: new Float64Array(n), V: new Float64Array(n), you: lane === 0 && i === you, X0: X }));
    cars.forEach(c => { let X = c.X0; for (let j = 0; j < n; j++) { const t = t0 + j * S.DT; c.X[j] = X; c.V[j] = S.v(c.lane, X, t); X += S.DT * S.v(c.lane, X + 0.5 * S.DT * c.V[j], t + 0.5 * S.DT); } });
    S.t0 = t0; S.n = n; S.cars = cars; S.me = cars.find(c => c.you);
    return S;
  };
  S.at = (c, t) => { const u = (t - S.t0) / S.DT, j = Math.max(0, Math.min(S.n - 2, Math.floor(u))), f = Math.max(0, Math.min(1, u - j)); return c.X[j] + (c.X[j + 1] - c.X[j]) * f; };
  S.vel = (c, t) => { const u = (t - S.t0) / S.DT, j = Math.max(0, Math.min(S.n - 1, Math.round(u))); return c.V[j]; };
  // changement de file à ts (durée D) : on retire la voiture de droite la plus proche (son absence = un trou qui roule avec la file depuis le début),
  // tu entres au milieu du trou puis suis le champ de la file de droite. S.me2 : X, V ; S.lat(t) ∈ [0, 1] (0 = file gauche, 1 = file droite).
  S.switchAt = function (ts, D) {
    const j0 = Math.round((ts - S.t0) / S.DT), right = S.cars.filter(c => c.lane === 1).sort((a, b) => a.X[0] - b.X[0]);
    let k = 1, best = 1e9; for (let i = 1; i < right.length - 1; i++) { const m = 0.5 * (right[i - 1].X[j0] + right[i + 1].X[j0]), d = Math.abs(m - S.me.X[j0]); if (d < best) { best = d; k = i; } }
    right[k].removed = true; const Xm = 0.5 * (right[k - 1].X[j0] + right[k + 1].X[j0]);
    const me2 = { lane: 1, X: new Float64Array(S.n), V: new Float64Array(S.n), you: true };
    let X = Xm; const Xr = new Float64Array(S.n);
    for (let j = j0; j < S.n; j++) { const t = S.t0 + j * S.DT; Xr[j] = X; const v = S.v(1, X, t); X += S.DT * S.v(1, X + 0.5 * S.DT * v, t + 0.5 * S.DT); }
    const sm = u => { u = Math.max(0, Math.min(1, u)); return u * u * (3 - 2 * u); };
    for (let j = 0; j < S.n; j++) { const t = S.t0 + j * S.DT, u = sm((t - ts) / D); me2.X[j] = j < j0 ? S.me.X[j] : S.me.X[j] + (Xr[j] - S.me.X[j]) * u; }
    for (let j = 0; j < S.n; j++) me2.V[j] = (me2.X[Math.min(S.n - 1, j + 1)] - me2.X[Math.max(0, j - 1)]) / (2 * S.DT);
    S.me2 = me2; S.ts = ts; S.D = D; S.lat = t => sm((t - ts) / D); S.gapIn = best;
    return me2;
  };
  // relevés entre ta voiture (file `myLane`) et l'autre file sur [a, b] : croisements (centres) et temps où l'autre file roule plus vite / moins vite que toi (vitesse du champ à ta hauteur)
  S.tally = function (a, b, myLane = 0, me = S.me) {
    const r = { passedYou: [], youPassed: [], tBeing: 0, tPassing: 0 };
    const ja = Math.round((a - S.t0) / S.DT), jb = Math.round((b - S.t0) / S.DT);
    for (const c of S.cars) { if (c.lane === myLane || c.removed) continue;
      for (let j = ja; j < jb; j++) { const d0 = c.X[j] - me.X[j], d1 = c.X[j + 1] - me.X[j + 1];
        if (d0 < 0 && d1 >= 0) r.passedYou.push(S.t0 + j * S.DT); if (d0 >= 0 && d1 < 0) r.youPassed.push(S.t0 + j * S.DT);
      } }
    for (let j = ja; j < jb; j++) { const t = S.t0 + j * S.DT, vo = S.v(1 - myLane, me.X[j], t); if (vo > me.V[j]) r.tBeing += S.DT; else r.tPassing += S.DT; }
    return r;
  };
  if (typeof module !== 'undefined') module.exports = S;
})(typeof window !== 'undefined' ? window : globalThis);
