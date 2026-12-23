---
name: reel-skills-collage-annotated
description: Annotated collage look for vertical (9:16) video. Vintage paper cut-outs, each moving part boxed like an object detector with its animation parameter. Good for: Showing how an animation or system is built. Meta, nerdy, shareable. Not for: Non-technical audiences.
---

# Annotated collage

Vintage paper cut-outs, each moving part boxed like an object detector with its animation parameter.

- **Use it when:** Showing how an animation or system is built. Meta, nerdy, shareable.
- **Skip it when:** Non-technical audiences.

## Files in this folder
- `storyboard.jpg` and `preview.png`: the finished look, six scenes of one example story. Look at both before you plan.
- `story.js`: the code of that example. It is the recipe: palette, textures, drawing functions, staging, caption style, sound.
- `pack.json`: the same facts as this file, as data.

## Art direction
| Colour | Use |
|---|---|
| `#efdcb4` | chart paper |
| `#33261c` | engraving ink |
| `#b8432c` | hull red |
| `#3f6f6c` | tank teal |
| `#c98f35` | ochre |
| `#ef2b2d` | detector boxes only |

- **Type:** Georgia italic captions on card. Chips in Consolas bold 17 px, written like code: rocket.rotate 75.7.
- **Light:** Soft top-left light, shadows of 5 px under each cut-out.
- **Material:** Parallel engraving lines across every cut-out, denser on the right side for shade. The chart shows compass arcs and small eight-point stars.
- **Camera:** Locked. The page is the frame; only the paper pieces and the labels move.
- **Transition:** Page turn, 0.5 s.
- **Sound:** Lo-fi bed at 92 bpm, a digital blip each time a box locks, against paper snaps.

## The look (keep these in every scene, not only the first)
- Warm vintage palette.
- Red detector boxes with corner handles and black label chips.
- Serif caption, one phrase at a time.

## How it moves
Pieces wobble or rotate; boxes follow them and the label reads the live value (for example fin[0].rotate 4.5°).

## How the example tells a story in this look
Idea: A nineteenth-century star atlas watched by a computer-vision system. Two centuries look at the same rocket and both are right.

| # | Beat | Shot | Action | Camera |
|---|---|---|---|---|
| 1 | **On the pad**<br>"How does a rocket reach orbit?" | Rocket before layered hills, engraved sun with a face | Boxes lock on the rocket and the sun, their values tremble with the motion | Locked |
| 2 | **Inside the tanks**<br>"About 90% of its weight is fuel and oxygen." | Open rocket, 90% in red serif | oxygen.fill and fuel.fill climb from 0.00 to 1.00 exactly as the liquid does | Locked |
| 3 | **Lift-off**<br>"Gas blasts down, so the rocket goes up." | Engraved clouds roll out of the ground line | rocket.y falls while gas.y rises: the two chips show the opposite signs | Locked |
| 4 | **The gravity turn**<br>"Then it tips over, to race sideways." | Star field, two small clouds | rocket.rotate runs to 76 degrees, a red arrow grows with speed.x | Locked |
| 5 | **Staging**<br>"Tank empty? Drop it. Lighter is faster." | Two halves with a box each | stage[0].rotate and stage[1].scale separate into two detections | Locked |
| 6 | **Orbit**<br>"At 7.8 km/s, it falls around the Earth." | Engraved Earth with a dotted ring | orbit.angle counts round, earth.lon drifts, speed above | Locked |

Take the method from it, not the subject: one idea per scene, one thing that changes on screen while the line is read, and a picture that could only exist in this look. Do not put a rocket in a video that is not about rockets.

## Build it
1. Write the script and time it on a real voice or a word list. One sentence per scene.
2. Write a storyboard with shot, action and camera for each scene, like the table above. Show it to the user.
3. Copy `reel-skills-kit/` into the project (it holds the runtime, the renderer and a working template) and follow `reel-skills-kit/template/README.md`. Reuse the drawing functions from `story.js`. The example runs on: Canvas 2D (kit/story-kit.js); FFmpeg. Other ways that work: HyperFrames; cut paper pieces as 2D rig, labels read from the animation values.
4. Render one still per scene and look at each one at full size. Compare with `storyboard.jpg`. Fix before you render the video.
5. Run the QA gate (skill `reel-skills-qa-gate`) and the house rules (skill `reel-skills-house-rules`) before you call it done.

## Pitfalls
- The labels must match the real values, or the joke dies.
- Do not box more than 5 things.

## Status
showcase: The rocket story is rendered in this repo, with sound. Nobody has reported a published video in this look yet.
