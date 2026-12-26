// « How long is that white line? » V2, le pari (en_ep159_whiteline). Personnages : persos.js. Scène three.js, unités = pieds, voiture à z = 0 (pare-chocs avant), route vers -z.
// Compiler : npx esbuild film.js --bundle --minify --format=iife --outfile=film.bundle.js   (three en dépendance)
import * as THREE from "three";
import TL from "./partition.json";
import { portrait } from "./persos.js";
const W = 1080, H = 1920, DUR = TL.dur; window.DUR = DUR;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, k) => a + (b - a) * k;
const seg = (t, a, b) => clamp((t - a) / (b - a)), ss = (k) => k * k * (3 - 2 * k), out = (k) => 1 - (1 - k) ** 3, inn = (k) => k * k * k;
const back = (k) => { const c = 1.9; return 1 + (c + 1) * (k - 1) ** 3 + c * (k - 1) ** 2; };
const rnd = (s) => { const x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const noise1 = (x) => { const i = Math.floor(x), f = ss(x - i); return lerp(rnd(i), rnd(i + 1), f) * 2 - 1; };
const YEL = "#ffcf3a", E = TL.ev;

const gc = document.getElementById("gl"), ov = document.getElementById("ov"), g = ov.getContext("2d");
const R = new THREE.WebGLRenderer({ canvas: gc, antialias: true, preserveDrawingBuffer: true });
R.setPixelRatio(1); R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.12;
const S = new THREE.Scene(); S.fog = new THREE.FogExp2(0x9a5f66, 0.00095);
const cam = new THREE.PerspectiveCamera(50, W / H, 0.3, 9000);
const SUN = new THREE.Vector3(0.05, 0.056, -1).normalize();
const hemi = new THREE.HemisphereLight(0x8fb0ff, 0x5a4048, 1.35); S.add(hemi);
const sun = new THREE.DirectionalLight(0xffa95c, 4.2); S.add(sun, sun.target); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.06;
const fill = new THREE.DirectionalLight(0x9db4ff, 0.75); fill.position.set(-20, 30, 60); S.add(fill);

const M = (c, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.7, metalness: 0, ...o });
const mesh = (geo, mat, x = 0, y = 0, z = 0, p = S, sh = true) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = sh; m.receiveShadow = sh; p.add(m); return m; };
const box = (w, h, d, mat, x, y, z, p, sh) => mesh(new THREE.BoxGeometry(w, h, d), mat, x, y, z, p, sh);
const tex = (w, h, f, rep) => { const c = document.createElement("canvas"); c.width = w; c.height = h; f(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); } return t; };

// ---------- ciel
const skyMat = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: { sun: { value: SUN } },
  vertexShader: "varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",
  fragmentShader: `varying vec3 d;uniform vec3 sun;
  float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
  float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
  float fb(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*n(p);p*=2.1;a*=.5;}return s;}
  void main(){vec3 v=normalize(d);float e=max(v.y,0.);
  vec3 c=mix(vec3(1.0,.50,.20),vec3(.86,.30,.27),smoothstep(0.,.10,e));c=mix(c,vec3(.36,.19,.38),smoothstep(.07,.26,e));c=mix(c,vec3(.075,.10,.27),smoothstep(.2,.55,e));c=mix(c,vec3(.02,.035,.12),smoothstep(.5,1.,e));
  float a=acos(clamp(dot(v,sun),-1.,1.));c+=vec3(1.,.55,.2)*.55*exp(-a*5.5);c+=vec3(1.,.5,.2)*.35*exp(-a*30.);vec3 sd=mix(vec3(1.9,.34,.10),vec3(2.6,.95,.22),smoothstep(-.045,.045,v.y-sun.y));
  vec2 q=vec2(atan(v.x,-v.z)*3.2,v.y*15.);float k=fb(q+vec2(3.,0.));float cl=smoothstep(.52,.78,k)*smoothstep(.015,.09,e)*smoothstep(.62,.2,e);
  vec3 cc=mix(vec3(1.25,.55,.32),vec3(.30,.17,.36),smoothstep(.05,.42,e));c=mix(c,cc,cl*.72);
  float st=step(.9972,h(floor(vec2(atan(v.x,-v.z),v.y)*260.)))*smoothstep(.38,.8,e);c+=st*.55;
  c*=.62;c=mix(c,sd,smoothstep(.0478,.0462,a));gl_FragColor=vec4(c,1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  }` });
const sky = new THREE.Mesh(new THREE.SphereGeometry(8000, 48, 32), skyMat); S.add(sky);
// ---------- montagnes
const ridge = (dist, h, col, seed, step) => { const p = [], n = 176, idx = []; for (let i = 0; i <= n; i++) { const a = lerp(-2.9, 2.9, i / n), x = Math.sin(a) * dist, z = -Math.cos(a) * dist; let y = 0, am = 1, f = step; for (let o = 0; o < 4; o++) { y += am * (noise1(a / 3 * f + seed + 50 + o * 9) * 0.5 + 0.5); f *= 2.2; am *= 0.45; } y = h * (0.25 + 0.6 * y) * (0.10 + 0.9 * ss(Math.min(1, Math.abs(a - 0.05) * 1.9))); p.push(x, -30, z, x, y, z); if (i) { const b = i * 2; idx.push(b - 2, b, b - 1, b - 1, b, b + 1); } } const G = new THREE.BufferGeometry(); G.setAttribute("position", new THREE.Float32BufferAttribute(p, 3)); G.setIndex(idx); const m = new THREE.Mesh(G, new THREE.MeshBasicMaterial({ color: col, side: THREE.DoubleSide, fog: false })); S.add(m); return m; };
const ridges = [ridge(6500, 780, 0x9c4a55, 1, 9), ridge(5200, 520, 0x6c3650, 40, 12), ridge(4200, 300, 0x3f2546, 77, 16)];
// ---------- sol, route
const sand = tex(512, 512, (c, w, h) => { c.fillStyle = "#6b4a45"; c.fillRect(0, 0, w, h); for (let i = 0; i < 5200; i++) { c.fillStyle = `rgba(${rnd(i) > 0.5 ? "150,104,84" : "50,34,44"},${0.1 + 0.2 * rnd(i + 0.3)})`; const r = 1 + 6 * rnd(i + 0.7) ** 3; c.beginPath(); c.ellipse(rnd(i + 0.1) * w, rnd(i + 0.2) * h, r * 1.6, r, 0, 0, 7); c.fill(); } }, [40, 40]);
const ground = mesh(new THREE.PlaneGeometry(6400, 6400), M(0xffffff, { map: sand, roughness: 1 }), 0, -0.35, -2600); ground.rotation.x = -Math.PI / 2; ground.castShadow = false;
const asph = tex(1024, 1024, (c, w, h) => { c.fillStyle = "#3b3e49"; c.fillRect(0, 0, w, h); for (let i = 0; i < 26000; i++) { const v = rnd(i + 0.5) > 0.5; c.fillStyle = v ? "rgba(140,146,165,.16)" : "rgba(8,9,16,.24)"; c.fillRect(rnd(i) * w, rnd(i + 0.25) * h, 1 + 2 * rnd(i + 0.6), 1 + 2 * rnd(i + 0.8)); }
  const ft = w / 44; for (const cx of [-6, 6]) for (const o of [-2.6, 2.6]) { const x = (22 + cx + o) * ft, gr = c.createLinearGradient(x - 1.5 * ft, 0, x + 1.5 * ft, 0); gr.addColorStop(0, "rgba(10,11,18,0)"); gr.addColorStop(0.5, "rgba(10,11,18,.34)"); gr.addColorStop(1, "rgba(10,11,18,0)"); c.fillStyle = gr; c.fillRect(x - 1.5 * ft, 0, 3 * ft, h); }
  c.strokeStyle = "rgba(6,7,12,.6)"; c.lineWidth = 2; for (const [x0, y0] of [[0.36, 0.22], [0.7, 0.66], [0.15, 0.8]]) { c.beginPath(); c.moveTo(x0 * w, y0 * h); for (let i = 1; i < 9; i++) c.lineTo(x0 * w + i * 17, y0 * h + 26 * noise1(i * 1.7 + x0 * 40)); c.stroke(); } }, [1, 100]);
