// Virage vu de dessus (ép. 8 « différentiel ») : la voiture suit un arc de cercle (essieu arrière sur le cercle de
// rayon turn_r, virage à gauche = vers −z), roues avant braquées (Ackermann), chaque roue tourne selon SON chemin,
// et les deux roues arrière tracent au sol leur trace (intérieure blanche, extérieure orange).
// Clés d'un plan : turn: 1, turn_r (4 m), turn_deg (180), turn_lead (1,5 m en ligne droite avant l'arc), turn_v (m/s),
// turn_at, turn_s0 (distance déjà parcourue au début du plan), turn_x0 / turn_z0 (départ de l'essieu arrière),
// tracks (1 = traces visibles), skid (1 = essieu rigide : la trace intérieure ripe, orange, l'extérieure est masquée),
// hop (0..1 : la voiture sautille, hypothèse « essieu rigide »),
// unroll: 1 = les deux traces du demi-tour déroulées en lignes droites côte à côte (unroll_x0, unroll_z0, unroll_lane),
// la voiture se pose alors avec x / z / yaw du plan.
import * as THREE from "three";
import { clamp } from "./util.js";

const N = 260, HALF = 0.12;   // échantillons par trace, demi-largeur de trace (m)

export function makeTurn(car, scene, theme) {
  const T = { car, wheels: {}, scene, accent: new THREE.Color(theme.accent || "#FF6B1A") };
  car.group.updateMatrixWorld(true);
  const v = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0);
  let xr = 0, xf = 0, zl = 0, zr = 0;
  for (const w of car.wheels) {
    w.getWorldPosition(v);
    const key = (v.x > 0 ? "f" : "r") + (v.z < 0 ? "l" : "r");
    T.wheels[key] = w;
    if (key[0] === "r") xr += v.x / 2; else xf += v.x / 2;
    if (key[1] === "l") zl += v.z / 2; else zr += v.z / 2;
    // axe vertical exprimé dans le repère du parent de la roue (pour le braquage)
    const q = new THREE.Quaternion(); w.parent.getWorldQuaternion(q);
    w.userData.upLocal = up.clone().applyQuaternion(q.invert()).normalize();
  }
  T.xr = xr; T.wb = xf - xr; T.tw = zr - zl;
  console.log(`[holo3d] virage : empattement ${T.wb.toFixed(2)} m, voie ${T.tw.toFixed(2)} m, essieu arrière x ${xr.toFixed(2)}`);
  const mk = (color) => {
    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.BufferAttribute(new Float32Array(N * 2 * 3), 3));
    const idx = []; for (let i = 0; i < N - 1; i++) { const a = 2 * i; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
    geo.setIndex(idx);
    const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -4, depthWrite: false }));
    m.renderOrder = 2; m.frustumCulled = false; m.visible = false; scene.add(m); return m;
  };
  T.inner = mk(0xf7f7fc); T.outer = mk(T.accent.getHex());
  // repères de l'écart (plan déroulé) : deux traits blancs perpendiculaires
  T.ticks = [0, 1].map(() => { const m = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.02, 1.0), new THREE.MeshBasicMaterial({ color: 0xf7f7fc })); m.visible = false; scene.add(m); return m; });
  T.key = "";
  return T;
}

// pose de l'essieu arrière à la distance s : position, cap φ (rad, rotation autour de y)
function pose(sh, s) {
  const r = sh.turn_r ?? 4, lead = sh.turn_lead ?? 1.5, Phi = ((sh.turn_deg ?? 180) * Math.PI) / 180;
  const x0 = sh.turn_x0 ?? 0, z0 = sh.turn_z0 ?? 0;
  if (s <= lead) return { x: x0 - lead + s, z: z0, phi: 0, arc: false };
  const phi = Math.min(Phi, (s - lead) / r);
  return { x: x0 + r * Math.sin(phi), z: z0 - r + r * Math.cos(phi), phi, arc: true };
}
const total = (sh) => (sh.turn_lead ?? 1.5) + (sh.turn_r ?? 4) * (((sh.turn_deg ?? 180) * Math.PI) / 180);

function fillTrack(T, mesh, sh, side, s0, s1, jitter) {
  const pos = mesh.geometry.attributes.position, a = pos.array;
  for (let i = 0; i < N; i++) {
    const s = s0 + ((s1 - s0) * i) / (N - 1), p = pose(sh, s);
    const lx = -Math.sin(p.phi), lz = -Math.cos(p.phi);   // vecteur « gauche » du cap
    const off = side * T.tw / 2 + (jitter ? 0.07 * Math.sin(s * 9.0) * clamp((s - (sh.turn_lead ?? 1.5)) / 0.5) : 0);
    const cx = p.x + lx * off, cz = p.z + lz * off;
    a.set([cx - lx * HALF, 0.012, cz - lz * HALF, cx + lx * HALF, 0.012, cz + lz * HALF], i * 6);
  }
  pos.needsUpdate = true; mesh.geometry.computeBoundingSphere();
}

function fillStraight(mesh, x0, z0, len) {
  const pos = mesh.geometry.attributes.position, a = pos.array;
  for (let i = 0; i < N; i++) { const z = z0 - (len * i) / (N - 1); a.set([x0 - HALF, 0.012, z, x0 + HALF, 0.012, z], i * 6); }
  pos.needsUpdate = true; mesh.geometry.computeBoundingSphere();
}

