// Mannequins de crash-test (ép. 7) : pièce simple autorisée par le brief, articulée en segments, assise dans la
// voiture (enfant de car.group : elle suit la voiture). Deux mannequins côté caméra (droite, z > 0) :
// « rear » à l'arrière (couleur accent = ce qui coûte, le corps non attaché), « front » devant (blanc, neutre).
// Ceinture blanche du mannequin arrière : 0 absente, 0,3 fantôme (place vide), 1 bouclée.
// Mouvement : lunge 0..1 = le corps arrière part vers l'avant (glisse + bascule) jusqu'au dossier avant ;
// push 0..1 = le mannequin avant est poussé vers le tableau de bord par le choc.
import * as THREE from "three";
import { clamp, ease } from "./util.js";

// pastille noir/jaune des mannequins réels (cible de suivi vidéo), dessinée une fois
function targetTex() {
  const c = document.createElement("canvas"); c.width = c.height = 128;
  const g = c.getContext("2d");
  g.fillStyle = "#111"; g.beginPath(); g.arc(64, 64, 62, 0, Math.PI * 2); g.fill();
  g.fillStyle = "#ffd23f";
  for (const a of [0, Math.PI]) { g.beginPath(); g.moveTo(64, 64); g.arc(64, 64, 58, a, a + Math.PI / 2); g.closePath(); g.fill(); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}

// un mannequin assis : bassin à l'origine du groupe, avant vers +x
function makeDummy(color, tex) {
  const skin = new THREE.MeshStandardMaterial({ color, roughness: 0.75, metalness: 0.0 });
  const joint = new THREE.MeshStandardMaterial({ color: 0x2b2f36, roughness: 0.6, metalness: 0.3 });
  const mark = new THREE.MeshBasicMaterial({ map: tex, transparent: true });
  const cap = (r, len) => new THREE.Mesh(new THREE.CapsuleGeometry(r, len, 6, 14), skin);
  const ball = (r, m = joint) => new THREE.Mesh(new THREE.SphereGeometry(r, 16, 12), m);
  const root = new THREE.Group();
  const pelvis = new THREE.Mesh(new THREE.BoxGeometry(0.26, 0.14, 0.34), skin); pelvis.position.y = 0.06; root.add(pelvis);
  // tronc : pivot à la hanche, incliné en arrière comme sur un dossier
  const torso = new THREE.Group(); torso.position.y = 0.1; root.add(torso);
  const chest = cap(0.15, 0.3); chest.scale.set(0.8, 1, 1.15); chest.position.y = 0.3; torso.add(chest);
  const neck = ball(0.045); neck.position.y = 0.56; torso.add(neck);
  const head = new THREE.Group(); head.position.y = 0.66; torso.add(head);
  const skull = ball(0.105, skin); skull.scale.set(1.0, 1.15, 0.92); head.add(skull);
  for (const z of [0.098, -0.098]) { const d = new THREE.Mesh(new THREE.CircleGeometry(0.05, 24), mark); d.position.set(0, 0, z); if (z < 0) d.rotation.y = Math.PI; head.add(d); }
  // bras : épaule → coude → poignet, posés le long du corps, mains vers l'avant
  for (const z of [0.2, -0.2]) {
    const sh = new THREE.Group(); sh.position.set(0, 0.46, z); torso.add(sh);
    sh.add(ball(0.05));
    const up = cap(0.045, 0.2); up.position.y = -0.14; sh.add(up);
    const el = new THREE.Group(); el.position.y = -0.28; el.rotation.z = Math.PI / 2.4; sh.add(el);
    el.add(ball(0.04));
    const fo = cap(0.04, 0.18); fo.position.y = -0.13; el.add(fo);
    sh.rotation.z = 0.25;
  }
  // jambes : cuisse vers l'avant, tibia vers le bas
  for (const z of [0.1, -0.1]) {
    const hip = new THREE.Group(); hip.position.set(0.04, 0.05, z); root.add(hip);
    hip.add(ball(0.06));
    const th = cap(0.065, 0.3); th.rotation.z = -Math.PI / 2; th.position.x = 0.2; hip.add(th);
    if (z > 0) { const d = new THREE.Mesh(new THREE.CircleGeometry(0.04, 20), mark); d.position.set(0.2, 0, 0.068); hip.add(d); }
    const knee = new THREE.Group(); knee.position.x = 0.42; hip.add(knee);
    knee.add(ball(0.055));
    const sh = cap(0.05, 0.3); sh.position.y = -0.2; knee.add(sh);
    const foot = new THREE.Mesh(new THREE.BoxGeometry(0.2, 0.06, 0.09), joint); foot.position.set(0.06, -0.4, 0); knee.add(foot);
    knee.rotation.z = -0.25;
  }
  root.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  return { root, torso, head, skin };
}

// ceinture 3 points (dans le repère du tronc + bassin) : baudrier épaule → hanche opposée, ventrale sur le bassin
function makeBelt(d) {
  const mat = new THREE.MeshStandardMaterial({ color: 0xf4f1ea, emissive: 0xf4f1ea, emissiveIntensity: 0.25, roughness: 0.6, transparent: true });
  const strap = (pts, parent) => { const m = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 40, 0.022, 6), mat); m.scale.set(1, 1, 1); parent.add(m); return m; };
  // le tube est un peu aplati (sangle) : on garde un rond fin, lisible à 360 px
  strap([new THREE.Vector3(-0.05, 0.6, 0.2), new THREE.Vector3(0.13, 0.44, 0.12), new THREE.Vector3(0.15, 0.22, -0.02), new THREE.Vector3(0.1, 0.02, -0.17)], d.torso);
  strap([new THREE.Vector3(0.0, 0.1, 0.2), new THREE.Vector3(0.15, 0.1, 0.1), new THREE.Vector3(0.16, 0.1, -0.1), new THREE.Vector3(0.0, 0.1, -0.2)], d.root);
  return mat;
}

