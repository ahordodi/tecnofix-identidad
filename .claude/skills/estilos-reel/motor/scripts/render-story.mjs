#!/usr/bin/env node
// Render the rocket story in the style of one, several or all packs.
//
//   node scripts/render-story.mjs cut-paper --sheet look.jpg       12 moments on one contact sheet (look at this first)
//   node scripts/render-story.mjs cut-paper --stills               preview.png, thumb.jpg and storyboard.jpg in the pack folder
//   node scripts/render-story.mjs cut-paper --video                showcase/rocket/cut-paper.mp4 with sound
//   node scripts/render-story.mjs --all --stills --video --jobs 4  everything
//   node scripts/render-story.mjs --family paper-and-print --video one family        --missing  only packs without a video
//   --scale 1.5 --out out/hd   draw at 1080 x 1920 and write the videos to another folder
import { existsSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { loadPacks, ROOT } from '../catalog/index.mjs';
import { openPage } from './lib/chrome.mjs';
import { cuesToWav, encodeVideo, ffmpeg, place, sheet, tempDir } from './lib/encode.mjs';
import '../story/rocket.js';

const argv = process.argv.slice(2), has = (n) => argv.includes(n), opt = (n, d = null) => { const i = argv.indexOf(n); return i >= 0 ? argv[i + 1] : d; }, STORY = globalThis.ROCKET_STORY;
const valued = ['--sheet', '--jobs', '--family', '--at', '--scale', '--out'], names = argv.filter((a, i) => !a.startsWith('--') && !valued.includes(argv[i - 1]));
const all = loadPacks(), unknown = names.filter((n) => !all.some((p) => p.id === n)); if (unknown.length) { console.error('unknown pack: ' + unknown.join(', ')); process.exit(2); }
let packs = has('--all') ? all : all.filter((p) => names.includes(p.id) || (opt('--family') && p.family === opt('--family')));
const video = (p) => join(opt('--out', join(ROOT, 'showcase', 'rocket')), p.id + '.mp4'); if (has('--missing')) packs = packs.filter((p) => !existsSync(video(p)));
if (!packs.length || !['--sheet', '--stills', '--video'].some(has)) { console.log('usage: node scripts/render-story.mjs <pack id ...> | --family name | --all   --sheet file.jpg [--at 1,5,9] | --stills | --video   [--jobs 4] [--missing] [--cpu] [--scale 1.5 --out folder]'); process.exit(packs.length ? 2 : 0); }

const SCALE = +opt('--scale', 1), PLAYER = join(ROOT, 'showcase', 'player.html'), jobs = Math.min(parseInt(opt('--jobs', 3), 10), packs.length), work = tempDir(), sheets = [], failed = [];
// the moment of each beat that shows what the brief says must be on screen
const KEY = [2.6, 3.0, 2.9, 2.6, 2.75, 3.2].map((u, i) => i * STORY.beat + u), times = opt('--at')?.split(',').map(Number) || KEY.flatMap((t, i) => [i * STORY.beat + [0.9, 1.4, 0.7, 1.0, 1.35, 1.0][i], t]);

async function one(pack) {
  const t0 = Date.now(); let tab = await openPage(PLAYER, { query: `pack=${pack.family}/${pack.id}&scale=${SCALE}`, gpu: !has('--cpu') });
  const grab = async (time, type = 'image/jpeg') => Buffer.from(await tab.evaluate(`(async () => { await window.renderAt(${time}); return document.getElementById('c').toDataURL('${type}', 0.94).split(',')[1]; })()`), 'base64');
  try {
    if (has('--sheet')) for (const [i, t] of times.entries()) { const f = join(work.dir, `${pack.id}-${i}.jpg`); writeFileSync(f, await grab(t)); sheets.push([packs.indexOf(pack), i, f]); }
    if (has('--stills')) {
      const dir = join(ROOT, 'styles', pack.family, pack.id), hero = pack.direction?.hero ?? KEY[2], tiles = [];
      const at = (n) => join(work.dir, `${pack.id}-${n}`); writeFileSync(at('preview.png'), await grab(hero, 'image/png')); for (const [i, t] of KEY.entries()) { const f = join(work.dir, `${pack.id}-k${i}.jpg`); writeFileSync(f, await grab(t)); tiles.push(f); }
      sheet(tiles, at('storyboard.jpg'), { cols: 6, cell: [270, 480], gap: 6 }); ffmpeg(['-i', at('preview.png'), '-vf', 'scale=360:-1:flags=lanczos', '-q:v', '4', at('thumb.jpg')]);
      for (const n of ['preview.png', 'thumb.jpg', 'storyboard.jpg']) await place(at(n), join(dir, n));
    }
    if (has('--video')) {
      const meta = JSON.parse(await tab.evaluate('JSON.stringify(window.SHOWCASE)')), wav = cuesToWav(meta.cues, meta.duration, join(work.dir, pack.id + '.wav'));
      await encodeVideo({ frames: meta.duration * meta.fps, fps: meta.fps, duration: meta.duration, out: video(pack), audio: wav, crf: SCALE > 1 ? 20 : 27, maxrate: SCALE > 1 ? null : '800k', frame: (i) => grab(i / meta.fps) });
    }
    console.log(`ok    ${pack.id}  ${((Date.now() - t0) / 1000).toFixed(0)}s`);
  } finally { await tab.close(); }
}
const queue = [...packs]; await Promise.all(Array.from({ length: jobs }, async () => { for (let p; (p = queue.shift()); ) try { await one(p); } catch (e) { failed.push(p.id); console.error(`FAIL  ${p.id}  ${e.message}`); } }));
if (has('--sheet') && sheets.length) { sheet(sheets.sort((a, b) => a[0] - b[0] || a[1] - b[1]).map((s) => s[2]), opt('--sheet'), { cols: times.length > 8 ? times.length : 6, cell: times.length > 8 ? [200, 356] : [270, 480], gap: 5, quality: 3 }); console.log('sheet', opt('--sheet')); }
work.done(); console.log(`${packs.length - failed.length}/${packs.length} rendered${failed.length ? '; failed: ' + failed.join(', ') : ''}`); process.exit(failed.length ? 1 : 0);
