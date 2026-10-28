// Regroupe la scène hologramme (three.js + modules) en un seul script classique pour la page HyperFrames.
//   node studio/holo3d/bundle.mjs build/<id>/runtime/elements/zz_holo3d.js
import { build } from "esbuild";
import path from "node:path";
import { fileURLToPath } from "node:url";
const here = path.dirname(fileURLToPath(import.meta.url));
const out = process.argv[2];
if (!out) throw new Error("sortie manquante");
await build({ entryPoints: [path.join(here, "src/index.js")], bundle: true, format: "iife", outfile: out, minify: false, target: "chrome120",
  logLevel: "error", absWorkingDir: path.join(here, "..") });
