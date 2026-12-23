---
name: reel-skills-chalkboard
description: Chalkboard look for vertical (9:16) video. White chalk with a dusty edge on a dark green board, smudges and handwriting. Good for: Teaching, formulas, "how it works" with steps. Not for: Fast, glossy topics.
---

# Chalkboard

White chalk with a dusty edge on a dark green board, smudges and handwriting.

- **Use it when:** Teaching, formulas, "how it works" with steps.
- **Skip it when:** Fast, glossy topics.

## Files in this folder
- `storyboard.jpg` and `preview.png`: the finished look, six scenes of one example story. Look at both before you plan.
- `story.js`: the code of that example. It is the recipe: palette, textures, drawing functions, staging, caption style, sound.
- `pack.json`: the same facts as this file, as data.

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

## The look (keep these in every scene, not only the first)
- Three passes per stroke: thin bright, wide faint, offset by 1 to 3 px.
- Handwriting font for labels.
- Two accent chalks maximum.

## How it moves
Strokes draw on with a slight speed variation. Arrows draw after the label. Erase by fading a smudge, not a hard cut.

## How the example tells a story in this look
Idea: The last five minutes of the best lesson of the year. The teacher never wipes a thing that still matters.

| # | Beat | Shot | Action | Camera |
|---|---|---|---|---|
| 1 | **On the pad**<br>"How does a rocket reach orbit?" | Ground line, rocket outline, a blue arrow rising at the right | The hull is drawn from the nose down, then orbit = ? is written and underlined in yellow | Slow 2 % push |
| 2 | **Inside the tanks**<br>"About 90% of its weight is fuel and oxygen." | Rocket enlarged, tanks as hatched boxes | Hatching climbs in blue and yellow, 90% is written and circled in red | Slow 2 % push |
| 3 | **Lift-off**<br>"Gas blasts down, so the rocket goes up." | Ground line with loops of smoke | gas and a down arrow, then rocket and an up arrow of the same length, action = reaction written above | Slow 2 % push |
| 4 | **The gravity turn**<br>"Then it tips over, to race sideways." | Curved horizon with the word air at the bottom | A dashed yellow path bends right, the note not height! appears, speed gets a red arrow | Slow 2 % push |
| 5 | **Staging**<br>"Tank empty? Drop it. Lighter is faster." | Empty board, two halves on a diagonal | The lower half slides down and is labelled empty; m gets a down arrow, a gets an up arrow | Slow 2 % push |
| 6 | **Orbit**<br>"At 7.8 km/s, it falls around the Earth." | White circle with continents, dashed yellow ring | The capsule circles, a small red arrow from it always points to the centre of the Earth | Slow 2 % push |

Take the method from it, not the subject: one idea per scene, one thing that changes on screen while the line is read, and a picture that could only exist in this look. Do not put a rocket in a video that is not about rockets.

## Build it
1. Write the script and time it on a real voice or a word list. One sentence per scene.
2. Write a storyboard with shot, action and camera for each scene, like the table above. Show it to the user.
3. Copy `reel-skills-kit/` into the project (it holds the runtime, the renderer and a working template) and follow `reel-skills-kit/template/README.md`. Reuse the drawing functions from `story.js`. The example runs on: Canvas 2D (kit/story-kit.js); FFmpeg. Other ways that work: HyperFrames; Canvas multi-pass strokes.
4. Render one still per scene and look at each one at full size. Compare with `storyboard.jpg`. Fix before you render the video.
5. Run the QA gate (skill `reel-skills-qa-gate`) and the house rules (skill `reel-skills-house-rules`) before you call it done.

## Pitfalls
- A clean vector font ruins it. Use a handwriting face.
- Keep text off the board edge.

## Status
showcase: The rocket story is rendered in this repo, with sound. Nobody has reported a published video in this look yet.
