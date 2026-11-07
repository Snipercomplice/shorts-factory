// Plan 2 « Entrer dans la fleur » en 3D (three.js) : test de faisabilité du recadrage v2 (7/11/2026).
// La page expose window.draw(t) et window.DUR comme une scène canvas : rendue par tools/rendu_html.mjs --gl.
// Caméra : travelling avant de 3,2 m jusque dans le calice, regard qui monte vers le ciel ; les pétales se déploient
// autour du point de vue ; ciel ambre → nuit, lune entre les pétales ; pétales translucides (transmission) ; bokeh.
import * as THREE from "three";
import { ParametricGeometry } from "three/examples/jsm/geometries/ParametricGeometry.js";
import { EffectComposer } from "three/examples/jsm/postprocessing/EffectComposer.js";
import { RenderPass } from "three/examples/jsm/postprocessing/RenderPass.js";
import { BokehPass } from "three/examples/jsm/postprocessing/BokehPass.js";
import { OutputPass } from "three/examples/jsm/postprocessing/OutputPass.js";

const W = 1080, H = 1920, DUR = 4.0; window.DUR = DUR;
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, u) => a + (b - a) * u, seg = (t, a, b) => cl((t - a) / (b - a));
const eio = u => u < .5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2, eo = u => 1 - (1 - u) * (1 - u);

const canvas = document.getElementById("c");
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
renderer.setSize(W, H, false); renderer.setPixelRatio(1);
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(42, W / H, 0.02, 60);

// ---- ciel : grand dôme à dégradé (texture canvas mise à jour), du soir ambré à la nuit bleue
const skyC = document.createElement("canvas"); skyC.width = 4; skyC.height = 512; const skyCtx = skyC.getContext("2d");
const skyTex = new THREE.CanvasTexture(skyC); skyTex.colorSpace = THREE.SRGBColorSpace;
const sky = new THREE.Mesh(new THREE.SphereGeometry(40, 32, 24), new THREE.MeshBasicMaterial({ map: skyTex, side: THREE.BackSide, fog: false }));
scene.add(sky);
function mixc(a, b, u) { const A = new THREE.Color(a), B = new THREE.Color(b); return "#" + A.lerp(B, u).getHexString(); }
function paintSky(n) {   // n = 0 soir, 1 nuit
  const g = skyCtx.createLinearGradient(0, 0, 0, 512);
  g.addColorStop(0, mixc("#2A3D7A", "#050A1E", n)); g.addColorStop(0.45, mixc("#7A5C8E", "#0F1B3F", n)); g.addColorStop(0.62, mixc("#D98A4F", "#2A2F55", n)); g.addColorStop(1, mixc("#F0B070", "#1A1A2E", n));
  skyCtx.fillStyle = g; skyCtx.fillRect(0, 0, 4, 512); skyTex.needsUpdate = true;
}
// ---- lumières : soleil couchant en contre-jour (traverse les pétales), ciel, lune
const sun = new THREE.DirectionalLight("#FFB070", 4.5); sun.position.set(-1.5, 2.2, -4); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); sun.shadow.camera.near = 0.5; sun.shadow.camera.far = 12; sun.shadow.bias = -0.002; sun.shadow.normalBias = 0.02;
const hemi = new THREE.HemisphereLight("#6A7BBF", "#3A2A1A", 1.2);
const moon = new THREE.PointLight("#CFD8FF", 0, 30, 1.2); moon.position.set(0.8, 8.5, -6);
const key = new THREE.DirectionalLight("#FFE2C0", 2.6); key.position.set(2.5, 3, 4.5); scene.add(key);          // lumière de face, côté caméra
const fill = new THREE.PointLight("#FFD9B0", 0, 4, 1.5); camera.add(fill); scene.add(camera);                        // petite lampe portée par la caméra (intérieur du calice)
scene.add(sun, hemi, moon);
// lune visible : sprite additif
const moonC = document.createElement("canvas"); moonC.width = moonC.height = 256; { const c = moonC.getContext("2d"); const g = c.createRadialGradient(128, 128, 20, 128, 128, 128); g.addColorStop(0, "rgba(255,250,235,1)"); g.addColorStop(0.3, "rgba(255,250,235,0.95)"); g.addColorStop(0.45, "rgba(230,235,255,0.35)"); g.addColorStop(1, "rgba(230,235,255,0)"); c.fillStyle = g; c.fillRect(0, 0, 256, 256); }
const moonSprite = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(moonC), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0 }));
moonSprite.position.set(0.8, 8.5, -6); moonSprite.scale.set(2.2, 2.2, 1); scene.add(moonSprite);

// ---- la fleur : pétales = surfaces paramétriques (longueur u, largeur v), creusées, légèrement vrillées
const petalMat = new THREE.MeshPhysicalMaterial({ color: "#FFFBF0", roughness: 0.62, metalness: 0, transmission: 0.42, thickness: 0.25, ior: 1.3,
  sheen: 0.6, sheenColor: new THREE.Color("#FFF4DC"), side: THREE.DoubleSide, attenuationColor: new THREE.Color("#F6E8C8"), attenuationDistance: 0.6 });
