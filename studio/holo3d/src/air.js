// Air : filets de fumée de soufflerie (lignes additives calculées sur le GPU à partir du temps),
// remous dans l'habitacle (points), air froid de la clim (points cyan), chaleur du moteur (points).
// Tout est fonction de uT (temps « particules », déjà remappé pour les ralentis) : aucun état.
import * as THREE from "three";
import { hash } from "./util.js";

// profil du toit (m) selon x dans le repère voiture (avant +x), demi-largeur selon x
const PROFILE_GLSL = `
  float prof(float x){
    // pare-chocs 0.55 → capot 0.95 → pare-brise → toit 1.42 → lunette → coffre 1.05 → 0.6
    float h = 0.55;
    h = mix(h, 0.95, smoothstep(2.35, 1.3, x));
    h = mix(h, 1.42, smoothstep(0.9, -0.1, x));
    h = mix(h, 1.05, smoothstep(-1.1, -1.9, x));
    h = mix(h, 0.6, smoothstep(-2.0, -2.4, x));
    return h * step(abs(x), 2.4);
  }
  float halfw(float x){ return 0.98 * sqrt(max(0.0, 1.0 - pow(abs(x) / 2.45, 6.0))); }
`;

export class Air {
  constructor(scene, theme) {
    const orange = new THREE.Color(theme.accent || "#FF6B1A"), cyan = new THREE.Color(theme.cool || "#38d6ff");
    // ---- filets
    const N = 650, K = 14, span = 16;
    const seed = new Float32Array(N * K * 4), s = new Float32Array(N * K), kk = new Float32Array(N * K * 2), idx = [];
    for (let i = 0; i < N; i++) {
      const h0 = hash(i * 4 + 1), h1 = hash(i * 4 + 2), h2 = hash(i * 4 + 3), h3 = hash(i * 4 + 4);
      const z0 = (h0 - 0.5) * 6.4, y0 = 0.04 + Math.pow(h1, 1.6) * 2.6, phase = h2, len = 0.5 + h3 * 1.3;
      const swirl = Math.abs(z0) > 0.75 && Math.abs(z0) < 1.35 && y0 > 0.8 && y0 < 1.45 ? 1 : 0;
      for (let k = 0; k < K; k++) {
        const v = i * K + k;
        seed.set([z0, y0, phase, len], v * 4); s[v] = k / (K - 1); kk.set([0.75 + hash(i * 7 + 9) * 0.6, swirl], v * 2);
        if (k < K - 1) idx.push(v, v + 1);
      }
    }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.BufferAttribute(new Float32Array(N * K * 3), 3));
    geo.setAttribute("aSeed", new THREE.BufferAttribute(seed, 4));
    geo.setAttribute("aS", new THREE.BufferAttribute(s, 1));
    geo.setAttribute("aK", new THREE.BufferAttribute(kk, 2));
    geo.setIndex(idx);
    geo.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 30);
    this.streakMat = new THREE.ShaderMaterial({
      uniforms: { uT: { value: 0 }, uAir: { value: 0 }, uSpeed: { value: 11 }, uSwirl: { value: 0 }, uSpan: { value: span },
        uXWin: { value: 0.3 }, uColor: { value: orange }, uWhite: { value: 0.35 }, uCar: { value: 0 } },
      vertexShader: `
        attribute vec4 aSeed; attribute float aS; attribute vec2 aK;
        uniform float uT, uAir, uSpeed, uSwirl, uSpan, uXWin, uCar; varying float vA;
        ${PROFILE_GLSL}
        void main(){
          float speed = uSpeed * aK.x;
          float head = uSpan * 0.5 - mod(uT * speed + aSeed.z * uSpan, uSpan);
          float x = head + aS * aSeed.w;
          float z = aSeed.x, y = aSeed.y;
          float hw = halfw(x);
          float lat = 1.0 - smoothstep(hw - 0.25, hw + 0.2, abs(z));
          float lift = max(0.0, prof(x) + 0.14 - y) * lat;
          y += lift;
          // près des flancs : l'air contourne la caisse
          float push = max(0.0, hw + 0.12 - abs(z)) * (1.0 - smoothstep(0.0, 0.9, y - 0.0)) * step(0.001, hw);
          z += sign(z) * push * (1.0 - lat * 0.3);
          // remous : les filets à hauteur de vitre entrent dans l'habitacle une fois la vitre passée
          if (aK.y > 0.5 && uSwirl > 0.001) {
            float u = clamp((uXWin - x) / 1.3, 0.0, 1.0) * uSwirl;
            z = mix(z, sign(z) * (0.45 + 0.25 * sin(u * 9.0 + aSeed.z * 6.28)), u);
            y = mix(y, 0.95 + 0.3 * sin(u * 7.0 + aSeed.z * 6.28), u);
          }
          vA = sin(3.14159 * aS) * uAir * (0.35 + 0.6 * aK.x);
          gl_Position = projectionMatrix * modelViewMatrix * vec4(x - uCar * 0.0, y, z, 1.0);
        }`,
      fragmentShader: `uniform vec3 uColor; uniform float uWhite; varying float vA;
        void main(){ vec3 c = mix(uColor, vec3(1.0), uWhite); gl_FragColor = vec4(c * vA * 1.9, vA * 0.85); }`,
      transparent: true, blending: THREE.AdditiveBlending, depthWrite: false,
    });
    this.streaks = new THREE.LineSegments(geo, this.streakMat);
    this.streaks.frustumCulled = false;
    scene.add(this.streaks);

    // ---- points génériques (remous, froid, chaleur) : même shader, modes différents
    const mk = (n, color, size, mode) => {
      const pos = new Float32Array(n * 3), sd = new Float32Array(n * 4);
      for (let i = 0; i < n; i++) sd.set([hash(i * 3 + 11 + mode * 100), hash(i * 3 + 12 + mode * 100), hash(i * 3 + 13 + mode * 100), hash(i * 5 + 1 + mode * 100)], i * 4);
      const g = new THREE.BufferGeometry();
      g.setAttribute("position", new THREE.BufferAttribute(pos, 3)); g.setAttribute("aSeed", new THREE.BufferAttribute(sd, 4));
      g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 30);
      const m = new THREE.ShaderMaterial({
        uniforms: { uT: { value: 0 }, uK: { value: 0 }, uColor: { value: color }, uSize: { value: size }, uMode: { value: mode }, uCar: { value: 0 } },
        vertexShader: `attribute vec4 aSeed; uniform float uT, uK, uSize, uMode, uCar; varying float vA;
          void main(){
            vec3 p; float a = 1.0;
            if (uMode < 0.5) { // remous habitacle : spirale autour de l'axe longitudinal
              float ang = uT * (2.5 + aSeed.w * 2.0) + aSeed.x * 6.28; float r = 0.18 + aSeed.y * 0.42;
              p = vec3(-1.2 + aSeed.z * 1.9, 1.0 + r * 0.55 * sin(ang), r * cos(ang));
              a = 0.5 + 0.5 * aSeed.w;
            } else if (uMode < 1.5) { // air froid : sort du tableau de bord, recule, retombe
              float life = 2.2; float u = mod(uT * 0.8 + aSeed.x * life, life) / life;
              p = vec3(0.55 - u * 2.0, 1.05 + 0.1 * sin(aSeed.y * 6.28) - u * u * 0.45, (aSeed.z - 0.5) * 0.9 + sin(u * 5.0 + aSeed.w * 6.28) * 0.08);
              a = sin(3.14159 * u);
            } else if (uMode > 2.5) { // fumée du pot (ép. 9) : sort à l'arrière, recule, monte et s'élargit
              float life = 2.6; float u = mod(uT * 0.75 + aSeed.x * life, life) / life;
              p = vec3(-2.3 - u * 1.6 - aSeed.y * 0.25, 0.32 + u * 0.35 + u * u * 1.1, 0.42 + (aSeed.z - 0.5) * (0.12 + u * 0.9));
              a = (1.0 - u) * min(1.0, u * 8.0) * 0.6;
            } else { // chaleur moteur : monte du capot, ondule
              float life = 1.6; float u = mod(uT * 0.9 + aSeed.x * life, life) / life;
              p = vec3(1.0 + aSeed.y * 1.1 + 0.08 * sin(u * 9.0 + aSeed.w * 6.28), 0.55 + u * 1.3, (aSeed.z - 0.5) * 1.3);
              a = sin(3.14159 * u) * 0.9;
            }
            vA = a * uK;
            vec4 mv = modelViewMatrix * vec4(p, 1.0);
            gl_PointSize = uSize * (1.0 + 0.6 * aSeed.w) * (26.0 / max(1.0, -mv.z));
            gl_Position = projectionMatrix * mv;
          }`,
        fragmentShader: `uniform vec3 uColor; varying float vA;
          void main(){ vec2 d = gl_PointCoord - 0.5; float r = dot(d, d) * 4.0; if (r > 1.0) discard;
            float f = (1.0 - r) * (1.0 - r); gl_FragColor = vec4(uColor * f * vA * 1.5, f * vA); }`,
        transparent: true, blending: THREE.AdditiveBlending, depthWrite: false,
      });
      const pts = new THREE.Points(g, m); pts.frustumCulled = false; scene.add(pts); return pts;
    };
    this.swirl = mk(420, orange, 4.0, 0);
    this.cold = mk(360, cyan, 4.5, 1);
    this.heat = mk(520, new THREE.Color("#ff7a2a"), 4.2, 2);
    this.exhaust = mk(360, new THREE.Color("#e8eef6"), 11.0, 3);
    this.white = new THREE.Color("#e8eef6"); this.hot = new THREE.Color("#ff7a2a");
  }
  // tp : temps particules ; s : { air, air_speed, swirl, cold, heat, car_x }
  set(tp, s) {
    const u = this.streakMat.uniforms;
    u.uT.value = tp; u.uAir.value = s.air ?? 0; u.uSpeed.value = s.air_speed ?? 11; u.uSwirl.value = s.swirl ?? 0;
    this.streaks.visible = (s.air ?? 0) > 0.001;
    this.streaks.position.x = s.car_x || 0;
    for (const [pts, k] of [[this.swirl, s.swirl], [this.cold, s.cold], [this.heat, s.heat]]) {
      pts.material.uniforms.uT.value = tp; pts.material.uniforms.uK.value = k ?? 0; pts.visible = (k ?? 0) > 0.001;
      pts.position.x = s.car_x || 0;
    }
    // fumée du pot : blanche (matin froid), orange quand elle porte l'essence perdue (exhaust_hot 0..1)
    const ex = this.exhaust.material.uniforms; ex.uT.value = tp; ex.uK.value = s.exhaust ?? 0; this.exhaust.visible = (s.exhaust ?? 0) > 0.001;
    ex.uColor.value.copy(this.white).lerp(this.hot, s.exhaust_hot ?? 0); this.exhaust.position.x = s.car_x || 0;
  }
}
