/* TECNOFIX · Desarme 3D de una PC. Código propio sobre three.js r160 (MIT). Todo es función del tiempo: renderAt(segundos).
   Coordenadas de la PC: x hacia el frente, y hacia arriba con la torre parada, z hacia la tapa lateral. Acostada, z apunta al techo. */
(() => {
const T = THREE, W = 1080, H = 1920, FPS = 30, { sin, cos, PI, min, max, abs, hypot, floor, exp } = Math, TAU = PI * 2;
const TINTA = '#142C3A', NAR = '#F08A25', MAR = '#F7F4ED';
const cl = (v, a = 0, b = 1) => min(b, max(a, v)), lerp = (a, b, t) => a + (b - a) * t, seg = (f, a, d) => cl((f - a) / d);
const io = (t) => t * t * (3 - 2 * t), out = (t) => 1 - (1 - t) ** 3, inn = (t) => t * t * t, fast = (t) => (t < .35 ? t * (1 - .65 ** 3) / .35 : 1 - (1 - t) ** 3);
const rng = (s) => () => { s |= 0; s = (s + 0x6d2b79f5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
// ---------------------------------------------------------------- tiempos
const w = window.T.w, DUR = window.T.dur, cue = (b, s, n = 0) => { const l = w.filter((q) => q[2] === b && q[0].startsWith(s)); if (!l[n]) throw new Error('cue ' + b + ' ' + s); return l[n][1]; };
const Q = [0]; for (let b = 1; b < 9; b++) Q.push(w.find((q) => q[2] === b)[1] - 6);
const C = { esto: cue(0, 'esto'), pelusa: cue(1, 'pelusa'), tierra: cue(1, 'tierra'), disi: cue(2, 'disipador'), saca: cue(2, 'saca'), proc: cue(2, 'procesador'), tapado: cue(2, 'tapado'), dos: cue(3, 'dos'), fall: cue(3, 'fallaban'), calor: cue(3, 'calor'),
  abr: cue(4, 'abrimos'), sac: cue(4, 'sacamos'), mug: cue(4, 'mugre'), vol: cue(4, 'volvio'), metal: cue(4, 'metal'), ter: cue(5, 'termica'), af: cue(5, 'afuera'), nueva: cue(5, 'nueva'), proc5: cue(5, 'procesador'), disi5: cue(5, 'disipador'),
  mira: cue(6, 'mira'), a1: cue(6, 'antes'), d1: cue(6, 'despues'), a2: cue(6, 'antes', 1), d2: cue(6, 'despues', 1), ruido: cue(7, 'ruido'), cal: cue(7, 'calienta'), no: cue(7, 'no'), apa: cue(7, 'apague'), esc: cue(8, 'escribinos'), tec: cue(8, 'tecnofix') };
const SFX = []; const sfx = (n, f, v = .8) => SFX.push([n, Math.round(f), v]);
// ---------------------------------------------------------------- escena
const R = new T.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); R.setPixelRatio(1); R.setSize(W, H, false); R.setClearColor(0, 0); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap; R.toneMapping = T.ACESFilmicToneMapping; R.toneMappingExposure = .86;
const S = new T.Scene(), cam = new T.PerspectiveCamera(32, W / H, .1, 200);
const lienzo = (a, b, d) => { const c = document.createElement('canvas'); c.width = a; c.height = b; d(c.getContext('2d'), a, b); return c; };
const tex = (a, b, d, srgb = true) => { const t = new T.CanvasTexture(lienzo(a, b, d)); if (srgb) t.colorSpace = T.SRGBColorSpace; t.anisotropy = 4; return t; };
const envT = tex(512, 256, (g, a, b) => { const l = g.createLinearGradient(0, 0, 0, b); l.addColorStop(0, '#fff'); l.addColorStop(.5, '#cfc8ba'); l.addColorStop(1, '#6b645a'); g.fillStyle = l; g.fillRect(0, 0, a, b); g.fillStyle = '#fff'; g.fillRect(30, 20, 90, 110); g.fillRect(300, 10, 60, 140); g.fillStyle = '#1b2b36'; g.fillRect(170, 40, 60, 130); g.fillRect(420, 50, 40, 120); }); envT.mapping = T.EquirectangularReflectionMapping;
const pm = new T.PMREMGenerator(R), env = pm.fromEquirectangular(envT).texture; S.environment = env;
S.add(new T.HemisphereLight('#fff6e8', '#8a7a66', .55)); const sol = new T.DirectionalLight('#fff3df', 2.6); sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048); Object.assign(sol.shadow.camera, { left: -9, right: 9, top: 9, bottom: -9, near: 1, far: 50 }); sol.shadow.bias = -.0006; sol.shadow.normalBias = .02; S.add(sol, sol.target);
const M = (c, r = .5, m = 0, o = {}) => new T.MeshStandardMaterial({ color: c, roughness: r, metalness: m, ...o });
const mesh = (g, m, x = 0, y = 0, z = 0) => { const q = new T.Mesh(g, m); q.position.set(x, y, z); q.castShadow = q.receiveShadow = true; return q; };
const box = (a, b, c, m, x, y, z) => mesh(new T.BoxGeometry(a, b, c), m, x, y, z), cil = (r1, r2, h, m, x, y, z, n = 24) => { const q = mesh(new T.CylinderGeometry(r1, r2, h, n), m, x, y, z); q.rotation.x = PI / 2; return q; };
const piso = mesh(new T.PlaneGeometry(200, 200), new T.ShadowMaterial({ opacity: .3 })); piso.rotation.x = -PI / 2; piso.castShadow = false; S.add(piso);
// ---------------------------------------------------------------- la PC
const CHAPA = M('#3d464e', .55, .2), CHAPA2 = M('#515b64', .5, .25), NEGRO = M('#14181c', .6), METAL = M('#c9ced2', .32, .9);
const placaT = tex(1024, 1024, (g, a) => { g.fillStyle = '#17212a'; g.fillRect(0, 0, a, a); const r = rng(4); g.lineWidth = 3; for (let i = 0; i < 150; i++) { g.strokeStyle = r() < .5 ? '#2b3b47' : '#22303a'; let x = r() * a, y = r() * a; g.beginPath(); g.moveTo(x, y); for (let k = 0; k < 4; k++) { const L = 40 + r() * 140, d = floor(r() * 8) * PI / 4; x += cos(d) * L; y += sin(d) * L; g.lineTo(x, y); } g.stroke(); } for (let i = 0; i < 420; i++) { g.fillStyle = ['#c9b27a', '#8d979e', '#0c1115', '#d8dcdf'][floor(r() * 4)]; g.fillRect(r() * a, r() * a, 6 + r() * 14, 5 + r() * 8); } g.strokeStyle = '#dfe6ea'; g.lineWidth = 3; g.strokeRect(40, 40, a - 80, a - 80); });
const agujeros = (cols, rows, base = '#2b3036') => tex(512, 512, (g, a) => { g.fillStyle = base; g.fillRect(0, 0, a, a); g.fillStyle = '#07090b'; for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) { g.beginPath(); g.arc((i + .5 + (j % 2) * .5) * a / (cols + .5), (j + .5) * a / rows, a / cols * .33, 0, TAU); g.fill(); } });
const fuenteT = tex(1024, 640, (g, a, b) => { g.fillStyle = '#a9afb4'; g.fillRect(0, 0, a, b); g.fillStyle = '#dfe3e5'; g.fillRect(60, 60, a - 120, b - 120); g.fillStyle = TINTA; g.font = '700 76px SG'; g.fillText('FUENTE', 100, 170); g.fillStyle = '#9aa4ab'; for (let i = 0; i < 5; i++) g.fillRect(100, 220 + i * 52, 520 - (i % 3) * 90, 20); g.fillStyle = NAR; g.fillRect(a - 300, 230, 180, 180); g.fillStyle = '#fff'; g.beginPath(); g.moveTo(a - 200, 250); g.lineTo(a - 250, 335); g.lineTo(a - 212, 335); g.lineTo(a - 225, 395); g.lineTo(a - 165, 305); g.lineTo(a - 205, 305); g.fill(); });
const ssdT = tex(512, 360, (g, a, b) => { g.fillStyle = '#23282d'; g.fillRect(0, 0, a, b); g.fillStyle = '#e9edef'; g.fillRect(40, 40, a - 80, b - 80); g.fillStyle = TINTA; g.font = '700 130px SG'; g.fillText('SSD', 90, 225); });
const ruidoT = (s, cub) => tex(512, 512, (g, a) => { const r = rng(s); for (let i = 0; i < 2600; i++) { const x = r() * a, y = r() * a, q = 6 + r() * 34, l = g.createRadialGradient(x, y, 0, x, y, q); const t = 150 + r() * 45; l.addColorStop(0, `rgba(${t + 30},${t + 8},${t - 22},${cub})`); l.addColorStop(1, `rgba(${t + 30},${t + 8},${t - 22},0)`); g.fillStyle = l; g.fillRect(x - q, y - q, q * 2, q * 2); } });
const MF = [ruidoT(3, .17), ruidoT(7, .26)].map((t) => new T.MeshStandardMaterial({ map: t, transparent: true, roughness: 1, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 }));

function pc() {
  const G = new T.Group(), p = { G }; const g = (n, x = 0, y = 0, z = 0) => { const q = new T.Group(); q.position.set(x, y, z); q.userData.b = q.position.clone(); G.add(q); return (p[n] = q); };
  // gabinete
  const cs = g('caja'); cs.add(box(4.2, 4.4, .05, CHAPA, 0, 2.2, -1), box(4.2, .06, 2, CHAPA, 0, 0, 0), box(4.2, .06, 2, CHAPA, 0, 4.4, 0)); const at = box(.06, 4.4, 2, CHAPA, -2.1, 2.2, 0); cs.add(at);
  const rej = box(.02, 1.25, 1.25, new T.MeshStandardMaterial({ map: agujeros(11, 12), roughness: .6 }), -2.075, 2.35, .1); cs.add(rej); for (let i = 0; i < 5; i++) cs.add(box(.03, .13, 1.4, CHAPA2, -2.07, .35 + i * .24, 0));
  for (const [x, y, a, b] of [[0, 4.36, 4.2, .1], [0, .05, 4.2, .1], [-2.06, 2.2, .1, 4.4], [2.06, 2.2, .1, 4.4]]) cs.add(box(a, b, .08, CHAPA2, x, y, .97));
  for (const x of [-1.6, 1.6]) for (const z of [-.7, .7]) cs.add(box(.35, .12, .3, NEGRO, x, -.09, z));
  const fr = g('frente', 2.2, 2.2, 0); fr.add(box(.22, 4.5, 2.08, M('#39434b', .4, .1), 0, 0, 0), box(.02, 3.0, .05, M(NAR, .5), .115, -.4, .62), box(.02, 3.0, .05, M(NAR, .5), .115, -.4, -.62)); const led = mesh(new T.CylinderGeometry(.09, .09, .03, 24), new T.MeshStandardMaterial({ color: '#000', emissive: NAR, emissiveIntensity: 1.6 }), .12, 1.75, .55); led.rotation.z = PI / 2; fr.add(led); p.led = led; for (let i = 0; i < 3; i++) fr.add(box(.02, .1, .22, NEGRO, .12, 1.75, .15 - i * .32));
  const tp = g('tapa', 0, 2.2, 1.04), tapaT = tex(1024, 1072, (h, a, b) => { h.fillStyle = '#4a545d'; h.fillRect(0, 0, a, b); h.strokeStyle = '#66717b'; h.lineWidth = 14; h.strokeRect(90, 90, a - 180, b - 180); h.fillStyle = '#07090b'; for (const [y0, n] of [[270, 9], [620, 9]]) for (let j = 0; j < n; j++) for (let i = 0; i < 16; i++) { h.beginPath(); h.arc(190 + i * 26 + (j % 2) * 13, y0 + j * 26, 8.5, 0, TAU); h.fill(); } }); tp.add(box(4.2, 4.4, .06, [CHAPA, CHAPA, CHAPA, CHAPA, new T.MeshStandardMaterial({ map: tapaT, roughness: .5, metalness: .3 }), CHAPA]));
  // fuente, bahía, disco
  const fu = g('fuente', -1.2, 3.8, -.25), gris = M('#b9bec2', .45, .5); fu.add(box(1.6, 1.06, 1.3, [gris, gris, gris, gris, new T.MeshStandardMaterial({ map: fuenteT, roughness: .5 }), gris]));
  const ba = g('bahia', 1.35, 3.55, -.2); ba.add(box(1.2, .05, 1.4, CHAPA2, 0, .7, 0), box(1.2, .05, 1.4, CHAPA2, 0, -.7, 0), box(.05, 1.4, 1.4, CHAPA2, -.6, 0, 0)); const ro = new T.MeshStandardMaterial({ map: agujeros(4, 5, '#3a4047'), roughness: .5 }); ba.add(box(1.2, 1.4, .05, [CHAPA2, CHAPA2, CHAPA2, CHAPA2, ro, CHAPA2], 0, 0, .7));
  const sd = g('ssd', -.9, .55, -.86); sd.add(box(1.0, .72, .14, [NEGRO, NEGRO, NEGRO, NEGRO, new T.MeshStandardMaterial({ map: ssdT, roughness: .5 }), NEGRO]));
  // placa madre
  const pl = g('placa', -.75, 1.95, -.86); pl.add(box(2.4, 2.1, .06, [NEGRO, NEGRO, NEGRO, NEGRO, new T.MeshStandardMaterial({ map: placaT, roughness: .55, metalness: .15 }), NEGRO]));
  const pt = [[.9, .3, .34, '#c3c8cc'], [.52, .34, .32, '#c3c8cc'], [.15, .3, .3, '#5d8fb5'], [-.2, .3, .3, '#5d8fb5'], [-.55, .24, .22, '#23282d']]; for (const [y, a, h, c] of pt) pl.add(box(.42, a, h, M(c, .35, .7), -1.05, y, .03 + h / 2));
  const r = rng(11); for (let i = 0; i < 7; i++) { pl.add(cil(.055, .055, .2, METAL, -.62 + (i % 2) * .13, .9 - i * .2, .12, 14)); } for (let i = 0; i < 6; i++) pl.add(box(.17, .17, .12, M('#3b4249', .5, .3), -.78, .78 - i * .22, .09)); for (let i = 0; i < 6; i++) pl.add(cil(.05, .05, .18, METAL, .1 + i * .16, -.42, .11, 14));
  for (let i = 0; i < 3; i++) pl.add(box(i === 0 ? 1.5 : .7, .1, .16, i === 0 ? M('#dfe3e6', .4) : NEGRO, i === 0 ? .1 : -.3, -.55 - i * .2, .1)); const ch = new T.Group(); for (let i = 0; i < 8; i++) ch.add(box(.03, .42, .13, M('#30373d', .4, .6), i * .06, 0, .1)); ch.add(box(.46, .42, .05, M('#30373d', .4, .6), .21, 0, .03)); ch.position.set(.55, -.75, .03); pl.add(ch, cil(.13, .13, .05, METAL, -.55, -.62, .08, 28), box(.12, .8, .22, NEGRO, 1.1, .1, .12));
  const ra = g('ram', .1, 2.4, -.62); for (const i of [0, 1]) { ra.add(box(.05, 1.25, .4, M('#1f7a4d', .5), i * .17, 0, 0)); for (let k = 0; k < 6; k++) ra.add(box(.075, .14, .2, NEGRO, i * .17, -.48 + k * .19, .05)); ra.add(box(.1, 1.3, .1, NEGRO, i * .17, 0, -.18)); }
  // procesador, pasta, disipador, ventilador (sobre el mismo eje)
  const X = -.72, Y = 2.36; const cp = g('cpu', X, Y, -.78); cp.add(box(.72, .72, .06, M('#d7d2c4', .4, .8)), box(.56, .56, .06, M('#2f7d57', .5), 0, 0, .04)); const ihs = box(.44, .44, .06, M('#d9dde0', .28, .95, { emissive: '#ff3a10', emissiveIntensity: 0 }), 0, 0, .1); cp.add(ihs); p.ihs = ihs;
  const vt = tex(256, 256, (h, a) => { const q = rng(9); h.clearRect(0, 0, a, a); h.fillStyle = '#7f7a6e'; h.beginPath(); for (let i = 0; i <= 60; i++) { const th = i / 60 * TAU, R0 = 104 + q() * 16; h.lineTo(128 + cos(th) * R0, 128 + sin(th) * R0); } h.fill(); h.globalCompositeOperation = 'destination-out'; h.lineWidth = 5; for (let i = 0; i < 16; i++) { let x = q() * a, y = q() * a; h.beginPath(); h.moveTo(x, y); for (let k = 0; k < 5; k++) { x += (q() - .5) * 90; y += (q() - .5) * 90; h.lineTo(x, y); } h.stroke(); } });
  const pv = g('pastaV', X, Y, -.64); pv.add(mesh(new T.PlaneGeometry(.42, .42), new T.MeshStandardMaterial({ map: vt, transparent: true, roughness: 1 }))); const pn = g('pastaN', X, Y, -.65); const gota = mesh(new T.SphereGeometry(.2, 40, 24), M(NAR, .35, 0)); pn.add(gota); p.gota = gota;
  const di = g('disipador', X, Y, -.36); const MD = (p.MD = M('#d5dadd', .28, .92)); di.add(box(.5, .5, .5, MD)); const al = [], o = new T.Object3D(); for (let s = 0; s < 4; s++) for (let i = -9; i <= 9; i++) { const u = i * .052, L = .52 - abs(u) * .28; o.position.set(0, 0, 0); o.rotation.set(0, 0, s * PI / 2); o.updateMatrix(); const m = new T.Matrix4().makeTranslation(u, .25 + L / 2 - .02, 0).scale(new T.Vector3(.016, L, .5)); al.push(o.matrix.clone().multiply(m)); } const ai = new T.InstancedMesh(new T.BoxGeometry(1, 1, 1), MD, al.length + 4); al.forEach((m, i) => ai.setMatrixAt(i, m)); for (let s = 0; s < 4; s++) { o.position.set(0, 0, 0); o.rotation.set(0, 0, PI / 4 + s * PI / 2); o.updateMatrix(); ai.setMatrixAt(al.length + s, o.matrix.clone().multiply(new T.Matrix4().makeTranslation(.62, 0, 0).scale(new T.Vector3(.62, .05, .5)))); } ai.castShadow = ai.receiveShadow = true; ai.frustumCulled = false; di.add(ai);
  const ve = g('vent', X, Y, .06); p.MV = M('#23282d', .45, .1); const aro = mesh(new T.TorusGeometry(.76, .045, 12, 64), p.MV); aro.scale.z = 3; ve.add(aro); for (let i = 0; i < 4; i++) { const a = PI / 4 + i * PI / 2, b = box(.7, .05, .04, p.MV, cos(a) * .4, sin(a) * .4, -.12); b.rotation.z = a; ve.add(b); }
  const as = new T.Group(); as.add(cil(.24, .24, .2, p.MV, 0, 0, 0, 32), cil(.17, .17, .02, M(NAR, .45), 0, 0, .11, 32)); const sh = new T.Shape(); sh.moveTo(.2, -.1); sh.quadraticCurveTo(.5, -.24, .7, -.02); sh.quadraticCurveTo(.68, .16, .6, .27); sh.quadraticCurveTo(.42, .06, .2, .1); const ag = new T.ExtrudeGeometry(sh, { depth: .02, bevelEnabled: false, curveSegments: 10 }); for (let i = 0; i < 7; i++) { const q = new T.Group(), b = mesh(ag, p.MV); b.rotation.x = .42; q.add(b); q.rotation.z = i / 7 * TAU; as.add(q); } ve.add(as); p.aspas = as;
  // cables
  const ca = g('cables'); const cols = ['#e8b51e', '#d8372c', '#16191c', '#ef7d22', '#e8b51e', '#16191c', '#8b5fb0', '#d8372c', '#2f9d63']; cols.forEach((c, i) => { const a = i * .055, q = rng(i + 30), j = () => (q() - .5) * .12; const pts = [[-.45, 3.35, .15 - a], [.15 + j(), 3.15 - a * .5, .25 + j()], [.62 + a + j(), 2.6, .1 + j()], [.72 + a + j(), 1.8, .0 + j()], [.6 + a, 1.35 + j(), -.2 + j()], [.42, 1.95 + a * 1.4, -.55]].map((v) => new T.Vector3(...v)); ca.add(mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts), 60, .032, 7), M(c, .5))); });
  for (let i = 0; i < 6; i++) { const q = rng(i + 60), j = () => (q() - .5) * .2; const pts = [[.72, 1.7, 0], [.8 + j(), 1.05, .1 + j()], [.45 + j(), .5 + j(), -.1 + j()], [-.1 + j(), .45, -.3 + j()], [-.38, .55, -.82]].map((v) => new T.Vector3(...v)); ca.add(mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts), 50, .03, 7), M(['#16191c', '#e8b51e', '#2b2f33', '#d8372c', '#16191c', '#2b2f33'][i], .55))); }
  // polvo: capas y pelusas
  p.capas = []; const capa = (a, b, m, pr, x, y, z, rx = 0) => { const q = mesh(new T.PlaneGeometry(a, b), m.clone()); q.position.set(x, y, z); q.rotation.x = rx; q.castShadow = false; p[pr].add(q); p.capas.push(q.material); return q; }; capa(2.36, 2.06, MF[0], 'placa', 0, 0, .036); capa(4.1, 1.9, MF[1], 'caja', 0, .045, 0, -PI / 2); capa(4.1, 4.3, MF[0], 'caja', 0, 2.2, -.97); capa(1.0, .72, MF[1], 'ssd', 0, 0, .075);
  return p;
}
const A = pc(); S.add(A.G); let B = null;
const PEL = []; { const r = rng(21), n = (k, fn) => { for (let i = 0; i < k; i++) { const [x, y, z, s] = fn(r); PEL.push({ x, y, z, s, a: r() * TAU, b: r() * TAU, d: r(), k: r() }); } }, d = () => (r() + r() + r()) / 1.5 - 1;
  n(1500, () => { const a = r() * TAU, q = .28 + .5 * Math.sqrt(r()); return [-.72 + cos(a) * q, 2.36 + sin(a) * q, -.1 + r() * .09, 0.012 + r() * .03]; });                                  // disipador
  n(1100, () => [-1.9 + r() * 3.7, .06 + r() ** 2 * .5, -.95 + r() * 1.7, .018 + r() * .042]);                                                                                    // fondo del gabinete
  n(900, () => [-1.85 + r() * 2.2, .95 + r() * 2.0, -.8 + r() ** 3 * .12, .008 + r() * .02]);                                                                                    // placa
  n(700, () => { const t = r(); return [.55 + d() * .28 + (t > .7 ? -(t - .7) * 2.4 : 0), 1.9 - t * 1.5 + d() * .15, .12 + d() * .16, .012 + r() * .028]; });                                // cables
}
const pelG = new T.IcosahedronGeometry(1, 2); { const q = pelG.attributes.position, r = rng(5); for (let i = 0; i < q.count; i++) { const v = new T.Vector3().fromBufferAttribute(q, i); const k = 1 + .55 * sin(v.x * 9 + v.y * 7) * cos(v.z * 8); q.setXYZ(i, v.x * k, v.y * k, v.z * k); } }
const pel = new T.InstancedMesh(pelG, M('#ffffff', 1), PEL.length); pel.castShadow = pel.receiveShadow = true; pel.frustumCulled = false; { const c = new T.Color(); PEL.forEach((q, i) => pel.setColorAt(i, c.set(['#8d7b63', '#75674f', '#a08d70', '#5f5344'][floor(q.k * 4)]))); } A.G.add(pel);
const CAL = 90, calor = new T.InstancedMesh(new T.SphereGeometry(1, 12, 10), new T.MeshBasicMaterial({ color: '#ff7a1a', transparent: true, opacity: .92 }), CAL); calor.frustumCulled = false; A.G.add(calor);
const brasa = new T.PointLight('#ff4a12', 0, 6, 1.5); A.G.add(brasa);
B = A.G.clone(true); B.traverse((q) => { if (q.isInstancedMesh && (q.count === CAL || q.count === PEL.length)) q.visible = false; if (q.isLight) q.visible = false; }); S.add(B);

