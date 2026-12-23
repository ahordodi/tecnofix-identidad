---
name: reel-skills-hero-object-doc
description: Hero object (documentary) look for vertical (9:16) video. One calm object on a pale seamless background with hairline callouts and small-caps labels. Good for: Product or object explainers, museum-style. Not for: Fast edits.
---

# Hero object (documentary)

One calm object on a pale seamless background with hairline callouts and small-caps labels.

- **Use it when:** Product or object explainers, museum-style.
- **Skip it when:** Fast edits.

## Files in this folder
- `storyboard.jpg` and `preview.png`: the finished look, six scenes of one example story. Look at both before you plan.
- `story.js`: the code of that example. It is the recipe: palette, textures, drawing functions, staging, caption style, sound.
- `pack.json`: the same facts as this file, as data.

## Art direction
| Colour | Use |
|---|---|
| `#f3efe7` | seamless paper |
| `#f7f4ee` | porcelain |
| `#b5382a` | the only red |
| `#b98a3e` | brass |
| `#2f2c29` | dark band and text |
| `#d79a3c` | amber acrylic |

- **Type:** Georgia for numbers and captions, small caps in a sans with 3 px tracking for names, italic for the explanation.
- **Light:** One large soft key from the upper left, long soft shadow to the right, white bounce from the floor.
- **Material:** Porcelain with clearcoat at roughness 0.35, polished brass, frosted glass tank window, amber acrylic flame.
- **Camera:** 50 mm look: 30 degree lens, object turns 10 to 15 degrees per beat. A 2 % push runs under every beat.
- **Transition:** Cross-fade, 0.45 s.
- **Sound:** Lo-fi bed at 72 bpm, one chime per callout.

## The look (keep these in every scene, not only the first)
- Off-white seamless floor.
- Soft shadow from one key light.
- 1.3 px callout lines, 3 px letter spacing.

## How it moves
The object turns slowly (10 to 15 degrees). Callout lines extend from the dot to the label, one per beat.

## How the example tells a story in this look
Idea: An exhibit. Nothing flies here: brass, acrylic and wire show flight the way a curator would.

| # | Beat | Shot | Action | Camera |
|---|---|---|---|---|
| 1 | **On the pad**<br>"How does a rocket reach orbit?" | Model on a white plinth with a brass edge | Callouts TOP STAGE - this part arrives, TANK - nearly all of it | Turns 12 degrees |
| 2 | **Inside the tanks**<br>"About 90% of its weight is fuel and oxygen." | Closer, the hull front is clear glass | Two frosted volumes fill, OXYGEN - so it can burn, FUEL - what burns, 90% in serif | Push in |
| 3 | **Lift-off**<br>"Gas blasts down, so the rocket goes up." | Model raised on three brass rods | The acrylic flame slides out of the nozzle, GAS - pushed down, ROCKET - pushed up | Rises with the model |
| 4 | **The gravity turn**<br>"Then it tips over, to race sideways." | Two brass wires, one bent: the path | The model glides along the bent wire, FIRST - straight up, THEN - sideways | Pans right |
| 5 | **Staging**<br>"Tank empty? Drop it. Lighter is faster." | Two rods, two parts | The parts are moved apart by hand speed, EMPTY - left behind | Slow 2 % push |
| 6 | **Orbit**<br>"At 7.8 km/s, it falls around the Earth." | White globe with brass continents and a brass ring | The small upper part travels on the ring, FALLING - and missing | Turns 10 degrees |

Take the method from it, not the subject: one idea per scene, one thing that changes on screen while the line is read, and a picture that could only exist in this look. Do not put a rocket in a video that is not about rockets.

## Build it
1. Write the script and time it on a real voice or a word list. One sentence per scene.
2. Write a storyboard with shot, action and camera for each scene, like the table above. Show it to the user.
3. Copy `reel-skills-kit/` into the project (it holds the runtime, the renderer and a working template) and follow `reel-skills-kit/template/README.md`. Reuse the drawing functions from `story.js`. The example runs on: three.js (kit/vendor, through kit/story-3d.js); Canvas 2D for captions and overlays (kit/story-kit.js); FFmpeg. Other ways that work: Blender or Three.js; HyperFrames for callouts.
4. Render one still per scene and look at each one at full size. Compare with `storyboard.jpg`. Fix before you render the video.
5. Run the QA gate (skill `reel-skills-qa-gate`) and the house rules (skill `reel-skills-house-rules`) before you call it done.

## Pitfalls
- Keep callouts away from the frame edge.
- Do not over-label.

## Status
showcase: The rocket story is rendered in this repo, with sound. Nobody has reported a published video in this look yet.
