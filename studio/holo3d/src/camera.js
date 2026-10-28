// Caméra : cadrages nommés (repère normalisé : voiture centrée, avant vers +x, sol y=0, longueur 4,6 m),
// mouvement amorti entre deux cadrages (power4.out), flottement doux, secousse sur l'impact.
import * as THREE from "three";
import { clamp, ease, lerp, deg, decay } from "./util.js";

// yaw : angle autour de l'axe vertical depuis l'avant (0 = face à la calandre, 90 = côté droit, 180 = arrière)
// pitch : hauteur de la caméra (°) ; dist : distance à la cible ; tx/ty/tz : cible ; fov vertical (°)
export const PRESETS = {
  hero:        { yaw: 34, pitch: 10, dist: 9.4, ty: 1.0, fov: 55 },    // 3/4 avant bas, ≈ 70 % de la largeur
  hero_tight:  { yaw: 30, pitch: 8, dist: 7.6, ty: 1.0, fov: 55 },
  front_low:   { yaw: 6, pitch: 3, dist: 6.2, ty: 0.9, fov: 55 },
  side:        { yaw: 88, pitch: 5, dist: 10.2, ty: 1.0, fov: 55 },
  door:        { yaw: 72, pitch: 8, dist: 4.6, tx: 0.1, ty: 1.05, tz: 0.4, fov: 55 },
  rear34:      { yaw: 148, pitch: 14, dist: 9.6, ty: 1.0, fov: 55 },
  rear34_high: { yaw: 140, pitch: 30, dist: 10.0, ty: 0.7, fov: 55 },
  top:         { yaw: 60, pitch: 58, dist: 12.0, ty: 0.3, fov: 55 },
  hood:        { yaw: 26, pitch: 20, dist: 5.2, tx: 1.3, ty: 0.9, fov: 55 },
  hood_macro:  { yaw: 22, pitch: 16, dist: 3.4, tx: 1.5, ty: 0.95, fov: 50 },
  cabin:       { yaw: 112, pitch: 12, dist: 4.5, tx: -0.2, ty: 1.1, fov: 58 },
  wall:        { yaw: 96, pitch: 8, dist: 12.5, tx: 3.0, ty: 1.0, fov: 55 },
};

export function camSpec(c) {
  if (typeof c === "string") { if (!PRESETS[c]) throw new Error(`cadrage inconnu : ${c}`); return { tx: 0, ty: 1.0, tz: 0, fov: 55, ...PRESETS[c] }; }
  if (c && c.preset) return { tx: 0, ty: 1.0, tz: 0, fov: 55, ...PRESETS[c.preset], ...c };
  return { yaw: 34, pitch: 10, dist: 11.5, tx: 0, ty: 1.0, tz: 0, fov: 55, ...(c || {}) };
}

const _p = new THREE.Vector3(), _t = new THREE.Vector3(), _r = new THREE.Vector3(), _u = new THREE.Vector3();
// pose la caméra pour le plan « shot » à l'instant t (absolu)
export function placeCamera(cam, shot, t, shotEnd) {
  const a = camSpec(shot.cam), b = shot.cam_to ? camSpec(shot.cam_to) : a;
  const dur = shot.move_dur ?? Math.max(0.1, shotEnd - shot.at);
  const u = (ease[shot.move || "soft"] || ease.soft)((t - shot.at - (shot.move_delay || 0)) / dur);
  const s = {}; for (const k of ["yaw", "pitch", "dist", "tx", "ty", "tz", "fov"]) s[k] = lerp(a[k], b[k], u);
  // flottement : lentes sinusoïdes (jamais figé, mais sans « vagues » visibles)
  const d = shot.drift ?? 0.6;
  const fy = d * 0.6 * Math.sin(t * 0.37 + 1.3), fp = d * 0.35 * Math.sin(t * 0.29 + 0.4), fd = d * 0.05 * Math.sin(t * 0.23);
  const yaw = deg(s.yaw + fy), pitch = deg(s.pitch + fp), dist = s.dist * (1 + fd);
  _t.set(s.tx, s.ty, s.tz);
  _p.set(Math.cos(pitch) * Math.cos(yaw), Math.sin(pitch), Math.cos(pitch) * Math.sin(yaw)).multiplyScalar(dist).add(_t);
  cam.position.copy(_p);
  cam.fov = s.fov;
  cam.lookAt(_t);
  // secousse (impact) : amortie, à droite/en haut
  const k = decay(t, shot.shake_at, 0.18) * (shot.shake ?? 0.06);
  if (k > 0.001) {
    const tau = t - Math.max(...(shot.shake_at || [0]).filter((x) => x <= t));
    _r.setFromMatrixColumn(cam.matrixWorld, 0); _u.setFromMatrixColumn(cam.matrixWorld, 1);
    cam.position.addScaledVector(_r, k * Math.sin(tau * 70)).addScaledVector(_u, k * 0.7 * Math.cos(tau * 55));
  }
  cam.rotation.z += deg(d * 0.25 * Math.sin(t * 0.31 + 2));
  cam.updateProjectionMatrix();
  return s;
}