function petalGeom(len, wid, cup) {
  return new ParametricGeometry((u, v, p) => {
    const w = Math.pow(Math.sin(Math.PI * u), 0.75) * wid * (0.55 + 0.45 * u);   // plus large vers la pointe arrondie
    const x = (v - 0.5) * 2 * w, y = u * len;
    const z = -cup * (u * u) * len + 0.35 * cup * (x * x) / (wid + 1e-6) + 0.02 * Math.sin(6 * u) * u;   // creusé, bord relevé
    p.set(x, y, z);
  }, 24, 12);
}
const flower = new THREE.Group(); scene.add(flower);
const petals = [];
function whorl(n, len, wid, cup, r0, ph, closedTilt, openTilt, lag) {
  for (let i = 0; i < n; i++) {
    const a = (i / n) * Math.PI * 2 + ph;
    const pivot = new THREE.Group(); pivot.position.set(Math.cos(a) * r0, 0, Math.sin(a) * r0); pivot.rotation.y = -a + Math.PI / 2;
    const m = new THREE.Mesh(petalGeom(len, wid, cup), petalMat); m.castShadow = true; m.receiveShadow = true;
    const tiltG = new THREE.Group(); tiltG.add(m); pivot.add(tiltG); flower.add(pivot);
    petals.push({ tiltG, closedTilt, openTilt, lag, twist: 0.12 * ((i % 2) ? 1 : -1), i });
  }
}
whorl(7, 0.62, 0.16, 0.28, 0.035, 0.3, -0.16, 1.2, 0);       // verticille externe
whorl(5, 0.50, 0.13, 0.32, 0.02, 0.95, -0.12, 0.72, 0.35);    // interne
// calice et pédoncule
const sepMat = new THREE.MeshStandardMaterial({ color: "#5E8A3C", roughness: 0.8 });
for (let i = 0; i < 6; i++) { const a = (i / 6) * Math.PI * 2; const s = new THREE.Mesh(petalGeom(0.22, 0.03, 0.4), sepMat); const p = new THREE.Group(); p.position.set(Math.cos(a) * 0.05, -0.03, Math.sin(a) * 0.05); p.rotation.y = -a + Math.PI / 2; const g = new THREE.Group(); g.rotation.x = 0.9; g.add(s); p.add(g); flower.add(p); }
const cup = new THREE.Mesh(new THREE.SphereGeometry(0.075, 20, 14), sepMat); cup.position.y = -0.03; cup.scale.set(1, 1.25, 1); flower.add(cup);
const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.018, 0.024, 2.2, 10), new THREE.MeshStandardMaterial({ color: "#4E7A3A", roughness: 0.9 })); stem.position.y = -1.15; flower.add(stem);
// étamines
const stamMat = new THREE.MeshStandardMaterial({ color: "#F2D88A", emissive: "#6A5010", roughness: 0.7 });
for (let i = 0; i < 2; i++) { const s = new THREE.Mesh(new THREE.SphereGeometry(0.012, 8, 8), stamMat); s.position.set(i ? 0.02 : -0.018, 0.12, i ? 0.01 : -0.012); flower.add(s); }
// feuilles sombres autour (arrière-plan, pour la profondeur)
const leafMat = new THREE.MeshStandardMaterial({ color: "#2E5A34", roughness: 0.75, side: THREE.DoubleSide });
for (let i = 0; i < 9; i++) { const l = new THREE.Mesh(petalGeom(0.9, 0.22, 0.5), leafMat); l.castShadow = true; const a = i * 2.4; l.position.set(Math.cos(a) * (0.9 + 0.35 * (i % 3)), -0.9 - 0.25 * (i % 4), Math.sin(a) * (0.9 + 0.35 * (i % 3))); l.rotation.set(-0.6 + 0.3 * (i % 3), a, 0.3); scene.add(l); }
// sol lointain (ombre)
flower.position.set(0, 0.55, 0);

// ---- post-traitement : bokeh (profondeur de champ)
const composer = new EffectComposer(renderer); composer.setSize(W, H);
composer.addPass(new RenderPass(scene, camera));
const bokeh = new BokehPass(scene, camera, { focus: 3.0, aperture: 0.00025, maxblur: 0.012 }); composer.addPass(bokeh);
composer.addPass(new OutputPass());

const target = new THREE.Vector3();
function draw(t) {
  t = cl(t, 0, DUR);
  const n = eio(seg(t, 0.6, 3.6));                      // soir → nuit
  paintSky(n); sun.intensity = lerp(4.5, 2.2, n); sun.color.set(mixc("#FFB070", "#9FB0FF", n)); hemi.intensity = lerp(1.2, 1.0, n);
  key.intensity = lerp(2.6, 0.9, n); key.color.set(mixc("#FFE2C0", "#AEBBFF", n)); renderer.toneMappingExposure = lerp(1.05, 1.12, n);
  fill.intensity = lerp(0, 0.35, seg(t, 2.0, 3.6)); fill.color.set(mixc("#FFD9B0", "#C9D4FF", n));
  moon.intensity = lerp(0, 24, seg(t, 1.6, 3.4)); moonSprite.material.opacity = seg(t, 1.5, 3.2);
  // pétales : ouverture (externe puis interne)
  for (const p of petals) { const u = eio(seg(t, 0.3 + p.lag, 3.4 + p.lag)); p.tiltG.rotation.x = lerp(p.closedTilt, p.openTilt, u); p.tiltG.rotation.y = p.twist * (1 - u); }
  // caméra : travelling avant jusque dans le calice, regard qui monte
  const c = eio(seg(t, 0, DUR));
  camera.position.set(lerp(0.0, 0.03, c), lerp(0.75, 0.50, c), lerp(3.2, 0.42, c));
  target.set(lerp(0, 0.35, c), lerp(0.75, 3.4, Math.pow(c, 1.6)), lerp(0, -1.1, c)); camera.lookAt(target);
  camera.fov = lerp(42, 62, c); camera.updateProjectionMatrix();
  bokeh.uniforms.focus.value = lerp(2.6, 0.35, c); bokeh.uniforms.aperture.value = lerp(0.00035, 0.0007, c);
  composer.render();
}
window.draw = draw; draw(0);
