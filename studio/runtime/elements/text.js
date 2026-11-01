// Titres et phrases : chapitre (en haut, avec barre de progression), mot qui surgit, bloc de texte,
// carton de fin. Zones de sécurité : rien d'important au-dessus de y=290.

// { num, title, color, progress: [i, n], at }
HF.el.chapter = {
  mount(sec, p) {
    const color = HF.col(p.color, "cyan");
    const [i, n] = p.progress || [0, 0];
    const bar = HF.h("div", { class: "progress" }, sec);
    const segs = [];
    for (let k = 0; k < n; k++) {
      const s = HF.h("div", { class: "seg" }, bar);
      s.style.background = k < i ? color : "#1b2232";
      segs.push(HF.h("div", { class: "fill", style: { background: color } }, s));
    }
    const chap = HF.h("div", { class: "chapter" }, sec);
    HF.h("div", { class: "num", text: p.num, style: { background: color } }, chap);
    HF.h("div", { class: "title", text: p.title }, chap);
    return (tl) => {
      if (n && i < n) tl.fromTo(segs[i], { width: "0%" }, { width: "100%", duration: 0.8, ease: "expo.out" }, p.at);
      tl.fromTo(chap, { x: -80, opacity: 0 }, { x: 0, opacity: 1, duration: 0.6, ease: "expo.out" }, p.at + 0.05);
    };
  },
};

// { text, color, at, y, size, hold } — surgit avec un léger dépassement, une pulsation, une lueur
HF.el.pop = {
  mount(sec, p) {
    const color = HF.col(p.color, "yellow");
    const e = HF.h("div", { class: "pop", text: p.text, style: {
      top: (p.y ?? 560) + "px", fontSize: (p.size ?? 150) + "px", color,
      textShadow: `0 0 40px ${color}8c, 0 0 90px ${color}59`,
    } }, sec);
    return (tl) => {
      tl.fromTo(e, { scale: 0.6, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.45, ease: "back.out(2.2)" }, p.at);
      tl.to(e, { scale: 1.06, duration: 0.18, yoyo: true, repeat: 1, ease: "sine.inOut" }, p.at + 0.5);
      if (p.out != null) tl.to(e, { opacity: 0, scale: 0.9, duration: 0.3, ease: "power2.in" }, p.out);
    };
  },
};

// { lines: [{ text, size, color, weight }], y, at, stagger } — « **mot** » passe en jaune
HF.el.text = {
  mount(sec, p) {
    const box = HF.h("div", { class: "textblock", style: { top: (p.y ?? 1080) + "px" } }, sec);
    const rows = p.lines.map((l) => HF.h("div", { html: HF.marked(l.text, HF.theme.yellow), style: {
      fontSize: (l.size ?? 44) + "px", color: HF.col(l.color, "white"), fontWeight: l.weight ?? 800, marginTop: (l.gap ?? 14) + "px",
    } }, box));
    // instant : la ligne est déjà là à l'image 0 (miniature et accroche, jamais d'image vide)
    return (tl) => rows.forEach((r, k) => p.lines[k].instant ? null :
      tl.fromTo(r, { y: 30, opacity: 0 }, { y: 0, opacity: 1, duration: 0.5, ease: "power3.out" }, (p.lines[k].at ?? p.at + k * (p.stagger ?? 0.35))));
  },
};

// { button, next, color, at } — bouton « ABONNE-TOI » à y=1000, annonce à y=1110
HF.el.endcard = {
  mount(sec, p) {
    const color = HF.col(p.color, "red");
    const btn = HF.h("div", { class: "endbtn", text: p.button, style: { background: color, boxShadow: `0 0 60px ${color}aa` } }, sec);
    const nx = p.next ? HF.h("div", { class: "endnext", text: p.next }, sec) : null;
    return (tl) => {
      tl.fromTo(btn, { scale: 0.5, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.5, ease: "back.out(2)" }, p.at);
      tl.to(btn, { scale: 1.05, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }, p.at + 0.6);
      if (nx) tl.fromTo(nx, { y: 20, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease: "power3.out" }, p.at + 0.5);
    };
  },
};

// Carton de chapitre 16:9 (vidéo longue, checkpoint 6.7) : { num, total, title, at, dur, color }
// Plein écran sur le fond du thème, « CHAPITRE 3 », trait d'accent, la question du chapitre, barre de progression
// en `total` segments ; entre en 0,35 s, tient, sort en 0,35 s ; même gabarit à chaque chapitre (charte 5.9).
HF.el.chapter_card = {
  mount(sec, p) {
    const color = HF.col(p.color, "yellow"), dur = p.dur ?? 1.8;
    const card = HF.h("div", { class: "chcard", style: { background: HF.theme.bg, opacity: 0 } }, sec);
    const num = HF.h("div", { class: "chnum", text: `Chapitre ${p.num}`, style: { color: HF.theme.text2 } }, card);
    const line = HF.h("div", { class: "chline", style: { background: color } }, card);
    const title = HF.h("div", { class: "chtitle", text: p.title, style: { color: HF.theme.white } }, card);
    const bar = HF.h("div", { class: "chbar" }, card);
    for (let k = 0; k < (p.total || 0); k++) HF.h("div", { class: "seg", style: { background: k < p.num ? color : "#2a3448" } }, bar);
    return (tl) => {
      tl.fromTo(card, { opacity: 0 }, { opacity: 1, duration: 0.35, ease: "power2.out" }, p.at);
      tl.fromTo([num, line, title], { y: 24 }, { y: 0, duration: 0.6, ease: "expo.out", stagger: 0.06 }, p.at);
      tl.to(card, { opacity: 0, duration: 0.35, ease: "power2.in" }, p.at + dur - 0.35);
    };
  },
};
