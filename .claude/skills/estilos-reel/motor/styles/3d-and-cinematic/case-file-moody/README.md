# Moody case file

Low-key light, one hard beam, fog, a desaturated grade and evidence-board red string.

[![Storyboard of the rocket story in the Moody case file look: pad, tanks, lift-off, turn, staging, orbit](storyboard.jpg)](../../../showcase/rocket/case-file-moody.mp4)

**[Watch the 24 second example](../../../showcase/rocket/case-file-moody.mp4)** (with sound) · [the code that draws it](story.js) · [the script every style follows](../../../story/rocket.js)

| | |
|---|---|
| Family | 3D & cinematic |
| Status | **showcase**. The rocket story is rendered in this repo, with sound. Nobody has reported a published video in this look yet. |
| The example runs on | three.js (kit/vendor, through kit/story-3d.js) · Canvas 2D for captions and overlays (kit/story-kit.js) · FFmpeg |
| You could also build it with | Blender or Three.js · HyperFrames for the overlay and grade |
| Cost | free, local, GPU helps |

**Use it when:** Mysteries, investigations, true-crime and "what really happened".
**Skip it when:** Light topics.

## The idea

A detective who cannot sleep solves the question How does a rocket reach orbit? with photos, pins and string.

## Art direction

| Colour | Use |
|---|---|
| `#1c1a17` | cork in shadow |
| `#cfc6b0` | paper |
| `#e8e6e0` | photo white |
| `#c8281e` | string and pencil |
| `#2f6f9f` | blue pins |
| `#285a6e` | teal shade |

- **Type:** Courier Prime / Courier New on typed cards, Segoe Print in red pencil. Key word red.
- **Light:** One swinging lamp from above: a hard oval that moves 3 degrees, everything else falls to 10%. Dust in the beam.
- **Material:** Cork board, silver-gelatin prints rendered from our own 3D rocket, index cards, tape. Desaturated to 45% and pushed toward teal; grain and vignette.
- **Camera:** One continuous move over a 2800 x 2700 px wall, with small hand tremor. No cut in 24 seconds.
- **Transition:** None. The camera travels along the string.
- **Sound:** Epic bed at 66 bpm with a low drone, thuds for photos, string ticks.

## Storyboard

| # | Beat | Shot | Action | Camera |
|---|---|---|---|---|
| 1 | **On the pad**<br>"How does a rocket reach orbit?" | Corner one: card CASE FILE / ROCKET / status: open and a photo of the rocket at the tower | The note to orbit? drops the last centimetre and bounces | Drifts in |
| 2 | **Inside the tanks**<br>"About 90% of its weight is fuel and oxygen." | Corner two: x-ray photo of two tanks, card WEIGHT CHECK | Nine tally marks are scratched, 90% in red pencil, string to OXYGEN and FUEL | Travels right |
| 3 | **Lift-off**<br>"Gas blasts down, so the rocket goes up." | Corner three: three photos in sequence | The pencil draws gas down and rocket up beside them | Small jolt at ignition |
| 4 | **The gravity turn**<br>"Then it tips over, to race sideways." | Corner four: graph paper FLIGHT PATH | Cut-out rockets are pinned along a string that bends, sideways! | Follows the bend |
| 5 | **Staging**<br>"Tank empty? Drop it. Lighter is faster." | Corner five: a photo torn in half | The halves slide apart, tag TANK 1 EMPTY, arrow lighter | Travels down |
| 6 | **Orbit**<br>"At 7.8 km/s, it falls around the Earth." | Corner six: photo of the Earth | String is pulled round ten pins into a circle, SOLVED is stamped | Slow push, holds |

## The look, as rules

- One spot light, deep shadows.
- Desaturate 55% and tint towards teal.
- Heavy grain and vignette.
- Monospace case-file label.

## How it moves

Very slow push-in. Pinned notes drop in with a tiny bounce. Red string draws between them.

## Pitfalls

- Under-lit is a risk on phone screens. Keep the subject at least 12% luminance.
- Do not fake real case numbers.

## Use it

- **Play it live:** `npm run play`, then open `http://localhost:4173/showcase/player.html?pack=3d-and-cinematic/case-file-moody&play`
- **Render it again:** `node scripts/render-story.mjs case-file-moody --stills --video`
- **With an agent:** install the pack ([how](../../../docs/install-agents.md)) and ask for a video in the *Moody case file* look, or paste this:

```text
Make a vertical video (9:16, 30 fps) about <TOPIC> in the "Moody case file" look from reel-skills.
Read styles/3d-and-cinematic/case-file-moody/SKILL.md and story.js first and reuse their drawing functions.
The example's idea: A detective who cannot sleep solves the question How does a rocket reach orbit? with photos, pins and string. Find the version of that idea that fits <TOPIC>; do not put the rocket in unless the topic is rockets.
Palette: #1c1a17 cork in shadow, #cfc6b0 paper, #e8e6e0 photo white, #c8281e string and pencil, #2f6f9f blue pins, #285a6e teal shade.
Type: Courier Prime / Courier New on typed cards, Segoe Print in red pencil. Key word red.
Light: One swinging lamp from above: a hard oval that moves 3 degrees, everything else falls to 10%. Dust in the beam.
Material: Cork board, silver-gelatin prints rendered from our own 3D rocket, index cards, tape. Desaturated to 45% and pushed toward teal; grain and vignette.
Camera: One continuous move over a 2800 x 2700 px wall, with small hand tremor. No cut in 24 seconds.
Transition: None. The camera travels along the string.
Sound: Epic bed at 66 bpm with a low drone, thuds for photos, string ticks.
Write a six-line storyboard (shot, action, camera) and show it to me before you write code. Then render one still per scene, look at every still, fix what is wrong, and only then render the video.
```

## Sources

- Finn notes G03: moody case file

<sub>Generated from `pack.json` by `npm run build`. Edit `pack.json` or `story.js`, not this file.</sub>
