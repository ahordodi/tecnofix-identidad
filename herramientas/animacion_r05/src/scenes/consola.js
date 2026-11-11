// consola.js: 6 s vertical intro for the TECNOFIX console-maintenance reel.
// An overheating console rattles on the bench; R05 pops up, notices, gets an idea and cools it with its fin.
(() => {
  const C = { wall: '#DCE4E6', wallDk: '#B9C7CC', board: '#C9D3D6', wood: '#C98F5E', woodDk: '#9C6A42',
              box: '#2E3A44', boxLt: '#4A5966', heat: '#F08A25', smoke: '#8C979D', air: '#7FB8D8', ok: '#5BC48A', bad: '#E5533D' };
  const BX = 300, BY = 1240, RX = 735, RY = 1262, S = 4.3;   // console centre-x and bench line; robot base; robot scale

  function consola(t, lt, dur) {
    const shake = 7 * (1 - seg(lt, 3.9, 4.4)), cool = seg(lt, 3.8, 4.5);
    camBegin(505 + 6 * wob(lt, .15), 840, 1.2 + .015 * lt);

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
    const led = mixCol(C.bad, C.ok, seg(lt, 4.15, 4.35));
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
    for (let k = 0; k < 4; k++) {
      const born = .3 + k * .75; if (lt < born) continue;
      const age = lt - born, blow = seg(lt, 3.75, 4.4);
      const x = BX - 60 + 40 * k + 18 * Math.sin(age * 2) - blow * 700, y = BY - 150 - age * 70 - blow * 60;
      const r = 26 + age * 9, a = Math.max(0, 1 - age / 3.2) * (1 - blow);
      if (a > .05) paint(ellPts(x, y, r, r * .8, 16, 4), { fill: C.smoke, fillOp: 150 * a, bleed: .25, tex: .4, ink: null });
    }

    // R05: hidden behind the bench, pops up, notices, leans, gets the idea, cools, bounces
    const up = backOut(seg(lt, 1.6, 2.02)), land = spring(lt, 2.02, 7, 20);
    const lean = kf(lt, [[2.9, 0], [3.25, -.11], [3.55, -.11], [3.75, -.04], [4.5, -.04], [4.75, 0]]);
    const tilt = kf(lt, [[2.9, 0], [3.25, -.09], [3.45, -.09], [3.6, .05], [4.5, .05], [4.7, 0]], backOut);
    const look = kf(lt, [[2.15, 0], [2.3, -1], [4.45, -1], [4.65, .15]]);
    const bounce = lt > 4.5 ? -Math.abs(Math.sin((lt - 4.5) * Math.PI * 2.1)) * 34 * (1 - seg(lt, 5.4, 5.9)) : 0;
    const takeK = spring(lt, 2.25, 9, 24) * .12, finning = seg(lt, 3.7, 3.8) * (1 - seg(lt, 4.45, 4.6));
    const blink = (lt > 2.0 && lt < 2.08) || (lt > 5.0 && lt < 5.08) ? 1 : 0;
    const em = lt < 2.25 ? null : lt < 2.95 ? ['!', 2.25] : lt < 3.35 ? null : lt < 4.4 ? ['bulb', 3.35] : lt > 4.6 ? ['spark', 4.6] : null;
    if (em && em[0] === 'bulb') glow(RX + 120, RY - 4.3 * 100, 120, '#FFD36B', .5 * seg(lt, 3.35, 3.5));
    r05(RX, RY, S, {
      dy: lerp(560, 0, up) + bounce, sq: -.06 * (1 - up) * (up > 0 ? 1 : 0) + land * .08 + takeK + (bounce ? -.02 : 0),
      rot: lean, tilt, headDy: land * 3, look, blink,
      fin: finning ? Math.sin(lt * 46) * .35 : .05 * wob(lt, 1), finSpin: finning,
      emote: em && em[0], emoteK: em ? seg(lt, em[1], em[1] + .18) : 0, emoteAge: em ? lt - em[1] : 0, noShadow: true,
    });

    // breeze from the fin to the console
    if (finning > .05) { boilSeed('breeze');
      for (let k = 0; k < 4; k++) { const ph = frac(lt * 2.4 + k / 4), x0 = RX - 120 - ph * 330, y0 = RY - 330 + k * 34;
        inkLine([[x0, y0], [x0 - 60, y0 - 10], [x0 - 120, y0 + 4]], 2.4 * Math.sin(ph * Math.PI) * finning, C.air, 'ink', .8); } }

    // the bench in front hides the robot's lower bust
    boilSeed('bench');
    paint(rectPts(-200, BY, W + 400, 900, 6), { wash: C.wood, ink: null });
    inkLine([[-50, BY], [W + 50, BY]], 2.2, PAL.ink, 'ink', .2);
    inkLine([[-50, BY + 22], [W + 50, BY + 22]], 1.2, C.woodDk, 'ink', .2);
    for (const yy of [1460, 1690]) inkLine([[-50, yy], [W + 50, yy + 6]], 1, C.woodDk, 'dry', .3);

    const at = toScreen(RX, RY - 260);
    camEnd();
    if (lt < .45) brushWipe(.5 + lt / .9, [R5.ink, '#2E4D5F']);                 // transition in
    if (lt > dur - .65) iris(...at, lerp(1300, 0, easeIn(seg(lt, dur - .65, dur - .05))), R5.ink);   // out
  }
  shots([[0, consola]]);
})();
