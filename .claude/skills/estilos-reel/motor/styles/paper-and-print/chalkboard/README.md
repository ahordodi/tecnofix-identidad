# Chalkboard

White chalk with a dusty edge on a dark green board, smudges and handwriting.

[![Storyboard of the rocket story in the Chalkboard look: pad, tanks, lift-off, turn, staging, orbit](storyboard.jpg)](../../../showcase/rocket/chalkboard.mp4)

**[Watch the 24 second example](../../../showcase/rocket/chalkboard.mp4)** (with sound) · [the code that draws it](story.js) · [the script every style follows](../../../story/rocket.js)

| | |
|---|---|
| Family | Paper, print & hand |
| Status | **showcase**. The rocket story is rendered in this repo, with sound. Nobody has reported a published video in this look yet. |
| The example runs on | Canvas 2D (kit/story-kit.js) · FFmpeg |
| You could also build it with | HyperFrames · Canvas multi-pass strokes |
| Cost | free, local |

**Use it when:** Teaching, formulas, "how it works" with steps.
**Skip it when:** Fast, glossy topics.

## The idea

The last five minutes of the best lesson of the year. The teacher never wipes a thing that still matters.

## Art direction

| Colour | Use |
|---|---|
| `#23382f` | board |
| `#f1f3ea` | white chalk |
| `#f6dd7a` | yellow chalk: fuel, gas, speed |
| `#9fd2ee` | blue chalk: oxygen, lift |
| `#f39a86` | red chalk: hull accents, empty |

- **Type:** Segoe Print, words written letter by letter at 40 to 60 px. Captions in the same hand, 45 px.
- **Light:** Room light from above: the board is 8% lighter at the top and has old wiped smears in it.
- **Material:** Each stroke is drawn three times: a thin bright core, a wide pass at 25% opacity and a third shifted by 1 to 3 px, broken up by noise so the board shows through.
- **Camera:** Fixed view with a slow 2 % push per beat, as if from the second row.
- **Transition:** The board is wiped: the old drawing fades to a smear under the new one, 0.3 s.
- **Sound:** Lo-fi bed at 82 bpm, a chalk tap at the start of every stroke group.

## Storyboard

| # | Beat | Shot | Action | Camera |
|---|---|---|---|---|
| 1 | **On the pad**<br>"How does a rocket reach orbit?" | Ground line, rocket outline, a blue arrow rising at the right | The hull is drawn from the nose down, then orbit = ? is written and underlined in yellow | Slow 2 % push |
| 2 | **Inside the tanks**<br>"About 90% of its weight is fuel and oxygen." | Rocket enlarged, tanks as hatched boxes | Hatching climbs in blue and yellow, 90% is written and circled in red | Slow 2 % push |
| 3 | **Lift-off**<br>"Gas blasts down, so the rocket goes up." | Ground line with loops of smoke | gas and a down arrow, then rocket and an up arrow of the same length, action = reaction written above | Slow 2 % push |
| 4 | **The gravity turn**<br>"Then it tips over, to race sideways." | Curved horizon with the word air at the bottom | A dashed yellow path bends right, the note not height! appears, speed gets a red arrow | Slow 2 % push |
| 5 | **Staging**<br>"Tank empty? Drop it. Lighter is faster." | Empty board, two halves on a diagonal | The lower half slides down and is labelled empty; m gets a down arrow, a gets an up arrow | Slow 2 % push |
| 6 | **Orbit**<br>"At 7.8 km/s, it falls around the Earth." | White circle with continents, dashed yellow ring | The capsule circles, a small red arrow from it always points to the centre of the Earth | Slow 2 % push |

## The look, as rules

- Three passes per stroke: thin bright, wide faint, offset by 1 to 3 px.
- Handwriting font for labels.
- Two accent chalks maximum.

## How it moves

Strokes draw on with a slight speed variation. Arrows draw after the label. Erase by fading a smudge, not a hard cut.

## Pitfalls

- A clean vector font ruins it. Use a handwriting face.
- Keep text off the board edge.

## Use it

- **Play it live:** `npm run play`, then open `http://localhost:4173/showcase/player.html?pack=paper-and-print/chalkboard&play`
- **Render it again:** `node scripts/render-story.mjs chalkboard --stills --video`
- **With an agent:** install the pack ([how](../../../docs/install-agents.md)) and ask for a video in the *Chalkboard* look, or paste this:

```text
Make a vertical video (9:16, 30 fps) about <TOPIC> in the "Chalkboard" look from reel-skills.
Read styles/paper-and-print/chalkboard/SKILL.md and story.js first and reuse their drawing functions.
The example's idea: The last five minutes of the best lesson of the year. The teacher never wipes a thing that still matters. Find the version of that idea that fits <TOPIC>; do not put the rocket in unless the topic is rockets.
Palette: #23382f board, #f1f3ea white chalk, #f6dd7a yellow chalk: fuel, gas, speed, #9fd2ee blue chalk: oxygen, lift, #f39a86 red chalk: hull accents, empty.
Type: Segoe Print, words written letter by letter at 40 to 60 px. Captions in the same hand, 45 px.
Light: Room light from above: the board is 8% lighter at the top and has old wiped smears in it.
Material: Each stroke is drawn three times: a thin bright core, a wide pass at 25% opacity and a third shifted by 1 to 3 px, broken up by noise so the board shows through.
Camera: Fixed view with a slow 2 % push per beat, as if from the second row.
Transition: The board is wiped: the old drawing fades to a smear under the new one, 0.3 s.
Sound: Lo-fi bed at 82 bpm, a chalk tap at the start of every stroke group.
Write a six-line storyboard (shot, action, camera) and show it to me before you write code. Then render one still per scene, look at every still, fix what is wrong, and only then render the video.
```

## Sources

- its-applied-ai: Chalkboard
- its-applied-ai.com/r/styles #39 "Chalkboard" (paper plane world)

<sub>Generated from `pack.json` by `npm run build`. Edit `pack.json` or `story.js`, not this file.</sub>
