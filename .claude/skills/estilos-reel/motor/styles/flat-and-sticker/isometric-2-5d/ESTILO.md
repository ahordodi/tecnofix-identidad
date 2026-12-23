---
name: reel-skills-isometric-2-5d
description: Isometric 2.5D look for vertical (9:16) video. A tiny world on a floating slab, 30-degree projection, no vanishing point. Good for: Systems, cities, server rooms, "how a place works". Not for: Anything with a camera move through space.
---

# Isometric 2.5D

A tiny world on a floating slab, 30-degree projection, no vanishing point.

- **Use it when:** Systems, cities, server rooms, "how a place works".
- **Skip it when:** Anything with a camera move through space.

## Files in this folder
- `storyboard.jpg` and `preview.png`: the finished look, six scenes of one example story. Look at both before you plan.
- `story.js`: the code of that example. It is the recipe: palette, textures, drawing functions, staging, caption style, sound.
- `pack.json`: the same facts as this file, as data.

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

## The look (keep these in every scene, not only the first)
- True 30-degree projection.
- Three tones per object (top, left, right).
- Soft ground shadow ellipse.

## How it moves
Objects rise from the slab one by one. Tiny parts (cars, people) loop. The camera does not move; the world breathes.

## How the example tells a story in this look
Idea: A desk toy: one floating slab whose top surface is replaced for every chapter.

| # | Beat | Shot | Action | Camera |
|---|---|---|---|---|
| 1 | **On the pad**<br>"How does a rocket reach orbit?" | Meadow slab, rocket on a plate, red truck, four trees | Trees and truck pop up from the middle outward, truck drives a short loop | Fixed |
| 2 | **Inside the tanks**<br>"About 90% of its weight is fuel and oxygen." | Warehouse floor, open rocket, ten cubes in a row | Nine cubes turn blue or orange and are lifted into the tanks, one stays grey, 90% | Fixed |
| 3 | **Lift-off**<br>"Gas blasts down, so the rocket goes up." | Meadow with smoke spheres in two tones | Spheres roll outward over the slab edge, red arrow down, blue arrow up | Fixed |
| 4 | **The gravity turn**<br>"Then it tips over, to race sideways." | Half coast, half sea; the shadow of the rocket lies on the water | The rocket leans and its shadow runs to the right, a red arrow lies on the ground | Fixed |
| 5 | **Staging**<br>"Tank empty? Drop it. Lighter is faster." | Sea slab, small boat | The lower stage drops into the water with a ring of foam, the upper one leaves the frame top | Fixed |
| 6 | **Orbit**<br>"At 7.8 km/s, it falls around the Earth." | Small slab with the Earth above it and one gold ring | The capsule follows the ring, in front and behind | Fixed |

Take the method from it, not the subject: one idea per scene, one thing that changes on screen while the line is read, and a picture that could only exist in this look. Do not put a rocket in a video that is not about rockets.

## Build it
1. Write the script and time it on a real voice or a word list. One sentence per scene.
2. Write a storyboard with shot, action and camera for each scene, like the table above. Show it to the user.
3. Copy `reel-skills-kit/` into the project (it holds the runtime, the renderer and a working template) and follow `reel-skills-kit/template/README.md`. Reuse the drawing functions from `story.js`. The example runs on: Canvas 2D (kit/story-kit.js); FFmpeg. Other ways that work: HyperFrames; SVG or Canvas with an iso projection helper.
4. Render one still per scene and look at each one at full size. Compare with `storyboard.jpg`. Fix before you render the video.
5. Run the QA gate (skill `reel-skills-qa-gate`) and the house rules (skill `reel-skills-house-rules`) before you call it done.

## Pitfalls
- Do not mix perspective and isometric.
- Keep one light direction.

## Status
showcase: The rocket story is rendered in this repo, with sound. Nobody has reported a published video in this look yet.
