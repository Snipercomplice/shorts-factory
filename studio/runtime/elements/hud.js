// HUD hologramme : compteur « qui arrive » sur le chiffre avec ralenti, étiquette accrochée à une pièce 3D.
// Pensés pour la scène holo3d (fond 3D) mais utilisables partout.

// { from, to, prefix, unit, decimals, label, at, hit_at, out, y, size, color }
// Le nombre part vite et freine très fort pour tomber sur « to » exactement à hit_at (impact + pulsation).
HF.el.hud = {
  mount(sec, p) {
    const color = HF.col(p.color, "yellow"), size = p.size ?? 230, y = p.y ?? 400;
    const box = HF.h("div", { class: "hud", style: { top: y + "px" } }, sec);
    const val = HF.h("div", { class: "hud-value", style: { fontSize: size + "px", color } }, box);
    const lab = p.label ? HF.h("div", { class: "hud-label", text: p.label }, box) : null;
    const ring = HF.svg("svg", { width: 1080, height: 70, viewBox: "0 0 1080 70", class: "hud-bar" }, box);
    HF.svg("rect", { x: 240, y: 28, width: 600, height: 12, rx: 6, fill: "#1b2232" }, ring);
    const fill = HF.svg("rect", { x: 240, y: 28, width: 0, height: 12, rx: 6, fill: color, filter: HF.glow(ring, 16, color) }, ring);
    const from = p.from ?? 0, to = p.to, hit = p.hit_at ?? p.at + 2, dec = p.decimals ?? 0;
    const text = (v) => `${p.prefix ?? ""}${HF.num(v, dec)}${p.unit ? p.unit : ""}`;
    val.textContent = text(from);
    HF.onTick((t) => {
      if (t < p.at) return;
      const u = HF.clamp((t - p.at) / Math.max(0.05, hit - p.at));
      const k = 1 - Math.pow(1 - u, 5);
      const v = from + (to - from) * k;
      val.textContent = text(v);
      fill.setAttribute("width", 600 * HF.clamp(Math.abs(v - from) / Math.max(1e-6, Math.abs(to - from))));
    });
    return (tl) => {
      tl.fromTo(box, { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, p.at);
      tl.fromTo(val, { scale: 1 }, { scale: 1.18, duration: 0.12, ease: "power2.out" }, hit);
      tl.to(val, { scale: 1, duration: 0.5, ease: "elastic.out(1, 0.45)" }, hit + 0.12);
      if (p.out != null) tl.to(box, { opacity: 0, duration: 0.25 }, p.out);
    };
  },
};

// { anchor, text, at, out, dx, dy, color } : étiquette reliée par un trait à une pièce de la voiture 3D
// (ancres publiées par holo3d : engine, window_r, window_l, dash, seats, wheels, hood, ac). dx/dy : décalage (px)
HF.el.callout = {
  mount(sec, p) {
    const color = HF.col(p.color, "yellow");
    const svg = HF.svg("svg", { width: 1080, height: 1920, viewBox: "0 0 1080 1920", style: "position:absolute;left:0;top:0;overflow:visible" }, sec);
    const line = HF.svg("polyline", { fill: "none", stroke: color, "stroke-width": 4, "stroke-linecap": "round", filter: HF.glow(svg, 10, color) }, svg);
    const dot = HF.svg("circle", { r: 10, fill: color, filter: HF.glow(svg, 14, color) }, svg);
    const ringEl = HF.svg("circle", { r: 22, fill: "none", stroke: color, "stroke-width": 3, opacity: 0.8 }, svg);
    const tag = HF.h("div", { class: "callout", text: p.text, style: { color, borderColor: color } }, sec);
    const dx = p.dx ?? 220, dy = p.dy ?? -160;
    // côté de l'étiquette : celui demandé (signe de dx) s'il tient dans l'image, sinon l'autre
    const x1side = (x, d, w) => { const want = dx >= 0 ? 1 : -1; const fits = (s) => (s > 0 ? x + d + w <= 1040 : x - d - w >= 40); return fits(want) ? want : fits(-want) ? -want : want; };
    const place = (t, anchors) => {
      const a = anchors[p.anchor]; if (!a) return;
      const tw = tag.offsetWidth;
      const side = x1side(a.x, Math.abs(dx), tw + 140);
      const x1 = HF.clamp(a.x, 60, 1020), y1 = HF.clamp(a.y, 260, 1400);
      // l'étiquette et son trait restent dans l'image (marge 40 px, au-dessus des sous-titres)
      const y2 = HF.clamp(y1 + dy, 320, 1180);
      let left = side > 0 ? x1 + Math.abs(dx) : x1 - Math.abs(dx) - tw;
      left = HF.clamp(left, 40, 1040 - tw);
      const x2 = side > 0 ? left : left + tw, x3 = HF.clamp(x2 + side * 120, 40, 1040);
      line.setAttribute("points", `${x1},${y1} ${x2},${y2} ${x3},${y2}`);
      dot.setAttribute("cx", x1); dot.setAttribute("cy", y1); ringEl.setAttribute("cx", x1); ringEl.setAttribute("cy", y1);
      const r = 18 + 10 * Math.sin(t * 6); ringEl.setAttribute("r", r);
      tag.style.left = left + "px"; tag.style.top = y2 - 70 + "px";
    };
    if (HF.holo3d) HF.holo3d.after.push(place); else HF.onTick((t) => place(t, {}));
    return (tl) => {
      tl.fromTo([svg, tag], { opacity: 0 }, { opacity: 1, duration: 0.3 }, p.at);
      if (p.out != null) tl.to([svg, tag], { opacity: 0, duration: 0.25 }, p.out);
    };
  },
};

// Barre d'étapes (calque global, v3 29/10) : le spectateur sait où il en est dans l'explication.
// episode.json → "steps": { "y": 1640, "items": [{ "label": "WINDOWS DOWN", "at": {word…} }, …] }, et "steps" dans "overlays".
// Étape en cours = accent + pastille pleine ; étapes passées = blanches ; à venir = grises. La ligne se remplit.
HF.el.steps = {
  mount(layer, p) {
    const items = p.items || [], y = p.y ?? 1640, n = items.length, x0 = 120, x1 = 960, acc = HF.col(p.color, "yellow");
    if (!n) return;
    const xs = items.map((_, i) => (n === 1 ? (x0 + x1) / 2 : x0 + (i * (x1 - x0)) / (n - 1)));
    const svg = HF.svg("svg", { width: 1080, height: 160, viewBox: "0 0 1080 160", style: `position:absolute;left:0;top:${y - 40}px;overflow:visible` }, layer);
    HF.svg("rect", { x: x0, y: 37, width: x1 - x0, height: 6, rx: 3, fill: "rgba(255,255,255,0.18)" }, svg);
    const bar = HF.svg("rect", { x: x0, y: 37, width: 0, height: 6, rx: 3, fill: acc }, svg);
    const dots = xs.map((x) => HF.svg("circle", { cx: x, cy: 40, r: 13, fill: "#1b2232", stroke: "rgba(255,255,255,0.35)", "stroke-width": 3 }, svg));
    const labs = p.labels === false ? items.map(() => HF.svg("text", {}, svg)) : items.map((it, i) => { const tx = HF.svg("text", { x: xs[i], y: 92, "text-anchor": "middle", "font-size": 30, "font-weight": 900, fill: "rgba(255,255,255,0.4)", style: "font-family:inherit;letter-spacing:1px" }, svg); tx.textContent = it.label; return tx; });
    const t0 = items[0].at ?? 0;
    HF.onTick((t) => {
      svg.style.opacity = HF.clamp((t - t0 + 0.3) / 0.3);
      let cur = -1; for (let i = 0; i < n; i++) if (t >= items[i].at) cur = i;
      // remplissage de la ligne jusqu'à l'étape en cours, glissé sur 0,4 s
      const xi = cur < 0 ? x0 : xs[cur], xp = cur <= 0 ? x0 : xs[cur - 1], u = cur < 0 ? 0 : HF.clamp((t - items[cur].at) / 0.4);
      bar.setAttribute("width", Math.max(0, xp + (xi - xp) * (1 - Math.pow(1 - u, 3)) - x0));
      for (let i = 0; i < n; i++) {
        const on = i === cur, done = i < cur;
        dots[i].setAttribute("fill", on ? acc : done ? "#f7f7fc" : "#1b2232");
        dots[i].setAttribute("r", on ? 13 + 5 * (1 - u) + 2 : 13);
        labs[i].setAttribute("fill", on ? acc : done ? "#f7f7fc" : "rgba(255,255,255,0.4)");
      }
    });
  },
};

// { anchor, pts: [[dx,dy],…], at, dur, out, color, width } : flèche épaisse qui se TRACE (0 → 100 % en dur s),
// points en px relatifs à une ancre 3D (window_r, rear, hood…), donc elle suit la caméra. Sans ancre : px absolus.
// Sert à montrer le mécanisme (l'air entre par la vitre, la traînée tire la voiture en arrière).
HF.el.arrow = {
  mount(sec, p) {
    const color = HF.col(p.color, "yellow"), wdt = p.width ?? 14, dur = p.dur ?? 0.6;
    const svg = HF.svg("svg", { width: 1080, height: 1920, viewBox: "0 0 1080 1920", style: "position:absolute;left:0;top:0;overflow:visible" }, sec);
    const path = HF.svg("path", { fill: "none", stroke: color, "stroke-width": wdt, "stroke-linecap": "round", "stroke-linejoin": "round", filter: HF.glow(svg, 12, color) }, svg);
    const head = HF.svg("polygon", { fill: color, filter: HF.glow(svg, 12, color) }, svg);
    const place = (t, anchors) => {
      const a = p.anchor ? anchors[p.anchor] : { x: 0, y: 0 }; if (!a) return;
      const P = p.pts.map(([x, y]) => [a.x + x, a.y + y]);
      // courbe lissée (quadratiques par les milieux)
      let d = `M${P[0][0]},${P[0][1]}`;
      for (let i = 1; i < P.length - 1; i++) { const m = [(P[i][0] + P[i + 1][0]) / 2, (P[i][1] + P[i + 1][1]) / 2]; d += ` Q${P[i][0]},${P[i][1]} ${m[0]},${m[1]}`; }
      d += ` L${P.at(-1)[0]},${P.at(-1)[1]}`;
      path.setAttribute("d", d);
      const L = path.getTotalLength(), u = HF.clamp((t - p.at) / dur), k = 1 - Math.pow(1 - u, 3);
      path.style.strokeDasharray = `${L}`; path.style.strokeDashoffset = `${L * (1 - k)}`;
      const e = path.getPointAtLength(L * k), b = path.getPointAtLength(Math.max(0, L * k - 4));
      const ang = Math.atan2(e.y - b.y, e.x - b.x), hs = wdt * 2.6;
      const pt = (r, th) => `${e.x + r * Math.cos(ang + th)},${e.y + r * Math.sin(ang + th)}`;
      head.setAttribute("points", `${pt(hs, 0)} ${pt(hs * 0.9, 2.4)} ${pt(hs * 0.9, -2.4)}`);
      head.style.opacity = k > 0.02 ? 1 : 0;
    };
    if (HF.holo3d) HF.holo3d.after.push(place); else HF.onTick((t) => place(t, {}));
    return (tl) => {
      tl.fromTo(svg, { opacity: 0 }, { opacity: 1, duration: 0.15 }, p.at);
      if (p.out != null) tl.to(svg, { opacity: 0, duration: 0.25 }, p.out);
    };
  },
};

// { rows: [{ title, at, bars: [{ label, v (0..1), win }] }], y, label_cost } : verdict visuel en mini-balances.
// Chaque ligne = une situation (TOWN, HIGHWAY) ; barres = coût en essence (sans chiffre), la gagnante cochée.
HF.el.versus = {
  mount(sec, p) {
    const acc = HF.col(p.color, "yellow"), y0 = p.y ?? 420;
    const box = HF.h("div", { style: { position: "absolute", left: "90px", width: (p.width ?? 900) + "px", top: y0 + "px", fontWeight: 900, color: "#f7f7fc" } }, sec);   // width : 740 garde la coche hors de la bande droite (zone sûre)
    // panel : fond sombre derrière les barres quand elles passent sur la scène 3D (ép. 7)
    if (p.panel) Object.assign(box.style, { background: "rgba(14,22,33,0.82)", borderRadius: "28px", padding: "18px 30px 0", boxSizing: "border-box" });
    const rows = (p.rows || []).map((r, i) => {
      const row = HF.h("div", { style: { marginBottom: "34px", opacity: 0 } }, box);
      HF.h("div", { text: r.title, style: { fontSize: "54px", marginBottom: "10px", letterSpacing: "1px" } }, row);
      const bars = r.bars.map((b) => {
        const line = HF.h("div", { style: { display: "flex", alignItems: "center", gap: "18px", margin: "8px 0" } }, row);
        HF.h("div", { text: b.label, style: { width: "220px", fontSize: "40px", color: b.win ? "#f7f7fc" : "#b3bdcc" } }, line);
        const track = HF.h("div", { style: { flex: 1, height: "34px", borderRadius: "17px", background: "rgba(255,255,255,0.14)", overflow: "hidden" } }, line);
        const fill = HF.h("div", { style: { width: "0%", height: "100%", borderRadius: "17px", background: b.win ? "#f7f7fc" : acc } }, track);
        const tick = HF.h("div", { text: b.win ? "✓" : "", style: { width: "50px", fontSize: "46px", color: "#5ef08a" } }, line);
        return { fill, b, tick };
      });
      return { row, bars, r };
    });
    HF.onTick((t) => {
      if (p.panel && rows.length) box.style.opacity = HF.clamp((t - rows[0].r.at) / 0.2);   // le fond n'arrive qu'avec la 1re ligne
      for (const { row, bars, r } of rows) {
        const u = HF.clamp((t - r.at) / 0.6), k = 1 - Math.pow(1 - u, 3);
        row.style.opacity = HF.clamp((t - r.at) / 0.2);
        for (const { fill, b, tick } of bars) { fill.style.width = (100 * b.v * k).toFixed(1) + "%"; tick.style.opacity = u >= 1 ? 1 : 0; }
      }
    });
  },
};

// Jauge de hauteur (calque global, ép. 7) : un immeuble de N étages à gauche, qui se remplit du bas vers le haut
// (la vitesse devient une hauteur), puis reste visible. Indicateur persistant du brief (§4.3 règle 4).
// episode.json → "gauge": { "at", "rise_at", "hit_at", "out", "floors": 3, "x": 50, "top": 600, "bottom": 1180,
//   "width": 120, "label": "3 FLOORS" } et "gauge" dans "overlays". Le libellé s'affiche à hit_at (quand la voix le dit).
HF.el.gauge = {
  mount(layer, p) {
    if (p.at == null) return;
    const n = p.floors ?? 3, x = p.x ?? 50, top = p.top ?? 600, bot = p.bottom ?? 1180, w = p.width ?? 120, fh = (bot - top) / n;
    const col = HF.col(p.color, "white");
    const svg = HF.svg("svg", { width: 1080, height: 1920, viewBox: "0 0 1080 1920", style: "position:absolute;left:0;top:0;overflow:visible" }, layer);
    HF.svg("rect", { x, y: top, width: w, height: bot - top, fill: "rgba(10,16,26,0.55)" }, svg);
    const fill = HF.svg("rect", { x, y: bot, width: w, height: 0, fill: col, opacity: 0.88, filter: HF.glow(svg, 14, col, 0.6) }, svg);
    for (let i = 0; i < n; i++) {
      const y = bot - (i + 1) * fh;
      HF.svg("rect", { x, y, width: w, height: fh, fill: "none", stroke: "rgba(255,255,255,0.75)", "stroke-width": 5 }, svg);
      for (const dx of [0.22, 0.58]) HF.svg("rect", { x: x + w * dx, y: y + fh * 0.22, width: w * 0.2, height: fh * 0.3, fill: "none", stroke: "rgba(255,255,255,0.45)", "stroke-width": 3 }, svg);
      const num = HF.svg("text", { x: x + w / 2, y: y + fh * 0.85, "text-anchor": "middle", "font-size": 40, "font-weight": 900, fill: "rgba(255,255,255,0.6)", style: "font-family:inherit" }, svg);
      num.textContent = String(i + 1);
    }
    HF.svg("rect", { x: x - 16, y: bot, width: w + 32, height: 8, rx: 4, fill: "rgba(255,255,255,0.8)" }, svg);
    const lab = HF.h("div", { text: p.label || "", style: { position: "absolute", left: x - 10 + "px", top: top - 110 + "px", fontSize: "52px", fontWeight: 900, color: "#f7f7fc", whiteSpace: "nowrap", lineHeight: 1, textShadow: "0 3px 12px rgba(0,0,0,0.6)" } }, layer);
    const rise = p.rise_at ?? p.at, hit = p.hit_at ?? rise + 2;
    HF.onTick((t) => {
      const vis = HF.clamp((t - p.at) / 0.3) * (p.out != null ? 1 - HF.clamp((t - p.out) / 0.3) : 1);
      svg.style.opacity = vis;
      const u = HF.clamp((t - rise) / Math.max(0.05, hit - rise)), k = 1 - Math.pow(1 - u, 3);
      const hh = (bot - top) * k;
      fill.setAttribute("y", bot - hh); fill.setAttribute("height", hh);
      lab.style.opacity = HF.clamp((t - hit) / 0.2) * vis;
      lab.style.transform = `scale(${1 + 0.15 * Math.max(0, 1 - (t - hit) / 0.25) * (t >= hit ? 1 : 0)})`;
    });
  },
};

// Jauge à zones (ép. 7 « ON YOUR CHEST ») : barre verticale à 3 zones sans chiffre (bas → haut), aiguille qui suit des
// valeurs clés 0..1 posées sur des mots. Indicateur persistant : même place, change quand la voix le dit.
// episode.json → "meter": { "at": {word…}, "out": …, "x": 46, "top": 560, "bottom": 1200, "title": "ON YOUR CHEST",
//   "zones": [{ "label": "LOOSE", "to": 0.33, "color": "text2" }, { "label": "SAFE", "to": 0.7, "color": "white" }, { "label": "CRUSH", "to": 1, "color": "yellow" }],
//   "keys": [{ "at": {word…}, "v": 0.5, "dur": 0.5 }, …] }, et "meter" dans "overlays".
HF.el.meter = {
  mount(layer, p) {
    if (p.at == null) return;
    const x = p.x ?? 46, top = p.top ?? 560, bot = p.bottom ?? 1200, w = p.width ?? 70, H = bot - top;
    const zones = p.zones || [], keys = (p.keys || []).slice().sort((a, b) => a.at - b.at);
    const svg = HF.svg("svg", { width: 1080, height: 1920, viewBox: "0 0 1080 1920", style: "position:absolute;left:0;top:0;overflow:visible" }, layer);
    HF.svg("rect", { x: x - 10, y: top - 10, width: w + (p.label_w ?? 190), height: H + 20, rx: 14, fill: "rgba(10,16,26,0.72)" }, svg);   // la plaque couvre aussi les noms de zones (lisibles sur tout fond)
    let from = 0;
    const zoneEls = zones.map((z) => {
      const y0 = bot - z.to * H, y1 = bot - from * H; from = z.to;
      const col = HF.col(z.color, "white");
      const r = HF.svg("rect", { x, y: y0 + 3, width: w, height: y1 - y0 - 6, rx: 8, fill: col, opacity: 0.28 }, svg);
      const t = HF.svg("text", { x: x + w + 22, y: (y0 + y1) / 2 + 14, "font-size": 38, "font-weight": 900, fill: col, opacity: 0.7, style: "font-family:inherit" }, svg);
      t.textContent = z.label; return { r, t };
    });
    // zone de chaque niveau v
    const zoneOf = (v) => { for (let i = 0; i < zones.length; i++) if (v <= zones[i].to + 1e-6) return i; return zones.length - 1; };
    const needle = HF.svg("g", {}, svg);
    HF.svg("rect", { x: x - 22, y: -5, width: w + 44, height: 10, rx: 5, fill: "#f7f7fc" }, needle);
    HF.svg("path", { d: `M ${x - 34} -16 L ${x - 14} 0 L ${x - 34} 16 Z`, fill: "#f7f7fc" }, needle);
    const title = HF.h("div", { text: p.title || "", style: { position: "absolute", left: x - 10 + "px", top: top - 84 + "px", fontSize: "44px", fontWeight: 900, color: "#f7f7fc", whiteSpace: "nowrap", lineHeight: 1, textShadow: "0 3px 12px rgba(0,0,0,0.6)" } }, layer);
    const valAt = (t) => {
      let v = p.start ?? 0, prev = v;
      for (const k of keys) {
        if (t < k.at) break;
        const u = HF.clamp((t - k.at) / (k.dur ?? 0.5)), e = 1 - Math.pow(1 - u, 3);
        v = prev + (k.v - prev) * e; prev = k.v;
        if (u < 1) return v;
      }
      return v;
    };
    HF.onTick((t) => {
      const vis = HF.clamp((t - p.at) / 0.3) * (p.out != null ? 1 - HF.clamp((t - p.out) / 0.3) : 1);
      svg.style.opacity = vis; title.style.opacity = vis;
      const v = valAt(t), zi = zoneOf(v);
      needle.setAttribute("transform", `translate(0 ${bot - v * H})`);
      zoneEls.forEach((z, i) => { z.r.setAttribute("opacity", i === zi ? 0.95 : 0.22); z.t.setAttribute("opacity", i === zi ? 1 : 0.7); });
    });
  },
};

// Deux barres horizontales comparées (ép. 8 « DISTANCE ROLLED ») : INSIDE / OUTSIDE, sans chiffre, qui avancent
// ensemble puis se séparent sur un mot ; l'écart peut porter une étiquette (« +5 M ») posée à son heure.
// episode.json → "duo": { "at": {word…}, "out": …, "x": 46, "y": 1110, "w": 470, "title": "DISTANCE ROLLED",
//   "rows": [{ "label": "INSIDE", "color": "white" }, { "label": "OUTSIDE", "color": "yellow" }],
//   "keys": [{ "at": {word…}, "v": [0.3, 0.3], "dur": 0.6 }, …], "gap": { "at": {word…}, "text": "+5 M" } }, et "duo" dans "overlays".
HF.el.duo = {
  mount(layer, p) {
    if (p.at == null) return;
    const x = p.x ?? 46, y = p.y ?? 1110, w = p.w ?? 470, lw = p.label_w ?? 190, bh = p.bar_h ?? 34, gapY = p.row_gap ?? 58;
    const rows = p.rows || [], keys = (p.keys || []).slice().sort((a, b) => a.at - b.at);
    const svg = HF.svg("svg", { width: 1080, height: 1920, viewBox: "0 0 1080 1920", style: "position:absolute;left:0;top:0;overflow:visible" }, layer);
    HF.svg("rect", { x: x - 12, y: y - 14, width: lw + w + 30, height: rows.length * gapY + 10, rx: 14, fill: "rgba(10,16,26,0.72)" }, svg);
    const els = rows.map((r, i) => {
      const col = HF.col(r.color, "white"), yy = y + i * gapY;
      const t = HF.svg("text", { x, y: yy + bh - 4, "font-size": 34, "font-weight": 900, fill: col, style: "font-family:inherit" }, svg); t.textContent = r.label;
      HF.svg("rect", { x: x + lw, y: yy, width: w, height: bh, rx: 8, fill: col, opacity: 0.16 }, svg);
      const bar = HF.svg("rect", { x: x + lw, y: yy, width: 0, height: bh, rx: 8, fill: col }, svg);
      return { bar, yy, t, col, hot: r.hot_at };   // hot_at : la ligne reste blanche avant (même pari pour les deux)
    });
    const gapT = p.gap ? HF.svg("text", { x: 0, y, "font-size": 34, "font-weight": 900, fill: HF.col(p.gap.color || "yellow", "yellow"), style: "font-family:inherit" }, svg) : null;
    if (gapT) gapT.textContent = p.gap.text;
    const title = HF.h("div", { text: p.title || "", style: { position: "absolute", left: x - 10 + "px", top: y - 74 + "px", fontSize: "40px", fontWeight: 900, color: "#f7f7fc", whiteSpace: "nowrap", lineHeight: 1, textShadow: "0 3px 12px rgba(0,0,0,0.6)" } }, layer);
    const valAt = (t, i) => {
      let v = (p.start || [0, 0])[i] ?? 0, prev = v;
      for (const k of keys) {
        if (t < k.at) break;
        const u = HF.clamp((t - k.at) / (k.dur ?? 0.6)), e = 1 - Math.pow(1 - u, 3);
        v = prev + (k.v[i] - prev) * e; prev = k.v[i];
        if (u < 1) return v;
      }
      return v;
    };
    HF.onTick((t) => {
      const vis = HF.clamp((t - p.at) / 0.3) * (p.out != null ? 1 - HF.clamp((t - p.out) / 0.3) : 1);
      svg.style.opacity = vis; title.style.opacity = vis;
      const vs = els.map((e, i) => {
        const v = HF.clamp(valAt(t, i)); e.bar.setAttribute("width", Math.max(0, v * w));
        if (e.hot != null) { const c = t >= e.hot ? e.col : HF.theme.white; e.bar.setAttribute("fill", c); e.t.setAttribute("fill", c); }
        return v;
      });
      if (gapT) {
        const on = t >= p.gap.at ? HF.clamp((t - p.gap.at) / 0.25) : 0;
        gapT.setAttribute("opacity", on);
        gapT.setAttribute("x", x + lw + (vs[0] ?? 0) * w + 14);   // dans le manque de la barre du haut
        gapT.setAttribute("y", y + bh - 4);
      }
    });
  },
};
