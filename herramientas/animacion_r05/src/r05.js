// r05.js: TECNOFIX's robot R05, painted with the kit's brushes.
// Geometry is copied from the brand file (herramientas/robots_refinados.py, a 100-unit grid).
// Brand rules: the two eyes stay identical, vertical and rounded; no mouth, brows or pupils.
// It acts with its body (hops, squash, lean, head tilt, fin), with gaze (both eyes slide together) and with emotes.

const R5 = { ink: '#142C3A', shell: '#F7F4ED', accent: '#F08A25', shellDk: '#D9D3C6' };

// Minimal SVG path sampler (absolute M L H V C Q Z) -> list of subpaths of points.
function svgPts(d, n = 8) {
  const tok = d.match(/[MLHVCQZ]|-?\d*\.?\d+/g); const out = []; let cur = [], x = 0, y = 0, i = 0, cmd = '';
  const num = () => +tok[i++];
  while (i < tok.length) {
    if (/[MLHVCQZ]/.test(tok[i])) cmd = tok[i++];
    if (cmd === 'M') { if (cur.length) out.push(cur); x = num(); y = num(); cur = [[x, y]]; cmd = 'L'; }
    else if (cmd === 'L') { x = num(); y = num(); cur.push([x, y]); }
    else if (cmd === 'H') { x = num(); cur.push([x, y]); }
    else if (cmd === 'V') { y = num(); cur.push([x, y]); }
    else if (cmd === 'C') {
      const a = [num(), num()], b = [num(), num()], c = [num(), num()];
      for (let k = 1; k <= n; k++) { const s = k / n, r = 1 - s;
        cur.push([r * r * r * x + 3 * r * r * s * a[0] + 3 * r * s * s * b[0] + s * s * s * c[0],
                  r * r * r * y + 3 * r * r * s * a[1] + 3 * r * s * s * b[1] + s * s * s * c[1]]); }
      [x, y] = c;
    } else if (cmd === 'Q') {
      const a = [num(), num()], c = [num(), num()];
      for (let k = 1; k <= n; k++) { const s = k / n, r = 1 - s;
        cur.push([r * r * x + 2 * r * s * a[0] + s * s * c[0], r * r * y + 2 * r * s * a[1] + s * s * c[1]]); }
      [x, y] = c;
    } else if (cmd === 'Z') { if (cur.length) out.push(cur); cur = []; }
    else i++;
  }
  if (cur.length) out.push(cur);
  return out;
}
const R5P = {};
const r5 = (key, d) => (R5P[key] ??= svgPts(d));
const mirror = P => P.map(([a, b]) => [100 - a, b]);
const loc = P => P.map(([a, b]) => [a - 50, b - 95.3]);   // origin: bottom centre of the bust