// ---------------------------------------------------------------- estado en cada cuadro
const est = { acostada: true };
const LIMPIA = (f) => seg(f, C.sac - 4, 46);
const abre = (f) => { const h = out(seg(f, C.disi - 6, 26)) * (1 - io(seg(f, Q[3] - 12, 8))); const d = f >= Q[4] ? 1 : 0; const v = (k, len = 24) => (d ? out(seg(f, C.abr - 8 + k, len)) : 0); return { h, v }; };
const vuelve = (f, k) => 1 - io(seg(f, C.disi5 - 14 + k, 20));
function pose(f) {
  const st = f >= Q[3] && f < Q[4] || f >= Q[8] - 4; est.acostada = !st; const { h, v } = abre(f), b4 = f >= Q[4], pa = f >= C.metal + 14;   // pa: primer plano de la pasta
  A.G.rotation.x = st ? 0 : -PI / 2; A.G.position.set(0, st ? .16 : 1.03, st ? 0 : 0); B.visible = st;
  const put = (n, x, y, z) => { const q = A[n], b = q.userData.b; q.position.set(b.x + x, b.y + y, b.z + z); q.visible = true; };
  for (const n of ['caja', 'frente', 'tapa', 'fuente', 'bahia', 'ssd', 'placa', 'ram', 'cpu', 'pastaV', 'pastaN', 'disipador', 'vent', 'cables']) put(n, 0, 0, 0);
  // tapa
  const t0 = seg(f, -9, 20) ** 1.6; if (st) A.tapa.position.z = 1.04; else { put('tapa', f < Q[4] ? 9 * t0 : 6 * v(-6, 22), 0, f < Q[4] ? .3 + 4 * t0 : 1 + 6 * v(-6, 22)); A.tapa.visible = f < Q[4] ? f < 22 : f < C.abr + 16; }
  // conjunto del disipador (explicación)
  if (!b4) { put('vent', 0, 0, 2.15 * h); put('disipador', 0, 0, 1.0 * h); A.cables.visible = true; }
  // desarme completo
  if (b4) { const e = (n, k, x, y, z) => { const q = v(k) * (f > C.disi5 - 20 ? vuelve(f, { vent: 10, disipador: 0 }[n] ?? 4) : 1); put(n, x * q, y * q, z * q); }; e('vent', 0, 0, 0, 4.7); e('disipador', 3, 0, 0, 3.35); e('fuente', 5, -.7, 1.3, 1.5); e('bahia', 6, .35, .25, 2.6); e('ram', 6, .25, 0, 2.3); e('cables', 2, .5, -.1, 3.4); e('ssd', 8, -.1, -.2, 2.2); e('cpu', 8, 0, 0, 1.75); e('pastaV', 8, 0, 0, 1.75); e('pastaN', 8, 0, 0, 1.75); e('placa', 9, 0, 0, .95); }
  A.cables.position.x += b4 ? 2.6 * io(seg(f, Q[5] - 6, 18)) * vuelve(f, 8) : 0;
  // limpieza
  const L = LIMPIA(f), mix = (m, a, b, q) => m.color.set(a).lerp(new T.Color(b), q); mix(A.MD, '#a8967c', '#b9c0c5', L); A.MD.roughness = lerp(1, .24, L); A.MD.metalness = lerp(0, .95, L); mix(A.MV, '#6b6153', '#23282d', L); A.capas.forEach((m) => (m.opacity = 1 - L));
  // pasta
  const q1 = f >= C.af - 2 ? out(seg(f, C.af - 2, 20)) : 0; A.pastaV.visible = !(q1 >= 1) && f > Q[2] && !st; if (q1 > 0) { A.pastaV.position.z += q1 * .7; A.pastaV.position.x += q1 * 1.6; A.pastaV.rotation.z = q1 * 2; } else A.pastaV.rotation.z = 0;
  const q2 = out(seg(f, C.nueva - 4, 16)), ap = seg(f, C.disi5 + 4, 8); A.pastaN.visible = q2 > 0; A.gota.scale.set(q2 * lerp(.72, 1.05, ap) + .001, q2 * lerp(.72, 1.05, ap) + .001, q2 * lerp(.42, .12, ap) + .001);
  // ventilador
  const vel = (x) => x; let g = 0; if (f < Q[1]) { const t = f % 24; g = .55 * out(cl(t / 5)) * (1 - io(cl((t - 6) / 12))); } else if (f < Q[2]) g = f * .02; else if (f >= Q[7]) { const a = min(f, C.apa) - Q[7]; g = a * .62 + (f > C.apa ? 6 * (1 - .93 ** (f - C.apa)) : 0); } A.aspas.rotation.z = -g;
  // brasa del procesador
  const cal = max(seg(f, C.saca - 6, 20) * (f < Q[3] ? 1 : 0) * (1 + .9 * seg(f, C.tapado - 4, 10)), f >= Q[3] && f < Q[4] ? 2.2 * seg(f, C.fall - 10, 24) : 0, f >= Q[7] && f < Q[8] ? 2.4 * seg(f, C.cal - 16, 26) * (1 - seg(f, C.apa + 2, 5)) : 0), pul = 1 + .16 * sin(f * .5);
  A.ihs.material.emissiveIntensity = cal * 1.1 * pul; brasa.intensity = st ? 0 : cal * 7 * pul; for (const m of [CHAPA, A.tapa.children[0].material[4]]) { m.emissive.set('#ff3a10'); m.emissiveIntensity = st ? cal * .13 * pul : 0; } brasa.position.set(-.72, 2.36, st ? .3 : -.2 + h * .3);
  A.led.material.emissiveIntensity = f > C.apa && f < Q[8] ? 0 : 1.8;
  // pelusas
  const o = new T.Object3D(); pel.visible = L < 1 && !st; const PA = [];
  if (pel.visible) PEL.forEach((q, i) => { let z = q.z, x = q.x, y = q.y, s = q.s; if (i < 1500) z += (b4 ? A.disipador.position.z + .36 : h * 1.0); else if (i >= 2600 && i < 3500) z += b4 ? A.placa.position.z + .86 : 0; else if (i >= 3500 && b4) { x += A.cables.position.x; z += A.cables.position.z; }
    const u = seg(f, C.sac - 4 + q.d * 22, 24); if (u > 0) { x += (x + .3 + (q.k - .5) * 2) * u * 2.6; y += (q.b / TAU - .3) * 3.2 * u; z += (1.2 + q.k * 3) * u * (1.6 - u); s *= 1 - u * u; } o.position.set(x, y, z); o.rotation.set(q.a + u * 5, q.b + u * 4, 0); o.scale.setScalar(max(s, 1e-4)); o.updateMatrix(); pel.setMatrixAt(i, o.matrix); }); pel.instanceMatrix.needsUpdate = true;
  // calor que sube
  const cA = f >= C.saca - 6 && f < Q[3], cB = f >= C.fall - 8 && f < Q[4], cC = f >= C.cal - 14 && f < C.apa + 4; calor.visible = cA || cB || cC;
  if (calor.visible) for (let i = 0; i < CAL; i++) { const r = rng(i + 400), a = r() * TAU, q = Math.sqrt(r()) * .26, sp = .7 + r() * .6, ph = r(); let u, x, y, z, s;
    if (cB) { u = ((f - C.fall) * .022 * sp + ph) % 1; const an = seg(f, C.fall - 8, 20); o.position.set(-1.8 + r() * 3.6, 4.5 + u * 2.4, -.8 + r() * 1.6 - (i % 2) * 3.5); s = .075 * (1 - u) * an; }
    else { const tp = seg(f, C.tapado - 6, 8) * (cA ? 1 : 0); u = ((f - C.saca) * .03 * sp + ph + 8) % 1; const top = cA ? lerp(3.1, 1.0, tp) : 1.6; z = -.6 + u * top; const ab = cA ? seg(u, .28, .5) : seg(u, .3, .5); o.position.set(-.72 + cos(a) * (q + ab * (.35 + tp * .5)) + .03 * sin(f * .3 + i), 2.45 + sin(a) * (q + ab * (.35 + tp * .5)), z); s = .042 * (1 - u * .75) * (cA ? seg(f, C.saca - 6, 14) : 1); }
    o.rotation.set(0, 0, 0); o.scale.setScalar(max(s, 1e-4)); o.updateMatrix(); calor.setMatrixAt(i, o.matrix); } calor.instanceMatrix.needsUpdate = true;
  if (st) { B.rotation.x = 0; const d = f < Q[4]; A.G.position.x = 0; A.G.position.z = d ? 1.75 : 0; B.position.set(-.3, .16, -1.75 - 9 * (1 - out(seg(f, C.dos - 9, 12)))); B.rotation.y = .0; B.visible = d; }
}
// ---------------------------------------------------------------- cámara: [cuadro, duración, posición, mira, arriba, ángulo] en coordenadas de la PC
const YY = [0, 1, 0], ZZ = [0, .25, 1], CAMS = () => [
  [-1, 1, [.5, .3, 15.5], [0, 2.2, 0], YY, 27], [2, 26, [-.55, 2.0, 6.4], [-.66, 2.33, 0], YY, 27],
  [Q[1] - 4, 16, [-.1, .1, 6.0], [-.1, 1.42, -.5], YY, 27], [C.tierra - 8, 16, [-.35, 1.3, 5.6], [-.7, 2.05, -.6], YY, 28],
  [Q[2] - 4, 26, [2.7, -5.2, 6.0], [-.72, 2.36, 1.42], ZZ, 28], [Q[3], 0, [17, 7.2, 10.5], [0, 2.15, 0], YY, 27],
  [Q[4], 0, [3.1, -6.6, 10.2], [-.1, 2.1, 1.0], ZZ, 34], [C.abr - 6, 26, [4.4, -9.5, 9.6], [0, 2.1, 2.5], ZZ, 35], [C.vol - 10, 22, [1.2, -1.4, 7.8], [-.72, 2.33, 3.0], ZZ, 24],
  [Q[5] - 4, 22, [1.0, -.6, 5.3], [-.72, 2.33, .95], ZZ, 22], [C.proc5 - 2, 20, [2.7, -4.6, 6.4], [-.72, 2.36, 1.0], ZZ, 29], [C.mira - 8, 18, [.1, 2.1, 12.8], [0, 2.2, 0], YY, 27],
  [Q[7] - 4, 18, [-.7, 1.75, 6.0], [-.7, 2.33, 0], YY, 27], [Q[8] - 4, 0, [11.5, 5.4, 13.5], [.75, 1.35, 0], YY, 29]];
