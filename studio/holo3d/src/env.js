// Décor : sol réfléchissant, flaque de lumière, lumières (contre-jour orange), soufflerie (anneaux),
// ville en fil de fer, mur hologramme + immeuble 3 étages. Tout en matériaux additifs discrets.
import * as THREE from "three";
import { rng } from "./util.js";
import { RectAreaLightUniformsLib } from "three/examples/jsm/lights/RectAreaLightUniformsLib.js";
import { Reflector } from "three/examples/jsm/objects/Reflector.js";

const additive = (color, opacity) => new THREE.LineBasicMaterial({ color, transparent: true, opacity, blending: THREE.AdditiveBlending, depthWrite: false });

export class Env {
  constructor(scene, theme, opts = {}) {
    this.scene = scene;
    const orange = new THREE.Color(theme.accent || "#FF6B1A"), cyan = new THREE.Color(theme.cool || "#38d6ff");
    this.orange = orange; this.cyan = cyan;

    // sol : cyclorama brillant, s'assombrit au loin (brouillard)
    const floor = new THREE.Mesh(new THREE.CircleGeometry(60, 64), new THREE.MeshPhysicalMaterial({
      color: 0x04060a, roughness: 0.5, metalness: 0.0, clearcoat: 0.3, clearcoatRoughness: 0.35, envMapIntensity: 0.04, specularIntensity: 0.3 }));
    floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor); this.floor = floor;
    // reflet réel de la voiture dans le sol (rendu miroir, additif, atténué et qui s'éteint au loin)
    const refl = new Reflector(new THREE.PlaneGeometry(60, 60), { clipBias: 0.003, textureWidth: opts.w || 540, textureHeight: opts.h || 960, color: 0xffffff });
    refl.rotation.x = -Math.PI / 2; refl.position.y = 0.002;
    const rm = refl.material;
    rm.transparent = true; rm.blending = THREE.AdditiveBlending; rm.depthWrite = false;
    rm.uniforms.uK = { value: opts.reflect ?? 0.32 };
    rm.vertexShader = rm.vertexShader.replace("varying vec4 vUv;", "varying vec4 vUv; varying vec3 vW;")
      .replace("vUv = textureMatrix * vec4( position, 1.0 );", "vUv = textureMatrix * vec4( position, 1.0 ); vW = ( modelMatrix * vec4( position, 1.0 ) ).xyz;");
    rm.fragmentShader = rm.fragmentShader.replace("varying vec4 vUv;", "varying vec4 vUv; varying vec3 vW; uniform float uK;")
      .replace("gl_FragColor = vec4( blendOverlay( base.rgb, color ), 1.0 );", "float fall = 1.0 - smoothstep( 2.0, 11.0, length( vW.xz ) ); gl_FragColor = vec4( base.rgb * uK * fall, 1.0 );");
    scene.add(refl); this.refl = refl;

