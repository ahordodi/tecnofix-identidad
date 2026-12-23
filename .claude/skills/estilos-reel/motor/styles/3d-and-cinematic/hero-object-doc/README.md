# Hero object (documentary)

One calm object on a pale seamless background with hairline callouts and small-caps labels.

[![Storyboard of the rocket story in the Hero object (documentary) look: pad, tanks, lift-off, turn, staging, orbit](storyboard.jpg)](../../../showcase/rocket/hero-object-doc.mp4)

**[Watch the 24 second example](../../../showcase/rocket/hero-object-doc.mp4)** (with sound) · [the code that draws it](story.js) · [the script every style follows](../../../story/rocket.js)

| | |
|---|---|
| Family | 3D & cinematic |
| Status | **showcase**. The rocket story is rendered in this repo, with sound. Nobody has reported a published video in this look yet. |
| The example runs on | three.js (kit/vendor, through kit/story-3d.js) · Canvas 2D for captions and overlays (kit/story-kit.js) · FFmpeg |
| You could also build it with | Blender or Three.js · HyperFrames for callouts |
| Cost | free, local |

**Use it when:** Product or object explainers, museum-style.
**Skip it when:** Fast edits.

## The idea

An exhibit. Nothing flies here: brass, acrylic and wire show flight the way a curator would.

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

## Storyboard

| # | Beat | Shot | Action | Camera |
|---|---|---|---|---|
| 1 | **On the pad**<br>"How does a rocket reach orbit?" | Model on a white plinth with a brass edge | Callouts TOP STAGE - this part arrives, TANK - nearly all of it | Turns 12 degrees |
| 2 | **Inside the tanks**<br>"About 90% of its weight is fuel and oxygen." | Closer, the hull front is clear glass | Two frosted volumes fill, OXYGEN - so it can burn, FUEL - what burns, 90% in serif | Push in |
| 3 | **Lift-off**<br>"Gas blasts down, so the rocket goes up." | Model raised on three brass rods | The acrylic flame slides out of the nozzle, GAS - pushed down, ROCKET - pushed up | Rises with the model |
| 4 | **The gravity turn**<br>"Then it tips over, to race sideways." | Two brass wires, one bent: the path | The model glides along the bent wire, FIRST - straight up, THEN - sideways | Pans right |
| 5 | **Staging**<br>"Tank empty? Drop it. Lighter is faster." | Two rods, two parts | The parts are moved apart by hand speed, EMPTY - left behind | Slow 2 % push |
| 6 | **Orbit**<br>"At 7.8 km/s, it falls around the Earth." | White globe with brass continents and a brass ring | The small upper part travels on the ring, FALLING - and missing | Turns 10 degrees |

## The look, as rules

- Off-white seamless floor.
- Soft shadow from one key light.
- 1.3 px callout lines, 3 px letter spacing.

## How it moves

The object turns slowly (10 to 15 degrees). Callout lines extend from the dot to the label, one per beat.

## Pitfalls

- Keep callouts away from the frame edge.
- Do not over-label.

## Use it

- **Play it live:** `npm run play`, then open `http://localhost:4173/showcase/player.html?pack=3d-and-cinematic/hero-object-doc&play`
- **Render it again:** `node scripts/render-story.mjs hero-object-doc --stills --video`
- **With an agent:** install the pack ([how](../../../docs/install-agents.md)) and ask for a video in the *Hero object (documentary)* look, or paste this:

```text
Make a vertical video (9:16, 30 fps) about <TOPIC> in the "Hero object (documentary)" look from reel-skills.
Read styles/3d-and-cinematic/hero-object-doc/SKILL.md and story.js first and reuse their drawing functions.
The example's idea: An exhibit. Nothing flies here: brass, acrylic and wire show flight the way a curator would. Find the version of that idea that fits <TOPIC>; do not put the rocket in unless the topic is rockets.
Palette: #f3efe7 seamless paper, #f7f4ee porcelain, #b5382a the only red, #b98a3e brass, #2f2c29 dark band and text, #d79a3c amber acrylic.
Type: Georgia for numbers and captions, small caps in a sans with 3 px tracking for names, italic for the explanation.
Light: One large soft key from the upper left, long soft shadow to the right, white bounce from the floor.
Material: Porcelain with clearcoat at roughness 0.35, polished brass, frosted glass tank window, amber acrylic flame.
Camera: 50 mm look: 30 degree lens, object turns 10 to 15 degrees per beat. A 2 % push runs under every beat.
Transition: Cross-fade, 0.45 s.
Sound: Lo-fi bed at 72 bpm, one chime per callout.
Write a six-line storyboard (shot, action, camera) and show it to me before you write code. Then render one still per scene, look at every still, fix what is wrong, and only then render the video.
```

## Sources

- Finn notes G08

<sub>Generated from `pack.json` by `npm run build`. Edit `pack.json` or `story.js`, not this file.</sub>