const K = CAMS(), v3 = (a) => new T.Vector3(...a);
function camara(f) {
  let i = 0; while (i + 1 < K.length && K[i + 1][0] <= f) i++; const k = K[i], fin = K[i + 1]?.[0] ?? DUR; let p = v3(k[2]), m = v3(k[3]), u = v3(k[4]).normalize(), a = k[5];
  const orb = (q, c, j, ff) => { const d = q.clone().sub(c), t = (ff - K[j][0]) / FPS, ax = v3(K[j][4]).normalize(); d.applyAxisAngle(ax, t * .035).multiplyScalar(1 - min(.07, t * .014)); return c.clone().add(d); };
  p = orb(p, m, i, max(f, k[0])); if (f < k[0] + k[1] && i > 0) { const z = K[i - 1], e = io(fast(seg(f, k[0], k[1]))), p0 = orb(v3(z[2]), v3(z[3]), i - 1, min(f, k[0])); p = p0.lerp(p, e); m = v3(z[3]).lerp(m, e); u = v3(z[4]).normalize().lerp(u, e).normalize(); a = lerp(z[5], a, e); }
  const Mx = A.G.matrixWorld.clone(); if (!est.acostada) Mx.makeTranslation(0, .16, 0); cam.position.copy(p.applyMatrix4(Mx)); cam.up.copy(u.transformDirection(Mx)); cam.fov = a; const q = m.applyMatrix4(Mx); if (f > C.apa && f < C.apa + 10) q.x += sin(f * 3) * .02; cam.lookAt(q); cam.updateProjectionMatrix(); cam.updateMatrixWorld();
  sol.position.set(q.x + (est.acostada ? -6 : 9), q.y + 13, q.z + (est.acostada ? 7 : 10)); sol.target.position.copy(q); sol.target.updateMatrixWorld();
}
// ---------------------------------------------------------------- gráfica 2D
const c2 = document.getElementById('c'), g = c2.getContext('2d'); const IMG = {};
const carga = (n, s) => new Promise((ok, no) => { const i = new Image(); i.onload = () => { IMG[n] = i; ok(); }; i.onerror = () => no(new Error('falta ' + s)); i.src = s; });
const rr = (x, y, a, b, r) => { g.beginPath(); g.roundRect(x, y, a, b, r); };
function chapa(txt, x, y, o = {}) { const { s = 84, bg = MAR, col = TINTA, at = -99, f = 0, hasta = 1e9, wt = 700 } = o; if (f < at || f >= hasta) return; const q = out(seg(f, at - 1, 7)), ls = txt.split('\n'); g.save(); g.font = `${wt} ${s}px SG`; const wd = max(...ls.map((l) => g.measureText(l).width)) + s * .7, hh = ls.length * s * 1.06 + s * .42; g.translate(x, y + (1 - q) * 46); g.globalAlpha = q; g.shadowColor = 'rgba(12,26,34,.28)'; g.shadowBlur = 26; g.shadowOffsetY = 12; rr(-wd / 2, -hh / 2, wd, hh, s * .2); g.fillStyle = bg; g.fill(); g.shadowColor = 'transparent'; g.fillStyle = col; g.textAlign = 'center'; g.textBaseline = 'middle'; ls.forEach((l, i) => g.fillText(l, 0, (i - (ls.length - 1) / 2) * s * 1.06 + s * .05)); g.restore(); }
const pan = (n, x = 0, y = 0, z = 0) => { const v = new T.Vector3(x, y, z).applyMatrix4(A[n].matrixWorld).project(cam); return [(v.x * .5 + .5) * W, (-v.y * .5 + .5) * H]; };
function rotulo(n, txt, off, lado, f, at, hasta = 1e9) { if (f < at || f >= hasta) return; const [x, y] = pan(n, ...off), q = out(seg(f, at, 9)), X = lado > 0 ? 1080 - 56 : 56, s = 46; g.save(); g.font = `700 ${s}px SG`; const wd = g.measureText(txt).width + 44, x1 = lado > 0 ? X - wd : X + wd; g.strokeStyle = TINTA; g.lineWidth = 5; g.beginPath(); g.moveTo(x, y); g.lineTo(lerp(x, x1, q), y); g.stroke(); g.beginPath(); g.arc(x, y, 11, 0, TAU); g.fillStyle = NAR; g.fill(); g.lineWidth = 5; g.stroke(); if (q > .6) { g.globalAlpha = seg(q, .6, .4); rr(min(X, x1), y - 40, wd, 80, 14); g.fillStyle = TINTA; g.fill(); g.fillStyle = MAR; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, (X + x1) / 2, y + 3); } g.restore(); }
function tarjeta(n, x, y, a, ang, q, m) { if (q <= 0) return; const b = a * 4 / 3; g.save(); g.translate(x, y + (1 - q) * 1500); g.rotate(ang); g.shadowColor = 'rgba(12,26,34,.42)'; g.shadowBlur = 50; g.shadowOffsetY = 22; g.fillStyle = '#fff'; rr(-a / 2 - 14, -b / 2 - 14, a + 28, b + 28, 22); g.fill(); g.shadowColor = 'transparent'; rr(-a / 2, -b / 2, a, b, 12); g.clip(); g.drawImage(IMG[n], -a / 2, -b / 2, a, b); if (m) { const [n2, u] = m; const cx = -a / 2 + a * u; if (u > 0) { g.save(); g.beginPath(); g.rect(-a / 2, -b / 2, a * u, b); g.clip(); g.drawImage(IMG[n2], -a / 2, -b / 2, a, b); g.restore(); if (u < 1) { g.fillStyle = NAR; g.fillRect(cx - 9, -b / 2, 18, b); g.beginPath(); g.arc(cx, 0, 44, 0, TAU); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.moveTo(cx - 22, 0); g.lineTo(cx - 6, -14); g.lineTo(cx - 6, 14); g.moveTo(cx + 22, 0); g.lineTo(cx + 6, -14); g.lineTo(cx + 6, 14); g.fill(); } } } g.restore(); }
function fondo(f) { const hot = max(f >= C.fall - 8 && f < Q[4] ? seg(f, C.fall - 8, 24) : 0, f >= C.tapado - 4 && f < Q[3] ? seg(f, C.tapado - 4, 10) : 0, f >= C.cal - 14 && f < Q[8] ? seg(f, C.cal - 14, 24) * (1 - seg(f, C.apa + 2, 5)) : 0), off = f >= C.apa + 2 && f < Q[8] - 2 ? seg(f, C.apa + 2, 5) : 0; const l = g.createRadialGradient(540, 860, 80, 540, 960, 1250), mix = (a, b, t) => '#' + new T.Color(a).lerp(new T.Color(b), t).getHexString(); l.addColorStop(0, mix(mix('#fbf8f1', '#ffd9a8', hot * .9), '#51636e', off)); l.addColorStop(.6, mix(mix('#ece5d6', '#f3a65a', hot * .75), '#22333d', off)); l.addColorStop(1, mix(mix('#d2c8b4', '#d9731c', hot * .7), '#0d1a22', off)); g.fillStyle = l; g.fillRect(0, 0, W, H); R.toneMappingExposure = lerp(.86, .34, off); }
function barrida(f, c) { const t = seg(f, c - 7, 14); if (t <= 0 || t >= 1) return; const y = lerp(H + 260, -H - 520, io(t)); g.save(); g.fillStyle = NAR; g.transform(1, -.09, 0, 1, 0, 0); g.fillRect(-20, y, W + 40, H + 360); g.fillStyle = TINTA; g.fillRect(-20, y - 70, W + 40, 70); g.restore(); }

