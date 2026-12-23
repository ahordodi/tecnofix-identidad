# Isometric 2.5D

A tiny world on a floating slab, 30-degree projection, no vanishing point.

[![Storyboard of the rocket story in the Isometric 2.5D look: pad, tanks, lift-off, turn, staging, orbit](storyboard.jpg)](../../../showcase/rocket/isometric-2-5d.mp4)

**[Watch the 24 second example](../../../showcase/rocket/isometric-2-5d.mp4)** (with sound) · [the code that draws it](story.js) · [the script every style follows](../../../story/rocket.js)

| | |
|---|---|
| Family | Flat, sticker & explainer |
| Status | **showcase**. The rocket story is rendered in this repo, with sound. Nobody has reported a published video in this look yet. |
| The example runs on | Canvas 2D (kit/story-kit.js) · FFmpeg |
| You could also build it with | HyperFrames · SVG or Canvas with an iso projection helper |
| Cost | free, local |

**Use it when:** Systems, cities, server rooms, "how a place works".
**Skip it when:** Anything with a camera move through space.

## The idea

A desk toy: one floating slab whose top surface is replaced for every chapter.

## Art direction

| Colour | Use |
|---|---|
| `#f3f1fa` | light faces |
| `#b9bddb` | side faces |
| `#f0524f` | rocket red |
| `#4f8ef0` | oxygen and sea |
| `#ffb03a` | fuel |
| `#8fd6a4` | meadow |
| `#4a4c78` | slab |

- **Type:** Segoe UI Black, 48 px captions in an indigo pill, 64 px numbers at the upper right.
- **Light:** Fixed key from the upper left: top face 100%, left face 86%, right face 68% of the colour.
- **Material:** Flat planes, three tones per object, cylinders shaded in vertical bands.
- **Camera:** Fixed isometric view. Objects rise and loop, the view never moves.
- **Transition:** The next slab rises from below and pushes the old one up, 0.5 s.
- **Sound:** Lo-fi bed at 104 bpm, pops for pieces that rise.

## Storyboard

| # | Beat | Shot | Action | Camera |
|---|---|---|---|---|
| 1 | **On the pad**<br>"How does a rocket reach orbit?" | Meadow slab, rocket on a plate, red truck, four trees | Trees and truck pop up from the middle outward, truck drives a short loop | Fixed |
| 2 | **Inside the tanks**<br>"About 90% of its weight is fuel and oxygen." | Warehouse floor, open rocket, ten cubes in a row | Nine cubes turn blue or orange and are lifted into the tanks, one stays grey, 90% | Fixed |
| 3 | **Lift-off**<br>"Gas blasts down, so the rocket goes up." | Meadow with smoke spheres in two tones | Spheres roll outward over the slab edge, red arrow down, blue arrow up | Fixed |
| 4 | **The gravity turn**<br>"Then it tips over, to race sideways." | Half coast, half sea; the shadow of the rocket lies on the water | The rocket leans and its shadow runs to the right, a red arrow lies on the ground | Fixed |
| 5 | **Staging**<br>"Tank empty? Drop it. Lighter is faster." | Sea slab, small boat | The lower stage drops into the water with a ring of foam, the upper one leaves the frame top | Fixed |
| 6 | **Orbit**<br>"At 7.8 km/s, it falls around the Earth." | Small slab with the Earth above it and one gold ring | The capsule follows the ring, in front and behind | Fixed |

## The look, as rules

- True 30-degree projection.
- Three tones per object (top, left, right).
- Soft ground shadow ellipse.

## How it moves

Objects rise from the slab one by one. Tiny parts (cars, people) loop. The camera does not move; the world breathes.

## Pitfalls

- Do not mix perspective and isometric.
- Keep one light direction.

## Use it

- **Play it live:** `npm run play`, then open `http://localhost:4173/showcase/player.html?pack=flat-and-sticker/isometric-2-5d&play`
- **Render it again:** `node scripts/render-story.mjs isometric-2-5d --stills --video`
- **With an agent:** install the pack ([how](../../../docs/install-agents.md)) and ask for a video in the *Isometric 2.5D* look, or paste this:

```text
Make a vertical video (9:16, 30 fps) about <TOPIC> in the "Isometric 2.5D" look from reel-skills.
Read styles/flat-and-sticker/isometric-2-5d/SKILL.md and story.js first and reuse their drawing functions.
The example's idea: A desk toy: one floating slab whose top surface is replaced for every chapter. Find the version of that idea that fits <TOPIC>; do not put the rocket in unless the topic is rockets.
Palette: #f3f1fa light faces, #b9bddb side faces, #f0524f rocket red, #4f8ef0 oxygen and sea, #ffb03a fuel, #8fd6a4 meadow, #4a4c78 slab.
Type: Segoe UI Black, 48 px captions in an indigo pill, 64 px numbers at the upper right.
Light: Fixed key from the upper left: top face 100%, left face 86%, right face 68% of the colour.
Material: Flat planes, three tones per object, cylinders shaded in vertical bands.
Camera: Fixed isometric view. Objects rise and loop, the view never moves.
Transition: The next slab rises from below and pushes the old one up, 0.5 s.
Sound: Lo-fi bed at 104 bpm, pops for pieces that rise.
Write a six-line storyboard (shot, action, camera) and show it to me before you write code. Then render one still per scene, look at every still, fix what is wrong, and only then render the video.
```

## Sources

- mg-styles-15 isometric (not the lemo-opuscar version)

<sub>Generated from `pack.json` by `npm run build`. Edit `pack.json` or `story.js`, not this file.</sub>
