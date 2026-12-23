---
name: reel-skills-pixel-16bit
description: 16-bit pixel art look for vertical (9:16) video. Drawn small, snapped to a 16-colour palette with ordered dither, scaled up hard. Good for: Retro games, indie stories, anything cute. Not for: Fine detail or small text.
---

# 16-bit pixel art

Drawn small, snapped to a 16-colour palette with ordered dither, scaled up hard.

- **Use it when:** Retro games, indie stories, anything cute.
- **Skip it when:** Fine detail or small text.

## Files in this folder
- `storyboard.jpg` and `preview.png`: the finished look, six scenes of one example story. Look at both before you plan.
- `story.js`: the code of that example. It is the recipe: palette, textures, drawing functions, staging, caption style, sound.
- `pack.json`: the same facts as this file, as data.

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

## The look (keep these in every scene, not only the first)
- One shared palette (Sweetie-16 here).
- Native 144 × 256, scale by an integer.
- Text is rendered in the low-res buffer too.
- The HUD lives in the same low-res buffer and uses a pixel font (the vendored pixelfx font is upper-case only).
- A cutaway or diagram reads best on a dark, dithered ground with 3 to 4 bright accent colours.
- Sound belongs to the look: chip blips on every UI change, a pulse-wave bed, one boom on the biggest moment.

## How it moves
Animate at 8 to 12 fps for sprites while the camera or particles run at 30 fps. Move in whole pixels only.

## How the example tells a story in this look
Idea: A lost 1992 launch game. Each sentence is one stage, the HUD reports the physics, and the last screen says STAGE CLEAR.

| # | Beat | Shot | Action | Camera |
|---|---|---|---|---|
| 1 | **On the pad**<br>"How does a rocket reach orbit?" | Dusk launch site: mountains, sea, red gantry, rocket with a steaming vent | PRESS START blinks, lights run up the gantry | Slow scroll to the right |
| 2 | **Inside the tanks**<br>"About 90% of its weight is fuel and oxygen." | Dark service screen, rocket left with open tanks, two gauges wired to it on the right | Waves rise in OXYGEN and FUEL, the bar in the HUD runs to 90% | Locked |
| 3 | **Lift-off**<br>"Gas blasts down, so the rocket goes up." | Launch site again | Four-frame smoke sprites roll out, sparks, ALT starts counting | Ground scrolls down, 2 px shake |
| 4 | **The gravity turn**<br>"Then it tips over, to race sideways." | High sky with two cloud banks | Rocket turns in 8 steps, speed lines, SPD rises in the HUD | Clouds scroll left at three speeds |
| 5 | **Staging**<br>"Tank empty? Drop it. Lighter is faster." | Violet nebula in dither | STAGE 1 flips from EMPTY to DROPPED, the sprite tumbles, -WEIGHT pops up | Locked |
| 6 | **Orbit**<br>"At 7.8 km/s, it falls around the Earth." | Dithered Earth with a light side, ring of dots | The capsule circles, STAGE CLEAR! blinks | Locked |

Take the method from it, not the subject: one idea per scene, one thing that changes on screen while the line is read, and a picture that could only exist in this look. Do not put a rocket in a video that is not about rockets.

## Build it
1. Write the script and time it on a real voice or a word list. One sentence per scene.
2. Write a storyboard with shot, action and camera for each scene, like the table above. Show it to the user.
3. Copy `reel-skills-kit/` into the project (it holds the runtime, the renderer and a working template) and follow `reel-skills-kit/template/README.md`. Reuse the drawing functions from `story.js`. The example runs on: Canvas 2D (kit/story-kit.js); bitmap type (kit/pixel-font.js); FFmpeg. Other ways that work: HyperFrames; Canvas + palette quantiser (pixelfx style).
4. Render one still per scene and look at each one at full size. Compare with `storyboard.jpg`. Fix before you render the video.
5. Run the QA gate (skill `reel-skills-qa-gate`) and the house rules (skill `reel-skills-house-rules`) before you call it done.

## Pitfalls
- Never scale by a non-integer.
- Do not blur. Nearest-neighbour only.
- pixelfx packs colours as ABGR integers and its alpha is dithered, not blended. Check both before debugging "wrong" colours.
- Flat is the failure mode. Add motion on every layer (parallax, shake, particles, hit-stop), not just on the subject.

## Status
showcase: The rocket story is rendered in this repo, with sound. Nobody has reported a published video in this look yet.
