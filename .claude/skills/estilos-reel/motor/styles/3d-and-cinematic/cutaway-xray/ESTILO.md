---
name: reel-skills-cutaway-xray
description: Cutaway / X-ray look for vertical (9:16) video. The hull is sliced open to show tanks and the engine, with glowing inner parts and labels. Good for: How something works inside. Machines, products, vehicles. Not for: Anything with no interesting interior.
---

# Cutaway / X-ray

The hull is sliced open to show tanks and the engine, with glowing inner parts and labels.

- **Use it when:** How something works inside. Machines, products, vehicles.
- **Skip it when:** Anything with no interesting interior.

## Files in this folder
- `storyboard.jpg` and `preview.png`: the finished look, six scenes of one example story. Look at both before you plan.
- `story.js`: the code of that example. It is the recipe: palette, textures, drawing functions, staging, caption style, sound.
- `pack.json`: the same facts as this file, as data.

## Art direction
| Colour | Use |
|---|---|
| `#22262e` | gunmetal shell |
| `#39b8ff` | oxygen |
| `#ff9a2e` | fuel |
| `#ffe9a8` | combustion |
| `#c24a34` | fins |
| `#0b0e14` | background |
| `#dfeaf5` | HUD |

- **Type:** Segoe UI 48 px captions. HUD chips of 20 px with a coloured dot, current step bright, others at 35%.
- **Light:** Dark room, cool rim from behind left, a weak key; the liquids and the flame do most of the lighting.
- **Material:** Brushed dark metal at roughness 0.35, liquids emissive below 1.5 so colour stays, glowing particles in the pipes.
- **Camera:** 34 degree lens, starts wide, pushes to the tanks, ends wide. A 2 % push runs under every beat.
- **Transition:** Vertical wipe, 0.5 s.
- **Sound:** Epic bed at 84 bpm, deep thud at ignition, low engine under the flame.

## The look (keep these in every scene, not only the first)
- Outer shell dark and metallic.
- Inner parts in saturated, distinct colours.
- Labels are thin lines with dots.
- Build the cutaway by leaving the front wall out (a half tube) instead of a clipping plane, so there is no cut face to cap.
- Make the hot part glow with a vertical gradient (white-yellow at the spark, deep orange at the piston). Keep emission strength under about 6, or the tone mapper washes it to peach.
- Drive the picture and the HUD from one clock (here the crank angle), so the labels can never disagree with the image.

## How it moves
Start in slow motion so each stage is readable, then ramp up. Push in on the head, pull out to a three-quarter view, finish on a slow orbit. A HUD list highlights the current stage from the same crank angle the render uses, and an rpm counter with a bar climbs as the camera pulls out.

## How the example tells a story in this look
Idea: One continuous look inside a working machine, from the tanks to the fire to the thing that pulls it all back.

| # | Beat | Shot | Action | Camera |
|---|---|---|---|---|
| 1 | **On the pad**<br>"How does a rocket reach orbit?" | Full rocket at the dark tower, hull open, tanks empty | The inner lights switch on from the top | Slow push |
| 2 | **Inside the tanks**<br>"About 90% of its weight is fuel and oxygen." | Tanks fill the frame | Two liquids rise, thin lines lead to 90% of the weight, HUD marks OXYGEN then FUEL | Push to 17 units, then hold |
| 3 | **Lift-off**<br>"Gas blasts down, so the rocket goes up." | Pipes, pump and chamber at the lower third | Dots run down both pipes, the chamber lights up, HUD marks PUMP then NOZZLE, the floor glows orange | Small shake, then rises |
| 4 | **The gravity turn**<br>"Then it tips over, to race sideways." | Open rocket on a diagonal, dotted path | Liquid levels sink while it flies, tilt value in the HUD | Follows, slow roll |
| 5 | **Staging**<br>"Tank empty? Drop it. Lighter is faster." | Dark space | The inner joint opens (joint: open), the empty tubes of the lower stage are visible | Slow pull back |
| 6 | **Orbit**<br>"At 7.8 km/s, it falls around the Earth." | Earth with a quarter cut out down to the core | A line from the capsule to the core is marked gravity | Slow orbit of 12 degrees |

Take the method from it, not the subject: one idea per scene, one thing that changes on screen while the line is read, and a picture that could only exist in this look. Do not put a rocket in a video that is not about rockets.

## Build it
1. Write the script and time it on a real voice or a word list. One sentence per scene.
2. Write a storyboard with shot, action and camera for each scene, like the table above. Show it to the user.
3. Copy `reel-skills-kit/` into the project (it holds the runtime, the renderer and a working template) and follow `reel-skills-kit/template/README.md`. Reuse the drawing functions from `story.js`. The example runs on: three.js (kit/vendor, through kit/story-3d.js); Canvas 2D for captions and overlays (kit/story-kit.js); FFmpeg. Other ways that work: Blender 5 (EEVEE, about 1.2 s per 720 x 1280 frame); ffmpeg drawtext for the HUD; Three.js clipping planes.
4. Render one still per scene and look at each one at full size. Compare with `storyboard.jpg`. Fix before you render the video.
5. Run the QA gate (skill `reel-skills-qa-gate`) and the house rules (skill `reel-skills-house-rules`) before you call it done.

## Pitfalls
- Cap the cut face, or you see through the model.
- Do not label more than 4 parts.
- In a portrait frame Blender applies the lens to the long side: a 50 mm lens at 14 m shows about 5 units across. Pull back or change sensor fit.
- Put a dark translucent panel behind HUD text, it will cross bright metal.

## Status
showcase: The rocket story is rendered in this repo, with sound. Nobody has reported a published video in this look yet.