const road = mesh(new THREE.PlaneGeometry(44, 4000), M(0xffffff, { map: asph, roughness: 0.82 }), 0, 0, -1850); road.rotation.x = -Math.PI / 2; road.castShadow = false;
const paint = M(0xffffff, { emissive: 0xfff2dd, emissiveIntensity: 0.30, roughness: 0.6 });
box(0.5, 0.03, 4000, paint, 12, 0.02, -1850).castShadow = false; box(0.5, 0.03, 4000, M(0xffc02e, { emissive: 0xffa000, emissiveIntensity: 0.22 }), -12, 0.02, -1850).castShadow = false;
// glissière + poteaux qui défilent
const steel = M(0x8d95ab, { roughness: 0.38, metalness: 0.6 });
box(0.25, 1.0, 4000, steel, 23, 2.1, -1850); const posts = []; for (let i = 0; i < 60; i++) posts.push(box(0.5, 2.6, 0.5, steel, 23.3, 1.0, 0));
const dark = M(0x1a1726, { roughness: 1 }); const poles = [];
for (let i = 0; i < 12; i++) { const p = new THREE.Group(); S.add(p); mesh(new THREE.CylinderGeometry(0.45, 0.65, 38, 8), dark, 0, 19, 0, p); box(11, 0.6, 0.6, dark, 0, 34, 0, p); box(8, 0.5, 0.5, dark, 0, 30.5, 0, p); poles.push(p); }
const wires = []; for (const dx of [-5, 0, 5]) { const pts = []; for (let k = 0; k < 11; k++) for (let j = 0; j < 8; j++) { const u = j / 8; pts.push(new THREE.Vector3(dx, 34.4 - 14 * u * (1 - u), -(k + u) * 160)); } const l = new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineBasicMaterial({ color: 0x1a1726 })); S.add(l); wires.push(l); }
const bushes = []; for (let i = 0; i < 110; i++) { const s = 1 + 2.6 * rnd(i + 0.4), b = mesh(new THREE.IcosahedronGeometry(s, 1), M(rnd(i) > 0.5 ? 0x4d4a44 : 0x5b4440, { roughness: 1, flatShading: true })); b.scale.y = 0.62; b.userData = { x: (rnd(i + 0.9) > 0.5 ? 1 : -1) * (30 + 150 * rnd(i + 0.2)), z: rnd(i + 0.6) * 1000 }; bushes.push(b); }
// ---------- les lignes
const lines = [], scarM = M(0x17181f, { roughness: 1 });
for (let i = 0; i < 40; i++) { const p = new THREE.Group(); S.add(p); const geo = new THREE.BoxGeometry(0.5, 0.09, 10); geo.translate(0, 0.045, 5); const m = new THREE.Mesh(geo, paint.clone()); m.castShadow = m.receiveShadow = true; p.add(m); const scar = box(0.56, 0.02, 10.05, scarM, 0, 0.012, 0, S); scar.castShadow = false; lines.push({ p, m, scar, k: i - 2 }); }
// ---------- voitures
const loft = (secs, mat, par) => { const n = 28, p = [], idx = []; for (const s of secs) for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, e = 2 / (s.q || 5), co = Math.cos(a), si = Math.sin(a), u = Math.sign(co) * Math.abs(co) ** e, v = Math.sign(si) * Math.abs(si) ** e; const wy = lerp(s.w0 ?? s.w, s.w1 ?? s.w, (v + 1) / 2); p.push(u * wy / 2, lerp(s.y0, s.y1, (v + 1) / 2), s.z); }
  for (let k = 0; k < secs.length - 1; k++) for (let i = 0; i < n; i++) { const a = k * n + i, b = k * n + (i + 1) % n, c = a + n, d = b + n; idx.push(a, c, b, b, c, d); }
  for (const [k, f] of [[0, 1], [secs.length - 1, 0]]) { const c = p.length / 3, s = secs[k]; p.push(0, (s.y0 + s.y1) / 2, s.z); for (let i = 0; i < n; i++) { const a = k * n + i, b = k * n + (i + 1) % n; f ? idx.push(c, a, b) : idx.push(c, b, a); } }
  const G = new THREE.BufferGeometry(); G.setAttribute("position", new THREE.Float32BufferAttribute(p, 3)); G.setIndex(idx); G.computeVertexNormals(); return mesh(G, mat, 0, 0, 0, par); };
const wheelG = new THREE.CylinderGeometry(1.1, 1.1, 0.75, 28); wheelG.rotateZ(Math.PI / 2); const rimG = new THREE.CylinderGeometry(0.68, 0.68, 0.78, 10); rimG.rotateZ(Math.PI / 2);
const tyre = M(0x0c0d12, { roughness: 0.95 }), rim = M(0xa9b0c2, { metalness: 0.7, roughness: 0.3 });
const redM = new THREE.MeshStandardMaterial({ color: 0x500008, emissive: 0xff1a10, emissiveIntensity: 1.6 });
const car = new THREE.Group(); S.add(car); car.position.x = 6;
{ const paintC = M(0xe9e3d8, { roughness: 0.28, metalness: 0.15 }), glass = M(0x10182c, { roughness: 0.08, metalness: 0.5 });
  loft([{ z: 15.1, w: 5.3, y0: 1.3, y1: 3.0 }, { z: 14.7, w: 5.8, y0: 0.95, y1: 3.45 }, { z: 12.6, w: 6.05, y0: 0.8, y1: 3.55 }, { z: 9, w: 6.1, y0: 0.7, y1: 3.4 }, { z: 5, w: 6.1, y0: 0.7, y1: 3.25 }, { z: 2, w: 5.95, y0: 0.75, y1: 2.85 }, { z: 0.6, w: 5.6, y0: 0.9, y1: 2.5 }, { z: 0, w: 5.0, y0: 1.1, y1: 2.15 }], paintC, car);
  loft([{ z: 14.0, w0: 5.2, w1: 4.6, y0: 3.2, y1: 3.5 }, { z: 11.7, w0: 5.45, w1: 4.2, y0: 3.1, y1: 4.72 }, { z: 9, w0: 5.5, w1: 4.35, y0: 3.0, y1: 4.86 }, { z: 6.8, w0: 5.5, w1: 4.3, y0: 3.0, y1: 4.68 }, { z: 3.6, w0: 5.2, w1: 4.6, y0: 2.9, y1: 3.12 }], glass, car);
  loft([{ z: 11.9, w: 4.15, y0: 4.56, y1: 4.78, q: 3 }, { z: 9, w: 4.3, y0: 4.62, y1: 4.95, q: 3 }, { z: 6.7, w: 4.2, y0: 4.52, y1: 4.76, q: 3 }], paintC, car);
  for (const x of [-2.72, 2.72]) for (const z of [2.9, 12]) { mesh(wheelG, tyre, x, 1.1, z, car); mesh(rimG, rim, x * 1.004, 1.1, z, car); }
  box(5.1, 0.17, 0.12, redM, 0, 2.86, 15.06, car, false); for (const x of [-2.25, 2.25]) box(1.0, 0.42, 0.2, redM, x, 2.8, 14.98, car, false);
  box(1.3, 0.62, 0.06, M(0xf3f3f3, { emissive: 0x777777, emissiveIntensity: 0.4 }), 0, 1.95, 15.14, car, false); box(4.6, 0.5, 0.3, M(0x15161c), 0, 1.18, 14.95, car); for (const x of [-3.25, 3.25]) box(0.65, 0.42, 0.35, paintC, x, 3.45, 5.6, car); }
