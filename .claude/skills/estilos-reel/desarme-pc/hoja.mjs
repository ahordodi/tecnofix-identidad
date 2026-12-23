import { openPage } from '/home/user/tecnofix-identidad/.claude/skills/estilos-reel/motor/scripts/lib/chrome.mjs'; import { writeFileSync } from 'node:fs';
const [,, lista, dir] = process.argv; const t = await openPage('index.html', { size: [1080, 1920], timeout: 50000 }); const t0 = Date.now(); const L = lista.split(',');
for (const f of L) { const d = await t.evaluate(`(()=>{window.renderAt(${f}/30);return document.getElementById('c').toDataURL('image/jpeg',.9).split(',')[1]})()`); writeFileSync(`${dir}/f${f.padStart(4,'0')}.jpg`, Buffer.from(d,'base64')); }
console.log('s/cuadro', ((Date.now()-t0)/1000/L.length).toFixed(2)); await t.close();
