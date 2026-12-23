# Blueprint

Cyanotype blue, white drafting lines, dimension arrows, centre lines and a title block.

[![Storyboard of the rocket story in the Blueprint look: pad, tanks, lift-off, turn, staging, orbit](storyboard.jpg)](../../../showcase/rocket/blueprint.mp4)

**[Watch the 24 second example](../../../showcase/rocket/blueprint.mp4)** (with sound) · [the code that draws it](story.js) · [the script every style follows](../../../story/rocket.js)

| | |
|---|---|
| Family | Paper, print & hand |
| Status | **showcase**. The rocket story is rendered in this repo, with sound. Nobody has reported a published video in this look yet. |
| The example runs on | Canvas 2D (kit/story-kit.js) · FFmpeg |
| You could also build it with | HyperFrames · SVG |
| Cost | free, local |

**Use it when:** Engineering, how-it-is-built, mechanisms.
**Skip it when:** Anything soft or emotional.

## The idea

The whole story as the drawing set an engineer would hand over: general arrangement, section, force diagram, flight path, separation, orbit plan.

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

## Storyboard

| # | Beat | Shot | Action | Camera |
|---|---|---|---|---|
| 1 | **On the pad**<br>"How does a rocket reach orbit?" | Sheet 1 GENERAL ARRANGEMENT: full elevation with ground line | Centre line first, then the outline, then dimensions in rocket radii, because no real size is claimed | Slow 2 % push |
| 2 | **Inside the tanks**<br>"About 90% of its weight is fuel and oxygen." | Sheet 2 SECTION A-A: open hull with two hatched tanks | Hatching climbs, leader lines name OXYGEN and FUEL, 90% of lift-off weight in yellow | Slow 2 % push |
| 3 | **Lift-off**<br>"Gas blasts down, so the rocket goes up." | Sheet 3 FORCE DIAGRAM | EXHAUST arrow down, THRUST arrow up, same length, note EQUAL AND OPPOSITE; plume in dashed line | Slow 2 % push |
| 4 | **The gravity turn**<br>"Then it tips over, to race sideways." | Sheet 4 FLIGHT PATH: axes height and distance | A dotted curve bends, an angle arc opens and reads degrees from vertical | Slow 2 % push |
| 5 | **Staging**<br>"Tank empty? Drop it. Lighter is faster." | Sheet 5 STAGE SEPARATION on an inclined centre line | The gap dimension counts up in rocket radii, notes STAGE 1: EMPTY and STAGE 2 ENGINE | Slow 2 % push |
| 6 | **Orbit**<br>"At 7.8 km/s, it falls around the Earth." | Sheet 6 ORBIT PLAN: Earth with cross centre lines | Capsule on a dashed circle, yellow arrow toward the centre, V = 7.8 KM/S | Slow 2 % push |

## The look, as rules

- Two-level grid (20 px and 100 px).
- Monospace labels, uppercase.
- Dashed centre lines and a title block.

## How it moves

Lines draw on from the centre line outward. Dimensions appear last, with their arrows growing from the middle.

## Pitfalls

- The dimensions must be real or clearly sample. This is a technical-looking claim.
- Keep line weight consistent.

## Use it

- **Play it live:** `npm run play`, then open `http://localhost:4173/showcase/player.html?pack=paper-and-print/blueprint&play`
- **Render it again:** `node scripts/render-story.mjs blueprint --stills --video`
- **With an agent:** install the pack ([how](../../../docs/install-agents.md)) and ask for a video in the *Blueprint* look, or paste this:

```text
Make a vertical video (9:16, 30 fps) about <TOPIC> in the "Blueprint" look from reel-skills.
Read styles/paper-and-print/blueprint/SKILL.md and story.js first and reuse their drawing functions.
The example's idea: The whole story as the drawing set an engineer would hand over: general arrangement, section, force diagram, flight path, separation, orbit plan. Find the version of that idea that fits <TOPIC>; do not put the rocket in unless the topic is rockets.
Palette: #17478f cyanotype blue, #eaf4ff drafting line, #ffd98a the one value that matters on each sheet.
Type: Consolas in capitals, 20 to 26 px for dimensions, 72 px for the key value. Title block with sheet number and scale.
Light: None. A faint uneven exposure of the paper, 4% lighter in the middle.
Material: Lines of 1.5, 2.5 and 4 px. Grid at 20 and 100 px. Hatching at 45 degrees for oxygen, 135 for fuel. Centre lines are dash-dot.
Camera: Fixed view with a slow 2 % push per beat, sheet frame 28 px inside the picture.
Transition: The next sheet slides over from the right, 0.45 s.
Sound: Lo-fi bed at 90 bpm, pen ticks as dimensions close, a snap for the stamped value.
Write a six-line storyboard (shot, action, camera) and show it to me before you write code. Then render one still per scene, look at every still, fix what is wrong, and only then render the video.
```

## Sources

- its-applied-ai: Blueprint

<sub>Generated from `pack.json` by `npm run build`. Edit `pack.json` or `story.js`, not this file.</sub>
