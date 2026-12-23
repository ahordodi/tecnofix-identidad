# Annotated collage

Vintage paper cut-outs, each moving part boxed like an object detector with its animation parameter.

[![Storyboard of the rocket story in the Annotated collage look: pad, tanks, lift-off, turn, staging, orbit](storyboard.jpg)](../../../showcase/rocket/collage-annotated.mp4)

**[Watch the 24 second example](../../../showcase/rocket/collage-annotated.mp4)** (with sound) · [the code that draws it](story.js) · [the script every style follows](../../../story/rocket.js)

| | |
|---|---|
| Family | Paper, print & hand |
| Status | **showcase**. The rocket story is rendered in this repo, with sound. Nobody has reported a published video in this look yet. |
| The example runs on | Canvas 2D (kit/story-kit.js) · FFmpeg |
| You could also build it with | HyperFrames · cut paper pieces as 2D rig, labels read from the animation values |
| Cost | free, local |

**Use it when:** Showing how an animation or system is built. Meta, nerdy, shareable.
**Skip it when:** Non-technical audiences.

## The idea

A nineteenth-century star atlas watched by a computer-vision system. Two centuries look at the same rocket and both are right.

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

## Storyboard

| # | Beat | Shot | Action | Camera |
|---|---|---|---|---|
| 1 | **On the pad**<br>"How does a rocket reach orbit?" | Rocket before layered hills, engraved sun with a face | Boxes lock on the rocket and the sun, their values tremble with the motion | Locked |
| 2 | **Inside the tanks**<br>"About 90% of its weight is fuel and oxygen." | Open rocket, 90% in red serif | oxygen.fill and fuel.fill climb from 0.00 to 1.00 exactly as the liquid does | Locked |
| 3 | **Lift-off**<br>"Gas blasts down, so the rocket goes up." | Engraved clouds roll out of the ground line | rocket.y falls while gas.y rises: the two chips show the opposite signs | Locked |
| 4 | **The gravity turn**<br>"Then it tips over, to race sideways." | Star field, two small clouds | rocket.rotate runs to 76 degrees, a red arrow grows with speed.x | Locked |
| 5 | **Staging**<br>"Tank empty? Drop it. Lighter is faster." | Two halves with a box each | stage[0].rotate and stage[1].scale separate into two detections | Locked |
| 6 | **Orbit**<br>"At 7.8 km/s, it falls around the Earth." | Engraved Earth with a dotted ring | orbit.angle counts round, earth.lon drifts, speed above | Locked |

## The look, as rules

- Warm vintage palette.
- Red detector boxes with corner handles and black label chips.
- Serif caption, one phrase at a time.

## How it moves

Pieces wobble or rotate; boxes follow them and the label reads the live value (for example fin[0].rotate 4.5°).

## Pitfalls

- The labels must match the real values, or the joke dies.
- Do not box more than 5 things.

## Use it

- **Play it live:** `npm run play`, then open `http://localhost:4173/showcase/player.html?pack=paper-and-print/collage-annotated&play`
- **Render it again:** `node scripts/render-story.mjs collage-annotated --stills --video`
- **With an agent:** install the pack ([how](../../../docs/install-agents.md)) and ask for a video in the *Annotated collage* look, or paste this:

```text
Make a vertical video (9:16, 30 fps) about <TOPIC> in the "Annotated collage" look from reel-skills.
Read styles/paper-and-print/collage-annotated/SKILL.md and story.js first and reuse their drawing functions.
The example's idea: A nineteenth-century star atlas watched by a computer-vision system. Two centuries look at the same rocket and both are right. Find the version of that idea that fits <TOPIC>; do not put the rocket in unless the topic is rockets.
Palette: #efdcb4 chart paper, #33261c engraving ink, #b8432c hull red, #3f6f6c tank teal, #c98f35 ochre, #ef2b2d detector boxes only.
Type: Georgia italic captions on card. Chips in Consolas bold 17 px, written like code: rocket.rotate 75.7.
Light: Soft top-left light, shadows of 5 px under each cut-out.
Material: Parallel engraving lines across every cut-out, denser on the right side for shade. The chart shows compass arcs and small eight-point stars.
Camera: Locked. The page is the frame; only the paper pieces and the labels move.
Transition: Page turn, 0.5 s.
Sound: Lo-fi bed at 92 bpm, a digital blip each time a box locks, against paper snaps.
Write a six-line storyboard (shot, action, camera) and show it to me before you write code. Then render one still per scene, look at every still, fix what is wrong, and only then render the video.
```

## Sources

- Author reference: annotated collage video (inferred method)

<sub>Generated from `pack.json` by `npm run build`. Edit `pack.json` or `story.js`, not this file.</sub>
