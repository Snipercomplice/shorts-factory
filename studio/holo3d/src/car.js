// La voiture : vrai modèle glTF (Khronos CarConcept, CC-BY 4.0 Eric Chadwick / DGG), jamais de primitives.
// Normalisé : centrée, avant vers +x, sol y=0, longueur 4,6 m. Trois rendus : « solid » (PBR), « xray »
// (caisse fantôme + arêtes orange, pièce clé pleine et lumineuse), balayage hologramme (plan de coupe).
import * as THREE from "three";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import { clamp, ease } from "./util.js";

export async function loadCar(url, theme, opts = {}) {
  const gltf = await new GLTFLoader().loadAsync(url);
  const root = gltf.scene;
  // variante de peinture (KHR_materials_variants, choisie à la main : GLTFLoader ne le fait pas)
  const variants = gltf.parser.json.extensions?.KHR_materials_variants?.variants?.map((v) => v.name) || [];
  const vi = variants.indexOf(opts.variant || "Torched Graphite");
  if (vi >= 0) {
    const jobs = [];
    root.traverse((o) => {
      const ext = o.userData?.gltfExtensions?.KHR_materials_variants;
      if (!o.isMesh || !ext) return;
      const map = ext.mappings.find((m) => m.variants.includes(vi));
      if (map) jobs.push(gltf.parser.getDependency("material", map.material).then((m) => { o.material = m; }));
    });
    await Promise.all(jobs);
  }
  // normalisation : longueur sur x, avant (phares) vers +x, sol à 0, centre en 0
  const box = new THREE.Box3().setFromObject(root), size = box.getSize(new THREE.Vector3());
  const group = new THREE.Group();
  group.add(root);
  if (size.z > size.x) root.rotation.y = Math.PI / 2;
  group.updateMatrixWorld(true);
  const head = root.getObjectByName("BodyHeadlights");
  if (head) {
    const hb = new THREE.Box3().setFromObject(head).getCenter(new THREE.Vector3());
    const cb = new THREE.Box3().setFromObject(root).getCenter(new THREE.Vector3());
    if (hb.x < cb.x) root.rotation.y += Math.PI;
    group.updateMatrixWorld(true);
  }
  const b2 = new THREE.Box3().setFromObject(root), s2 = b2.getSize(new THREE.Vector3());
  const k = (opts.length || 4.6) / s2.x;
  root.scale.setScalar(k);
  group.updateMatrixWorld(true);
  const b3 = new THREE.Box3().setFromObject(root), c3 = b3.getCenter(new THREE.Vector3());
  root.position.set(-c3.x, -b3.min.y, -c3.z);
  group.updateMatrixWorld(true);

  const orange = new THREE.Color(theme.accent || "#FF6B1A");
  const car = { group, root, parts: {}, mats: new Set(), solidMeshes: [], scanPlane: new THREE.Plane(new THREE.Vector3(0, -1, 0), 100),
    scanPlaneInv: new THREE.Plane(new THREE.Vector3(0, 1, 0), 100), windowMeshes: [], wheels: [] };

  // plaque et emblème portent les logos Khronos / 3D Commerce (marques déposées) : retirés
  for (const n of ["License Plate", "InteriorSteeringEmblem"]) { const o = root.getObjectByName(n); if (o) o.removeFromParent(); }
  root.traverse((o) => {
    if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; car.solidMeshes.push(o); car.mats.add(o.material); }
  });
  // phares / feux : matériaux émissifs pilotables
  const byName = (n) => [...car.mats].filter((m) => m.name === n);
  car.lightMats = { head: byName("Headlight"), tail: byName("Brakelight"), signal: byName("Signallight") };
  for (const m of [...car.lightMats.head, ...car.lightMats.tail, ...car.lightMats.signal]) { m.userData.emis0 = m.emissiveIntensity ?? 1; m.toneMapped = true; }

  // vitres de portes : matériau cloné (plan de coupe à la ceinture de caisse) pour qu'elles « descendent dans la porte »
  for (const name of ["BodyDoorRWindow", "BodyDoorLWindow"]) {
    const w = root.getObjectByName(name);
    if (!w) continue;
    const wb = new THREE.Box3().setFromObject(w);
    w.material = w.material.clone(); car.mats.add(w.material);
    w.userData.belt = wb.min.y + 0.01; w.userData.y0 = w.position.y; w.userData.h = wb.max.y - wb.min.y;
    w.userData.beltPlane = new THREE.Plane(new THREE.Vector3(0, 1, 0), -w.userData.belt);
    w.material.clippingPlanes = [w.userData.beltPlane, car.scanPlane];
    car.windowMeshes.push(w);
  }
  // coupe longitudinale (ép. 7) : retire tout ce qui dépasse z = cut_z côté caméra, pour voir les places arrière
  car.cutPlane = new THREE.Plane(new THREE.Vector3(0, 0, -1), 1000);
  const wheelMats = new Set(); for (const n of ["WheelFrontL", "WheelFrontR", "WheelRearL", "WheelRearR"]) root.getObjectByName(n)?.traverse((o) => { if (o.isMesh) wheelMats.add(o.material); });
  for (const m of car.mats) {
    if (!m.clippingPlanes) m.clippingPlanes = [car.scanPlane];
    if (!wheelMats.has(m)) m.clippingPlanes = [...m.clippingPlanes, car.cutPlane];
    if (m.transmission > 0) { m.transmission = 0; m.transparent = true; m.opacity = 0.35; m.roughness = Math.min(m.roughness, 0.15); m.depthWrite = false; }
  }
  // lumière d'habitacle (s'allume quand une vitre descend ou que la clim souffle)
  car.cabinLight = new THREE.PointLight(orange.getHex(), 0, 3.5, 2); car.cabinLight.position.set(-0.2, 1.0, 0); group.add(car.cabinLight);
  // roues : nœuds parents (axe de rotation = l'axe local le plus court)
  for (const name of ["WheelFrontL", "WheelFrontR", "WheelRearL", "WheelRearR"]) { const w = root.getObjectByName(name); if (w) { car.wheels.push(w); w.traverse((o) => { if (o.isMesh) o.userData.wheel = true; }); } }
  if (car.wheels.length) {
    // axe de rotation = la plus petite dimension de la roue DANS SON PROPRE REPÈRE (les roues avant du modèle sont
    // braquées : leur essieu n'est pas parallèle à celui de la voiture). On tourne en partant de l'orientation
    // d'origine q0 : q = q0 · R(axe local, angle). Avant le 29/10 : rotation autour d'un axe faux → roue qui battait.
    root.updateMatrixWorld(true);
    let sz = null;
    for (const w of car.wheels) {
      const inv = w.matrixWorld.clone().invert(), bb = new THREE.Box3();
      w.traverse((o) => { if (o.isMesh) { o.geometry.computeBoundingBox(); bb.union(o.geometry.boundingBox.clone().applyMatrix4(o.matrixWorld).applyMatrix4(inv)); } });
      const z = bb.getSize(new THREE.Vector3());
      w.userData.axle = z.x <= z.y && z.x <= z.z ? new THREE.Vector3(1, 0, 0) : z.y <= z.z ? new THREE.Vector3(0, 1, 0) : new THREE.Vector3(0, 0, 1);
      w.userData.q0 = w.quaternion.clone();
      if (!sz) sz = new THREE.Box3().setFromObject(w).getSize(new THREE.Vector3());
    }
    car.wheelAxis = "local";
    car.wheelR = Math.max(sz.x, sz.y, sz.z) / 2;
    console.log("[holo3d] essieux " + car.wheels.map((w) => w.name + ":" + w.userData.axle.toArray().join("")).join(" "));
  }
  // pièces nommées (ancres pour les étiquettes HUD + pièce mise en avant en rayons X)
  const part = (key, names) => { const objs = names.map((n) => root.getObjectByName(n)).filter(Boolean); if (objs.length) car.parts[key] = objs; };
  part("engine", ["Engine"]); part("window_r", ["BodyDoorRWindow"]); part("window_l", ["BodyDoorLWindow"]);
  part("seats", ["InteriorSeatsColor1", "InteriorSeatsColor2"]); part("dash", ["InteriorDashMid", "InteriorDashSides"]);
  part("wheels", ["WheelFrontL", "WheelFrontR", "WheelRearL", "WheelRearR"]); part("hood", ["BodyHood"]); part("rear", ["BodyTaillights"]); part("roof", ["BodyRoofPanel", "BodyWindshield", "BodyRearwindow", "BodyWindowsRearSides"]); part("hood_all", ["BodyHood", "BodyHoodInterior01", "BodyHoodInterior02", "BodyHoodTopgrill", "BodyHoodUnder"]);
  part("cage", ["InteriorCage", "InteriorRearHatch", "InteriorPillar", "BodyPillars"]);
  // portière droite (côté caméra des cadrages side/door) : à ôter pour voir les places de profil (coupe)
  part("door_r", ["BodyDoorRColor1", "BodyDoorRColor2", "BodyDoorRHandle01", "BodyDoorRHandle02", "BodyDoorRMirror", "BodyDoorRMirrorColor1", "BodyDoorRMirrorColor2", "BodyDoorRWindow", "BodyDoorRWindowGasket", "InteriorDoorR01", "InteriorDoorR02", "InteriorDoorR03", "InteriorDoorR04", "InteriorDoorR05", "InteriorDoorR06", "BodyWindowsRearSides"]);   // arceaux + vitre de hayon : à ôter avec le toit pour voir les places arrière
  part("steering", ["InteriorSteeringWheel01", "InteriorSteeringWheel02", "InteriorSteeringWheel03", "InteriorSteeringWheel04"]);

  // compresseur de clim : pièce mécanique simple, procédurale (poulie + courroie), posée devant le moteur
  const ac = new THREE.Group();
  const acMat = new THREE.MeshStandardMaterial({ color: 0x8d949e, metalness: 0.9, roughness: 0.35 });
  const pulley = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.11, 0.06, 32), acMat); pulley.rotation.z = Math.PI / 2;
  const body = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.1, 0.22, 24), acMat); body.rotation.z = Math.PI / 2; body.position.x = -0.14;
  const belt = new THREE.Mesh(new THREE.TorusGeometry(0.115, 0.012, 8, 48), new THREE.MeshStandardMaterial({ color: 0x222222, roughness: 0.9 })); belt.rotation.y = Math.PI / 2;
  ac.add(pulley, body, belt);
  car.acGroup = ac; car.acPulley = pulley;
  group.add(ac);
  ac.visible = false;
  const eng = car.parts.engine?.[0];
  if (eng) { const eb = new THREE.Box3().setFromObject(eng); ac.position.set(eb.max.x + 0.02, (eb.min.y + eb.max.y) / 2 + 0.05, eb.min.z + 0.25); }
  else ac.position.set(1.7, 0.7, 0.3);
  // courroie moteur → compresseur (v3) : poulie de vilebrequin + boucle orange à tirets qui défilent
  {
    const cz = eng ? new THREE.Box3().setFromObject(eng).getCenter(new THREE.Vector3()).z : 0;
    const dz = cz - ac.position.z, dy = -0.2, rA = 0.125, rB = 0.16;
    const crank = new THREE.Mesh(new THREE.CylinderGeometry(rB - 0.01, rB - 0.01, 0.06, 32), acMat); crank.rotation.z = Math.PI / 2; crank.position.set(0, dy, dz); ac.add(crank);
    const pts = [];
    const ang = Math.atan2(dy, dz), n = 18;
    for (let k = 0; k <= n; k++) { const a = ang + Math.PI / 2 + (k / n) * Math.PI; pts.push(new THREE.Vector3(0.0, rA * Math.sin(a), rA * Math.cos(a))); }
    for (let k = 0; k <= n; k++) { const a = ang - Math.PI / 2 + (k / n) * Math.PI; pts.push(new THREE.Vector3(0.0, dy + rB * Math.sin(a), dz + rB * Math.cos(a))); }
    const curve = new THREE.CatmullRomCurve3(pts, true);
    const len = curve.getLength();
    const beltMat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false,
      uniforms: { uT: { value: 0 }, uLen: { value: len }, uC: { value: new THREE.Color(theme.accent || "#FF6B1A").multiplyScalar(2.2) }, uOn: { value: 0 } },
      vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
      fragmentShader: `uniform float uT, uLen, uOn; uniform vec3 uC; varying vec2 vUv;
        void main(){ float f = fract(vUv.x * uLen / 0.08 - uT); vec3 c = mix(vec3(0.12), uC, uOn * (0.55 + 0.45 * step(0.5, f))); gl_FragColor = vec4(c, 1.0); }` });
    const beltMesh = new THREE.Mesh(new THREE.TubeGeometry(curve, 120, 0.014, 6, true), beltMat);
    ac.add(beltMesh); car.beltMat = beltMat; belt.visible = false;
  }
  car.parts.ac = [ac];

  // ---- rayons X : copie fantôme (arêtes + voile) de chaque maillage
  const xray = new THREE.Group();
  // coque hologramme : Fresnel (les bords brillent, les faces de face restent transparentes), fines lignes
  // horizontales dans la hauteur, additif, deux faces (on voit la surface proche et la surface lointaine)
  const ghostMat = new THREE.ShaderMaterial({
    uniforms: { uColor: { value: new THREE.Color(orange) }, uMix: { value: 1 }, uT: { value: 0 } },
    vertexShader: `#include <clipping_planes_pars_vertex>
      varying vec3 vN; varying vec3 vV; varying vec3 vW;
      void main(){
        #include <begin_vertex>
        #include <project_vertex>
        #include <clipping_planes_vertex>
        vN = normalize(normalMatrix * normal); vV = normalize(-mvPosition.xyz); vW = (modelMatrix * vec4(position, 1.0)).xyz;
      }`,
    fragmentShader: `#include <clipping_planes_pars_fragment>
      uniform vec3 uColor; uniform float uMix, uT; varying vec3 vN; varying vec3 vV; varying vec3 vW;
      void main(){
        #include <clipping_planes_fragment>
        float f = pow(1.0 - abs(dot(normalize(vN), normalize(vV))), 2.4);
        float lines = 0.78 + 0.22 * sin(vW.y * 90.0 + uT * 2.0);
        float a = (0.018 + 0.5 * f) * lines * uMix;
        gl_FragColor = vec4(uColor * 1.3 * a, 1.0);
      }`,
    transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.FrontSide, clipping: true, clippingPlanes: [car.scanPlaneInv] });
  const edgeMat = new THREE.LineBasicMaterial({ color: new THREE.Color(orange).multiplyScalar(1.4), transparent: true, opacity: 0.3, blending: THREE.AdditiveBlending, depthWrite: false, clippingPlanes: [car.scanPlaneInv] });
  car.ghostMat = ghostMat; car.edgeMat = edgeMat;
  const focusMat = new THREE.MeshStandardMaterial({ color: 0x3a2a20, emissive: orange, emissiveIntensity: 2.2, roughness: 0.5, metalness: 0.3, clippingPlanes: [car.scanPlaneInv] });
  car.focusMat = focusMat;
  car.xrayParts = [];
  const skip = /Glass|Window|Windshield|Mirror|Gasket|Wipers/;
  // arêtes : seulement les grands panneaux et les sièges / tableau de bord (sinon soupe de fils) ; les roues restent pleines
  const EDGE_OK = /^BodyDoor[LR]Color|^BodyHood$|^BodyRoofPanel|^BodyPanelsColor2|^BodyRearPanelsColor1|^BodyPillars|^Axles|InteriorSeatsColor|InteriorDashMid|InteriorSteeringWheel0/;
  root.updateMatrixWorld(true);
  // pas de coque pour les garnitures intérieures ni le dessous (accumulation = blob orange)
  const NO_GHOST = /InteriorDoor|InteriorFloor|InteriorMid|InteriorRearPanels|InteriorPedal|InteriorSteering(?!Wheel)|InteriorRearHatch|BodyHoodInterior|BodyHoodUnder|BodyUnderside|Gasket|Wipers|Handle|Mirror|Topgrill/;
  for (const m of car.solidMeshes) {
    if (m.userData.wheel || NO_GHOST.test(m.name)) continue;
    const ghost = new THREE.Mesh(m.geometry, ghostMat);
    ghost.matrixAutoUpdate = false; ghost.matrix.copy(m.matrixWorld); ghost.userData.src = m;
    xray.add(ghost);
    if (!skip.test(m.name) && EDGE_OK.test(m.name) && m.geometry.attributes.position.count < 60000) {
      const e = new THREE.LineSegments(new THREE.EdgesGeometry(m.geometry, 40), edgeMat);
      e.matrixAutoUpdate = false; e.matrix.copy(m.matrixWorld); e.userData.src = m;
      xray.add(e);
    }
    car.xrayParts.push(ghost);
  }
  car.xray = xray; xray.visible = false;
  // la pièce mise en avant (ex. moteur) est rendue pleine et lumineuse dans la vue rayons X
  car.focusMeshes = [];
  for (const [key, objs] of Object.entries(car.parts)) for (const o of objs) o.traverse((mm) => { if (mm.isMesh) { const f = new THREE.Mesh(mm.geometry, focusMat); f.matrixAutoUpdate = false; f.userData.key = key; f.userData.src = mm; f.visible = false; xray.add(f); car.focusMeshes.push(f); } });

  // ligne de balayage hologramme (barre lumineuse horizontale)
  const scanBar = new THREE.Mesh(new THREE.BoxGeometry(5.0, 0.01, 2.3), new THREE.MeshBasicMaterial({ color: 0xffd0a0, transparent: true, opacity: 0.55, blending: THREE.AdditiveBlending, depthWrite: false }));
  const scanHaze = new THREE.Mesh(new THREE.BoxGeometry(5.0, 0.08, 2.3), new THREE.MeshBasicMaterial({ color: orange, transparent: true, opacity: 0.07, blending: THREE.AdditiveBlending, depthWrite: false }));
  car.scan = new THREE.Group(); car.scan.add(scanBar, scanHaze); car.scan.visible = false;
  car.height = b3.max.y - b3.min.y;
  const info = {}; for (const [k, o] of Object.entries(car.parts)) { const c = new THREE.Box3().setFromObject(o[0]).getCenter(new THREE.Vector3()); info[k] = [c.x, c.y, c.z].map((v) => +v.toFixed(2)); }
  console.log("[holo3d] voiture " + car.length + " m, hauteur " + car.height.toFixed(2) + ", axe roues " + car.wheelAxis + ", pièces " + JSON.stringify(info));
  car.length = opts.length || 4.6;
  return car;
}

