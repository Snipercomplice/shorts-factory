// Enrouleur de ceinture en coupe (ép. 7 « ceinture à charge explosive ») : pièce simple en primitives, vue comme
// un schéma de manuel, montrée seule (la voiture est masquée pendant ces plans : "reel": 1).
// Repère : bobine centrée en (0, 1, 0), axe de la bobine selon z (cadrage de face : yaw 90), sangle qui monte à gauche.
// Pièces : plaque de fond, bobine + sangle enroulée, flasque à rayons (montre la rotation), pignon, générateur de gaz
// ouvert (la charge visible dedans), tube de gaz vers le pignon, barre de torsion de section carrée (sa torsion se voit).
// Paramètres animés (animParam) : fire 0..1 (allumage + gaz), wind 0..1 (bobine tourne à l'envers, sangle rentre),
// give 0..1 (la barre se tord, la bobine lâche un peu de sangle). reel_focus : "charge" | "strap" | "bar" = seule pièce orange.
import * as THREE from "three";
import { clamp } from "./util.js";

const CY = 1.0, R0 = 0.11;   // centre et rayon du noyau de bobine

function stripes(color, line, n, horizontal) {
  const c = document.createElement("canvas"); c.width = 64; c.height = 256;
  const g = c.getContext("2d"); g.fillStyle = color; g.fillRect(0, 0, 64, 256);
  g.fillStyle = line;
  for (let i = 0; i < n; i++) { const y = (i + 0.5) * 256 / n; g.fillRect(6, y - 3, 52, 6); }
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

export function makeReel(theme) {
  const accent = new THREE.Color(theme.accent || "#FF6B1A");
  const steel = new THREE.MeshStandardMaterial({ color: 0x6f7884, metalness: 0.8, roughness: 0.4 });
  const dark = new THREE.MeshStandardMaterial({ color: 0x2c333d, metalness: 0.5, roughness: 0.6 });
  const g = new THREE.Group(); g.visible = false;
  const R = { group: g, steel, accent };

  // plaque de fond (le carter, dont la face avant est ôtée) + pied
  const plate = new THREE.Mesh(new THREE.BoxGeometry(0.78, 1.0, 0.03), dark); plate.position.set(0.05, CY - 0.12, -0.16); g.add(plate);
  const foot = new THREE.Mesh(new THREE.BoxGeometry(0.78, 0.04, 0.34), dark); foot.position.set(0.05, CY - 0.6, 0); g.add(foot);

  // bobine : noyau + sangle enroulée (rayon variable) + flasque à rayons à l'avant
  const core = new THREE.Mesh(new THREE.CylinderGeometry(R0, R0, 0.22, 40), steel); core.rotation.x = Math.PI / 2; core.position.y = CY; g.add(core);
  R.strapMat = new THREE.MeshStandardMaterial({ color: 0xcfc9bc, roughness: 0.9, metalness: 0 });
  // faces de la bobine : spires concentriques (la sangle enroulée se lit comme une sangle)
  const rc = document.createElement("canvas"); rc.width = rc.height = 256; const rg = rc.getContext("2d");
  rg.fillStyle = "#cfc9bc"; rg.fillRect(0, 0, 256, 256); rg.strokeStyle = "#7d776c"; rg.lineWidth = 3;
  for (let r = 60; r < 128; r += 9) { rg.beginPath(); rg.arc(128, 128, r, 0, Math.PI * 2); rg.stroke(); }
  const ringTex = new THREE.CanvasTexture(rc); ringTex.colorSpace = THREE.SRGBColorSpace;
  R.capMat = new THREE.MeshStandardMaterial({ color: 0xffffff, map: ringTex, roughness: 0.9 });
  R.wound = new THREE.Mesh(new THREE.CylinderGeometry(1, 1, 0.17, 64), [R.strapMat, R.capMat, R.capMat]); R.wound.rotation.x = Math.PI / 2; R.wound.position.y = CY; g.add(R.wound);
  const flange = new THREE.Group(); flange.position.set(0, CY, 0.1); g.add(flange); R.flange = flange;
  const ring = new THREE.Mesh(new THREE.TorusGeometry(0.235, 0.012, 10, 64), steel); flange.add(ring);
  for (let k = 0; k < 5; k++) { const sp = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.235, 0.012), steel); const a = (k / 5) * Math.PI * 2; sp.position.set(0.1175 * Math.sin(a), 0.1175 * Math.cos(a), 0); sp.rotation.z = -a; flange.add(sp); }
  // pignon (entraîné par le gaz) devant la flasque
  const pinion = new THREE.Group(); pinion.position.set(0, CY, 0.15); g.add(pinion); R.pinion = pinion;
  pinion.add(new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.07, 0.04, 32).rotateX(Math.PI / 2), dark));
  for (let k = 0; k < 12; k++) { const tth = new THREE.Mesh(new THREE.BoxGeometry(0.026, 0.03, 0.04), dark); const a = (k / 12) * Math.PI * 2; tth.position.set(0.082 * Math.cos(a), 0.082 * Math.sin(a), 0); tth.rotation.z = a; pinion.add(tth); }

  // sangle qui sort de la bobine (côté gauche, tangente) et monte vers l'épaule ; marques de couture qui défilent
  R.strapTex = stripes("#cfc9bc", "#8a8478", 10);
  R.strapTex.repeat.set(1, 6);
  R.strapUpMat = new THREE.MeshStandardMaterial({ color: 0xffffff, map: R.strapTex, roughness: 0.9 });
  R.strap = new THREE.Mesh(new THREE.BoxGeometry(0.014, 1.6, 0.16), R.strapUpMat); g.add(R.strap);

  // barre de torsion : section carrée, anneaux de sommets que l'on tourne (la torsion se lit sur les arêtes)
  const L = 0.62, seg = 40;
  const barGeo = new THREE.BoxGeometry(0.05, 0.05, L, 1, 1, seg); barGeo.translate(0, 0, 0.03);
  R.barPos0 = barGeo.attributes.position.array.slice(); R.barL = L;
  R.barMat = new THREE.MeshStandardMaterial({ color: 0x9aa3ae, metalness: 0.7, roughness: 0.35, flatShading: true });
  R.bar = new THREE.Mesh(barGeo, R.barMat); R.bar.position.y = CY; g.add(R.bar);

  // générateur de gaz : demi-coque (la face avant est coupée) + charge visible dedans, en bas à droite
  const gx = 0.3, gy = CY - 0.36;
  const shell = new THREE.Mesh(new THREE.CylinderGeometry(0.065, 0.065, 0.24, 32, 1, true, Math.PI / 2, Math.PI), new THREE.MeshStandardMaterial({ color: 0x8d96a3, metalness: 0.75, roughness: 0.38, side: THREE.DoubleSide }));
  shell.position.set(gx, gy, 0.15); g.add(shell);
  R.chargeMat = new THREE.MeshStandardMaterial({ color: 0x5b4636, roughness: 0.6, emissive: accent.clone(), emissiveIntensity: 0 });
  R.charge = new THREE.Mesh(new THREE.CylinderGeometry(0.042, 0.042, 0.12, 24), R.chargeMat); R.charge.position.set(gx, gy - 0.04, 0.15); g.add(R.charge);
  // tube de gaz : du générateur jusqu'au pignon (verre fumé) ; le gaz qui le remplit = tube intérieur blanc qui s'allonge
  const curve = new THREE.CatmullRomCurve3([new THREE.Vector3(gx, gy + 0.12, 0.15), new THREE.Vector3(gx, gy + 0.3, 0.15), new THREE.Vector3(0.2, CY - 0.06, 0.15), new THREE.Vector3(0.1, CY - 0.1, 0.15)]);
  g.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 48, 0.03, 12), new THREE.MeshStandardMaterial({ color: 0x9fb4c8, transparent: true, opacity: 0.28, roughness: 0.1, depthWrite: false })));
  R.gasMat = new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.9 });
  R.gasGeo = new THREE.TubeGeometry(curve, 48, 0.022, 10); R.gas = new THREE.Mesh(R.gasGeo, R.gasMat); g.add(R.gas);
  R.gasCount = R.gasGeo.index.count;
  // lueur de l'allumage (petit halo dans la coque)
  R.glow = new THREE.PointLight(accent.getHex(), 0, 1.2, 2); R.glow.position.set(gx, gy, 0.3); g.add(R.glow);

  g.traverse((o) => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  // ancres 2D (étiquettes HUD)
  R.parts = { reel_charge: [R.charge], reel_spool: [R.wound], reel_bar: [R.bar], reel_strap: [R.strap], reel_pinion: [pinion] };
  return R;
}

