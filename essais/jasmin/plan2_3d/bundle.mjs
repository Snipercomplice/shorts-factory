// Regroupe la scène 3D du plan 2 (three.js) en page HTML autonome pour tools/rendu_html.mjs --gl.
//   node essais/jasmin/plan2_3d/bundle.mjs build/jasmin/plan2_3d.html
import { createRequire } from "node:module"; const { build } = createRequire(import.meta.url)("../../../studio/node_modules/esbuild/lib/main.js"); import fs from "node:fs"; import path from "node:path"; import { fileURLToPath } from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url)); const out = process.argv[2]; if (!out) throw new Error("sortie manquante");
const js = path.resolve(path.dirname(out), "plan2_3d.bundle.js");
await build({ entryPoints: [path.join(here, "src.js")], bundle: true, format: "iife", outfile: js, minify: false, target: "chrome120", logLevel: "error",
  absWorkingDir: path.join(here, "..", "..", "..", "studio"), nodePaths: [path.join(here, "..", "..", "..", "studio", "node_modules")] });
fs.writeFileSync(out, `<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;background:#000}canvas{display:block}</style></head><body>
<canvas id="c" width="1080" height="1920"></canvas><script src="${path.basename(js)}"></script></body></html>`);
console.log(out);