    // flaque de lumière orange sous la voiture (texture radiale, additive)
    const cv = document.createElement("canvas"); cv.width = cv.height = 256;
    const g = cv.getContext("2d"), grad = g.createRadialGradient(128, 128, 0, 128, 128, 128);
    grad.addColorStop(0, "rgba(255,120,40,0.28)"); grad.addColorStop(0.45, "rgba(255,107,26,0.08)"); grad.addColorStop(1, "rgba(255,107,26,0)");
    g.fillStyle = grad; g.fillRect(0, 0, 256, 256);
    const tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace;
    this.pool = new THREE.Mesh(new THREE.PlaneGeometry(10, 6), new THREE.MeshBasicMaterial({ map: tex, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
    this.pool.rotation.x = -Math.PI / 2; this.pool.position.y = 0.004; scene.add(this.pool);

    // lumières : clé blanche chaude, deux contre-jours orange, remplissage froid faible
    this.key = new THREE.SpotLight(0xfff0dc, 300, 60, 0.7, 0.5, 2); this.key.position.set(6, 9, 7);
    this.key.castShadow = true; this.key.shadow.mapSize.set(2048, 2048); this.key.shadow.bias = -0.0004; this.key.shadow.radius = 3;
    scene.add(this.key, this.key.target);
    this.rim1 = new THREE.SpotLight(opts.rim_color ? new THREE.Color(opts.rim_color).getHex() : orange.getHex(), 260, 60, 0.8, 0.6, 2); this.rim1.position.set(-9, 3.0, -7); scene.add(this.rim1, this.rim1.target);
    this.rim2 = new THREE.SpotLight(0xffb070, 180, 60, 0.8, 0.6, 2); this.rim2.position.set(-7, 4, 8); scene.add(this.rim2, this.rim2.target);
    this.fill = new THREE.HemisphereLight(0x9fb8d8, 0x1a1f28, opts.fill ?? 0.22); scene.add(this.fill);
    RectAreaLightUniformsLib.init();
    this.panelL = new THREE.RectAreaLight(opts.rim_color ? new THREE.Color(opts.rim_color).getHex() : orange.getHex(), 7, 7, 2.2); this.panelL.position.set(-5.5, 2.4, -4.5); this.panelL.lookAt(0, 0.6, 0); scene.add(this.panelL);
    this.panelR = new THREE.RectAreaLight(0xffb070, 4.5, 7, 2.2); this.panelR.position.set(-5.5, 2.8, 4.8); this.panelR.lookAt(0, 0.6, 0); scene.add(this.panelR);
    this.panelTop = new THREE.RectAreaLight(0xfff4e6, 2.5, 3, 8); this.panelTop.position.set(0.5, 5.5, 0); this.panelTop.lookAt(0, 0, 0); scene.add(this.panelTop);

    // soufflerie : anneaux + lignes longitudinales + grille au sol
    this.tunnel = new THREE.Group();
    const ring = new THREE.BufferGeometry().setFromPoints(Array.from({ length: 65 }, (_, i) => { const a = (i / 64) * Math.PI * 2; return new THREE.Vector3(0, 1.1 + 2.7 * Math.sin(a), 2.7 * Math.cos(a)); }));
    const ringMat = additive(orange, 0.35);
    for (let x = -9; x <= 9; x += 1.8) { const l = new THREE.Line(ring, ringMat); l.position.x = x; this.tunnel.add(l); }
    const longs = [];
    for (let k = 0; k < 14; k++) { const a = (k / 14) * Math.PI * 2; longs.push(new THREE.Vector3(-9, 1.1 + 2.7 * Math.sin(a), 2.7 * Math.cos(a)), new THREE.Vector3(9, 1.1 + 2.7 * Math.sin(a), 2.7 * Math.cos(a))); }
    this.tunnel.add(new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(longs), additive(orange, 0.12)));
    const grid = [];
    for (let i = -20; i <= 20; i++) { grid.push(new THREE.Vector3(i, 0.01, -20), new THREE.Vector3(i, 0.01, 20), new THREE.Vector3(-20, 0.01, i), new THREE.Vector3(20, 0.01, i)); }
    this.grid = new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(grid), additive(orange, 0.1));
    scene.add(this.grid); this.tunnel.add(this.grid.clone()); scene.add(this.tunnel);
    this.tunnelMats = [ringMat, ...this.tunnel.children.map((c) => c.material)];

    // ville : immeubles en fil de fer, loin derrière
    this.city = new THREE.Group();
    const r = rng(42), cityMat = additive(orange, 0.45), cityMat2 = additive(0xffffff, 0.14);
    for (let i = 0; i < 46; i++) {
      const w = 3 + r() * 6, h = 4 + r() * 20, d = 3 + r() * 6;
      const geo = new THREE.EdgesGeometry(new THREE.BoxGeometry(w, h, d));
      const m = new THREE.LineSegments(geo, i % 3 ? cityMat2 : cityMat);
      const side = r() < 0.5 ? -1 : 1;
      m.position.set(-36 + r() * 72, h / 2, side * (6.5 + r() * 12));
      this.city.add(m);
      // fenêtres : points
      const pts = []; for (let f = 1; f < h / 2.8; f++) for (let c = 0; c < w / 1.6; c++) if (r() < 0.6) pts.push(new THREE.Vector3(-w / 2 + 0.8 + c * 1.6, -h / 2 + f * 2.8, (side < 0 ? d / 2 : -d / 2)));
      const pm = new THREE.Points(new THREE.BufferGeometry().setFromPoints(pts), new THREE.PointsMaterial({ color: 0xffc080, size: 0.14, transparent: true, opacity: 0.6, blending: THREE.AdditiveBlending, depthWrite: false }));
      pm.position.copy(m.position); this.city.add(pm);
    }
    scene.add(this.city);
    this.cityMats = [cityMat, cityMat2, ...this.city.children.filter((c) => c.isPoints).map((c) => c.material)];

    // mur hologramme (devant, à x = +wallX) + immeuble de 3 étages à côté
    this.wall = new THREE.Group();
    const wallMat = additive(opts.wall_color ? new THREE.Color(opts.wall_color) : orange, 0.5), bldMat = additive(opts.building_color ? new THREE.Color(opts.building_color) : cyan, opts.building_color ? 0.9 : 0.45);
    const wpts = [];
    for (let i = 0; i <= 12; i++) { wpts.push(new THREE.Vector3(0, 0, -3 + i * 0.5), new THREE.Vector3(0, 3.2, -3 + i * 0.5)); }
    for (let j = 0; j <= 8; j++) { wpts.push(new THREE.Vector3(0, j * 0.4, -3), new THREE.Vector3(0, j * 0.4, 3)); }
    this.wall.add(new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(wpts), wallMat));
    const bld = new THREE.Group();
    for (let f = 0; f < 3; f++) { const e = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(4, 3, 4)), bldMat); e.position.set(0, 1.5 + f * 3, 0); bld.add(e); }
    bld.position.set(1.0, 0, -5.0); this.wall.add(bld);
    // mur plein (ép. 7) : bloc de béton mat devant la grille, face avant à x = 5,8 (la voiture s'y arrête à x ≈ 3,5)
    if (opts.wall_solid) {
      const blk = new THREE.Mesh(new THREE.BoxGeometry(0.4, 1.6, 4.4), new THREE.MeshStandardMaterial({ color: 0x9aa3ad, roughness: 0.85, metalness: 0.0 }));
      blk.position.set(0, 0.8, 0); blk.castShadow = blk.receiveShadow = true; this.wall.add(blk); this.wallBlock = blk;
    }
    this.wall.position.x = 6; scene.add(this.wall);
    this.wallMats = [wallMat, bldMat];
    // plateforme hologramme sous la voiture : deux cercles gradués, rotation lente
    this.platform = new THREE.Group();
    this.platMat = additive(orange, 0.5);
    const circ = (r, n) => new THREE.Line(new THREE.BufferGeometry().setFromPoints(Array.from({ length: n + 1 }, (_, i) => { const a = (i / n) * Math.PI * 2; return new THREE.Vector3(r * Math.cos(a), 0.012, r * Math.sin(a)); })), this.platMat);
    this.platform.add(circ(3.3, 128), circ(3.75, 128));
    const ticks = []; for (let i = 0; i < 72; i++) { const a = (i / 72) * Math.PI * 2, r0 = i % 6 ? 3.38 : 3.3, r1 = i % 6 ? 3.5 : 3.7; ticks.push(new THREE.Vector3(r0 * Math.cos(a), 0.012, r0 * Math.sin(a)), new THREE.Vector3(r1 * Math.cos(a), 0.012, r1 * Math.sin(a))); }
    this.platform.add(new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(ticks), this.platMat));
    scene.add(this.platform);
    this.set({ tunnel: 0, city: 0, wall: 0, pool: 1 });
  }
  set(s) {
    const vis = (grp, mats, k, base) => { grp.visible = k > 0.001; mats.forEach((m) => { m.opacity = base(m) * k; }); };
    const baseOf = (m) => (m.userData.base ??= m.opacity);
    for (const m of [...this.tunnelMats, ...this.cityMats, ...this.wallMats, this.grid.material]) baseOf(m);
    vis(this.tunnel, this.tunnelMats, s.tunnel ?? 0, baseOf);
    vis(this.city, this.cityMats, s.city ?? 0, baseOf);
    vis(this.wall, this.wallMats, s.wall ?? 0, baseOf);
    this.grid.visible = (s.grid ?? 0.6) > 0.001; this.grid.material.opacity = baseOf(this.grid.material) * (s.grid ?? 0.6);
    this.pool.material.opacity = s.pool ?? 1;
    const L = s.lights_k ?? 1;
    this.key.intensity = 300 * L; this.refl.material.uniforms.uK.value = (s.reflect ?? 0.32); this.rim1.intensity = 260 * (s.rim ?? 1); this.rim2.intensity = 180 * (s.rim ?? 1); this.panelL.intensity = 7 * (s.rim ?? 1); this.panelR.intensity = 4.5 * (s.rim ?? 1); this.platform.rotation.y = (s.t || 0) * 0.08; this.platform.visible = (s.platform ?? 1) > 0.001; this.platMat.opacity = 0.5 * (s.platform ?? 1);
  }
}