function dibuja(f) {
  fondo(f); g.drawImage(R.domElement, 0, 0); const P = { f };
  // 0
  if (f < Q[1]) { const q = out(seg(f, C.esto - 5, 10)) * (1 - inn(seg(f, Q[1] - 8, 8))); tarjeta('disip_antes', 540, 1010, 800, -.025, q); chapa('¿ESTO RESPIRA?', 540, 330, { ...P, s: 108, bg: NAR, hasta: Q[1] - 2 }); }
  chapa('PELUSA', 540, 330, { ...P, s: 112, bg: NAR, at: C.pelusa - 2, hasta: C.tierra - 4 }); chapa('TIERRA', 540, 330, { ...P, s: 112, bg: NAR, at: C.tierra - 2, hasta: Q[2] - 2 });
  // 2
  if (f >= Q[2] && f < Q[3]) { chapa('EL DISIPADOR', 540, 330, { ...P, at: C.disi - 4, hasta: C.tapado - 2 }); rotulo('vent', 'VENTILADOR', [.7, 0, 0], 1, f, C.disi + 14); rotulo('disipador', 'DISIPADOR', [-.7, 0, 0], -1, f, C.disi + 8); rotulo('cpu', 'PROCESADOR', [.3, 0, .1], 1, f, C.proc - 4); chapa('TAPADO', 540, 330, { ...P, s: 150, bg: NAR, at: C.tapado - 1 }); }
  // 3
  if (f >= Q[3] - 2 && f < Q[4]) { chapa('LLEGARON DOS', 540, 330, { ...P, at: C.dos - 6 }); chapa('FALLABAN\nPOR EL CALOR', 540, 1390, { ...P, s: 96, bg: NAR, at: C.fall - 2 }); }
  // 4
  if (f >= Q[4] && f < Q[5]) { chapa('PIEZA POR PIEZA', 540, 300, { ...P, at: C.abr, hasta: C.sac - 2 }); chapa('AFUERA LA MUGRE', 540, 300, { ...P, s: 92, bg: NAR, at: C.sac, hasta: C.vol - 6 }); tarjeta('disip_despues', 540, 1030, 860, .015, out(seg(f, C.vol + 8, 10)) * (1 - inn(seg(f, Q[5] - 7, 8)))); chapa('METAL OTRA VEZ', 540, 330, { ...P, s: 96, bg: NAR, at: C.metal - 5 }); }
  // 5
  if (f >= Q[5] && f < C.mira - 6) { chapa('PASTA TÉRMICA', 540, 330, { ...P, at: Q[5] + 8, hasta: C.af - 4 }); chapa('LA VIEJA, AFUERA', 540, 330, { ...P, at: C.af - 2, hasta: C.nueva - 5 }); chapa('PASTA NUEVA', 540, 330, { ...P, s: 100, bg: NAR, at: C.nueva - 4 }); rotulo('disipador', 'DISIPADOR', [-.7, 0, 0], -1, f, C.disi5 - 4); rotulo('cpu', 'PROCESADOR', [.3, 0, .1], 1, f, C.proc5 + 2); }
  // 6
  chapa('MIRÁ EL CAMBIO', 540, 330, { ...P, at: C.mira, hasta: C.a1 - 6 });
  if (f >= C.a1 - 10 && f < Q[7]) { const s1 = out(seg(f, C.a1 - 10, 10)), s2 = out(seg(f, C.a2 - 12, 10)), fin = inn(seg(f, Q[7] - 8, 8)); if (s2 < 1) tarjeta('amd_antes', 540, 1015, 900, 0, s1, ['amd_despues', io(seg(f, C.d1 - 5, 13))]); if (s2 > 0) tarjeta('intel_antes', 540, 1015, 900, 0, s2 * (1 - fin), ['intel_despues', io(seg(f, C.d2 - 5, 13))]);
    chapa('ANTES', 540, 330, { ...P, at: C.a1 - 4, hasta: C.d1 - 2 }); chapa('DESPUÉS', 540, 330, { ...P, bg: NAR, at: C.d1 - 2, hasta: C.a2 - 10 }); chapa('ANTES', 540, 330, { ...P, at: C.a2 - 4, hasta: C.d2 - 2 }); chapa('DESPUÉS', 540, 330, { ...P, bg: NAR, at: C.d2 - 2, hasta: Q[7] - 4 }); }
  // 7
  if (f >= Q[7] && f < Q[8]) { chapa('¿HACE RUIDO?', 540, 330, { ...P, at: C.ruido - 8, hasta: C.cal - 6 }); chapa('¿SE CALIENTA?', 540, 330, { ...P, bg: NAR, at: C.cal - 5, hasta: C.no - 4 }); chapa('NO ESPERES A\nQUE SE APAGUE', 540, 360, { ...P, s: 104, bg: TINTA, col: MAR, at: C.no - 3 }); }
  // 8
  if (f >= Q[8] - 2) { const i = cl(floor((f - Q[8]) / 2), 0, 1e4), n = i < 44 ? i : 44 + (i - 44) % 10, im = IMG['x' + n]; g.save(); g.shadowColor = 'rgba(12,26,34,.35)'; g.shadowBlur = 30; g.shadowOffsetY = 16; g.drawImage(im, 560, 560, im.width * .95, im.height * .95); g.restore(); chapa('ESCRIBINOS', 540, 1330, { ...P, s: 150, bg: NAR, at: C.esc - 4 }); chapa('TECNOFIX · VILLA ÁNGELA', 540, 1492, { ...P, s: 58, at: C.tec - 2 }); }
  for (const c of [Q[3], Q[4], Q[8] - 4]) barrida(f, c);
}
[['whoosh', 4, .9], ['click', 25, .5], ['click', 49, .5], ['slap', C.esto - 1, .9], ['pop', C.pelusa, .7], ['whoosh', C.tierra - 8, .5], ['pop', C.tierra, .7], ['whoosh', C.disi - 8, .7], ['click', C.disi + 8, .7], ['click', C.disi + 14, .7], ['hiss', C.saca, .25], ['click', C.proc - 4, .7], ['slap', C.tapado, 1], ['whoosh', Q[3] - 6, .9], ['whoosh', C.dos - 9, .6], ['pop', C.dos - 3, .7], ['slap', C.fall - 1, .9], ['whoosh', Q[4] - 6, .9],
  ['drill', C.abr - 10, .5], ['whoosh', C.abr - 2, .7], ['air', C.sac - 4, .9], ['air', C.sac + 14, .7], ['whoosh', C.vol - 8, .6], ['slide', C.vol + 8, .8], ['ding', C.metal - 4, .5], ['slide', C.af - 2, 1], ['pop', C.nueva - 3, .9], ['whoosh', C.disi5 - 14, .5], ['slap', C.disi5 + 5, .7], ['whoosh', C.mira - 6, .7], ['slide', C.a1 - 9, .8], ['slide', C.d1 - 4, 1], ['ding', C.d1 + 5, .5], ['slide', C.a2 - 11, .8], ['slide', C.d2 - 4, 1], ['ding', C.d2 + 5, .5],
  ['whoosh', Q[7] - 4, .6], ['fan', Q[7] + 2, .55], ['pop', C.ruido - 7, .6], ['pop', C.cal - 4, .7], ['slap', C.no - 2, .8], ['glitch', C.apa, .5], ['whoosh', Q[8] - 10, .9], ['slap', C.esc - 3, 1], ['pop', C.tec - 1, .6]].forEach((e) => sfx(...e));