const truck = new THREE.Group(); S.add(truck); const brake = redM.clone();
{ const wh = M(0xf1ede6, { roughness: 0.55 }), frame = M(0x22242e, { roughness: 0.7 });
  const doors = tex(850, 950, (c, w, h) => { c.fillStyle = "#e4e2e4"; c.fillRect(0, 0, w, h); const gr = c.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, "rgba(255,255,255,.25)"); gr.addColorStop(1, "rgba(60,50,80,.28)"); c.fillStyle = gr; c.fillRect(0, 0, w, h); c.strokeStyle = "#8d8d99"; c.lineWidth = 16; c.strokeRect(8, 8, w - 16, h - 16); c.fillStyle = "#4c4d5a"; c.fillRect(w / 2 - 4, 0, 8, h);
    for (const x of [0.13, 0.35, 0.65, 0.87]) { c.fillStyle = "#a9abb8"; c.fillRect(x * w - 7, 20, 14, h - 40); c.fillStyle = "#6a6c79"; c.fillRect(x * w - 3, 20, 4, h - 40); for (const y of [0.05, 0.4, 0.75, 0.94]) { c.fillStyle = "#6a6c79"; c.fillRect(x * w - 17, y * h, 34, 18); } }
    for (const x of [0.35, 0.65]) { c.fillStyle = "#8b8d9a"; c.fillRect(x * w - 62, 0.63 * h, 124, 16); }
    c.fillStyle = "#23263a"; c.textAlign = "center"; c.font = "800 50px Inter"; c.fillText("IF YOU CAN READ THIS,", w / 2, 0.27 * h); c.font = "900 92px Inter"; c.fillStyle = "#d8342b"; c.fillText("COUNT.", w / 2, 0.37 * h);
    for (let i = 0; i < 12; i++) { c.fillStyle = i % 2 ? "#f4f4f4" : "#d3232b"; c.fillRect(i * w / 12, h - 34, w / 12, 24); } });
  truck.userData.doors = doors;
  const bx = new THREE.Mesh(new THREE.BoxGeometry(8.5, 9.5, 53), [wh, wh, wh, frame, M(0xffffff, { map: doors, roughness: 0.6, emissive: 0xffffff, emissiveMap: doors, emissiveIntensity: 0.13 }), wh]); bx.position.set(0, 8.75, -26.5); bx.castShadow = bx.receiveShadow = true; truck.add(bx);
  for (const s of [-1, 1]) for (let i = 0; i < 14; i++) box(0.05, 0.28, 1.9, i % 2 ? M(0xffffff) : M(0xd3232b), s * 4.28, 4.25, -2 - i * 3.6, truck, false);
  box(8.3, 0.7, 0.4, frame, 0, 3.8, 0.02, truck); box(7.6, 0.42, 0.4, M(0xd8d8de), 0, 1.75, -0.1, truck); for (const x of [-2.4, 2.4]) box(0.35, 1.9, 0.35, frame, x, 2.7, -0.2, truck);
  for (const x of [-3.5, 3.5]) { box(1.0, 0.42, 0.12, brake, x, 3.8, 0.26, truck, false); box(2.2, 2.5, 0.12, M(0x121319), x * 0.92, 1.95, -1.4, truck); }
  for (const x of [-0.6, 0, 0.6]) box(0.32, 0.18, 0.1, brake, x, 13.35, 0.06, truck, false); for (const x of [-4, 4]) box(0.32, 0.18, 0.1, brake, x, 13.35, 0.06, truck, false);
  const wg = new THREE.CylinderGeometry(1.7, 1.7, 1.9, 24); wg.rotateZ(Math.PI / 2); for (const z of [-4.5, -8.6, -48, -52, -66]) for (const x of [-3.3, 3.3]) mesh(wg, tyre, x, 1.7, z, truck);
  const red = M(0xc8372e, { roughness: 0.35 }); box(8.2, 9.6, 8, red, 0, 7.2, -60, truck); box(7.2, 5.2, 7, red, 0, 5, -67, truck); box(1.2, 1.2, 40, frame, 0, 3.4, -45, truck); box(7.6, 1.6, 0.4, M(0x10182c), 0, 10, -64.1, truck); }
// ---------- panier
const hoop = new THREE.Group(); S.add(hoop); const HX = -4.4, ball = mesh(new THREE.SphereGeometry(0.39, 28, 20), M(0xe8742a, { roughness: 0.6, emissive: 0x7a2c05, emissiveIntensity: 0.5 }));
{ const pm = M(0x3a4260, { roughness: 0.4, metalness: 0.4 }); mesh(new THREE.CylinderGeometry(0.24, 0.3, 12.2, 14), pm, 0, 6.1, -4.6, hoop); const a = box(0.3, 0.3, 3.2, pm, 0, 11.6, -3.2, hoop); a.rotation.x = 0.1; box(2.6, 0.35, 2.6, pm, 0, 0.17, -4.6, hoop);
  const bb = tex(600, 350, (c, w, h) => { c.fillStyle = "#f6f3ee"; c.fillRect(0, 0, w, h); c.strokeStyle = "#e0452f"; c.lineWidth = 20; c.strokeRect(12, 12, w - 24, h - 24); c.lineWidth = 14; c.strokeRect(200, 130, 200, 150); });
  box(6, 3.5, 0.15, M(0xffffff, { map: bb, emissive: 0xffffff, emissiveMap: bb, emissiveIntensity: 0.32 }), 0, 11.25, -1.75, hoop);
  const r = mesh(new THREE.TorusGeometry(0.76, 0.075, 10, 40), new THREE.MeshStandardMaterial({ color: 0xff5a1e, emissive: 0xff4a10, emissiveIntensity: 0.7 }), 0, 10, -0.85, hoop); r.rotation.x = Math.PI / 2; box(0.5, 0.2, 0.9, r.material, 0, 10, -1.5, hoop);
  const pts = []; for (let i = 0; i < 12; i++) for (const s of [1, -1]) for (let j = 0; j < 5; j++) { const f = (j0) => { const a = (i + s * j0 * 0.5) / 12 * 6.2832, q = lerp(0.75, 0.42, (j0 / 5) ** 0.7); return new THREE.Vector3(Math.cos(a) * q, 10 - j0 * 0.3, -0.85 + Math.sin(a) * q); }; pts.push(f(j), f(j + 1)); }
  hoop.add(new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineBasicMaterial({ color: 0xffffff }))); }
