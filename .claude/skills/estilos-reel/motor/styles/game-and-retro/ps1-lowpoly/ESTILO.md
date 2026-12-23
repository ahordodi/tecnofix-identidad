---
name: reel-skills-ps1-lowpoly
description: PS1 low-poly look for vertical (9:16) video. Cheap geometry, careful paint: 10-sided hulls with tiny hand-painted textures, vertex light, affine warp, fog, 15-bit dither. Good for: Nostalgic, game-world explainers; characters acting out a topic. Not for: Clean corporate content.
---

# PS1 low-poly

Cheap geometry, careful paint: 10-sided hulls with tiny hand-painted textures, vertex light, affine warp, fog, 15-bit dither.

- **Use it when:** Nostalgic, game-world explainers; characters acting out a topic.
- **Skip it when:** Clean corporate content.

## Files in this folder
- `storyboard.jpg` and `preview.png`: the finished look, six scenes of one example story. Look at both before you plan.
- `story.js`: the code of that example. It is the recipe: palette, textures, drawing functions, staging, caption style, sound.
- `pack.json`: the same facts as this file, as data.

## Art direction
| Colour | Use |
|---|---|
| `#27509c` | sky top |
| `#f6d9a8` | horizon haze, also the fog |
| `#e9e4d8` | painted hull |
| `#d8402f` | nose, fins, gantry |
| `#f2b632` | hazard stripes, rails, key words |
| `#58b8ea` | liquid oxygen |
| `#f08a2c` | fuel and flame |

- **Type:** 5 x 7 bitmap font with lower case, white with a dark outline, one coloured key word per line. Labels sit in blue chips with a white border.
- **Light:** One warm sun from the front right, a blue ambient term and a cool rim, all calculated per vertex. No shadow maps: shadows and dirt are painted into the textures.
- **Material:** 32 to 128 px textures painted in code: three or four flat tones per colour in blotches, panel seams, rust stains, frost on the oxygen tank, stencilled OX and FUEL. Nearest neighbour, mostly affine mapping, vertices snapped to a coarse grid, 15-bit colour with ordered dither.
- **Camera:** 35 to 40 degree lens, slow dollies, eye height of a person on the pad. Frame rate of the picture is 15.
- **Transition:** Screen pixelates into blocks and resolves in the next place, 0.5 s.
- **Sound:** Chip arpeggio at 112 bpm, coin on the 90% mark, triangle-wave counter blips, low boom at ignition.

## The look (keep these in every scene, not only the first)
- Spend the effort on paint, not on polygons: every surface gets a 32 to 128 px texture with 3 or 4 flat tones, seams, stains and one readable stencil.
- Light per vertex and multiply it into the texture. Never use shadow maps or smooth specular.
- Let texture coordinates interpolate without perspective (about 75% affine here) and snap vertices to a coarse grid, on subdivided floors so the warp stays charming.
- Give the set real things to look at: gantry with rails and arms, hazard mount, fence, palms, crates, cones, a fuel truck. Fog hides the edge of the world.
- Render at 360 x 640, limit colour to 5 bits per channel with ordered dither, scale up exactly 2x with hard pixels.
- Sky and clouds are painted backdrops with visible brush shapes, in saturated colours.

## How it moves
The picture runs at 15 fps. Cameras dolly slowly, smoke is a pile of faceted puffs that grow and spread, chips wipe open like a game menu.

## How the example tells a story in this look
Idea: A lost 1997 disc game about rocket science. Every surface is cheap geometry wearing careful paint, and the explainer uses the game's own menu chips and gauge screens.

| # | Beat | Shot | Action | Camera |
|---|---|---|---|---|
| 1 | **On the pad**<br>"How does a rocket reach orbit?" | Low three-quarter view from the concrete apron. Rocket slightly right of centre, red truss gantry filling the left edge, fuel truck and cones on the right, fence, dunes and palms behind | Crane hook hangs still, clouds slide, the hose droops between truck and mount | Slow dolly in from 31 to 29 units, window of the rocket stays on the upper third |
| 2 | **Inside the tanks**<br>"About 90% of its weight is fuel and oxygen." | Blue grid void. Lower stage fills the height, front panel swung away, inner wall with rivets visible | Two blotchy liquids climb, dotted leader lines open the OXYGEN and FUEL chips, a green gauge screen counts to 90% | Push from 27 to 17 units, then hold |
| 3 | **Lift-off**<br>"Gas blasts down, so the rocket goes up." | Same apron, lens wider (40 degrees), camera almost on the ground | Faceted smoke rolls toward the lens, white speed wedges flash for half a second, green arrow marks the rocket, orange arrow marks the gas | Tilts up with the rocket, ground drops out of frame |
| 4 | **The gravity turn**<br>"Then it tips over, to race sideways." | Flat side view over a band of painted peach clouds | Rocket leans over along a trail of square yellow dots while the sky goes from blue to near black and chunky stars appear | Locked camera, the clouds do the moving |
| 5 | **Staging**<br>"Tank empty? Drop it. Lighter is faster." | Deep navy space with square stars, rocket on a diagonal | Lower stage tumbles down and left with a red EMPTY chip, the second engine lights with speed wedges, green STAGE 2 GO chip | Slow pull back from 30 to 34 units |
| 6 | **Orbit**<br>"At 7.8 km/s, it falls around the Earth." | Painted 18-sided Earth, dashed yellow orbit, big speed chip on top | Upper stage crosses in front of South America while the planet turns, counter lands on 7.8 | Locked, last second holds |

Take the method from it, not the subject: one idea per scene, one thing that changes on screen while the line is read, and a picture that could only exist in this look. Do not put a rocket in a video that is not about rockets.

## Build it
1. Write the script and time it on a real voice or a word list. One sentence per scene.
2. Write a storyboard with shot, action and camera for each scene, like the table above. Show it to the user.
3. Copy `reel-skills-kit/` into the project (it holds the runtime, the renderer and a working template) and follow `reel-skills-kit/template/README.md`. Reuse the drawing functions from `story.js`. The example runs on: Three.js with one small custom shader (kit/story-3d.js); Canvas 2D for painting the textures; FFmpeg. Other ways that work: Blender (bake the vertex light, render at 320 x 568, scale up with hard pixels); Godot 4 with a nearest-filter low-resolution viewport.
4. Render one still per scene and look at each one at full size. Compare with `storyboard.jpg`. Fix before you render the video.
5. Run the QA gate (skill `reel-skills-qa-gate`) and the house rules (skill `reel-skills-house-rules`) before you call it done.

## Pitfalls
- Ugliness is not authenticity. Untextured grey boxes with noise on top read as a bug, not as an era.
- Full affine warp on big polygons tears the ground apart. Subdivide the floor and keep a little perspective correction.
- three.js Lambert material lights per pixel, which instantly looks modern. Use a vertex-lit shader.
- A colour-managed pipeline washes the paint out. Load the textures as raw data and write the result straight to the screen.

## Status
shipped: The author has published real videos in this look, and the rocket story is rendered in this repo.
