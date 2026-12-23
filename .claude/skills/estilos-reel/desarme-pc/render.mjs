import { openPage } from '/home/user/tecnofix-identidad/.claude/skills/estilos-reel/motor/scripts/lib/chrome.mjs'; import { spawn } from 'node:child_process'; import { writeFileSync } from 'node:fs';
const [,, a, b, out] = process.argv; const t = await openPage('index.html', { size: [1080, 1920], timeout: 90000 });
writeFileSync('sfx.json', JSON.stringify(await t.evaluate('({sfx:window.SFX,dur:Math.round(window.SHOWCASE.duration*30)})')));
const ff = spawn('ffmpeg', ['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p','-threads','1',out], { stdio: ['pipe','inherit','inherit'] });
for (let f = +a; f < +b; f++) { const d = await t.evaluate(`(()=>{window.renderAt(${f}/30);return document.getElementById('c').toDataURL('image/jpeg',.97).split(',')[1]})()`); if (!ff.stdin.write(Buffer.from(d,'base64'))) await new Promise((r) => ff.stdin.once('drain', r)); if (f % 50 === 0) console.log(out, f); }
ff.stdin.end(); await new Promise((r) => ff.on('close', r)); await t.close(); console.log(out, 'fin');