// ---------- le géocoucou qui était posé sur la ligne
const bird = new THREE.Group(); S.add(bird); const birdH = new THREE.Group(); let birdT;
{ const br = M(0x9a6a48, { emissive: 0x5a3320, emissiveIntensity: 0.45 }), cr = M(0xf0dcc0, { emissive: 0xa08468, emissiveIntensity: 0.4 }), dk = M(0x35202a, { emissive: 0x1a0c14, emissiveIntensity: 0.5 }); const sp = (r, m, x, y, z, sx, sy, sz, p) => { const q = mesh(new THREE.SphereGeometry(r, 20, 14), m, x, y, z, p); q.scale.set(sx, sy, sz); return q; };
  const bd = sp(0.42, br, 0, 0.95, 0, 1.45, 0.9, 0.85, bird); bd.rotation.z = 0.25; const be = sp(0.36, cr, 0.12, 0.86, 0, 1.3, 0.85, 0.88, bird); be.rotation.z = 0.25; for (let i = 0; i < 5; i++) { const w = sp(0.2, dk, -0.1 - 0.13 * i, 1.0 - 0.02 * i, 0.33, 0.9, 0.2, 0.3, bird); w.rotation.z = 0.35; }
  birdT = new THREE.Group(); birdT.position.set(-0.5, 0.95, 0); bird.add(birdT); const tl = box(1.35, 0.1, 0.26, dk, -0.65, 0, 0, birdT); const tl2 = box(1.1, 0.06, 0.34, cr, -0.6, -0.05, 0, birdT);
  const nk = mesh(new THREE.CylinderGeometry(0.15, 0.24, 0.62, 12), cr, 0.5, 1.33, 0, bird); nk.rotation.z = -0.35;
  birdH.position.set(0.62, 1.66, 0); bird.add(birdH); sp(0.25, br, 0, 0, 0, 1.15, 0.95, 0.95, birdH); const bk = mesh(new THREE.ConeGeometry(0.085, 0.55, 10), dk, 0.48, -0.03, 0, birdH); bk.rotation.z = -Math.PI / 2 - 0.08;
  for (let i = 0; i < 5; i++) { const c = mesh(new THREE.ConeGeometry(0.07, 0.42, 6), dk, -0.06 - 0.06 * i, 0.28 - 0.03 * i, 0, birdH); c.rotation.z = 0.35 + 0.28 * i; }
  for (const d of [-1, 1]) { sp(0.125, M(0xffffff, { emissive: 0xffffff, emissiveIntensity: 0.55 }), 0.1, 0.05, d * 0.17, 1, 1, 0.7, birdH); sp(0.062, M(0x0a0610), 0.13, 0.05, d * 0.255, 1, 1, 0.6, birdH); sp(0.1, M(0xff7a2a, { emissive: 0xff5a10, emissiveIntensity: 0.6 }), -0.08, 0.0, d * 0.19, 1.2, 0.45, 0.4, birdH); }
  for (const x of [-0.06, 0.16]) { const l = mesh(new THREE.CylinderGeometry(0.03, 0.035, 0.62, 6), dk, x, 0.31, 0.02, bird); box(0.3, 0.04, 0.12, dk, x + 0.08, 0.02, 0.02, bird); } }
// poussière de peinture
const crumbs = []; for (let i = 0; i < 46; i++) crumbs.push(box(0.09, 0.05, 0.13, paint, 0, -5, 0, S, false));