window.SFX = SFX; window.SHOWCASE = { duration: DUR / FPS, fps: FPS, canvas: '#c' };
window.renderAt = (t) => { const f = Math.round(t * FPS); pose(f); A.G.updateMatrixWorld(true); camara(f); S.updateMatrixWorld(true); g.setTransform(1, 0, 0, 1, 0, 0); const cubre = f >= C.a1 + 1 && f < Q[7] - 8 && false; if (!cubre) R.render(S, cam); dibuja(f); };
window.portada = () => { const f = C.tapado + 8; pose(f); A.G.updateMatrixWorld(true); camara(f); cam.fov = 30; const q = cam.position.clone(); cam.setViewOffset(W, H, 0, -150, W, H); cam.updateProjectionMatrix(); cam.updateMatrixWorld(); S.updateMatrixWorld(true); g.setTransform(1, 0, 0, 1, 0, 0); fondo(f); R.render(S, cam); g.drawImage(R.domElement, 0, 0); chapa('TAPADO\nDE TIERRA', 540, 462, { f, s: 142, bg: NAR, at: 0 }); cam.clearViewOffset(); };
window.__ready = false; (async () => { try { await Promise.all(['700 50px SG', '500 50px SG'].map((q) => document.fonts.load(q))); for (const n of ['disip_antes', 'disip_despues', 'intel_antes', 'intel_despues', 'amd_antes', 'amd_despues']) await carga(n, `fotos/${n}.jpg`); for (let i = 0; i < 54; i++) await carga('x' + i, `fx/${String(i).padStart(3, '0')}.png`); fuenteT.needsUpdate = true; window.renderAt(0); } catch (e) { window.__error = e.stack || String(e); } window.__ready = true; })();
})();
