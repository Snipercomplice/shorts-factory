// Différentiel en coupe (ép. 8) : pièce simple en primitives, vue comme un schéma de manuel, montrée seule (la voiture
// est masquée pendant ces plans : "diff": 1). Deux roues posées au sol (y = 0) reliées par deux demi-arbres.
// Repère : axe des roues selon z, roue intérieure (gauche du virage) en −z, arbre de transmission vers +x.
// Pièces : couronne dentée + boîtier (tournent ensemble), axe des satellites, deux satellites, deux planétaires,
// pignon d'attaque, deux demi-arbres, deux roues avec un repère blanc (on voit à quelle vitesse chacune tourne).
// Variante « essieu rigide » (diff_solid: 1) : une seule barre grise entre les roues, sans engrenages.
// Paramètres animés : split 0..0,4 (écart de vitesse : la roue intérieure ralentit d'autant que l'extérieure accélère),
// diff_spin (rad/s du boîtier, 4,5). diff_focus : "box" | "spiders" | "inner" | "outer" | "bar" = seule pièce orange.
import * as THREE from "three";
import { clamp, ease } from "./util.js";

const RW = 0.42, WW = 0.26, ZW = 1.05;   // rayon, largeur et position des roues

function bevel(r0, r1, h, n, mat, toothMat) {
  // pignon conique : cône tronqué (petit rayon vers +y local) + dents en boîtes sur le flanc
  const g = new THREE.Group();
  g.add(new THREE.Mesh(new THREE.CylinderGeometry(r0, r1, h, 32), mat));
  for (let k = 0; k < n; k++) {
    const a = (k / n) * Math.PI * 2, rm = (r0 + r1) / 2;
    const t = new THREE.Mesh(new THREE.BoxGeometry(0.022, h * 1.05, 0.03), toothMat);
    t.position.set(rm * Math.cos(a), 0, rm * Math.sin(a)); t.rotation.y = -a;
    t.rotation.z = Math.atan2(r1 - r0, h) * Math.cos(a); t.rotation.x = -Math.atan2(r1 - r0, h) * Math.sin(a);
    g.add(t);
  }
  return g;
}

export function makeDiff(theme) {
  const accent = new THREE.Color(theme.accent || "#FF6B1A");
  const steel = () => new THREE.MeshStandardMaterial({ color: 0x8a939e, metalness: 0.75, roughness: 0.35 });
  const dark = new THREE.MeshStandardMaterial({ color: 0x3a424d, metalness: 0.5, roughness: 0.55 });
  const g = new THREE.Group(); g.visible = false;
  const D = { group: g, accent, mats: {} };
  const CY = RW;

  // roues : pneu sombre, jante claire, repère blanc qui traverse (visible des deux côtés)
  const tireMat = (D.mats.tireIn = new THREE.MeshStandardMaterial({ color: 0x23272e, roughness: 0.85 }));
  D.mats.tireOut = tireMat.clone();
  const mkWheel = (z, tm) => {
    const w = new THREE.Group(); w.position.set(0, CY, z); g.add(w);
    w.add(new THREE.Mesh(new THREE.CylinderGeometry(RW, RW, WW, 48).rotateX(Math.PI / 2), tm));
    w.add(new THREE.Mesh(new THREE.CylinderGeometry(0.26, 0.26, WW + 0.006, 40).rotateX(Math.PI / 2), new THREE.MeshStandardMaterial({ color: 0x4a525d, metalness: 0.6, roughness: 0.4 })));   // jante sombre : le repère blanc se lit
    const mark = new THREE.Mesh(new THREE.BoxGeometry(0.07, 0.36, WW + 0.016), new THREE.MeshBasicMaterial({ color: 0xf7f7fc })); mark.position.y = 0.2; w.add(mark);
    const tread = new THREE.Mesh(new THREE.BoxGeometry(0.09, 0.012, WW + 0.004), new THREE.MeshBasicMaterial({ color: 0xf7f7fc })); tread.position.y = RW + 0.002; w.add(tread);
    return w;
  };
  D.wIn = mkWheel(-ZW, D.mats.tireIn); D.wOut = mkWheel(ZW, D.mats.tireOut);

  // demi-arbres (tournent avec leur roue)
  D.mats.shaft = steel();
  const shaft = (z0, z1) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, Math.abs(z1 - z0), 16).rotateX(Math.PI / 2), D.mats.shaft); m.position.set(0, CY, (z0 + z1) / 2); g.add(m); return m; };
  D.shIn = shaft(-ZW + WW / 2, -0.2); D.shOut = shaft(0.2, ZW - WW / 2);

  // planétaires (axe z, petit rayon vers le centre)
  D.mats.side = steel();
  const sideG = (z) => { const p = new THREE.Group(); p.position.set(0, CY, z); g.add(p); const b = bevel(0.075, 0.115, 0.06, 14, D.mats.side, D.mats.side); b.rotation.x = z < 0 ? -Math.PI / 2 : Math.PI / 2; p.add(b); return p; };
  D.sideIn = sideG(-0.17); D.sideOut = sideG(0.17);

  // boîtier tournant : couronne (anneau denté côté extérieur), deux bras, axe des satellites, satellites
  const carrier = new THREE.Group(); carrier.position.set(0, CY, 0); g.add(carrier); D.carrier = carrier;
  D.mats.box = steel();
  const ring = new THREE.Mesh(new THREE.RingGeometry(0.2, 0.36, 64), D.mats.box); ring.position.z = 0.27; carrier.add(ring);
  const ringBack = new THREE.Mesh(new THREE.CylinderGeometry(0.36, 0.36, 0.05, 64, 1, true).rotateX(Math.PI / 2), D.mats.box); ringBack.position.z = 0.295; carrier.add(ringBack);
  for (let k = 0; k < 36; k++) { const a = (k / 36) * Math.PI * 2; const t = new THREE.Mesh(new THREE.BoxGeometry(0.024, 0.07, 0.04), D.mats.box); t.position.set(0.31 * Math.cos(a), 0.31 * Math.sin(a), 0.25); t.rotation.z = a - Math.PI / 2; carrier.add(t); }
  for (const s of [1, -1]) { const arm = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.05, 0.3), D.mats.box); arm.position.set(0, s * 0.235, 0.12); carrier.add(arm); }
  const pin = new THREE.Mesh(new THREE.CylinderGeometry(0.022, 0.022, 0.5, 16), D.mats.box); carrier.add(pin);
  D.mats.spider = steel();
  D.spiders = [1, -1].map((s) => { const p = new THREE.Group(); p.position.y = s * 0.17; carrier.add(p); const b = bevel(0.06, 0.1, 0.055, 10, D.mats.spider, D.mats.spider); b.rotation.x = s > 0 ? Math.PI : 0; p.add(b); return p; });

  // pignon d'attaque + arbre de transmission (vers +x), devant la couronne
  const pinion = new THREE.Group(); pinion.position.set(0.31, CY, 0.33); g.add(pinion); D.pinion = pinion;
  const pb = bevel(0.04, 0.07, 0.06, 9, dark, dark); pb.rotation.z = Math.PI / 2; pinion.add(pb);
  const drive = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 1.2, 16).rotateZ(Math.PI / 2), dark); drive.position.x = 0.62; pinion.add(drive);

  // essieu rigide (hypothèse) : barre grise à tirets
  const c = document.createElement("canvas"); c.width = 256; c.height = 8; const cg = c.getContext("2d");
  cg.fillStyle = "#9aa3ae"; cg.fillRect(0, 0, 256, 8); cg.fillStyle = "#5b636e"; for (let i = 0; i < 8; i++) cg.fillRect(i * 32 + 18, 0, 14, 8);
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace;
  D.mats.bar = new THREE.MeshStandardMaterial({ color: 0xffffff, map: tex, metalness: 0.5, roughness: 0.5 });
  D.bar = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.05, 2 * ZW - WW, 24).rotateX(Math.PI / 2), D.mats.bar); D.bar.position.y = CY; g.add(D.bar);
  D.gears = [D.shIn, D.shOut, D.sideIn, D.sideOut, carrier, pinion];

  g.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  D.parts = { diff_box: [ring], diff_spider: [D.spiders[0]], diff_inner: [D.wIn], diff_outer: [D.wOut], diff_bar: [D.bar] };
  return D;
}