// r05(x, y, s, o): (x, y) = bottom centre of the bust; s = pixels per grid unit (the robot is ~91 x 89 units).
// o: dx, dy (px), sq (squash), rot (lean, pivots at the base), tilt (head), headDy (grid units, head lag),
//    look (-1..1: both eyes slide together), blink (0..1), fin (fin wobble, radians), finSpin (0..1 spin blur),
//    emote, emoteK, emoteAge, noShadow, boilKey
function r05(x, y, s, o = {}) {
  const id = o.boilKey ?? 'r05', rs = part => boilSeed(`r05 ${id} ${part}`);
  const sw = clamp(s * .38, .5, 2.6), sq = o.sq || 0;
  x += o.dx || 0; y += o.dy || 0;
  if (!o.noShadow) {
    rs('shadow');
    paint(ellPts(x, y + 4, 48 * s * (1 - Math.min(.4, Math.abs(o.dy || 0) / 900)), 6 * s, 22),
      { fill: R5.ink, fillOp: 70, bleed: .25, tex: .3, border: .1, ink: null });
  }
  push(); translate(x, y); if (o.rot) rotate(o.rot); scale(s * (1 + sq * .5), s * (1 - sq));
  const P = (key, d, m) => { const sub = r5(key, d)[0]; return loc(m ? mirror(sub) : sub); };
  const shellPaint = (pts, extra = {}) => paint(pts, { wash: R5.shell, ink: R5.ink, sw: sw / s, ...extra });

  // bust: shoulders, dark bands, orange chest plate, screws
  rs('bust');
  shellPaint(P('bust', 'M4.7 95.3C10.6 80.7 18 76.4 29.5 76.4H70.5C82 76.4 89.4 80.7 95.3 95.3Z'));
  const band = 'M17.4 95.3C20 86.8 22.7 79.8 27.8 76.4H32.2C27.6 79.9 25 87.4 23.3 95.3Z';
  paint(P('bandL', band), { wash: R5.ink, ink: null }); paint(P('bandR', band, true), { wash: R5.ink, ink: null });
  paint(P('chest', 'M36.2 95.3L41 86.4Q41.8 84.9 44 84.9H56Q58.2 84.9 59 86.4L63.8 95.3Z'), { wash: R5.accent, ink: R5.ink, sw: sw * .7 / s });
  for (const cx of [31.7, 68.3]) paint(ellPts(cx - 50, 83 - 95.3, 1.4, 1.4, 10), { wash: R5.shell, ink: R5.ink, sw: sw * .55 / s });

  // head group: neck rings, connectors, shell, fin, visor, eyes (tilts and lags as one piece)
  push(); translate(0, -28.3 + (o.headDy || 0)); if (o.tilt) rotate(o.tilt); translate(0, 28.3);
  rs('neck');
  shellPaint(rrPts(35.5 - 50, 71.4 - 95.3, 29, 6.2, 3.1)); shellPaint(rrPts(35.5 - 50, 66 - 95.3, 29, 6.2, 3.1));
  rs('ears');
  const earA = 'M10.6 36C6.4 36 4.7 40 4.7 45.2C4.7 50.4 6.4 54.4 10.6 54.4Z';
  const earB = 'M12.2 33H17.3V57.5H12.2Q9.4 57.5 9.4 54.6V35.9Q9.4 33 12.2 33Z';
  for (const m of [false, true]) { shellPaint(P('earA', earA, m)); shellPaint(P('earB', earB, m)); }
  rs('fin');
  push(); translate(2, -79.3); rotate(o.fin || 0); translate(-2, 79.3);   // pivots where the fin meets the head
  paint(P('fin', 'M52 16L57.7 7.9Q58.8 6 61 6H71.8Q74.8 6 75.7 8.9L79 20.7Z'), { wash: R5.accent, ink: R5.ink, sw: sw / s });
  pop();
  if ((o.finSpin || 0) > .05) for (let k = 0; k < 3; k++)   // little motion arcs around the fin while it works
    inkLine([[8 + k * 6, -92 - k * 5], [16 + k * 6, -97 - k * 5], [24 + k * 6, -94 - k * 5]], sw * .7 / s, R5.accent, 'ink', .8);
  rs('shell');
  shellPaint(P('head', 'M41 15.1H60C74 15.1 84 22.2 84 34.4V54.3C84 63.1 77.1 67 65.5 67H34.5C22.9 67 16 63.1 16 54.3V34.4C16 22.2 26 15.1 41 15.1Z'));
  for (const [cx, cy] of [[31.7, 26.5], [68.3, 26.5], [31.7, 58.3], [68.3, 58.3]]) paint(ellPts(cx - 50, cy - 95.3, 1.4, 1.4, 10), { wash: R5.shell, ink: R5.ink, sw: sw * .55 / s });
  rs('visor');
  paint(P('visor', 'M29.4 36.2H70.6C75.7 36.2 77.8 39.1 77.8 43.1V46.4C77.8 51.2 75.7 53.2 70.6 53.2H29.4C24.3 53.2 22.2 51.2 22.2 46.4V43.1C22.2 39.1 24.3 36.2 29.4 36.2Z'),
    { wash: R5.ink, ink: R5.ink, sw: sw * .6 / s });
  // the two eyes: identical, vertical, rounded; they only slide together (gaze) and blink
  rs('eyes');
  const lx = clamp(o.look || 0, -1, 1) * 4.5, bl = 1 - clamp(o.blink || 0) * .85, eh = 12.8 * bl;
  for (const ex of [36.5, 58.5]) paint(rrPts(ex - 50 + lx, 38.3 - 95.3 + (12.8 - eh) / 2, 5, eh, Math.min(2.5, eh / 2)), { wash: R5.shell, ink: null });
  pop();
  pop();
  if (o.emote) emote(o.emote, x + 34 * s, y - 100 * s, s * 5.5, o.emoteK ?? 1, o.emoteAge ?? T);
  boilSeed(`after r05 ${id}`);
}
