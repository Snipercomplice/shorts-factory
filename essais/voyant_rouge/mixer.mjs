// Pose la voix sur le film, baisse le fil sonore sous elle, règle le niveau et assemble le fichier final SANS recalculer l'image.
//   node mixer.mjs --voix-dir son/voix            # un fichier audio par phrase, dans l'ordre des lignes de script.json
//   node mixer.mjs --voix voix.mp3 --words words.json   # une seule prise + mots calés ({w, key, start, end}, format du projet)
//   options : --sortie le_voyant_rouge.mp4   --cible -14   (LUFS intégré ; crête limitée à -2 dBFS avant AAC (≤ −1 dBTP après))
// Chaque phrase est placée à son repère « at » ; le script s'arrête si une phrase dépasse « max_end » (elle déborderait du plan).
import { spawnSync } from 'node:child_process';
import fs from 'node:fs'; import path from 'node:path';

const args = process.argv.slice(2), opt = (k, d) => { const i = args.indexOf(k); return i >= 0 && i + 1 < args.length ? args[i + 1] : d; };
const lines = JSON.parse(fs.readFileSync('script.json', 'utf8')).lines, out = opt('--sortie', 'le_voyant_rouge.mp4'), cible = +opt('--cible', -14);
const run = (cmd, a) => { const r = spawnSync(cmd, a, { encoding: 'utf8' }); if (r.status) { console.error(r.stderr.slice(-800)); process.exit(1); } return r; };
const dur = f => +run('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).stdout.trim();
fs.mkdirSync('son/voix_decoupee', { recursive: true });

// 1. une source audio par phrase
let segs;
if (opt('--voix-dir')) {
  const dir = opt('--voix-dir'), files = fs.readdirSync(dir).filter(f => /\.(wav|mp3|aiff|m4a|flac)$/i.test(f)).sort();
  if (files.length !== lines.length) { console.error(`${files.length} fichiers pour ${lines.length} phrases`); process.exit(1); }
  segs = files.map(f => path.join(dir, f));
} else {
  const voix = opt('--voix'), words = JSON.parse(fs.readFileSync(opt('--words'), 'utf8'));
  segs = lines.map(l => {
    const w = words.filter(x => x.key === l.key); if (!w.length) { console.error('aucun mot calé pour la phrase ' + l.key); process.exit(1); }
    const a = Math.max(0, Math.min(...w.map(x => x.start)) - 0.06), b = Math.max(...w.map(x => x.end)) + 0.14, f = `son/voix_decoupee/${l.key}.wav`;
    run('ffmpeg', ['-v', 'error', '-y', '-ss', String(a), '-to', String(b), '-i', voix, '-af', 'afade=t=in:d=0.02,areverse,afade=t=in:d=0.04,areverse', f]); return f;
  });
}

// 2. chaque phrase tient-elle dans son plan ?
let ok = true;
lines.forEach((l, i) => { const end = l.at + dur(segs[i]), fit = end <= l.max_end; if (!fit) ok = false;
  console.log(`${l.key.padEnd(8)} ${l.at.toFixed(2)} → ${end.toFixed(2)} s (limite ${l.max_end}) ${fit ? 'ok' : 'DÉBORDE'}`); });
if (!ok) { console.error('Une phrase déborde de son plan : refaire la prise plus vive, raccourcir le texte, ou allonger le plan (rendre.mjs --from/--to).'); process.exit(2); }

// 3. voix placée, fil sonore abaissé sous la voix (compression latérale), mélange à plat
const inputs = ['-i', 'son/fil_sonore.wav', ...segs.flatMap(s => ['-i', s])];
const place = lines.map((l, i) => `[${i + 1}:a]aresample=48000,aformat=channel_layouts=stereo,adelay=${Math.round(l.at * 1000)}:all=1[v${i}]`).join(';');
const graph = `${place};${lines.map((_, i) => `[v${i}]`).join('')}amix=inputs=${lines.length}:normalize=0:duration=longest,apad=whole_dur=34,asplit[vo][cle];` +
  `[0:a][cle]sidechaincompress=threshold=0.02:ratio=6:attack=15:release=350[fond];[fond][vo]amix=inputs=2:normalize=0:duration=first[mix]`;
run('ffmpeg', ['-v', 'error', '-y', ...inputs, '-filter_complex', graph, '-map', '[mix]', '-t', '34', 'son/mix_brut.wav']);

// 4. niveau : gain fixe vers la cible (pas de normalisation dynamique, qui gonflerait le silence voulu), puis limiteur
const mes = run('ffmpeg', ['-nostats', '-i', 'son/mix_brut.wav', '-af', 'ebur128', '-f', 'null', '-']).stderr;
const I = +mes.match(/I:\s+(-?[0-9.]+) LUFS/g).pop().match(/-?[0-9.]+/)[0], gain = cible - I;
run('ffmpeg', ['-v', 'error', '-y', '-i', 'son/mix_brut.wav', '-af', `volume=${gain.toFixed(2)}dB,alimiter=limit=0.78:attack=2:release=60:level=disabled`, 'son/mix_final.wav']);

// 5. assemblage : l'image est copiée telle quelle
run('ffmpeg', ['-v', 'error', '-y', '-i', 'film_muet.mp4', '-i', 'son/mix_final.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-shortest', '-movflags', '+faststart', out]);
const fin = run('ffmpeg', ['-nostats', '-i', out, '-af', 'ebur128=peak=true', '-f', 'null', '-']).stderr;
console.log(`${out} : ${fin.match(/I:\s+-?[0-9.]+ LUFS/g).pop()} · ${fin.match(/Peak:\s+-?[0-9.]+ dBFS/g).pop()} · gain appliqué ${gain.toFixed(1)} dB`);
