// Fil sonore du film « Le voyant rouge », entièrement synthétisé (aucun échantillon tiers, donc aucun droit à vérifier).
//   node son.mjs  →  son/fil_sonore.wav (48 kHz, stéréo, 34 s)
// Piste séparée de l'image : on la remplace ou on la retouche sans recalculer le film. Repères = window.timeline() de film.html.
import fs from 'node:fs';
const SR = 48000, DUR = 34, N = SR * DUR, L = new Float32Array(N), R = new Float32Array(N), TAU = Math.PI * 2;
let seed = 20261112;
const rnd = () => { seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 2147483648 - 1; };
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), seg = (t, a, b) => clamp((t - a) / (b - a)), ease = x => x * x * (3 - 2 * x), lerp = (a, b, x) => a + (b - a) * x;
const lp = () => { let y = 0; return (x, fc) => (y += (1 - Math.exp(-TAU * fc / SR)) * (x - y)); };
const SPARKS = [14.8, 15.5, 16.1, 16.6], STOP = 22.5;
const ratio = t => { if (t < 17) return 1; if (t >= STOP) return 0; const u = t - 17, k = u / 5.5; return Math.max(0, 1 - k + 0.25 * Math.sin(u * 7) * k * (1 - k)); };
const pressure = t => 1 - ease(seg(t, 10, 12.5));

const fEng = lp(), fRoad = lp(), fW1 = lp(), fW2 = lp(), fO1 = lp(), fO2 = lp(), fS = lp(), fG1 = lp(), fG2 = lp(), fAir = lp(), fP = lp();
let ph = 0;
for (let i = 0; i < N; i++) {
  const t = i / SR, n = rnd(); let c = 0, l = 0, r = 0;
  // moteur : grave et étouffé dans l'habitacle, plus présent une fois « dans » le moteur, il ralentit puis se tait
  const rt = ratio(t);
  if (t < STOP) {
    ph += TAU * 78 * rt / SR;
    let e = 0.35 * Math.sin(ph * 0.5) + Math.sin(ph) + 0.25 * Math.sin(ph * 1.5 + 1) + 0.5 * Math.sin(ph * 2 + 0.4) + 0.22 * Math.sin(ph * 3 + 2) + 0.12 * Math.sin(ph * 4 + 0.7);
    e *= 1 + 0.1 * Math.sin(TAU * 6.5 * t);
    const open = ease(seg(t, 3, 3.7)), lvl = lerp(0.2, 0.26, open) * (t < 17 ? 1 : 0.6 + 0.4 * rt);
    c += fEng(e, lerp(200, 1100, open)) * lvl;
    c += fRoad(n, 380) * 0.5 * (1 - open);                                    // bruit de roulement, plan 1 seulement
  }
  // carillon discret quand le voyant s'allume
  if (t >= 0.6 && t < 1.9) { const u = t - 0.6; c += 0.10 * Math.sin(TAU * 988 * u) * Math.exp(-u / 0.25) + 0.07 * Math.sin(TAU * 1318 * u) * Math.exp(-u / 0.32); }
  // entrée par le voyant : un souffle qui monte
  if (t >= 2.9 && t < 3.8) { const x = seg(t, 2.9, 3.8), w = (fW1(n, lerp(600, 5000, x)) - fW2(n, lerp(200, 900, x))) * Math.sin(Math.PI * x) * 0.5; l += w * (1 - 0.4 * x); r += w * (0.6 + 0.4 * x); }
  // l'huile sous pression : un souffle fluide qui disparaît avec la pression
  if (t >= 3.5 && t < 13) c += (fO1(n, 2600) - fO2(n, 700)) * 0.11 * pressure(t) * ease(seg(t, 3.5, 4.2)) * (1 + 0.3 * Math.sin(TAU * 0.7 * t));
  // premiers contacts : raclements secs
  for (const s of SPARKS) if (t >= s && t < s + 0.4) { const u = t - s; c += (n - fS(n, 1800)) * Math.exp(-u / 0.07) * 0.4 + 0.1 * Math.sin(TAU * 2400 * u) * Math.exp(-u / 0.05); }
  // le coussinet s'essuie : frottement continu, rythmé par la rotation, puis un crissement
  if (t >= 17 && t < STOP) {
    const gate = Math.pow(Math.abs(Math.sin(ph / 8)), 2);
    c += (fG1(n, 3600) - fG2(n, 700)) * 0.8 * gate * lerp(0.5, 1, seg(t, 17, 20));
    if (rt > 0.04) c += 0.035 * Math.sin(TAU * (1900 - 800 * seg(t, 19, STOP)) * t) * seg(t, 18.5, 20) * rt;
  }
  // l'arrêt net : un seul coup sourd, puis le silence jusqu'à la coupe
  if (t >= STOP && t < STOP + 0.5) { const u = t - STOP; c += 0.75 * Math.sin(TAU * 55 * u) * Math.exp(-u / 0.09) + n * 0.3 * Math.exp(-u / 0.02); }
  // plan 5 : air de nuit, relais des feux de détresse, une voiture qui dépasse
  if (t >= 25) {
    c += fAir(n, 480) * 0.15 * seg(t, 25, 25.03);
    const u = (t - 25) % 0.4, k = Math.floor((t - 25) / 0.4);
    if (u < 0.05) c += 0.42 * Math.sin(TAU * (k % 2 ? 1500 : 2100) * u) * Math.exp(-u / 0.006) + n * 0.2 * Math.exp(-u / 0.003);
    if (t >= 28.9 && t < 32) {
      const env = t < 29.5 ? ease(seg(t, 28.9, 29.5)) : Math.exp(-(t - 29.5) / 0.7), w = fP(n, lerp(1800, 450, seg(t, 29.2, 31.5))) * env * 0.85 + 0.07 * Math.sin(TAU * lerp(92, 70, seg(t, 29.2, 31)) * t) * env;
      const pan = lerp(0.85, 0.5, seg(t, 29.2, 31)); l += w * pan; r += w * (1 - pan);
    }
  }
  L[i] = c + l; R[i] = c + r;
}
let peak = 0; for (let i = 0; i < N; i++) peak = Math.max(peak, Math.abs(L[i]), Math.abs(R[i]));
const gain = 0.5 / peak, buf = Buffer.alloc(44 + N * 4);
buf.write('RIFF', 0); buf.writeUInt32LE(36 + N * 4, 4); buf.write('WAVEfmt ', 8); buf.writeUInt32LE(16, 16); buf.writeUInt16LE(1, 20); buf.writeUInt16LE(2, 22);
buf.writeUInt32LE(SR, 24); buf.writeUInt32LE(SR * 4, 28); buf.writeUInt16LE(4, 32); buf.writeUInt16LE(16, 34); buf.write('data', 36); buf.writeUInt32LE(N * 4, 40);
for (let i = 0; i < N; i++) { buf.writeInt16LE(Math.round(clamp(L[i] * gain, -1, 1) * 32767), 44 + i * 4); buf.writeInt16LE(Math.round(clamp(R[i] * gain, -1, 1) * 32767), 46 + i * 4); }
fs.mkdirSync('son', { recursive: true }); fs.writeFileSync('son/fil_sonore.wav', buf);
console.log('son/fil_sonore.wav écrit, crête ramenée à -6 dBFS (gain ×' + gain.toFixed(2) + ')');
