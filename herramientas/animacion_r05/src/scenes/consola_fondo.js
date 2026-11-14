// consola_fondo.js: fondo sin robot vertical intro for the TECNOFIX console-maintenance reel.
// An overheating console rattles on the bench; R05 pops up, notices, gets an idea and cools it with its fin.
(() => {
  const C = { wall: '#DCE4E6', wallDk: '#B9C7CC', board: '#C9D3D6', wood: '#C98F5E', woodDk: '#9C6A42',
              box: '#2E3A44', boxLt: '#4A5966', heat: '#F08A25', smoke: '#8C979D', air: '#7FB8D8', ok: '#5BC48A', bad: '#E5533D' };
  const BX = 265, BY = 1240, RX = 735, RY = 1262, S = 4.3;   // console centre-x and bench line; robot base; robot scale

  function consola(t, lt, dur) {
    const shake = 7, cool = 0;
    camBegin(505, 840, 1.2);

    // wall, pegboard and a shelf: one quiet world in the brand's blue-greys
    boilSeed('wall');
    paint(rectPts(-200, -200, W + 400, BY + 260), { wash: C.wall, ink: null });
    for (let k = 0; k < 6; k++) inkLine([[-40, 200 + k * 170 + 20 * hash(k)], [W + 40, 230 + k * 170]], 9, mixCol(C.wall, C.wallDk, .35), 'dry', .4);
    paint(rectPts(-100, 330, W + 200, 520, 8), { wash: C.board, ink: null });
    boilSeed('pegs');
    for (let i = 0; i < 48; i++) { const px = 60 + (i % 12) * 88, py = 380 + Math.floor(i / 12) * 120;
      paint(ellPts(px, py, 6, 6, 8), { wash: C.wallDk, ink: null }); }
    boilSeed('shelf');
    paint(rectPts(80, 640, 920, 22, 3), { wash: C.wood, fill: C.woodDk, fillOp: 60, tex: .4, ink: PAL.ink, sw: 1.2 });

    // the console: rattles, smokes and glows hot until R05 cools it
    const [sx, sy] = [shake * Math.sin(lt * 61), shake * .5 * Math.sin(lt * 47 + 1)];
    boilSeed('console');
    glow(BX + sx, BY - 60, 260, C.heat, .35 * (1 - cool));
    paint(rrPts(BX - 190 + sx, BY - 120 + sy, 380, 120, 22, 2), { wash: C.box, ink: PAL.ink, sw: 1.6 });
    paint(rrPts(BX - 175 + sx, BY - 112 + sy, 350, 26, 12, 1), { wash: C.boxLt, ink: null });
    for (let k = 0; k < 7; k++) inkLine([[BX - 150 + k * 22 + sx, BY - 70 + sy], [BX - 150 + k * 22 + sx, BY - 30 + sy]], 1.1, '#11191F', 'ink', 0);
    inkLine([[BX + 20 + sx, BY - 52 + sy], [BX + 140 + sx, BY - 52 + sy]], 1.2, '#11191F', 'ink', 0);
    const led = C.bad;
    glow(BX + 160 + sx, BY - 30 + sy, 40, led, .9);
    paint(ellPts(BX + 160 + sx, BY - 30 + sy, 8, 8, 10), { wash: led, ink: PAL.ink, sw: .8 });

    // heat waves rising, fading out as it cools
    boilSeed('heat');
    for (let k = 0; k < 3; k++) {
      const ph = frac(lt * .7 + k / 3), a = (1 - cool) * Math.sin(ph * Math.PI);
      if (a < .08) continue;
      const x0 = BX - 90 + k * 90, y0 = BY - 140 - ph * 220, pts = [];
      for (let j = 0; j <= 6; j++) pts.push([x0 + 14 * Math.sin(j * 1.2 + lt * 6 + k), y0 - j * 22]);
      inkLine(pts, 2.2 * a, mixCol(C.wall, C.heat, a), 'ink', .8);
    }
    // smoke puffs: rise while hot; the breeze blows them off to the left
    boilSeed('smoke');
    for (let k = 0; k < 9; k++) {
      const born = .3 + k * .75; if (lt < born) continue;
      const age = lt - born, blow = 0;
      const x = BX - 60 + 40 * k + 18 * Math.sin(age * 2) - blow * 700, y = BY - 150 - age * 70 - blow * 60;
      const r = 26 + age * 9, a = Math.max(0, 1 - age / 3.2) * (1 - blow);
      if (a > .05) paint(ellPts(x, y, r, r * .8, 16, 4), { fill: C.smoke, fillOp: 150 * a, bleed: .25, tex: .4, ink: null });
    }

    // the bench in front hides the robot's lower bust
    boilSeed('bench');
    paint(rectPts(-200, BY, W + 400, 900, 6), { wash: C.wood, ink: null });
    inkLine([[-50, BY], [W + 50, BY]], 2.2, PAL.ink, 'ink', .2);
    inkLine([[-50, BY + 22], [W + 50, BY + 22]], 1.2, C.woodDk, 'ink', .2);
    for (const yy of [1460, 1690]) inkLine([[-50, yy], [W + 50, yy + 6]], 1, C.woodDk, 'dry', .3);

    camEnd();
    if (lt < .45) brushWipe(.5 + lt / .9, [R5.ink, '#2E4D5F']);                 // transition in
  }
  shots([[0, consola]]);
})();