// ================= état à l'instant t
const V = (x, y, z) => new THREE.Vector3(x, y, z), P0 = V(), look = V();
const shot = (t) => TL.plans.filter((p) => t >= p.t).pop() || TL.plans[0], cut = (t) => shot(t).c;
const FT = 88; // 60 mph
const eye = (t, amp = 1) => { cam.fov = 58; P0.set(4.7 + 0.03 * noise1(t * 1.3), 4.05 + amp * 0.035 * noise1(t * 5.1), 6.4); look.set(3.2 + 0.25 * noise1(t * 0.6 + 7), 2.3 + amp * 0.10 * noise1(t * 4.3 + 3), -40); };
const standAt = (k, t) => { if (k === 0) return t; return E.toutes + 0.16 * Math.abs(k) ** 0.86; };
function place(t) {
  const c = cut(t); let off = 0, gap = 900, scroll = 0, inside = false, shake = 0; sun.intensity = 4.2;
  hoop.visible = ball.visible = false; for (const b of crumbs) b.position.y = -5; for (const l of lines) l.a = 0;
  if (c === "A") { inside = true; const u = Math.max(0, t), ta = E.gel - 0.45; // route à 60 mph, puis le temps se fige
    const d = (x) => x < ta ? FT * x : FT * ta + FT * 0.9 * (1 - Math.exp(-(x - ta) / 0.2)) * 0.2 / 0.9 * 1; const dEnd = d(9); scroll = d(u); off = ((-20 - dEnd + scroll) % 40 + 40) % 40; eye(Math.min(t, E.gel) + 0.08 * Math.max(0, t - E.gel)); const z = ss(seg(t, E.gel - 0.2, E.deux + 0.6)); cam.fov = lerp(58, 33, z); look.lerp(V(1.2, 0.6, -40), z); }
  else if (c === "C") { off = 20; const k = seg(t, E.leve0, E.leve1); const m = ss(seg(t, E.toutes - 0.35, E.toutes + 1.9));
    const a0 = k < 1 ? (k < 0.14 ? 0.05 * ss(k / 0.14) : lerp(0.05, 1, ss((k - 0.14) / 0.86))) : 1 + 0.03 * Math.exp(-(t - E.leve1) * 6) * Math.sin((t - E.leve1) * 26);
    for (const l of lines) l.a = l.k < 0 ? 0 : l.k === 0 ? a0 : back(seg(t, standAt(l.k, t), standAt(l.k, t) + 0.42)) * (t > standAt(l.k, t) ? 1 : 0);
    const dr = t - E.exterieur, lift = ss(seg(t, E.exterieur, E.leve1)), dep = lerp(lerp(19, 28, lift), 118, m) - 0.1 * dr - 1.6 * ss(seg(t, E.leve1, E.panier)) * (1 - m), orb = 2.2 * ss(seg(t, E.leve1 - 0.3, E.toutes)) * (1 - m), hv = lerp(lerp(7.2, 13, lift), 13, m); // demi-hauteur vue à la ligne
    cam.fov = 2 * Math.atan(hv / dep) * 180 / Math.PI; P0.set(lerp(lerp(-2.4, -1.5, lift), -7, m) + orb, lerp(lerp(1.3, 4.4, lift), 5.6, m), 10 + dep); look.set(lerp(lerp(0.2, 0.1, lift), -1.5, m), lerp(lerp(-0.6, 4.4, lift), 4.5, m), 10);
    const hs = seg(t, E.panier - 0.36, E.panier), he = seg(t, E.toutes - 0.25, E.toutes + 0.35); if (t > E.panier - 0.36 && he < 1) { hoop.visible = true; const b = t > E.panier ? 0.45 * Math.abs(Math.sin((t - E.panier) * 11)) * Math.exp(-(t - E.panier) * 7) : 0; hoop.position.set(HX, lerp(24, 0, inn(hs)) + b + 30 * inn(he), 10.85);
      const q = t - E.ball; if (q > -0.62 && he <= 0) { ball.visible = true; const y = 10 - 16 * q * 1 - 13 * q * q; const x = HX + (q < 0 ? -q * 5.0 : 0), yy = q < 0 ? 10 + 8.5 * -q * (1.15 + q) * 1.6 : Math.max(0.39, 10 - 5 * q - 16 * q * q); ball.position.set(x, yy, 10 + (q < 0 ? -q * 8 : 0)); ball.rotation.x = t * 9; } }
    if (t > E.leve0) crumbs.forEach((b, i) => { const t0 = E.leve0 + 0.1 + 0.9 * rnd(i), q = t - t0; if (q < 0) return; const r = rnd(i + 0.5) * 10, a = 1.2 * seg(t0, E.leve0, E.leve1); const y0 = 0.1 + r * Math.sin(a), y = Math.max(0.03, y0 + 2 * q - 16 * q * q); const f = Math.min(q, 0.7); b.position.set((rnd(i + 0.2) - 0.5) * (0.6 + 5 * f), y, 10 + r * Math.cos(a) + (rnd(i + 0.8) - 0.3) * 3 * f); b.rotation.set(q * 9 * (y > 0.04), i, i); });
    shake = 0.10 * Math.exp(-Math.max(0, t - E.leve1) * 9) * (t > E.leve1) + 0.13 * Math.exp(-Math.max(0, t - E.panier) * 9) * (t > E.panier) + 0.05 * seg(t, E.toutes, E.toutes + 0.4) * (1 - seg(t, E.toutes + 1.6, E.toutes + 2.4)); }
  else if (c === "her" || c === "him") { inside = true; const fz = t > E.leve0 && t < E.camion, d = c === "her" ? 1 : -1; scroll = fz ? 300 : FT * t; off = scroll % 40; gap = 900; cam.fov = 44; P0.set(c === "her" ? 5.5 : 6.5, 4.3 + (fz ? 0 : 0.04 * noise1(t * 5)), 6.4); look.set(P0.x + d * 40, 4.9, -9); }
  else if (c === "E") { inside = true; eye(t); scroll = FT * t; off = scroll % 40; gap = 40; const z = out(seg(t, E.camion, E.camion + 0.7)); cam.fov = lerp(72, 60, z); look.set(5.0, 4.4 + 0.08 * noise1(t * 4), -40); }
  else if (c === "F") { off = 0; gap = 40; const k = out(seg(t, E.dessus, E.dessus + 0.9)); cam.fov = 48; const d = t - E.dessus; P0.set(lerp(-30, -13, k) + 0.6 * d, lerp(26, 62, k) + 0.5 * d, lerp(52, 47, k)); look.set(3.0, 0, -3); }
  else if (c === "G") { inside = true; const k = seg(t, E.fonce, E.fonce + 40 / FT); off = 40 * k; gap = lerp(40, 1.6, k); eye(t, 0.2); look.set(5.0, lerp(4.4, 5.0, k), -40); cam.fov = 60; shake = t > E.fonce + 40 / FT ? 0.16 * Math.exp(-(t - E.fonce - 40 / FT) * 7) : 0; if (k >= 1) off = 40; }
  else if (c === "H") { const k = ss(seg(t, E.sept, E.sept + 1.5)); gap = lerp(40, 280, k); cam.fov = lerp(48, 62, k); const d = seg(t, E.sept, E.fin); P0.set(lerp(-12, -44, k) + 6 * d, lerp(62, 132, k), lerp(47, 84, k) - 5 * d); look.set(lerp(3, 4, k), 0, lerp(-3, -48, k)); }
  else { inside = true; eye(t); gap = 280; const d0 = t - E.fin, tv = E.reprise - E.fin; scroll = 7 * d0 + (d0 > tv ? (FT - 7) * (d0 - tv) ** 2 / (2 * (DUR - E.reprise)) : 0); off = scroll % 40; const k = 1 - ss(seg(t, E.reprise - 0.5, DUR)); cam.fov = lerp(58, 34, k); look.lerp(V(2.6, 0.2, -40), k); }
  // défilement
  const D = c === "A" ? off : off; for (const l of lines) { const zNear = -(l.k * 40) + D; l.p.position.set(0, 0.01, zNear - 10); l.m.rotation.x = -Math.PI / 2 * l.a; l.scar.position.z = zNear - 5; l.scar.visible = l.a > 0.002; l.p.visible = !(c === "C" && l.k < 0); }
  asph.offset.y = D / 40; sand.offset.y = scroll / 160; posts.forEach((p, i) => { p.position.z = 40 - i * 13.33 + (D % 13.33); }); const po = scroll % 160; poles.forEach((p, i) => p.position.set(-62, 0, 150 - i * 160 + po)); wires.forEach((w) => w.position.set(-62, 0, 150 + po)); bushes.forEach((b) => { b.position.set(b.userData.x, 0, 120 - ((b.userData.z - scroll) % 1000 + 1000) % 1000); });
  bird.visible = c === "C" || c === "E" || c === "G"; bird.scale.setScalar(1.12); birdH.rotation.set(0, 0.35 * Math.sin(t * 1.7), 0.10 * Math.sin(t * 2.3)); birdT.rotation.z = -0.55 + 0.25 * Math.sin(t * 3.1);
  if (c === "C") { const l0 = lines.find((l) => l.k === 0), a = l0.a * Math.PI / 2, rr = 9.3, mv = Math.sin(Math.PI * seg(t, E.leve0, E.leve1)); bird.position.set(0.02, 0.06 + rr * Math.sin(a) + 0.7 * ss(seg(l0.a, 0.8, 1)) + 0.5 * mv * Math.abs(Math.sin(t * 13)), 10 + rr * Math.cos(a) ); bird.rotation.set(0, Math.PI, 0.22 * mv * Math.sin(t * 26)); birdT.rotation.z += 0.9 * mv * Math.sin(t * 24); const q = t - E.panier; if (q > -0.2 && t < E.toutes) { birdH.rotation.set(0, 0, -0.75 * ss(seg(t, E.ball - 0.1, E.ball + 0.45))); } if (t >= E.toutes) birdH.rotation.set(0, 1.9 * ss(seg(t, E.toutes, E.toutes + 0.5)) , 0.15 * Math.sin(t * 5)); }
  else if (c === "E" || c === "G") { bird.position.set(4.3, 13.5, -gap - 0.6); bird.rotation.set(0, 0.35, 0); }
  car.visible = !inside; truck.position.set(6, 0, -gap); truck.visible = c !== "C" && c !== "her" && c !== "him"; const br = c === "G" && t > E.fonce - 0.12 ? 5 : 1.5; brake.emissiveIntensity = br;
  if (shake) { P0.x += shake * noise1(t * 40); P0.y += shake * noise1(t * 37 + 9); }
  cam.position.copy(P0); cam.up.set(0, 1, 0); cam.lookAt(look); cam.updateProjectionMatrix(); cam.updateMatrixWorld(); sky.position.copy(P0); ridges.forEach((r) => r.position.set(P0.x, 0, P0.z));
  // ombres : zone suivie
  const far = c === "F" || c === "H", A = far ? (c === "H" ? 190 : 80) : 75, cz = c === "C" ? -10 : c === "F" ? -30 : c === "H" ? -120 : -40; const sd = far ? V(0.42, 0.72, -1).normalize() : V(0.13, 0.27, -1).normalize();
  sun.target.position.set(3, 0, cz); sun.position.copy(sun.target.position).addScaledVector(sd, 400); const sc = sun.shadow.camera; sc.left = -A; sc.right = A; sc.top = A; sc.bottom = -A; sc.near = 10; sc.far = 900; sc.updateProjectionMatrix();
  sun.intensity = far ? 9 : 4.2; hemi.intensity = far ? 2.4 : 1.35; ground.material.color.setRGB(...(far ? [1.02, 1.28, 1.15] : [1, 1, 1])); const hot = (l) => c === "F" ? (l.k === 0 ? ss(seg(t, E.uneligne, E.uneligne + 0.2)) : 0) : c === "H" ? (l.k >= 0 && l.k < 7 ? ss(seg(t, chiffre(l.k), chiffre(l.k) + 0.15)) : 0) : c === "A" ? (l.k === cible(D) ? ss(seg(t, E.gel - 0.1, E.gel + 0.15)) : 0) : 0;
  for (const l of lines) { const h = hot(l); l.m.material.color.setRGB(1, lerp(1, 0.68, h), lerp(1, 0.08, h)); l.m.material.emissive.setRGB(1, lerp(0.92, 0.55, h), lerp(0.82, 0.02, h)); l.m.material.emissiveIntensity = lerp(c === "C" ? 0.95 : 0.34, 0.95, h); }
  return { c, inside, D, gap };
}
const cible = () => 1; const chiffre = (k) => E.sept + 0.35 + 0.17 * k;
const proj = (x, y, z) => { const v = V(x, y, z).project(cam); return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H, v.z]; };

