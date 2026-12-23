---
name: reel-skills-case-file-moody
description: Moody case file look for vertical (9:16) video. Low-key light, one hard beam, fog, a desaturated grade and evidence-board red string. Good for: Mysteries, investigations, true-crime and "what really happened". Not for: Light topics.
---

# Moody case file

Low-key light, one hard beam, fog, a desaturated grade and evidence-board red string.

- **Use it when:** Mysteries, investigations, true-crime and "what really happened".
- **Skip it when:** Light topics.

## Files in this folder
- `storyboard.jpg` and `preview.png`: the finished look, six scenes of one example story. Look at both before you plan.
- `story.js`: the code of that example. It is the recipe: palette, textures, drawing functions, staging, caption style, sound.
- `pack.json`: the same facts as this file, as data.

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

## The look (keep these in every scene, not only the first)
- One spot light, deep shadows.
- Desaturate 55% and tint towards teal.
- Heavy grain and vignette.
- Monospace case-file label.

## How it moves
Very slow push-in. Pinned notes drop in with a tiny bounce. Red string draws between them.

## How the example tells a story in this look
Idea: A detective who cannot sleep solves the question How does a rocket reach orbit? with photos, pins and string.

| # | Beat | Shot | Action | Camera |
|---|---|---|---|---|
| 1 | **On the pad**<br>"How does a rocket reach orbit?" | Corner one: card CASE FILE / ROCKET / status: open and a photo of the rocket at the tower | The note to orbit? drops the last centimetre and bounces | Drifts in |
| 2 | **Inside the tanks**<br>"About 90% of its weight is fuel and oxygen." | Corner two: x-ray photo of two tanks, card WEIGHT CHECK | Nine tally marks are scratched, 90% in red pencil, string to OXYGEN and FUEL | Travels right |
| 3 | **Lift-off**<br>"Gas blasts down, so the rocket goes up." | Corner three: three photos in sequence | The pencil draws gas down and rocket up beside them | Small jolt at ignition |
| 4 | **The gravity turn**<br>"Then it tips over, to race sideways." | Corner four: graph paper FLIGHT PATH | Cut-out rockets are pinned along a string that bends, sideways! | Follows the bend |
| 5 | **Staging**<br>"Tank empty? Drop it. Lighter is faster." | Corner five: a photo torn in half | The halves slide apart, tag TANK 1 EMPTY, arrow lighter | Travels down |
| 6 | **Orbit**<br>"At 7.8 km/s, it falls around the Earth." | Corner six: photo of the Earth | String is pulled round ten pins into a circle, SOLVED is stamped | Slow push, holds |

Take the method from it, not the subject: one idea per scene, one thing that changes on screen while the line is read, and a picture that could only exist in this look. Do not put a rocket in a video that is not about rockets.

## Build it
1. Write the script and time it on a real voice or a word list. One sentence per scene.
2. Write a storyboard with shot, action and camera for each scene, like the table above. Show it to the user.
3. Copy `reel-skills-kit/` into the project (it holds the runtime, the renderer and a working template) and follow `reel-skills-kit/template/README.md`. Reuse the drawing functions from `story.js`. The example runs on: three.js (kit/vendor, through kit/story-3d.js); Canvas 2D for captions and overlays (kit/story-kit.js); FFmpeg. Other ways that work: Blender or Three.js; HyperFrames for the overlay and grade.
4. Render one still per scene and look at each one at full size. Compare with `storyboard.jpg`. Fix before you render the video.
5. Run the QA gate (skill `reel-skills-qa-gate`) and the house rules (skill `reel-skills-house-rules`) before you call it done.

## Pitfalls
- Under-lit is a risk on phone screens. Keep the subject at least 12% luminance.
- Do not fake real case numbers.

## Status
showcase: The rocket story is rendered in this repo, with sound. Nobody has reported a published video in this look yet.
