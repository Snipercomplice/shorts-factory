// Post-traitement : bloom (UnrealBloomPass) + passe « HUD » (aberration chromatique très légère,
// scanlines très légères, vignette, flash blanc) + OutputPass (AgX + sRGB).
import * as THREE from "three";
import { EffectComposer } from "three/examples/jsm/postprocessing/EffectComposer.js";
import { RenderPass } from "three/examples/jsm/postprocessing/RenderPass.js";
import { UnrealBloomPass } from "three/examples/jsm/postprocessing/UnrealBloomPass.js";
import { ShaderPass } from "three/examples/jsm/postprocessing/ShaderPass.js";
import { OutputPass } from "three/examples/jsm/postprocessing/OutputPass.js";

const HudShader = {
  uniforms: { tDiffuse: { value: null }, uFlash: { value: 0 }, uAberr: { value: 0.006 }, uScan: { value: 0.035 },
    uVignette: { value: 0.55 }, uRes: { value: new THREE.Vector2(1080, 1920) }, uFade: { value: 0 } },
  vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
  fragmentShader: `
    uniform sampler2D tDiffuse; uniform float uFlash, uAberr, uScan, uVignette, uFade; uniform vec2 uRes; varying vec2 vUv;
    void main(){
      vec2 d = vUv - 0.5; float r2 = dot(d, d);
      float ab = uAberr * r2;
      vec3 c;
      c.r = texture2D(tDiffuse, vUv + d * ab).r;
      c.g = texture2D(tDiffuse, vUv).g;
      c.b = texture2D(tDiffuse, vUv - d * ab).b;
      float scan = 1.0 - uScan * (0.5 + 0.5 * sin(vUv.y * uRes.y * 1.4));
      c *= scan;
      c *= 1.0 - uVignette * smoothstep(0.18, 0.95, r2 * 2.2);
      c = mix(c, vec3(1.0), uFlash);
      c *= 1.0 - uFade;
      gl_FragColor = vec4(c, 1.0);
    }`,
};

export class Post {
  constructor(renderer, scene, camera, w, h, p = {}) {
    this.composer = new EffectComposer(renderer);
    this.composer.setSize(w, h);
    this.composer.addPass(new RenderPass(scene, camera));
    this.bloom = new UnrealBloomPass(new THREE.Vector2(w, h), p.bloom ?? 0.35, p.bloom_radius ?? 0.2, p.bloom_threshold ?? 1.25);
    this.composer.addPass(this.bloom);
    this.hud = new ShaderPass(HudShader);
    this.hud.uniforms.uRes.value.set(w, h);
    this.hud.uniforms.uAberr.value = p.aberration ?? 0.006;
    this.hud.uniforms.uScan.value = p.scanlines ?? 0.035;
    this.hud.uniforms.uVignette.value = p.vignette ?? 0.55;
    this.composer.addPass(new OutputPass());
    this.composer.addPass(this.hud);
  }
  render(flash, fade, bloom) {
    this.hud.uniforms.uFlash.value = flash;
    this.hud.uniforms.uFade.value = fade;
    if (bloom != null) this.bloom.strength = bloom;
    this.composer.render();
  }
}
