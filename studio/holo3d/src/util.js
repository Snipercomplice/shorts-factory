// Petites fonctions pures partagées par la scène hologramme. Tout dépend de t (déterministe).
export const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const lerp = (a, b, u) => a + (b - a) * u;
export const smooth = (u) => { u = clamp(u); return u * u * (3 - 2 * u); };
// « freinage doux » = power4.out : départ vif, arrivée qui s'amortit
export const ease = {
  soft: (u) => 1 - Math.pow(1 - clamp(u), 4),
  out3: (u) => 1 - Math.pow(1 - clamp(u), 3),
  inout: (u) => { u = clamp(u); return u < 0.5 ? 8 * u * u * u * u : 1 - Math.pow(-2 * u + 2, 4) / 2; },
  expo: (u) => (u >= 1 ? 1 : 1 - Math.pow(2, -10 * clamp(u))),
  linear: (u) => clamp(u),
  // ralenti : monte vite puis freine très fort (compteur qui « arrive » sur le chiffre)
  slowmo: (u) => 1 - Math.pow(1 - clamp(u), 6),
};
export const rng = (seed) => () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
export const hash = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
// temps « particules » avec ralentis : intégrale de la vitesse de lecture (1 hors ralenti, factor dedans)
export function remap(t, slows) {
  let tp = t;
  for (const s of slows || []) {
    const d = clamp(t - s.at, 0, s.dur);
    tp -= (1 - (s.factor ?? 0.15)) * d;
  }
  return tp;
}
// facteur de vitesse instantané (pour les roues, etc.)
export function speedAt(t, slows) {
  for (const s of slows || []) if (t >= s.at && t < s.at + s.dur) return s.factor ?? 0.15;
  return 1;
}
// décroissance d'un flash/choc après chaque instant de la liste
export function decay(t, times, tau = 0.06) {
  let v = 0;
  for (const t0 of times || []) if (t >= t0) v = Math.max(v, Math.exp(-(t - t0) / tau));
  return v;
}
export const deg = (a) => (a * Math.PI) / 180;
