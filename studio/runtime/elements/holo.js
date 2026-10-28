// Voiture « hologramme » : maquette filaire en 3D (en mètres), projetée sur un canvas 2D.
// Aucune bibliothèque, aucun modèle téléchargé : la caisse est extrudée à partir du même profil
// que car.js. Règle de lisibilité : une seule pièce allumée à la fois (couleur accent), le reste
// s'efface (dim) pour que l'œil sache où regarder.
// { at, y, scale, cam: { yaw, pitch, dist }, spin, air, swirl, cold, wheels,
//   changes: [{ at, yaw, pitch, dist, air, swirl, cold, duration }],
//   highlight: [{ part, at, out, label, lx, ly }], base, accent, cool, fade }  (fade: 0 = visible dès l'image 0)
//   parts : body, windows, wheels, engine, ac
//   air : lignes d'air sur la caisse (0-1) ; swirl : remous qui entrent par les vitres (0-1) ;
//   cold : air froid de la clim dans l'habitacle (0-1)
(() => {
  // profil de car.js (px, y vers le bas) → mètres, y vers le haut, sol à 0
  const P = [[-430, 40], [-420, -20], [-380, -55], [-250, -70], [-150, -150], [40, -160], [150, -95],
    [360, -75], [420, -45], [440, 10], [430, 45]];
  const M = (px) => px / 200, Y = (py) => (118 - py) / 200;
  // hauteur du toit (m) à l'abscisse x (m) : interpolation linéaire du profil
  function top(x) {
    const px = x * 200;
    for (let i = 1; i < P.length; i++) {
      const [x0, y0] = P[i - 1], [x1, y1] = P[i];
      if (px >= Math.min(x0, x1) && px <= Math.max(x0, x1) && x1 !== x0) return Y(y0 + ((y1 - y0) * (px - x0)) / (x1 - x0));
    }
    return Y(45);
  }
  const BELT = Y(-75), FLOOR = Y(45), X0 = M(-425), X1 = M(435);
  // demi-largeur : caisse 0,9 m, arrondie aux bouts ; pavillon rentré (tumblehome)
  const halfW = (x) => 0.9 * Math.sqrt(HF.clamp(1 - ((x - 0.02) / 2.25) ** 8, 0.05, 1));

  // segments par pièce : [x1, y1, z1, x2, y2, z2]
  const parts = { body: [], windows: [], wheels: [], engine: [], ac: [] };
  const seg = (k, a, b) => parts[k].push([...a, ...b]);
  const poly = (k, pts, closed = true) => { for (let i = 1; i < pts.length; i++) seg(k, pts[i - 1], pts[i]); if (closed) seg(k, pts[pts.length - 1], pts[0]); };

  // caisse : anneaux transversaux + lignes longitudinales
  const N = 26, ring = (x) => {
    const w = halfW(x), h = top(x), gh = Math.max(BELT, h);
    const wt = h > BELT + 0.05 ? w * 0.72 : w * 0.9;
    return [[x, FLOOR, -w * 0.92], [x, (FLOOR + BELT) / 2, -w], [x, BELT, -w * 0.97], [x, gh, -wt], [x, gh, wt], [x, BELT, w * 0.97], [x, (FLOOR + BELT) / 2, w], [x, FLOOR, w * 0.92]];
  };
  const rings = [];
  for (let i = 0; i <= N; i++) rings.push(ring(X0 + ((X1 - X0) * i) / N));
  rings.forEach((r, i) => { if (i % 2 === 0 || i === N) poly("body", r); });
  for (let k = 0; k < 8; k++) for (let i = 1; i <= N; i++) seg("body", rings[i - 1][k], rings[i][k]);

  // vitres latérales (même tracé que la vitre de car.js), des deux côtés
  const glass = [[-130, -140], [30, -148], [125, -92], [-200, -80]];
  for (const s of [-1, 1]) {
    const pts = glass.map(([px, py]) => { const x = M(px), y = Y(py); return [x, y, s * (y > BELT + 0.05 ? halfW(x) * 0.8 : halfW(x) * 0.96)]; });
    poly("windows", pts);
    // montant central
    seg("windows", [M(-40), Y(-82), s * halfW(M(-40)) * 0.95], [M(-40), Y(-150), s * halfW(M(-40)) * 0.74]);
  }

  // roues : jante + 5 rayons (les rayons tournent : recalculés à chaque image)
  const WR = 0.39, WX = [M(-270), M(270)], WZ = 0.82;
  const wheel = (ang) => {
    const out = [];
    for (const wx of WX) for (const s of [-1, 1]) {
      const z = s * WZ, c = [];
      for (let k = 0; k <= 20; k++) { const a = (k / 20) * 2 * Math.PI; c.push([wx + WR * Math.cos(a), WR + WR * Math.sin(a), z]); }
      for (let k = 1; k < c.length; k++) out.push([...c[k - 1], ...c[k]]);
      for (let k = 0; k < 5; k++) { const a = ang + (k * 2 * Math.PI) / 5; out.push([wx, WR, z, wx + 0.8 * WR * Math.cos(a), WR + 0.8 * WR * Math.sin(a), z]); }
    }
    return out;
  };

  // moteur : bloc sous le capot ; clim : compresseur (cylindre) devant le moteur, reliés par la courroie
  const box = (k, x0, x1, y0, y1, z0, z1) => {
    const v = [[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0], [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]];
    [[0, 1], [1, 2], [2, 3], [3, 0], [4, 5], [5, 6], [6, 7], [7, 4], [0, 4], [1, 5], [2, 6], [3, 7]].forEach(([a, b]) => seg(k, v[a], v[b]));
  };
  box("engine", M(220), M(380), 0.45, 0.85, -0.35, 0.3);
  for (let k = 0; k < 4; k++) { const x = M(240 + k * 38); seg("engine", [x, 0.85, -0.1], [x, 0.95, -0.1]); }
  const AC = { x: M(400), y: 0.6, z: 0.1, r: 0.14 };
  for (const zz of [AC.z, AC.z + 0.28]) {
    const c = [];
    for (let k = 0; k <= 16; k++) { const a = (k / 16) * 2 * Math.PI; c.push([AC.x + AC.r * Math.cos(a), AC.y + AC.r * Math.sin(a), zz]); }
    poly("ac", c, false);
  }
  for (let k = 0; k < 8; k++) { const a = (k / 8) * 2 * Math.PI; seg("ac", [AC.x + AC.r * Math.cos(a), AC.y + AC.r * Math.sin(a), AC.z], [AC.x + AC.r * Math.cos(a), AC.y + AC.r * Math.sin(a), AC.z + 0.28]); }
  seg("ac", [AC.x, AC.y + AC.r, AC.z + 0.1], [M(330), 0.82, AC.z + 0.1]);
  seg("ac", [AC.x, AC.y - AC.r, AC.z + 0.1], [M(330), 0.62, AC.z + 0.1]);

  // centre de chaque pièce (pour accrocher les étiquettes)
  const centers = {};
  for (const [k, list] of Object.entries(parts)) {
    const c = [0, 0, 0];
    for (const sg of list) for (let i = 0; i < 3; i++) c[i] += (sg[i] + sg[i + 3]) / (2 * list.length);
    centers[k] = c;
  }
  centers.windows = [M(-40), Y(-115), -halfW(M(-40)) * 0.85];   // la vitre côté caméra (z < 0 face à la caméra)
  centers.wheels = [WX[1], WR, -WZ];
  const ease = (u) => (u < 0.5 ? 2 * u * u : 1 - (-2 * u + 2) ** 2 / 2);
  // valeur d'un réglage à l'heure t : valeur de départ puis changements successifs (interpolés)
  function track(p, key, def) {
    const pts = [[-1e9, p[key] ?? def]];
    for (const c of (p.changes || []).slice().sort((a, b) => a.at - b.at)) if (c[key] != null) pts.push([c.at, c[key], c.duration ?? 1.0]);
    return (t) => {
      let v = pts[0][1];
      for (let i = 1; i < pts.length; i++) {
        const [at, to, d] = pts[i];
        if (t <= at) break;
        v = v + (to - v) * ease(HF.clamp((t - at) / d));
      }
      return v;
    };
  }

  HF.el.holo = {
    mount(sec, p) {
      const cv = HF.h("canvas", { width: 1080, height: 1920, class: "full" }, sec);
      const g = cv.getContext("2d");
      const base = HF.col(p.base || "#F4F1EA"), accent = HF.col(p.accent || "#FF6B1A"), cool = HF.col(p.cool || "#7FD3FF");
      const cam = p.cam || {};
      const yaw = track({ ...p, yaw: cam.yaw ?? -35 }, "yaw"), pitch = track({ ...p, pitch: cam.pitch ?? 14 }, "pitch"), dist = track({ ...p, dist: cam.dist ?? 8.5 }, "dist");
      const air = track(p, "air", 0), swirl = track(p, "swirl", 0), cold = track(p, "cold", 0);
      const cy = p.y ?? 960, F = 1500 * (p.scale ?? 1);
      const hl = p.highlight || [];
      const st = { o: 0 };

      HF.onTick((t) => {
        g.clearRect(0, 0, 1080, 1920);
        if (st.o <= 0) return;
        const a = ((yaw(t) + (p.spin ?? 0) * (t - p.at)) * Math.PI) / 180, b = (pitch(t) * Math.PI) / 180, d = dist(t);
        const ca = Math.cos(a), sa = Math.sin(a), cb = Math.cos(b), sb = Math.sin(b);
        const proj = (x, y, z) => {
          y -= 0.7;                                           // on vise le milieu de la voiture
          const x1 = ca * x - sa * z, z1 = sa * x + ca * z;   // lacet
          const y2 = cb * y - sb * z1, z2 = sb * y + cb * z1 + d;   // tangage, recul
          return [540 + (F * x1) / z2, cy - (F * y2) / z2, z2];
        };
        // pièces allumées à cette heure : si une pièce l'est, les autres s'effacent
        const on = new Set(hl.filter((h) => t >= h.at && (h.out == null || t < h.out)).map((h) => h.part));
        const draw = (list, color, alpha, width) => {
          // plus loin = plus pâle : 3 tranches de profondeur
          const buckets = [[], [], []];
          for (const s of list) {
            const A = proj(s[0], s[1], s[2]), B = proj(s[3], s[4], s[5]);
            if (A[2] < 0.3 || B[2] < 0.3) continue;
            const k = Math.max(0, Math.min(2, Math.floor(((A[2] + B[2]) / 2 - d + 2.5) / 1.7)));
            buckets[k].push(A, B);
          }
          g.strokeStyle = color; g.shadowColor = color;
          buckets.forEach((bk, k) => {
            if (!bk.length) return;
            g.globalAlpha = st.o * alpha * [1, 0.65, 0.38][k];
            g.lineWidth = width * [1.15, 1, 0.85][k];
            g.beginPath();
            for (let i = 0; i < bk.length; i += 2) { g.moveTo(bk[i][0], bk[i][1]); g.lineTo(bk[i + 1][0], bk[i + 1][1]); }
            g.stroke();
          });
        };
        g.lineCap = "round"; g.shadowBlur = 14;

        // sol : grille en perspective
        const grid = [];
        for (let k = -6; k <= 6; k++) { grid.push([k, 0, -6, k, 0, 6]); grid.push([-6, 0, k, 6, 0, k]); }
        draw(grid, base, 0.08, 1.4);

        const ang = -(p.wheels ?? 0) * (t - p.at);
        const dim = on.size ? 0.28 : 1;
        for (const k of ["body", "engine", "ac", "windows"]) {
          const lit = on.has(k);
          if (!lit && (k === "engine" || k === "ac") && !on.size) { draw(parts[k], base, 0.35, 1.6); continue; }
          draw(parts[k], lit ? accent : base, lit ? 1 : (k === "body" ? 0.8 : 0.85) * dim, lit ? 3.6 : 2.4);
        }
        draw(wheel(ang), on.has("wheels") ? accent : base, on.has("wheels") ? 1 : 0.7 * dim, on.has("wheels") ? 3.4 : 2);

        // air sur la caisse : tirets qui glissent de l'avant vers l'arrière en suivant le toit
        const av = air(t);
        if (av > 0.01) {
          const flow = [];
          for (const z of [-0.45, 0.45]) for (let lane = 0; lane < 2; lane++) {
            const lift = 0.15 + lane * 0.28;
            for (let k = 0; k < 4; k++) {
              const u = (((k / 4 - t * 0.8 * (1 + lane * 0.1) + z) % 1) + 1) % 1;
              for (let q = 0; q < 6; q++) {           // tiret de 0,9 m en 6 morceaux : il épouse le toit
                const x0 = 3.0 - u * 6.0 - q * 0.15, x1 = x0 - 0.15;
                flow.push([x0, Math.max(top(x0), 0.45) + lift, z, x1, Math.max(top(x1), 0.45) + lift, z]);
              }
            }
          }
          draw(flow, cool, 0.85 * av, 2.6);
        }
        // remous : l'air entre par la vitre côté caméra et tourbillonne dans l'habitacle (accent = ce qui coûte)
        const sw = swirl(t);
        if (sw > 0.01) {
          const sp = [];
          for (let k = 0; k < 7; k++) {
            const r = 0.12 + 0.05 * (k % 3), ph = t * (4 + k) + k * 1.7;
            const cx = M(-80 + ((k * 53) % 180)), cyy = Y(-110) + 0.05 * Math.sin(k), z = 0.25 - (k % 4) * 0.18;
            for (let q = 0; q < 9; q++) {
              const a0 = ph + q * 0.55, a1 = a0 + 0.45, rr = r * (1 + q * 0.06);
              sp.push([cx + rr * Math.cos(a0), cyy + rr * Math.sin(a0), z, cx + rr * Math.cos(a1), cyy + rr * Math.sin(a1), z]);
            }
          }
          draw(sp, accent, sw, 2.6);
        }
        // clim : souffle froid qui part du tableau de bord vers les sièges
        const cv2 = cold(t);
        if (cv2 > 0.01) {
          const cf = [];
          for (const z of [-0.4, 0, 0.4]) for (let k = 0; k < 4; k++) {
            const u = (((k / 4 + t * 0.7) % 1) + 1) % 1, x0 = M(120) - u * 1.6;
            cf.push([x0, 1.0 - u * 0.15, z, x0 - 0.3, 0.98 - u * 0.15, z]);
          }
          draw(cf, cool, cv2, 2.6);
        }
        // étiquettes : trait depuis la pièce allumée jusqu'à son nom (lisible sans le son)
        g.shadowBlur = 10; g.font = "900 54px 'Inter Display', sans-serif"; g.textAlign = "center";
        for (const h of hl) {
          if (!h.label || t < h.at || (h.out != null && t >= h.out)) continue;
          const u = HF.clamp((t - h.at) / 0.3), c = centers[h.part], [px, py] = proj(c[0], c[1], c[2]);
          const lx = h.lx ?? 540, ly = h.ly ?? cy - 330;
          g.globalAlpha = st.o * u; g.strokeStyle = accent; g.fillStyle = accent; g.shadowColor = accent; g.lineWidth = 3;
          g.beginPath(); g.arc(px, py, 9, 0, 2 * Math.PI); g.fill();
          g.beginPath(); g.moveTo(px, py); g.lineTo(px + (lx - px) * u, py + (ly - 56 - py) * u); g.stroke();
          g.fillText(h.label, lx, ly);
        }
        g.shadowBlur = 0; g.globalAlpha = 1;
      });

      return (tl) => {
        if (p.fade === 0) tl.set(st, { o: 1 }, p.at);
        else tl.fromTo(st, { o: 0 }, { o: 1, duration: p.fade ?? 0.5, ease: "power2.out" }, p.at);
      };
    },
  };
})();
