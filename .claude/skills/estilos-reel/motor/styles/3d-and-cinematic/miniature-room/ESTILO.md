---
name: reel-skills-miniature-room
description: Miniature diorama look for vertical (9:16) video. Tilt-shift blur on a tiny model world, saturated colour, warm light, tiny people. Good for: Systems and places that benefit from "toy world" charm. Not for: Serious or realistic topics.
---

# Miniature diorama

Tilt-shift blur on a tiny model world, saturated colour, warm light, tiny people.

- **Use it when:** Systems and places that benefit from "toy world" charm.
- **Skip it when:** Serious or realistic topics.

## Files in this folder
- `storyboard.jpg` and `preview.png`: the finished look, six scenes of one example story. Look at both before you plan.
- `story.js`: the code of that example. It is the recipe: palette, textures, drawing functions, staging, caption style, sound.
- `pack.json`: the same facts as this file, as data.

## Art direction
| Colour | Use |
|---|---|
| `#b98f68` | desk wood |
| `#7cc04a` | felt grass |
| `#e2372f` | tower and fins |
| `#f7f2e6` | hull |
| `#37aef2` | oxygen |
| `#ffab1f` | fuel |
| `#2f8f9a` | mug |

- **Type:** Segoe UI Semibold, 50 px, white with a soft shadow. Values hang on real objects.
- **Light:** Desk lamp from the left, warm, with one clear shadow per object; window fill from the right.
- **Material:** Painted wood, felt, cotton wool, ceramic. Saturation raised by 35%, blur above and below a 25% focus band.
- **Camera:** 35 degrees from above, moves of less than 1 unit.
- **Transition:** Fade, 0.35 s.
- **Sound:** Lo-fi bed at 96 bpm, pops; splash and bonk for the mug.

## The look (keep these in every scene, not only the first)
- Blur above and below a narrow focus band.
- Saturation +35%.
- Single warm sun with long soft shadows.

## How it moves
High angle, tiny camera moves. Little people and cars loop on tiny paths.

## How the example tells a story in this look
Idea: Somebody built this at night at the desk. Physics class with household objects.

| # | Beat | Shot | Action | Camera |
|---|---|---|---|---|
| 1 | **On the pad**<br>"How does a rocket reach orbit?" | Felt field, road with a truck, workers of 1 cm, ruler beside the rocket | Truck loops, workers shuffle | Slow tilt down |
| 2 | **Inside the tanks**<br>"About 90% of its weight is fuel and oxygen." | Closer, ruler next to the open rocket | The red slider climbs to 90 with the liquids | Push |
| 3 | **Lift-off**<br>"Gas blasts down, so the rocket goes up." | The pad on the desk, seen from 35 degrees above, gantry on the left | Cotton wool swells out of the engine | Rises 2 units |
| 4 | **The gravity turn**<br>"Then it tips over, to race sideways." | The rocket hangs on fishing line above the desk | It is tilted by the line, the shadow shows the bend | Pans right |
| 5 | **Staging**<br>"Tank empty? Drop it. Lighter is faster." | The mug comes into view | The empty stage drops into the coffee, drops fly | Follows the fall, returns |
| 6 | **Orbit**<br>"At 7.8 km/s, it falls around the Earth." | Desk globe on a wooden foot | The upper stage runs on a wire ring round the globe | Locked |

Take the method from it, not the subject: one idea per scene, one thing that changes on screen while the line is read, and a picture that could only exist in this look. Do not put a rocket in a video that is not about rockets.

## Build it
1. Write the script and time it on a real voice or a word list. One sentence per scene.
2. Write a storyboard with shot, action and camera for each scene, like the table above. Show it to the user.
3. Copy `reel-skills-kit/` into the project (it holds the runtime, the renderer and a working template) and follow `reel-skills-kit/template/README.md`. Reuse the drawing functions from `story.js`. The example runs on: three.js (kit/vendor, through kit/story-3d.js); Canvas 2D for captions and overlays (kit/story-kit.js); FFmpeg. Other ways that work: Three.js or Blender; tilt-shift as a post blur.
4. Render one still per scene and look at each one at full size. Compare with `storyboard.jpg`. Fix before you render the video.
5. Run the QA gate (skill `reel-skills-qa-gate`) and the house rules (skill `reel-skills-house-rules`) before you call it done.

## Pitfalls
- A tilt-shift needs a high camera angle or it looks like a mistake.

## Status
showcase: The rocket story is rendered in this repo, with sound. Nobody has reported a published video in this look yet.
