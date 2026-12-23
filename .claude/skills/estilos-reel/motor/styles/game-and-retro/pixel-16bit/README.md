# 16-bit pixel art

Drawn small, snapped to a 16-colour palette with ordered dither, scaled up hard.

[![Storyboard of the rocket story in the 16-bit pixel art look: pad, tanks, lift-off, turn, staging, orbit](storyboard.jpg)](../../../showcase/rocket/pixel-16bit.mp4)

**[Watch the 24 second example](../../../showcase/rocket/pixel-16bit.mp4)** (with sound) · [the code that draws it](story.js) · [the script every style follows](../../../story/rocket.js)

| | |
|---|---|
| Family | Game & retro eras |
| Status | **showcase**. The rocket story is rendered in this repo, with sound. Nobody has reported a published video in this look yet. |
| The example runs on | Canvas 2D (kit/story-kit.js) · bitmap type (kit/pixel-font.js) · FFmpeg |
| You could also build it with | HyperFrames · Canvas + palette quantiser (pixelfx style) |
| Cost | free, local |

**Use it when:** Retro games, indie stories, anything cute.
**Skip it when:** Fine detail or small text.

## The idea

A lost 1992 launch game. Each sentence is one stage, the HUD reports the physics, and the last screen says STAGE CLEAR.

## Art direction

| Colour | Use |
|---|---|
| `#1a1c2c` | darkest |
| `#5d275d` | dusk |
| `#b13e53` | red |
| `#ef7d57` | orange |
| `#ffcd75` | yellow |
| `#a7f070` | HUD green |
| `#41a6f6` | oxygen |
| `#73eff7` | spark cyan |
| `#f4f4f4` | hull |
| `#94b0c2` | grey |

- **Type:** 5 x 7 bitmap font at 1 native pixel. Captions in boxes with a light border, key words yellow.
- **Light:** Painted: warm rim from the low sun on the left of the hull, cool shadow on the right. Highlights are single pixels.
- **Material:** Sweetie-16 palette with 4 x 4 ordered dither. 1 game pixel = 5 page pixels. Nothing is ever placed between pixels.
- **Camera:** Side scroller. Layers move at 0.1, 0.25, 0.5, 0.8 and 1 times the speed of the ground.
- **Transition:** The screen dissolves in 16 px blocks, 0.4 s.
- **Sound:** Chip arpeggio at 132 bpm, coin on key values, blips for HUD changes, one boom at ignition.

## Storyboard

| # | Beat | Shot | Action | Camera |
|---|---|---|---|---|
| 1 | **On the pad**<br>"How does a rocket reach orbit?" | Dusk launch site: mountains, sea, red gantry, rocket with a steaming vent | PRESS START blinks, lights run up the gantry | Slow scroll to the right |
| 2 | **Inside the tanks**<br>"About 90% of its weight is fuel and oxygen." | Dark service screen, rocket left with open tanks, two gauges wired to it on the right | Waves rise in OXYGEN and FUEL, the bar in the HUD runs to 90% | Locked |
| 3 | **Lift-off**<br>"Gas blasts down, so the rocket goes up." | Launch site again | Four-frame smoke sprites roll out, sparks, ALT starts counting | Ground scrolls down, 2 px shake |
| 4 | **The gravity turn**<br>"Then it tips over, to race sideways." | High sky with two cloud banks | Rocket turns in 8 steps, speed lines, SPD rises in the HUD | Clouds scroll left at three speeds |
| 5 | **Staging**<br>"Tank empty? Drop it. Lighter is faster." | Violet nebula in dither | STAGE 1 flips from EMPTY to DROPPED, the sprite tumbles, -WEIGHT pops up | Locked |
| 6 | **Orbit**<br>"At 7.8 km/s, it falls around the Earth." | Dithered Earth with a light side, ring of dots | The capsule circles, STAGE CLEAR! blinks | Locked |

## The look, as rules

- One shared palette (Sweetie-16 here).
- Native 144 × 256, scale by an integer.
- Text is rendered in the low-res buffer too.
- The HUD lives in the same low-res buffer and uses a pixel font (the vendored pixelfx font is upper-case only).
- A cutaway or diagram reads best on a dark, dithered ground with 3 to 4 bright accent colours.
- Sound belongs to the look: chip blips on every UI change, a pulse-wave bed, one boom on the biggest moment.

## How it moves

Animate at 8 to 12 fps for sprites while the camera or particles run at 30 fps. Move in whole pixels only.

## Pitfalls

- Never scale by a non-integer.
- Do not blur. Nearest-neighbour only.
- pixelfx packs colours as ABGR integers and its alpha is dithered, not blended. Check both before debugging "wrong" colours.
- Flat is the failure mode. Add motion on every layer (parallax, shake, particles, hit-stop), not just on the subject.

## Use it

- **Play it live:** `npm run play`, then open `http://localhost:4173/showcase/player.html?pack=game-and-retro/pixel-16bit&play`
- **Render it again:** `node scripts/render-story.mjs pixel-16bit --stills --video`
- **With an agent:** install the pack ([how](../../../docs/install-agents.md)) and ask for a video in the *16-bit pixel art* look, or paste this:

```text
Make a vertical video (9:16, 30 fps) about <TOPIC> in the "16-bit pixel art" look from reel-skills.
Read styles/game-and-retro/pixel-16bit/SKILL.md and story.js first and reuse their drawing functions.
The example's idea: A lost 1992 launch game. Each sentence is one stage, the HUD reports the physics, and the last screen says STAGE CLEAR. Find the version of that idea that fits <TOPIC>; do not put the rocket in unless the topic is rockets.
Palette: #1a1c2c darkest, #5d275d dusk, #b13e53 red, #ef7d57 orange, #ffcd75 yellow, #a7f070 HUD green, #41a6f6 oxygen, #73eff7 spark cyan, #f4f4f4 hull, #94b0c2 grey.
Type: 5 x 7 bitmap font at 1 native pixel. Captions in boxes with a light border, key words yellow.
Light: Painted: warm rim from the low sun on the left of the hull, cool shadow on the right. Highlights are single pixels.
Material: Sweetie-16 palette with 4 x 4 ordered dither. 1 game pixel = 5 page pixels. Nothing is ever placed between pixels.
Camera: Side scroller. Layers move at 0.1, 0.25, 0.5, 0.8 and 1 times the speed of the ground.
Transition: The screen dissolves in 16 px blocks, 0.4 s.
Sound: Chip arpeggio at 132 bpm, coin on key values, blips for HUD changes, one boom at ignition.
Write a six-line storyboard (shot, action, camera) and show it to me before you write code. Then render one still per scene, look at every still, fix what is wrong, and only then render the video.
```

## Also in this look

- [studies/pixel-engine](../../../studies/pixel-engine/): a separate motion study, a car engine cut open in pixel art, with a live HUD. [Video](../../../studies/videos/pixel-engine.mp4)

## Sources

- pixelfx (MIT)
- mg-styles-15 pixel
- its-applied-ai.com/r/styles #15 "Pixel Art" (pixelfx, https://github.com/patch-gg/pixelfx)

<sub>Generated from `pack.json` by `npm run build`. Edit `pack.json` or `story.js`, not this file.</sub>