// ================= dessin par-dessus : habitacle, étiquettes, sous-titres
const F = (w, s) => { g.font = `${w} ${s}px Inter`; };
const pill = (txt, x, y, s = 1, col = YEL, a = 1, fg = "#0c1226") => { if (a <= 0) return; g.save(); g.globalAlpha = a; g.translate(x, y); g.scale(s, s); F(800, 40); const w = g.measureText(txt).width + 48; g.fillStyle = col; g.beginPath(); g.roundRect(-w / 2, -33, w, 66, 12); g.fill(); g.fillStyle = fg; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, 0, 2); g.restore(); };
const tag = (txt, a = 1, col = "#8fe3ff") => { g.save(); g.globalAlpha = a; F(800, 30); g.letterSpacing = "2px"; const w = g.measureText(txt).width + 44; g.fillStyle = "rgba(9,14,32,.82)"; g.beginPath(); g.roundRect(W / 2 - w / 2, 316, w, 58, 10); g.fill(); g.fillStyle = col; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, W / 2, 347); g.restore(); };
const stroke = (pts, col, w, a = 1, dash) => { g.save(); g.globalAlpha = a; g.strokeStyle = col; g.lineWidth = w; g.lineCap = "round"; if (dash) g.setLineDash(dash); g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.stroke(); g.restore(); };
function cabine(t, st) {
  const j = 5 * noise1(t * 5.1) * (st.c === "G" ? 0.3 : 1), dy = 1235 + j; g.save();
  let gr = g.createLinearGradient(0, 0, 0, 190); gr.addColorStop(0, "#05070f"); gr.addColorStop(1, "#0d1122"); g.fillStyle = gr; g.beginPath(); g.moveTo(0, 0); g.lineTo(W, 0); g.lineTo(W, 150 + j); g.quadraticCurveTo(W / 2, 90 + j, 0, 175 + j); g.fill(); g.strokeStyle = "rgba(255,170,100,.5)"; g.lineWidth = 3; g.beginPath(); g.moveTo(W, 151 + j); g.quadraticCurveTo(W / 2, 91 + j, 0, 176 + j); g.stroke();
  // montant gauche
  gr = g.createLinearGradient(0, 0, 120, 0); gr.addColorStop(0, "#04060d"); gr.addColorStop(1, "#141a30"); g.fillStyle = gr; g.beginPath(); g.moveTo(0, 150); g.lineTo(70, 160 + j); g.quadraticCurveTo(40, 700, -10, 1240); g.fill();
  // planche de bord
  gr = g.createLinearGradient(0, dy, 0, H); gr.addColorStop(0, "#1b2140"); gr.addColorStop(0.12, "#10152a"); gr.addColorStop(1, "#05070f"); g.fillStyle = gr; g.beginPath(); g.moveTo(0, dy + 28); g.bezierCurveTo(180, dy - 62, 520, dy - 66, 640, dy - 8); g.bezierCurveTo(760, dy + 22, 930, dy + 4, W, dy - 10); g.lineTo(W, H); g.lineTo(0, H); g.fill();
  g.strokeStyle = "rgba(255,164,92,.75)"; g.lineWidth = 4; g.beginPath(); g.moveTo(0, dy + 28); g.bezierCurveTo(180, dy - 62, 520, dy - 66, 640, dy - 8); g.bezierCurveTo(760, dy + 22, 930, dy + 4, W, dy - 10); g.stroke();
  // compteur 60 mph
  const cx = 385, cy = 1665 + j, r = 172; g.save(); g.fillStyle = "#070a16"; g.beginPath(); g.arc(cx, cy, r + 26, 0, 7); g.fill(); g.strokeStyle = "#2a335c"; g.lineWidth = 6; g.stroke();
  for (let v = 0; v <= 120; v += 5) { const a = 2.36 + v / 120 * 4.71, b = v % 20 === 0; g.strokeStyle = b ? "#e9edff" : "#6d7aa8"; g.lineWidth = b ? 6 : 3; g.beginPath(); g.moveTo(cx + Math.cos(a) * r, cy + Math.sin(a) * r); g.lineTo(cx + Math.cos(a) * (r - (b ? 26 : 14)), cy + Math.sin(a) * (r - (b ? 26 : 14))); g.stroke(); }
  const a = 2.36 + (60 + 0.5 * noise1(t)) / 120 * 4.71; g.strokeStyle = "#ff5a36"; g.lineWidth = 8; g.lineCap = "round"; g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + Math.cos(a) * (r - 20), cy + Math.sin(a) * (r - 20)); g.stroke(); g.fillStyle = "#e9edff"; F(800, 62); g.textAlign = "center"; g.fillText("60", cx, cy + 92); F(600, 24); g.fillStyle = "#8b98c8"; g.fillText("MPH", cx, cy + 124); g.restore();
  // volant
  g.strokeStyle = "#090c18"; g.lineWidth = 62; g.beginPath(); g.arc(385, 2010 + j, 520, Math.PI * 1.04, Math.PI * 1.96); g.stroke(); g.strokeStyle = "rgba(120,140,200,.35)"; g.lineWidth = 4; g.beginPath(); g.arc(385, 2010 + j, 549, Math.PI * 1.08, Math.PI * 1.92); g.stroke();
  // aération
  g.fillStyle = "#0a0e1c"; g.strokeStyle = "#2a335c"; g.lineWidth = 4; g.beginPath(); g.roundRect(800, 1580 + j, 230, 120, 26); g.fill(); g.stroke(); for (let i = 1; i < 5; i++) { g.beginPath(); g.moveTo(820, 1580 + j + i * 24); g.lineTo(1010, 1580 + j + i * 24); g.stroke(); }
  // rétroviseur
  g.fillStyle = "#080b16"; g.beginPath(); g.roundRect(700, 128 + j, 330, 104, 34); g.fill(); gr = g.createLinearGradient(0, 140, 0, 222); gr.addColorStop(0, "#1f2a57"); gr.addColorStop(1, "#6a4468"); g.fillStyle = gr; g.beginPath(); g.roundRect(714, 140 + j, 302, 80, 24); g.fill(); g.restore();
}
function plan(t, st) { // gros plan : vitre, siège, personnage
  const p = shot(t), her = st.c === "her", lx = her ? -1 : 1, X = (x) => her ? x : W - x, i = TL.plans.indexOf(p), end = (TL.plans[i + 1] || { t: DUR }).t, k = seg(t, p.t, end), fr = t > E.leve0 && t < E.camion ? 0 : 1; g.save(); g.filter = "blur(5px)"; g.drawImage(gc, -20, -20, W + 40, H + 40); g.filter = "none";
  const j = fr * 4 * noise1(t * 5.1); g.fillStyle = "#070914"; const wd = new Path2D(); wd.rect(-10, -10, W + 20, H + 20); wd.moveTo(X(-60), 300 + j); wd.bezierCurveTo(X(300), 190 + j, X(700), 176 + j, X(880), 196 + j); wd.quadraticCurveTo(X(925), 205 + j, X(930), 260 + j); wd.lineTo(X(968), 930 + j); wd.quadraticCurveTo(X(972), 1000 + j, X(900), 1008 + j); wd.lineTo(X(-60), 1070 + j); wd.closePath(); const gr = g.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, "#090c1a"); gr.addColorStop(0.55, "#1a1f3c"); gr.addColorStop(1, "#05070f"); g.fillStyle = gr; g.fill(wd, "evenodd"); g.strokeStyle = "rgba(255,176,104,.6)"; g.lineWidth = 4; g.beginPath(); g.moveTo(X(-60), 1070 + j); g.lineTo(X(900), 1008 + j); g.stroke();
  g.save(); g.fillStyle = "#12162c"; g.strokeStyle = "#2b3358"; g.lineWidth = 5; g.beginPath(); g.roundRect(X(690) - 190, 470 + j, 380, 330, 80); g.fill(); g.stroke(); g.beginPath(); g.roundRect(X(690) - 330, 790 + j, 660, 1300, 120); g.fill(); g.stroke(); g.restore();
  const e = { ...p.e }; if (p.e2) { const m = ss(seg(t, p.t2, p.t2 + 0.22)); for (const n in { ...p.e, ...p.e2 }) e[n] = lerp(p.e[n] ?? (n === "lid" ? 1 : 0), p.e2[n] ?? (n === "lid" ? 1 : 0), m); } const env = TL.levres[st.c], q = t * 30, a = env[Math.min(env.length - 1, Math.floor(q))] || 0, b = env[Math.min(env.length - 1, Math.floor(q) + 1)] || 0, o = lerp(a, b, q % 1); e.open = Math.max(e.open || 0, o * 0.95); e.dy = (e.dy || 0) - 10 * o; e.tilt = (e.tilt || 0) + 0.012 * noise1(t * 2.2) + 0.02 * o * noise1(t * 6);
  const z = (p.z || 1.12) + 0.05 * k, en = 1 + 0.05 * Math.exp(-(t - p.t) * 14); g.translate(W / 2 + lx * -10, 846); g.scale(z * en, z * en); g.translate(-W / 2, -742 + j * 0.6); portrait(g, st.c, e, t); g.restore();
  const s0 = g.createLinearGradient(X(0), 0, X(760), 0); s0.addColorStop(0, "rgba(255,150,70,.30)"); s0.addColorStop(1, "rgba(255,150,70,0)"); g.save(); g.globalCompositeOperation = "screen"; g.fillStyle = s0; g.fillRect(0, 0, W, H); g.restore(); const v = g.createLinearGradient(0, 1130, 0, H); v.addColorStop(0, "rgba(6,8,22,0)"); v.addColorStop(0.5, "rgba(6,8,22,.72)"); v.addColorStop(1, "rgba(6,8,22,.95)"); g.fillStyle = v; g.fillRect(0, 1130, W, H - 1130); const hd = g.createLinearGradient(0, 0, 0, 420); hd.addColorStop(0, "rgba(6,8,22,.75)"); hd.addColorStop(1, "rgba(6,8,22,0)"); g.fillStyle = hd; g.fillRect(0, 0, W, 420); }
