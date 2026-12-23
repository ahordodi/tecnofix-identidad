---
name: reel-skills-blueprint
description: Blueprint look for vertical (9:16) video. Cyanotype blue, white drafting lines, dimension arrows, centre lines and a title block. Good for: Engineering, how-it-is-built, mechanisms. Not for: Anything soft or emotional.
---

# Blueprint

Cyanotype blue, white drafting lines, dimension arrows, centre lines and a title block.

- **Use it when:** Engineering, how-it-is-built, mechanisms.
- **Skip it when:** Anything soft or emotional.

## Files in this folder
- `storyboard.jpg` and `preview.png`: the finished look, six scenes of one example story. Look at both before you plan.
- `story.js`: the code of that example. It is the recipe: palette, textures, drawing functions, staging, caption style, sound.
- `pack.json`: the same facts as this file, as data.

## Art direction
| Colour | Use |
|---|---|
| `#17478f` | cyanotype blue |
| `#eaf4ff` | drafting line |
| `#ffd98a` | the one value that matters on each sheet |

- **Type:** Consolas in capitals, 20 to 26 px for dimensions, 72 px for the key value. Title block with sheet number and scale.
- **Light:** None. A faint uneven exposure of the paper, 4% lighter in the middle.
- **Material:** Lines of 1.5, 2.5 and 4 px. Grid at 20 and 100 px. Hatching at 45 degrees for oxygen, 135 for fuel. Centre lines are dash-dot.
- **Camera:** Fixed view with a slow 2 % push per beat, sheet frame 28 px inside the picture.
- **Transition:** The next sheet slides over from the right, 0.45 s.
- **Sound:** Lo-fi bed at 90 bpm, pen ticks as dimensions close, a snap for the stamped value.

## The look (keep these in every scene, not only the first)
- Two-level grid (20 px and 100 px).
- Monospace labels, uppercase.
- Dashed centre lines and a title block.

## How it moves
Lines draw on from the centre line outward. Dimensions appear last, with their arrows growing from the middle.

## How the example tells a story in this look
Idea: The whole story as the drawing set an engineer would hand over: general arrangement, section, force diagram, flight path, separation, orbit plan.

| # | Beat | Shot | Action | Camera |
|---|---|---|---|---|
| 1 | **On the pad**<br>"How does a rocket reach orbit?" | Sheet 1 GENERAL ARRANGEMENT: full elevation with ground line | Centre line first, then the outline, then dimensions in rocket radii, because no real size is claimed | Slow 2 % push |
| 2 | **Inside the tanks**<br>"About 90% of its weight is fuel and oxygen." | Sheet 2 SECTION A-A: open hull with two hatched tanks | Hatching climbs, leader lines name OXYGEN and FUEL, 90% of lift-off weight in yellow | Slow 2 % push |
| 3 | **Lift-off**<br>"Gas blasts down, so the rocket goes up." | Sheet 3 FORCE DIAGRAM | EXHAUST arrow down, THRUST arrow up, same length, note EQUAL AND OPPOSITE; plume in dashed line | Slow 2 % push |
| 4 | **The gravity turn**<br>"Then it tips over, to race sideways." | Sheet 4 FLIGHT PATH: axes height and distance | A dotted curve bends, an angle arc opens and reads degrees from vertical | Slow 2 % push |
| 5 | **Staging**<br>"Tank empty? Drop it. Lighter is faster." | Sheet 5 STAGE SEPARATION on an inclined centre line | The gap dimension counts up in rocket radii, notes STAGE 1: EMPTY and STAGE 2 ENGINE | Slow 2 % push |
| 6 | **Orbit**<br>"At 7.8 km/s, it falls around the Earth." | Sheet 6 ORBIT PLAN: Earth with cross centre lines | Capsule on a dashed circle, yellow arrow toward the centre, V = 7.8 KM/S | Slow 2 % push |

Take the method from it, not the subject: one idea per scene, one thing that changes on screen while the line is read, and a picture that could only exist in this look. Do not put a rocket in a video that is not about rockets.

## Build it
1. Write the script and time it on a real voice or a word list. One sentence per scene.
2. Write a storyboard with shot, action and camera for each scene, like the table above. Show it to the user.
3. Copy `reel-skills-kit/` into the project (it holds the runtime, the renderer and a working template) and follow `reel-skills-kit/template/README.md`. Reuse the drawing functions from `story.js`. The example runs on: Canvas 2D (kit/story-kit.js); FFmpeg. Other ways that work: HyperFrames; SVG.
4. Render one still per scene and look at each one at full size. Compare with `storyboard.jpg`. Fix before you render the video.
5. Run the QA gate (skill `reel-skills-qa-gate`) and the house rules (skill `reel-skills-house-rules`) before you call it done.

## Pitfalls
- The dimensions must be real or clearly sample. This is a technical-looking claim.
- Keep line weight consistent.

## Status
showcase: The rocket story is rendered in this repo, with sound. Nobody has reported a published video in this look yet.