export function makeDummies(car, theme) {
  const tex = targetTex();
  const rear = makeDummy(new THREE.Color(theme.accent || "#FF6B1A"), tex);
  const front = makeDummy(0x9ea8b5, tex);   // gris clair : blanc pur fait une boule de bloom
  // places côté caméra (z > 0) ; hauteurs mesurées sur le modèle (plancher 0,27, assise ≈ 0,5)
  rear.base = new THREE.Vector3(-1.02, 0.47, 0.43); front.base = new THREE.Vector3(0.12, 0.47, 0.43);
  for (const d of [rear, front]) { d.root.position.copy(d.base); d.root.visible = false; car.group.add(d.root); }
  const beltMat = makeBelt(rear);
  car.dummies = { rear, front, beltMat };
  // ancres 2D : tronc du mannequin arrière, tête du mannequin avant
  car.parts.dummy = [rear.torso.children[0]]; car.parts.dummy_head = [rear.head]; car.parts.dummy_front = [front.torso.children[0]];
}

// s : { dummy: 0|1, lunge 0..1, push 0..1, belt 0..1 }
export function setDummies(car, s) {
  const D = car.dummies; if (!D) return;
  const on = (s.dummy ?? 0) > 0.5;
  D.rear.root.visible = D.front.root.visible = on;
  if (!on) return;
  const L = clamp(s.lunge ?? 0), P = clamp(s.push ?? 0), B = clamp(s.belt ?? 0);
  // ceinture bouclée : le corps est retenu (petit déplacement) ; sinon il part jusqu'au dossier avant
  const k = B > 0.9 ? 0.18 : 1;
  const lr = L * k;
  D.rear.root.position.set(D.rear.base.x + 0.5 * lr, D.rear.base.y + 0.06 * Math.sin(Math.PI * lr), D.rear.base.z);
  D.rear.torso.rotation.z = 0.32 - 1.0 * lr;          // 0,32 rad = dossier ; vers l'avant quand le corps part
  D.rear.head.rotation.z = -0.5 * lr;
  D.front.root.position.set(D.front.base.x + 0.1 * P, D.front.base.y, D.front.base.z);
  D.front.torso.rotation.z = 0.32 - 0.55 * P;
  D.front.head.rotation.z = -0.4 * P;
  D.beltMat.opacity = B > 0.9 ? 1 : B > 0.01 ? 0.32 : 0;
  D.beltMat.visible = B > 0.01;
  D.beltMat.emissiveIntensity = B > 0.9 ? 0.25 : 0.6;
}

// valeur animée d'un paramètre de plan : de « from » vers la cible à « at » en « dur » (courbe soft)
export function animParam(sh, key, prev, t) {
  const to = sh[key] ?? 0, from = sh[key + "_from"] ?? prev ?? to, at = sh[key + "_at"] ?? sh.at, dur = sh[key + "_dur"] ?? 0.4;
  return from + (to - from) * ease.soft(clamp((t - at) / dur));
}
