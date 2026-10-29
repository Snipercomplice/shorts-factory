// Flow (v3, 29/10) : lignes de courant LISIBLES autour de la voiture, en tubes à tirets animés.
// - lignes « calmes » (blanc froid) : glissent sur le capot, le toit, les flancs, se referment derrière ;
// - lignes « vitre ouverte » (orange, brillent) : entrent par la vitre droite, tourbillonnent dans l'habitacle,
//   ressortent en sillage turbulent derrière la voiture (= la traînée). Montent avec `flow_open` (0..1).
// Tout est fonction du temps (uT) : aucun état, seek avant/arrière identique.
import * as THREE from "three";

// profil du toit (même courbe que air.js), x dans le repère voiture (avant +x)
const sm = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
const mix = (a, b, k) => a + (b - a) * k;
function prof(x) {
  let h = 0.55;
  h = mix(h, 0.95, sm(2.35, 1.3, x)); h = mix(h, 1.42, sm(0.9, -0.1, x));
  h = mix(h, 1.05, sm(-1.1, -1.9, x)); h = mix(h, 0.6, sm(-2.0, -2.4, x));
  return Math.abs(x) <= 2.4 ? h : 0;
}
const halfw = (x) => 0.98 * Math.sqrt(Math.max(0, 1 - Math.pow(Math.abs(x) / 2.45, 6)));

const VS = `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`;
const FS = `uniform vec3 uColor; uniform float uT, uLen, uDash, uOp, uPhase; varying vec2 vUv;
  void main(){
    float s = vUv.x * uLen / uDash - uT + uPhase;
    float f = fract(s);
    float a = smoothstep(0.0, 0.12, f) * (1.0 - smoothstep(0.55, 0.7, f));
    a *= smoothstep(0.0, 0.06, vUv.x) * (1.0 - smoothstep(0.9, 1.0, vUv.x));
    gl_FragColor = vec4(uColor * a * uOp, 1.0);
  }`;

export class Flow {
  constructor(scene, theme) {
    this.group = new THREE.Group(); scene.add(this.group);
    const white = new THREE.Color("#dfeeff"), orange = new THREE.Color(theme.accent || "#FF6B1A");
    this.calm = []; this.open = [];
    const add = (pts, list, color, gain, r, phase) => {
      const curve = new THREE.CatmullRomCurve3(pts.map((p) => new THREE.Vector3(...p)), false, "centripetal");
      const len = curve.getLength();
      const mat = new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: FS, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
        uniforms: { uColor: { value: color.clone().multiplyScalar(gain) }, uT: { value: 0 }, uLen: { value: len }, uDash: { value: 1.6 }, uOp: { value: 0 }, uPhase: { value: phase } } });
      const m = new THREE.Mesh(new THREE.TubeGeometry(curve, Math.ceil(len * 14), r, 6, false), mat);
      m.frustumCulled = false; this.group.add(m); list.push(m);
    };
    // calmes : au-dessus (plans z), et sur les flancs
    let n = 0;
    for (const z of [-0.35, 0.35]) for (const g of [0.12, 0.4]) {
      const pts = [];
      for (let x = 8; x >= -10; x -= 0.25) {
        const base = 0.45 + g * 1.6;
        const top = prof(x) * Math.sqrt(Math.max(0, 1 - (z / 1.05) ** 2)) + g;
        const wake = x < -2.3 ? Math.exp((x + 2.3) / 2.2) : 1;   // se referme derrière
        pts.push([x, Math.max(base, top * wake + base * (1 - wake)), z]);
      }
      add(pts, this.calm, white, 0.55, 0.011, (n++ * 0.37) % 1);
    }
    for (const side of [-1, 1]) for (const y of [0.55]) {
      const pts = [];
      for (let x = 8; x >= -10; x -= 0.25) pts.push([x, y, side * (halfw(x) + 0.18 + (y > 1 ? 0.1 : 0)) + side * (Math.abs(x) > 2.45 ? 0 : 0)]);
      add(pts, this.calm, white, 0.55, 0.011, (n++ * 0.37) % 1);
    }
    // vitre ouverte (côté droit = +z, vitre vers x -0.1, y 1.0-1.25) : entrée, tourbillon, sillage turbulent
    for (let i = 0; i < 6; i++) {
      const y0 = 0.98 + i * 0.05, ph = i * 0.9;
      const pts = [];
      for (let x = 8; x > 0.5; x -= 0.4) pts.push([x, y0, 1.12 + 0.02 * i]);
      pts.push([0.3, y0, 1.0], [0.0, y0 - 0.02, 0.75]);
      for (let k = 0; k <= 26; k++) {   // tourbillon dans l'habitacle
        const a = ph + k * 0.42, r = 0.18 + 0.12 * Math.sin(k * 0.35 + i);
        pts.push([-0.35 + 0.28 * Math.cos(a) - k * 0.012, 0.95 + r * Math.sin(a) * 0.9, 0.2 + 0.28 * Math.sin(a * 0.5 + i)]);
      }
      pts.push([-1.0, 1.15, 0.8], [-1.4, 1.2, 1.15]);
      for (let x = -1.8; x >= -9; x -= 0.3) {   // sillage : volutes qui s'élargissent
        const k = (-1.8 - x) / 7.2, amp = 0.15 + 0.6 * k;
        pts.push([x, 1.0 + amp * Math.sin(x * 2.6 + ph) * 0.8 - 0.25 * k, 1.0 + amp * Math.cos(x * 2.1 + ph)]);
      }
      add(pts, this.open, orange, 2.6, 0.022, i * 0.29);
    }
  }
  // s : { flow: 0..1 (lignes calmes), flow_open: 0..1 (lignes vitre), speed, x }
  set(t, s) {
    this.group.position.x = s.x || 0;
    const T = t * (s.speed ?? 2.2);
    for (const m of this.calm) { m.material.uniforms.uT.value = T; m.material.uniforms.uOp.value = s.flow ?? 0; m.visible = (s.flow ?? 0) > 0.001; }
    for (const m of this.open) { m.material.uniforms.uT.value = T * 1.15; m.material.uniforms.uOp.value = s.flow_open ?? 0; m.visible = (s.flow_open ?? 0) > 0.001; }
  }
}