function sousTitres(t) {
  const s = TL.st.filter((x) => t >= x.t && t < x.f).pop(); if (!s) return; const k = out(seg(t, s.t, s.t + 0.13)) || (s.t <= 0 ? 1 : 0); g.save(); g.globalAlpha = s.t <= 0 ? 1 : 0.3 + 0.7 * k; g.textAlign = "center"; g.textBaseline = "middle"; g.lineJoin = "round"; const n = s.l.length;
  s.l.forEach((l, i) => { const y = 1392 + (i - (n - 1) / 2) * 84 + (s.t <= 0 ? 0 : 14 * (1 - k)); const hl = l.startsWith("*"), txt = hl ? l.slice(1) : l; F(800, 74); g.letterSpacing = "-1.5px"; const w = g.measureText(txt).width; if (w > 960) F(800, 74 * 960 / w); g.strokeStyle = "rgba(5,8,20,.92)"; g.lineWidth = 16; g.shadowColor = "rgba(0,0,0,.55)"; g.shadowBlur = 18; g.strokeText(txt, W / 2, y); g.shadowBlur = 0; g.fillStyle = hl ? YEL : "#fff"; g.fillText(txt, W / 2, y); }); g.restore();
}
const bloomC = document.createElement("canvas"); bloomC.width = 270; bloomC.height = 480; const bc = bloomC.getContext("2d");
function overlay(t, st) {
  g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, W, H);
  bc.filter = "none"; bc.globalCompositeOperation = "copy"; bc.filter = "brightness(.72) contrast(3.2)"; bc.drawImage(gc, 0, 0, 270, 480); g.save(); g.globalCompositeOperation = "lighter"; g.globalAlpha = 0.34; g.filter = "blur(26px)"; g.drawImage(bloomC, 0, 0, W, H); g.restore();
  if (st.c === "her" || st.c === "him") plan(t, st); else if (st.inside) cabine(t, st);
  else { const v = g.createLinearGradient(0, 1150, 0, H); v.addColorStop(0, "rgba(6,8,22,0)"); v.addColorStop(1, "rgba(6,8,22,.72)"); g.fillStyle = v; g.fillRect(0, 1150, W, H - 1150); }
  const top = g.createLinearGradient(0, 0, 0, 460); top.addColorStop(0, "rgba(6,8,22,.5)"); top.addColorStop(1, "rgba(6,8,22,0)"); if (!st.inside) { g.fillStyle = top; g.fillRect(0, 0, W, 460); }
  if (st.c === "A") { const z = -40 + st.D, a = seg(t, E.gel - 0.05, E.gel + 0.2); if (a > 0) { const p = proj(0.8, 0, z), q = proj(0.8, 0, z - 10); const k = out(a); const m = [lerp(p[0], q[0], k), lerp(p[1], q[1], k)]; stroke([p, m], YEL, 6, a); for (const e of [p, m]) stroke([[e[0] - 16, e[1]], [e[0] + 16, e[1]]], YEL, 6, a); const b = back(seg(t, E.deux, E.deux + 0.28)); if (t < E.deux) pill("?", (p[0] + q[0]) / 2 + 80, (p[1] + q[1]) / 2, k, "#fff"); else pill("2 FEET", (p[0] + q[0]) / 2 + 170, (p[1] + q[1]) / 2, Math.max(0.01, b) * 1.25); } }
  if (st.c === "C" && t > E.leve1 - 0.1 && t < E.toutes) { const a = seg(t, E.leve1 - 0.1, E.leve1 + 0.2), f = a * (1 - seg(t, E.panier - 0.5, E.panier - 0.3)); if (f > 0) { const p = proj(-0.85, 0, 10), q = proj(-0.85, 2, 10); stroke([p, q], "#fff", 7, f); for (const e of [p, q]) stroke([[e[0] - 15, e[1]], [e[0] + 15, e[1]]], "#fff", 7, f); F(800, 40); pill("HER GUESS", (p[0] + q[0]) / 2 - 160, (p[1] + q[1]) / 2, 0.95, "#fff", f); } }
  if (st.c === "C") { const a = back(seg(t, E.dix, E.dix + 0.3)), f = 1 - seg(t, E.toutes - 0.3, E.toutes - 0.05); if (t > E.dix && f > 0) { const p = proj(0.95, 0, 10), q = proj(0.95, 10, 10), k = out(seg(t, E.dix, E.dix + 0.35)), m = [lerp(p[0], q[0], k), lerp(p[1], q[1], k)]; stroke([p, m], YEL, 7, f); for (const e of [p, m]) stroke([[e[0] - 18, e[1]], [e[0] + 18, e[1]]], YEL, 7, f); pill("10 FEET", (p[0] + q[0]) / 2 + 150, lerp(p[1], q[1], 0.62), Math.max(0.01, a) * 1.25, YEL, f);
      const h = seg(t, E.panier + 0.15, E.panier + 0.5); if (h > 0) { const u = proj(0, 10, 10), w = proj(HX + 0.76, 10, 10); stroke([u, [lerp(u[0], w[0], out(h)), lerp(u[1], w[1], out(h))]], YEL, 6, f, [16, 14]); } } }
  if (st.c === "F") { const x = -2.0, a = seg(t, E.uneligne, E.uneligne + 0.2), b = seg(t, E.untrou, E.untrou + 0.2); const br = (z0, z1, k, txt, col) => { if (k <= 0) return; const p = proj(x, 0, z0), q = proj(x, 0, z1), o = out(k), m = [lerp(p[0], q[0], o), lerp(p[1], q[1], o)]; stroke([p, m], col, 7); for (const e of [p, m]) stroke([[e[0] - 15, e[1]], [e[0] + 15, e[1]]], col, 7); pill(txt, (p[0] + q[0]) / 2 - 150, (p[1] + q[1]) / 2, Math.max(0.01, back(k)) * 1.1, col); }; br(-0.2, -10, a, "1 LINE", YEL); br(-10.8, -39.6, b, "1 GAP", "#8fe3ff"); }
  if (st.c === "G") { const T1 = 40 / FT, k = seg(t, E.fonce, E.fonce + T1); const s = 1 + 0.25 * Math.exp(-Math.max(0, t - E.fonce - T1) * 8) * (k >= 1); g.save(); g.translate(W / 2, 560); g.scale(s, s); F(900, 190); g.textAlign = "center"; g.textBaseline = "middle"; g.letterSpacing = "-6px"; g.lineWidth = 26; g.lineJoin = "round"; g.strokeStyle = "rgba(6,9,24,.92)"; const tx = (k * T1).toFixed(2) + " s"; g.strokeText(tx, 0, 0); g.fillStyle = k >= 1 ? "#ff5a4a" : "#fff"; g.fillText(tx, 0, 0); g.restore(); const fl = k >= 1 ? 0.35 * Math.exp(-(t - E.fonce - T1) * 10) : 0; if (fl > 0.01) { g.fillStyle = `rgba(255,60,40,${fl})`; g.fillRect(0, 0, W, H); } }
  if (st.c === "H") { for (let k = 0; k < 7; k++) { const a = seg(t, chiffre(k), chiffre(k) + 0.25); if (a <= 0) continue; const p = proj(-4.5, 0, -k * 40 - 5), s = clamp(1.55 - 0.09 * k, 0.8, 2) * back(a); g.save(); g.translate(p[0] - 26, p[1]); g.scale(s, s); g.fillStyle = YEL; g.beginPath(); g.arc(0, 0, 33, 0, 7); g.fill(); g.fillStyle = "#0c1226"; F(900, 42); g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(String(k + 1), 0, 3); g.restore(); }
    const b = seg(t, E.trois, E.trois + 0.45); if (b > 0) { const p = proj(14.5, 0, 0), q = proj(14.5, 0, -280), o = out(b); stroke([p, [lerp(p[0], q[0], o), lerp(p[1], q[1], o)]], "#8fe3ff", 8); pill("3 SECONDS", (p[0] + q[0]) / 2 + 150, (p[1] + q[1]) / 2, Math.max(0.01, back(b)) * 1.2, "#8fe3ff"); } }
  if (st.c === "I") { const f = 1 - seg(t, E.reprise, E.reprise + 0.25); if (f > 0) for (let k = 0; k < 5; k++) { const a = seg(t, E.fin + 0.45 + 0.19 * k, E.fin + 0.65 + 0.19 * k); const z = -(k + 1) * 40 + st.D - 5; if (a <= 0 || z < -285) continue; const p = proj(-1.6 - 1.1 * k, 0, z), s = clamp(26 / (6.4 - z), 0.0, 1) * 3.2; const sz = clamp(s, 0.8, 1.7) * back(a); g.save(); g.globalAlpha = f; g.translate(p[0], p[1] - 4); g.scale(sz, sz); g.fillStyle = YEL; F(900, 46); g.textAlign = "right"; g.textBaseline = "middle"; g.lineWidth = 9; g.strokeStyle = "rgba(6,9,24,.85)"; g.lineJoin = "round"; g.strokeText(String(k + 1), 0, 0); g.fillText(String(k + 1), 0, 0); g.restore(); } }
  // en-tête
  g.save(); F(800, 31); g.letterSpacing = "1.5px"; g.textBaseline = "middle"; g.textAlign = "left"; const w1 = g.measureText("///").width, w2 = g.measureText("UNDER THE HOOD").width, x0 = (W - w1 - w2 - 4) / 2; g.shadowColor = "rgba(0,0,0,.6)"; g.shadowBlur = 8; g.fillStyle = YEL; g.fillText("///", x0, 276); g.fillStyle = "#fff"; g.fillText("UNDER THE HOOD", x0 + w1 + 4, 276); g.restore();
  if (st.c === "G") tag("IF THE TRUCK STOPS DEAD", 1, "#ff9d8f"); 
  sousTitres(t);
}
window.draw = (t) => { const st = place(t); R.render(S, cam); overlay(t, st); };
window.timeline = () => ({ dur: DUR, events: Object.entries(E).map(([name, t]) => ({ name, t })).concat(lines.filter((l) => l.k > 0 && l.k < 16).map((l) => ({ name: "debout" + l.k, t: standAt(l.k) + 0.3 }))) });