// état par image : { look: 'solid'|'xray', focus: [keys], window: 0..1, lights: 0..1, scan: {y, from},
//   wheel_angle, x (déplacement), ac: 0..1, pulley_angle, xray_mix }
const _qw = new THREE.Quaternion();
export function setCar(car, s) {
  const look = s.look || "solid";
  const scanning = s.scan != null;
  // plans de coupe : balayage (sinon, plans « loin » = rien de coupé)
  if (scanning) {
    const y = s.scan.y;
    if (s.scan.from === "xray") { car.scanPlane.set(new THREE.Vector3(0, 1, 0), -y); car.scanPlaneInv.set(new THREE.Vector3(0, -1, 0), y); }
    else { car.scanPlane.set(new THREE.Vector3(0, -1, 0), y); car.scanPlaneInv.set(new THREE.Vector3(0, 1, 0), -y); }
    car.scan.position.y = y; car.scan.visible = y > 0.005 && y < car.height - 0.005;
  } else {
    car.scanPlane.set(new THREE.Vector3(0, -1, 0), 1000); car.scanPlaneInv.set(new THREE.Vector3(0, -1, 0), 1000); car.scan.visible = false;
  }
  const showSolid = look === "solid" || scanning;
  const showXray = look === "xray" || scanning;
  for (const m of car.solidMeshes) m.visible = showSolid || !!m.userData.wheel;
  car.xray.visible = showXray;
  // pièces masquées (ex. capot ôté pour montrer la clim) : hide = ["hood", …] (clés de car.parts)
  const hidden = new Set(s.hide || []);
  for (const k of hidden) for (const ob of car.parts[k] || []) ob.traverse((m) => { if (m.isMesh) m.visible = false; });
  // en rayons X pur, le fantôme garde un voile et des arêtes ; la pièce clé est pleine
  const focus = new Set(s.focus || []);
  for (const f of car.focusMeshes) { f.visible = showXray && focus.has(f.userData.key); f.matrix.copy(f.userData.src.matrixWorld); }
  car.focusMat.emissiveIntensity = 1.0 + 0.8 * (s.pulse ?? 0);
  car.ghostMat.uniforms.uMix.value = s.xray_mix ?? 1; car.ghostMat.uniforms.uT.value = s.t ?? 0; car.edgeMat.opacity = 0.3 * (s.xray_mix ?? 1);
  // vitres : descendent dans la porte
  const w = clamp(s.window ?? 0);
  for (const m of car.windowMeshes) { m.position.y = m.userData.y0 - w * (m.userData.h + 0.02) / m.parent.getWorldScale(new THREE.Vector3()).y; }
  car.cabinLight.intensity = 16 * (s.cabin ?? 0);
  // phares, feux (émissifs modérés : le bloom fait le reste, sans boule blanche)
  const L = s.lights ?? 0;
  for (const m of car.lightMats.head) m.emissiveIntensity = m.userData.emis0 * (0.2 + 3.2 * L);
  for (const m of car.lightMats.tail) { m.emissive.set(0xff2a10); m.emissiveIntensity = 0.3 + 5 * L; }
  // roues
  for (const wh of car.wheels) wh.quaternion.copy(wh.userData.q0).multiply(_qw.setFromAxisAngle(wh.userData.axle, s.wheel_angle ?? 0));
  // clim
  car.acGroup.visible = (s.ac ?? 0) > 0.001 && (showXray || hidden.has("hood") || hidden.has("hood_all"));
  car.acPulley.rotation.x = s.pulley_angle ?? 0;
  if (car.beltMat) { car.beltMat.uniforms.uT.value = (s.pulley_angle ?? 0) * 0.6; car.beltMat.uniforms.uOn.value = Math.min(1, s.ac ?? 0); }
  car.cutPlane.constant = s.cut_z ?? 1000;
  // déplacement (le décor reste fixe, la voiture avance)
  car.group.position.x = s.x ?? 0;
  car.group.updateMatrixWorld(true);
  if (showXray) for (const o of car.xray.children) if (o.userData.src) o.matrix.copy(o.userData.src.matrixWorld);
}