// s : { reel: 0|1, fire, wind, give, reel_focus, t }
export function setReel(R, s) {
  const on = (s.reel ?? 0) > 0.5;
  R.group.visible = on;
  if (!on) return;
  const F = clamp(s.fire ?? 0), W = clamp(s.wind ?? 0), G = clamp(s.give ?? 0);
  // quantité de sangle enroulée : rentre avec wind (+), ressort un peu avec give (−)
  const rad = R0 + 0.075 + 0.03 * W - 0.012 * G;
  R.wound.scale.set(rad, 1, rad);
  // angle de la bobine : à l'envers (sens trigo = sangle qui rentre côté gauche) pendant wind, un peu à l'endroit pendant give
  const ang = 2.6 * W - 0.7 * G;
  R.flange.rotation.z = ang; R.pinion.rotation.z = ang;
  // la sangle part de la tangente gauche et monte ; ses coutures défilent vers le bas quand elle rentre
  R.strap.position.set(-rad - 0.007, CY + 0.8, 0);
  R.strapTex.offset.y = (ang * rad) / 1.6 * 6;
  // barre : torsion progressive le long de z (0 à l'arrière, maximum à l'avant), arêtes en hélice
  const tw = 1.1 * G, p0 = R.barPos0, pos = R.bar.geometry.attributes.position, a = pos.array;
  for (let i = 0; i < a.length; i += 3) {
    const z = p0[i + 2], u = clamp((z + R.barL / 2 - 0.03) / R.barL), th = tw * u + ang;
    const c = Math.cos(th), sn = Math.sin(th);
    a[i] = p0[i] * c - p0[i + 1] * sn; a[i + 1] = p0[i] * sn + p0[i + 1] * c; a[i + 2] = z;
  }
  pos.needsUpdate = true; R.bar.geometry.computeVertexNormals();
  // allumage : la charge brille puis s'éteint (consumée) ; le gaz remplit le tube
  const flash = F > 0 && F < 1 ? Math.sin(Math.PI * F) : 0;
  const focus = s.reel_focus;
  R.chargeMat.color.set(focus === "charge" ? R.accent : (F >= 1 ? 0x2a2420 : 0x5b4636));
  R.chargeMat.emissiveIntensity = focus === "charge" ? 0.35 + 1.2 * flash : 0;
  R.glow.intensity = 1.5 * flash;   // lueur contenue dans la coque (pas de halo sur toute l'image)
  R.gas.visible = F > 0.02;
  R.gasGeo.setDrawRange(0, Math.floor(R.gasCount * clamp(F * 1.6)) - (Math.floor(R.gasCount * clamp(F * 1.6)) % 3));
  R.gasMat.opacity = 0.9 * (1 - 0.6 * clamp((F - 0.7) / 0.3));
  // une seule pièce orange
  R.strapMat.color.set(focus === "strap" ? R.accent : 0xcfc9bc);
  R.capMat.color.set(focus === "strap" ? R.accent : 0xffffff);
  R.strapUpMat.color.copy(focus === "strap" ? R.accent : new THREE.Color(0xffffff));
  R.barMat.color.set(focus === "bar" ? R.accent : 0x9aa3ae);
  R.barMat.emissive.set(focus === "bar" ? R.accent : 0x000000); R.barMat.emissiveIntensity = focus === "bar" ? 0.25 : 0;
}