// s : { diff, diff_solid, split (0..0,4), split_at, split_dur, diff_spin, diff_focus, t, at (début du plan) }
export function setDiff(D, s) {
  const on = (s.diff ?? 0) > 0.5;
  D.group.visible = on;
  if (!on) return;
  const solid = (s.diff_solid ?? 0) > 0.5;
  D.bar.visible = solid; for (const o of D.gears) o.visible = !solid;
  // écart de vitesse : rampe de split_from à split entre split_at et split_at + split_dur ; angles = intégrale (pure en t)
  const w = s.diff_spin ?? 4.5, t = s.t, t0 = s.at ?? 0;
  const d0 = s.split_from ?? 0, d1 = solid ? 0 : (s.split ?? 0), sa = s.split_at ?? t0, sd = s.split_dur ?? 0.8;
  const dAt = (x) => d0 + (d1 - d0) * ease.inout((x - sa) / sd);
  let I = 0; const n = 40; for (let i = 0; i < n; i++) { const x = t0 + ((t - t0) * (i + 0.5)) / n; I += dAt(x) * (t - t0) / n; }
  const thC = w * t, thIn = thC - w * I, thOut = thC + w * I, psi = (thOut - thIn) / 2;
  D.carrier.rotation.z = thC;
  D.wIn.rotation.z = solid ? thC : thIn; D.wOut.rotation.z = solid ? thC : thOut;
  D.shIn.rotation.z = thIn; D.shOut.rotation.z = thOut;
  D.sideIn.rotation.z = thIn; D.sideOut.rotation.z = thOut;
  D.spiders[0].rotation.y = psi; D.spiders[1].rotation.y = -psi;
  D.pinion.rotation.x = -thC * 3.6;
  // tremblement du pneu intérieur (annonce du ripage, hypothèse « essieu rigide ») à partir de tremble_at
  const tr = s.tremble_at != null && s.t_abs >= s.tremble_at ? 1 : 0;
  const ta = tr ? Math.min(1, 0.4 + 0.6 * (s.t_abs - s.tremble_at)) : 0;   // le tremblement monte en 1 s
  D.wIn.position.y = RW + ta * 0.012 * Math.sin(s.t_abs * 95);
  D.wIn.position.x = ta * 0.009 * Math.sin(s.t_abs * 71 + 1);
  // une seule pièce orange
  const f = s.diff_focus, gray = 0x8a939e;
  D.mats.box.color.set(f === "box" ? D.accent : gray); D.mats.box.emissive.set(f === "box" ? D.accent : 0); D.mats.box.emissiveIntensity = f === "box" ? 0.2 : 0;
  for (const k of ["side", "spider"]) { const m = D.mats[k], hit = f === "box" || (f === "spiders" && k === "spider"); m.color.set(hit ? D.accent : gray); m.emissive.set(hit ? D.accent : 0); m.emissiveIntensity = hit ? 0.25 : 0; }
  D.mats.tireIn.color.set(f === "inner" ? D.accent : 0x23272e);
  D.mats.tireOut.color.set(f === "outer" ? D.accent : 0x23272e);
  D.mats.bar.color.set(f === "bar" ? D.accent : 0xffffff);
}
