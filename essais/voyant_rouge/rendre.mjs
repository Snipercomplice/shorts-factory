// Rend une scène film-canvas (window.draw(t), window.DUR) en MP4 muet, sans dépendance : Chrome installé + ffmpeg.
//   node rendre.mjs film.html sortie.mp4 [--fps 30] [--from 0] [--to DUR] [--frames 1.5,6,20 --out dossier]
// Une seule session Chrome pilotée par le protocole de débogage ; chaque image est lue sur le canvas (PNG).
// --from/--to rend un seul passage : une correction locale ne recalcule pas tout le film.
import { spawn } from 'node:child_process';
import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os';

const args = process.argv.slice(2), [html, out] = args;
const opt = (k, d) => { const i = args.indexOf(k); return i > 0 && i + 1 < args.length ? args[i + 1] : d; };
if (!html || !out) { console.error('usage : node rendre.mjs film.html sortie.mp4 [--fps 30] [--from a --to b] [--frames t1,t2 --out dossier]'); process.exit(2); }
const fps = +opt('--fps', 30);
const CH = process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const m = fs.readFileSync(html, 'utf8').match(/<canvas[^>]*width="(\d+)"[^>]*height="(\d+)"/), W = +m[1], H = +m[2];
const port = 9400 + (process.pid % 400), prof = fs.mkdtempSync(path.join(os.tmpdir(), 'chr_rendu_'));
const chrome = spawn(CH, [...(process.getuid?.() === 0 ? ['--no-sandbox'] : []), '--headless=new', '--disable-gpu', '--hide-scrollbars', `--remote-debugging-port=${port}`, `--user-data-dir=${prof}`, `--window-size=${W},${H}`, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let page;
for (let i = 0; i < 60 && !page; i++) { try { page = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page'); } catch {} if (!page) await sleep(200); }
if (!page) { chrome.kill(); console.error('Chrome ne répond pas'); process.exit(1); }
const ws = new WebSocket(page.webSocketDebuggerUrl); await new Promise(r => ws.addEventListener('open', r));
let id = 0; const wait = new Map();
ws.addEventListener('message', e => { const d = JSON.parse(e.data); if (d.id && wait.has(d.id)) { wait.get(d.id)(d); wait.delete(d.id); } });
const send = (method, params = {}) => new Promise(r => { const i = ++id; wait.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async expression => { const r = await send('Runtime.evaluate', { expression, returnByValue: true }); if (r.result.exceptionDetails) throw new Error(r.result.exceptionDetails.text + ' ' + (r.result.exceptionDetails.exception?.description || '')); return r.result.result.value; };
await send('Page.enable');
await send('Page.navigate', { url: 'file://' + path.resolve(html) + '?t=0' });
for (let i = 0; i < 50; i++) { if (await ev('typeof window.draw === "function" && window.DUR')) break; await sleep(100); }
const DUR = await ev('window.DUR');
const frame = async t => Buffer.from((await ev(`(window.draw(${t}), document.querySelector('canvas').toDataURL('image/png'))`)).split(',')[1], 'base64');

const frames = opt('--frames', null);
if (frames) {
  const dir = opt('--out', path.dirname(out)); fs.mkdirSync(dir, { recursive: true });
  for (const t of frames.split(',').map(Number)) fs.writeFileSync(path.join(dir, `t${t.toFixed(2).replace('.', '_')}.png`), await frame(t));
} else {
  const from = +opt('--from', 0), to = +opt('--to', DUR), n = Math.round((to - from) * fps), t0 = Date.now();
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-vcodec', 'png', '-r', String(fps), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
    '-crf', '16', '-preset', 'medium', '-g', String(fps * 2), '-keyint_min', String(fps * 2), '-sc_threshold', '0', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < n; i++) { const buf = await frame(from + i / fps); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
  console.log(`${out} : ${n} images à ${fps} i/s en ${((Date.now() - t0) / 1000).toFixed(0)} s`);
}
ws.close(); chrome.kill();
