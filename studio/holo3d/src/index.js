// Élément HyperFrames « holo3d » : fond 3D de tout l'épisode (une seule scène three.js), piloté par
// une liste de plans 3D dans episode.json → "background": { "type": "holo3d", "shots": [...] }.
// Chaque image est une fonction pure du temps t : seek avant/arrière identique, rendu reproductible.
// Le rendu attend le modèle (événement hf-seek + waitUntil) : HyperFrames ne capture jamais une image vide.
import * as THREE from "three";
import { RoomEnvironment } from "three/examples/jsm/environments/RoomEnvironment.js";
import { RGBELoader } from "three/examples/jsm/loaders/RGBELoader.js";
import { GroundedSkybox } from "three/examples/jsm/objects/GroundedSkybox.js";
import { loadCar, setCar } from "./car.js";
import { Air } from "./air.js";
import { Flow } from "./flow.js";
import { Env } from "./env.js";
import { Post } from "./post.js";
import { placeCamera } from "./camera.js";
import { makeDummies, setDummies, animParam } from "./dummy.js";
import { makeReel, setReel } from "./reel.js";
import { makeDiff, setDiff } from "./diff.js";
import { makeTurn, setTurn } from "./turn.js";
import { clamp, ease, remap, speedAt, decay, lerp } from "./util.js";

const DEFAULTS = { flow: 0, flow_open: 0, flow_speed: 2.2, look: "solid", focus: [], window: 0, window_dur: 0.7, lights: 0.35, air: 0, air_speed: 11, swirl: 0, cold: 0, heat: 0, exhaust: 0, exhaust_hot: 0,
  tunnel: 0, city: 0, wall: 0, grid: 0.5, pool: 0.7, drift: 0.6, move: "soft", exposure: 1, bloom: null, scan_dur: 0.9, ac: 0, pulse: 0, rim: 1, key: 1, reflect: 0.32 };

