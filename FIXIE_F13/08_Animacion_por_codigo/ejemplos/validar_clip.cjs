'use strict';
const fs = require('node:fs');
const E = require('../fixie-engine.js'), data = require('../fixie-data.js');
const [, , file, requested = '0'] = process.argv;
if (!file) {console.error('Uso: node validar_clip.cjs ruta.json [tiempo]'); process.exitCode = 1;}
else {
  try {
    const clip = JSON.parse(fs.readFileSync(file, 'utf8'));
    const normalized = E.normalizeClip(clip, data);
    console.log(JSON.stringify({valid: true, seconds: normalized.seconds, fps: normalized.fps, time: Number(requested), state: E.sampleClip(clip, Number(requested), data)}, null, 2));
  } catch (error) {console.error(error.message); process.exitCode = 1;}
}
