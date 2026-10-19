// Prépare le dossier de rendu : bibliothèques, polices, et data.js tiré de ../scene_air.json
import fs from "node:fs";
fs.mkdirSync("vendor", { recursive: true });
fs.mkdirSync("assets/fonts", { recursive: true });
fs.copyFileSync("node_modules/gsap/dist/gsap.min.js", "vendor/gsap.min.js");
fs.copyFileSync("node_modules/@hyperframes/shader-transitions/dist/index.global.js", "vendor/index.global.js");
const FONTS = process.env.INTER_DIR || "/usr/share/fonts/opentype/inter";
for (const f of ["InterDisplay-Bold.otf", "InterDisplay-ExtraBold.otf", "InterDisplay-Black.otf"])
  fs.copyFileSync(`${FONTS}/${f}`, `assets/fonts/${f}`);
const s = JSON.parse(fs.readFileSync("../scene_air.json", "utf8"));
fs.writeFileSync("data.js", "window.SCENE = " + JSON.stringify(s) + ";\n");