HF.el.holo3d = {
  mount(layer, p) {
    const W = 1080, H = 1920, scale = p.scale ?? 1;
    const canvas = HF.h("canvas", { width: Math.round(W * scale), height: Math.round(H * scale), style: { position: "absolute", left: 0, top: 0, width: W + "px", height: H + "px" } }, layer);
    const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true, alpha: false, powerPreference: "high-performance" });
    renderer.setPixelRatio(1);
    renderer.setSize(Math.round(W * scale), Math.round(H * scale), false);
    renderer.toneMapping = THREE.AgXToneMapping;
    renderer.toneMappingExposure = p.exposure ?? 1.1;
    renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    renderer.localClippingEnabled = true;
    const theme = { accent: HF.theme.yellow || "#FF6B1A", cool: HF.theme.cyan || "#38d6ff", bg: HF.theme.bg };
    const scene = new THREE.Scene();
    const bgc = document.createElement("canvas"); bgc.width = 270; bgc.height = 480;
    const g2 = bgc.getContext("2d"); g2.fillStyle = theme.bg; g2.fillRect(0, 0, 270, 480);
    const rg = g2.createRadialGradient(135, 250, 10, 135, 250, 300);
    const gl = p.bg_glow ?? 1; rg.addColorStop(0, `rgba(255,120,50,${0.22 * gl})`); rg.addColorStop(0.35, `rgba(60,40,30,${0.18 * gl})`); rg.addColorStop(1, "rgba(0,0,0,0)");
    g2.fillStyle = rg; g2.fillRect(0, 0, 270, 480);
    const bgTex = new THREE.CanvasTexture(bgc); bgTex.colorSpace = THREE.SRGBColorSpace;
    scene.background = bgTex;
    scene.fog = new THREE.FogExp2(new THREE.Color(theme.bg), p.fog ?? 0.018);
    const pmrem = new THREE.PMREMGenerator(renderer);
    scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
    scene.environmentIntensity = p.env ?? 0.55;
    const camera = new THREE.PerspectiveCamera(48, W / H, 0.1, 200);
    const env = new Env(scene, theme, { w: Math.round(W * scale / 2), h: Math.round(H * scale / 2), fill: p.fill, rim_color: p.rim_color, wall_color: p.wall_color, building_color: p.building_color, wall_solid: p.wall_solid }), air = new Air(scene, theme), flow = new Flow(scene, theme);
    const post = new Post(renderer, scene, camera, Math.round(W * scale), Math.round(H * scale), p);
    const shots = (p.shots || []).slice().sort((a, b) => a.at - b.at);
    if (!shots.length || shots[0].at > 0) shots.unshift({ id: "_debut", at: 0, cam: "hero" });
    const total = HF.ep.total;
    let car = null, reel = null, diff = null, turn = null, lastT = -1;
    const anchors = {}; HF.holo3d = { anchors, after: [], draw: null, ready: null, scene, renderer, camera, env, air, post, dbg: {} };

    const carReady = loadCar("assets/models/" + (p.model || "CarConcept.glb"), theme, { variant: p.variant, length: p.length }).then((c) => {
      car = c; scene.add(c.group, c.xray, c.scan);
      if (p.dummies) makeDummies(c, theme, p.dummies);
      if (p.reel) { reel = makeReel(theme); scene.add(reel.group); Object.assign(c.parts, reel.parts); }
      if (p.diff) { diff = makeDiff(theme); scene.add(diff.group); Object.assign(c.parts, diff.parts); }
      if (p.turn) turn = makeTurn(c, scene, theme);
      env.key.target.position.set(0, 0.5, 0); env.rim1.target.position.set(0, 0.8, 0); env.rim2.target.position.set(0, 0.8, 0);
    });
    // décor photo (ép. 9) : HDRI Poly Haven (CC0) en ciel posé au sol + éclairage d'environnement ; remplace le cyclorama
    let backdrop = Promise.resolve();
    if (p.backdrop) backdrop = new RGBELoader().loadAsync("assets/models/" + p.backdrop).then((tex) => {
      tex.mapping = THREE.EquirectangularReflectionMapping;
      const rot = (p.backdrop_rot ?? 0) * Math.PI / 180, hgt = p.backdrop_height ?? 2.2;
      scene.environment = pmrem.fromEquirectangular(tex).texture; scene.environmentRotation.y = rot;
      scene.environmentIntensity = p.backdrop_env ?? 0.9;
      const sky = new GroundedSkybox(tex, hgt, p.backdrop_radius ?? 70); sky.position.y = hgt - 0.01; sky.rotation.y = -rot;
      sky.material.toneMapped = true; scene.add(sky);
      env.floor.visible = false; scene.fog = null;
      // ombre de contact sous la voiture (dégradé radial sombre qui suit la voiture)
      const cv = document.createElement("canvas"); cv.width = cv.height = 256; const g = cv.getContext("2d");
      const gr = g.createRadialGradient(128, 128, 10, 128, 128, 128); gr.addColorStop(0, "rgba(0,0,0,0.78)"); gr.addColorStop(0.55, "rgba(0,0,0,0.45)"); gr.addColorStop(1, "rgba(0,0,0,0)");
      g.fillStyle = gr; g.fillRect(0, 0, 256, 256); const st = new THREE.CanvasTexture(cv);
      env.blob = new THREE.Mesh(new THREE.PlaneGeometry(5.6, 2.6), new THREE.MeshBasicMaterial({ map: st, transparent: true, depthWrite: false }));
      env.blob.rotation.x = -Math.PI / 2; env.blob.position.y = 0.01; scene.add(env.blob);
    });
    const ready = Promise.all([carReady, backdrop]);
    HF.holo3d.ready = ready;

    // état d'un plan 3D à l'instant t (héritage des valeurs par défaut, transitions internes au plan)
    function stateAt(t) {
      let i = 0; while (i + 1 < shots.length && shots[i + 1].at <= t) i++;
      const sh = { ...DEFAULTS, ...shots[i] }, end = i + 1 < shots.length ? shots[i + 1].at : total, u = t - sh.at;
      const s = { shot: sh, end };
      // vitre : vers la cible à window_at (sinon dès le début du plan), en window_dur
      const w0 = sh.window_from ?? (i > 0 ? (shots[i - 1].window ?? DEFAULTS.window) : 0);
      const wa = sh.window_at ?? sh.at;
      s.window = lerp(w0, sh.window, ease.inout((t - wa) / sh.window_dur));
      // balayage hologramme : la ligne monte de 0 à la hauteur de la voiture
      if (sh.scan_at != null && car) {
        const k = clamp((t - sh.scan_at) / sh.scan_dur);
        if (k > 0 && k < 1) s.scan = { y: ease.out3(k) * (car.height + 0.02), from: sh.scan_from || "solid" };
        s.look = k >= 1 ? (sh.scan_from === "xray" ? "solid" : "xray") : k <= 0 ? (sh.scan_from === "xray" ? "xray" : "solid") : sh.look;
        if (sh.scan_from === "xray") { s.look = k >= 1 ? "solid" : "xray"; } else { s.look = k >= 1 ? "xray" : "solid"; }
        if (k > 0 && k < 1) s.look = sh.look;
      } else s.look = sh.look;
      s.focus = sh.focus;
      // montée progressive de l'air / des effets au début du plan (fx_in secondes)
      const fin = sh.fx_in != null ? ease.soft(u / sh.fx_in) : 1;
      s.air = sh.air * fin; s.swirl = sh.swirl * (sh.swirl_at != null ? ease.soft((t - sh.swirl_at) / (sh.fx_in || 0.5)) : fin); s.cold = sh.cold * fin; s.heat = sh.heat * fin; s.exhaust = sh.exhaust; s.exhaust_hot = sh.exhaust_hot;
      s.air_speed = sh.air_speed; s.lights = sh.lights * (sh.lights_at != null ? ease.soft((t - sh.lights_at) / 0.3) : 1); s.tunnel = sh.tunnel; s.city = sh.city; s.wall = sh.wall; s.grid = sh.grid; s.pool = sh.pool; s.rim = sh.rim;
      s.pulse = sh.pulse ? 0.5 + 0.5 * Math.sin(t * 9) : 0;
      s.ac = sh.ac;
      // lignes d'air (v3) : flow monte avec fx_in ; flow_open monte à flow_open_at (sinon début du plan) en 0,8 s
      s.flow = sh.flow * fin;
      const fo0 = sh.flow_open_from ?? 0, foa = sh.flow_open_at ?? sh.at;
      s.flow_open = lerp(fo0, sh.flow_open, ease.inout((t - foa) / 0.8));
      // ralentis : temps particules + facteur instantané
      const slows = (sh.slow || []).map((x) => ({ at: x.at ?? sh.at, dur: x.dur ?? 1, factor: x.factor ?? 0.15 }));
      s.tp = remap(t, slows); s.speedK = speedAt(t, slows);
      // déplacement : la voiture roule vers +x à partir de drive_at (m/s), roues qui tournent
      const dv = sh.drive ?? 0, da = sh.drive_at ?? sh.at;
      s.x = (sh.x ?? 0) + (dv ? dv * Math.max(0, Math.min(t, sh.stop_at ?? Infinity) - da) : 0);   // x : décalage fixe ; stop_at : la voiture s'arrête (mur)
      const roll = (sh.wheels ?? (sh.air ? sh.air_speed : 0)) + dv;
      // vitesse de rotation plafonnée à 8 rad/s : au-delà, effet stroboscopique (jantes à 5 branches qui semblent tourner à l'envers)
      s.wheel_angle = car ? Math.min(8, roll / Math.max(0.2, car.wheelR)) * s.tp : 0;
      s.pulley_angle = s.tp * 30 * (sh.ac || 0);
      s.flash = decay(t, sh.flash_at, 0.06) * (sh.flash ?? 0.9);
      s.fade = sh.fade_in ? 1 - ease.out3(u / sh.fade_in) : 0;
      if (sh.fade_out) s.fade = Math.max(s.fade, ease.out3((t - (end - sh.fade_out)) / sh.fade_out));
      s.exposure = sh.exposure; s.bloom = sh.bloom;
      // mannequins (ép. 7) : lunge / push / belt vont vers la cible du plan depuis celle du plan précédent
      s.dummy = sh.dummy ?? 0;
      for (const k of ["lunge", "push", "belt", "fire", "wind", "give"]) s[k] = animParam(sh, k, i > 0 ? shots[i - 1][k] : 0, t);
      s.reel = sh.reel ?? 0;
      s.diff = sh.diff ?? 0;
      return s;
    }

    function draw(t) {
      if (!car) return;
      const s = stateAt(t);
      setCar(car, { cut_z: s.shot.cut_z, hide: s.shot.hide, look: s.look, focus: s.focus, window: s.window, lights: s.lights, scan: s.scan, wheel_angle: s.wheel_angle, x: s.x, ac: s.ac, pulley_angle: s.pulley_angle, pulse: s.pulse, cabin: Math.max(s.window, s.cold, s.swirl), t });
      setDummies(car, { ...s, dummy_focus: s.shot.dummy_focus_at == null || t >= s.shot.dummy_focus_at ? s.shot.dummy_focus : null });   // la pièce devient orange quand la voix la nomme
      if (reel) setReel(reel, { reel: s.reel, fire: s.fire, wind: s.wind, give: s.give, reel_focus: s.shot.reel_focus });
      if (diff) setDiff(diff, { ...s.shot, t: s.tp, t_abs: t, at: s.shot.at, diff_focus: s.shot.diff_focus_at == null || t >= s.shot.diff_focus_at ? s.shot.diff_focus : null });
      car.group.visible = !(s.reel > 0.5 || s.diff > 0.5);   // plans « enrouleur » / « différentiel » : la pièce seule, comme un schéma
      if (turn) setTurn(turn, s.shot, s.tp, car.group.visible);
      flow.set(s.tp, { flow: s.flow, flow_open: s.flow_open, speed: s.shot.flow_speed, x: s.x });
      air.set(s.tp, { air: s.air, air_speed: s.air_speed, swirl: s.swirl, cold: s.cold, heat: s.heat, exhaust: s.exhaust, exhaust_hot: s.exhaust_hot, car_x: s.x });
      env.set({ tunnel: s.tunnel, city: s.city, wall: s.wall, grid: s.grid, pool: s.pool, rim: s.rim, t, platform: s.shot.platform ?? 1, lights_k: s.shot.key, reflect: s.shot.reflect });
      env.pool.position.x = s.x; if (env.blob) env.blob.position.x = s.x;
      placeCamera(camera, s.shot, t, s.end);
      renderer.toneMappingExposure = (p.exposure ?? 1.1) * s.exposure;
      if (HF.holo3d.dbg.nopost) { renderer.render(scene, camera); } else post.render(s.flash, s.fade, s.bloom ?? p.bloom ?? 0.35);
      // ancres 2D (px) des pièces, pour les étiquettes HUD
      const v = new THREE.Vector3();
      for (const [key, objs] of Object.entries(car.parts)) {
        new THREE.Box3().setFromObject(objs[0]).getCenter(v).project(camera);
        anchors[key] = { x: (v.x * 0.5 + 0.5) * W, y: (-v.y * 0.5 + 0.5) * H, visible: v.z < 1 };
      }
      for (const f of HF.holo3d.after) f(t, anchors);
      lastT = t;
    }
    HF.holo3d.draw = (t) => ready.then(() => draw(t));
    window.addEventListener("hf-seek", (e) => { const t = e.detail.time; e.detail.waitUntil(ready.then(() => { if (t !== lastT) draw(t); })); });
    HF.onTick((t) => { if (car && t !== lastT) draw(t); });
    return null;
  },
};