const _qs = new THREE.Quaternion(), _qw = new THREE.Quaternion();
// sh : plan courant ; t : temps absolu ; tp : temps « ralenti ». Appelé APRÈS setCar (remplace position et roues).
export function setTurn(T, sh, t, visible) {
  const car = T.car, on = visible && (sh.turn ?? 0) > 0.5, un = visible && (sh.unroll ?? 0) > 0.5;
  T.inner.visible = T.outer.visible = false; for (const k of T.ticks) k.visible = false;
  car.group.position.y = 0; car.group.rotation.set(0, 0, 0);
  if (un) {
    // demi-tour déroulé : deux lignes droites qui montent à l'écran (vers −z), départ commun
    // écart réel (π × voie d'une voiture réelle ≈ 5 m) : la voie du modèle (2,07 m) est plus large que la réalité
    const r = sh.turn_r ?? 4, gap = sh.unroll_gap ?? 5.0, Li = Math.PI * r - gap / 2, Lo = Math.PI * r + gap / 2, lane = sh.unroll_lane ?? 2.6;
    const x0 = sh.unroll_x0 ?? 0, z0 = sh.unroll_z0 ?? 0;
    fillStraight(T.inner, x0 - lane / 2, z0, Li); fillStraight(T.outer, x0 + lane / 2, z0, Lo);
    T.inner.visible = T.outer.visible = true;
    T.ticks.forEach((k, i) => { k.visible = true; k.position.set(x0 + lane / 2, 0.02, z0 - (i ? Lo : Li)); k.rotation.y = Math.PI / 2; k.scale.z = 1.3; });
    T.gap = { a: z0 - Li, b: z0 - Lo, x: x0 + lane / 2 };
    car.group.position.set(sh.x ?? x0 + lane / 2, 0, sh.z ?? z0 - (Li + Lo) / 2);
    car.group.rotation.y = ((sh.yaw ?? 90) * Math.PI) / 180;
    car.group.updateMatrixWorld(true);
    return;
  }
  if (!on) { car.group.position.z = sh.z ?? 0; if (sh.yaw != null) car.group.rotation.y = (sh.yaw * Math.PI) / 180; car.group.updateMatrixWorld(true); return; }
  const S = total(sh), v = sh.turn_v ?? 3, at = sh.turn_at ?? sh.at;
  const s = clamp((sh.turn_s0 ?? 0) + v * Math.max(0, t - at), 0, S);
  const p = pose(sh, s);
  // centre de la voiture = essieu arrière + (−xr) le long du cap
  const fx = Math.cos(p.phi), fz = -Math.sin(p.phi);
  car.group.position.set(p.x - T.xr * fx, 0, p.z - T.xr * fz);
  car.group.rotation.y = p.phi;
  // sautillement (essieu rigide) : petits bonds + roulis
  const hop = sh.hop ?? 0;
  if (hop > 0 && p.arc) { const b = Math.abs(Math.sin(t * 2 * Math.PI * 2.4)); car.group.position.y = 0.07 * hop * b; car.group.rotation.z = 0.025 * hop * Math.sin(t * 2 * Math.PI * 2.4); }
  // roues : chaque roue tourne selon son propre chemin ; braquage Ackermann des roues avant dans l'arc
  const r = sh.turn_r ?? 4, lead = sh.turn_lead ?? 1.5, sa = Math.max(0, s - lead), sl = Math.min(s, lead);
  const steerK = clamp((s - lead + 0.8) / 0.8);   // braquage progressif sur le dernier 0,8 m de ligne droite
  const k = Math.min(1, 8 / Math.max(0.1, v / car.wheelR));   // plafond 8 rad/s (stroboscope)
  const rad = { rl: r - T.tw / 2, rr: r + T.tw / 2 };
  rad.fl = Math.hypot(rad.rl, T.wb); rad.fr = Math.hypot(rad.rr, T.wb);
  for (const [key, w] of Object.entries(T.wheels)) {
    const solid = (sh.skid ?? 0) > 0.5;   // essieu rigide : les deux roues arrière font le même tour
    const R = key[0] === "r" && solid ? r + T.tw / 2 : rad[key];
    const dist = sl + (sa * R) / r, ang = (k * dist) / car.wheelR;
    const steer = key[0] === "f" ? steerK * Math.atan(T.wb / (key[1] === "l" ? rad.rl : rad.rr)) : 0;
    _qs.setFromAxisAngle(w.userData.upLocal, steer);
    w.quaternion.copy(_qs).multiply(w.userData.q0).multiply(_qw.setFromAxisAngle(w.userData.axle, ang));
  }
  car.group.updateMatrixWorld(true);
  // traces des roues arrière, depuis track_from_s jusqu'à la position actuelle
  if ((sh.tracks ?? 0) > 0.5 && s > (sh.track_from_s ?? 0) + 0.05) {
    const s0 = sh.track_from_s ?? 0, skid = (sh.skid ?? 0) > 0.5;
    fillTrack(T, T.inner, sh, 1, s0, s, skid);
    T.inner.material.color.copy(skid ? T.accent : new THREE.Color(0xf7f7fc));
    T.inner.visible = true;
    if (!skid) { fillTrack(T, T.outer, sh, -1, s0, s, false); T.outer.visible = true; }
  }
}
