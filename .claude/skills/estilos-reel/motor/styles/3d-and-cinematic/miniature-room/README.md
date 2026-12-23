# Miniature diorama

Tilt-shift blur on a tiny model world, saturated colour, warm light, tiny people.

[![Storyboard of the rocket story in the Miniature diorama look: pad, tanks, lift-off, turn, staging, orbit](storyboard.jpg)](../../../showcase/rocket/miniature-room.mp4)

**[Watch the 24 second example](../../../showcase/rocket/miniature-room.mp4)** (with sound) · [the code that draws it](story.js) · [the script every style follows](../../../story/rocket.js)

| | |
|---|---|
| Family | 3D & cinematic |
| Status | **showcase**. The rocket story is rendered in this repo, with sound. Nobody has reported a published video in this look yet. |
| The example runs on | three.js (kit/vendor, through kit/story-3d.js) · Canvas 2D for captions and overlays (kit/story-kit.js) · FFmpeg |
| You could also build it with | Three.js or Blender · tilt-shift as a post blur |
| Cost | free, local |

**Use it when:** Systems and places that benefit from "toy world" charm.
**Skip it when:** Serious or realistic topics.

## The idea

Somebody built this at night at the desk. Physics class with household objects.

## Art direction

| Colour | Use |
|---|---|
| `#b98f68` | desk wood |
| `#7cc04a` | felt grass |
| `#e2372f` | tower and fins |
| `#f7f2e6` | hull |
| `#37aef2` | oxygen |
| `#ffab1f` | fuel |
| `#2f8f9a` | mug |

- **Type:** Segoe UI Semibold, 50 px, white with a soft shadow. Values hang on real objects.
- **Light:** Desk lamp from the left, warm, with one clear shadow per object; window fill from the right.
- **Material:** Painted wood, felt, cotton wool, ceramic. Saturation raised by 35%, blur above and below a 25% focus band.
- **Camera:** 35 degrees from above, moves of less than 1 unit.
- **Transition:** Fade, 0.35 s.
- **Sound:** Lo-fi bed at 96 bpm, pops; splash and bonk for the mug.

## Storyboard

| # | Beat | Shot | Action | Camera |
|---|---|---|---|---|
| 1 | **On the pad**<br>"How does a rocket reach orbit?" | Felt field, road with a truck, workers of 1 cm, ruler beside the rocket | Truck loops, workers shuffle | Slow tilt down |
| 2 | **Inside the tanks**<br>"About 90% of its weight is fuel and oxygen." | Closer, ruler next to the open rocket | The red slider climbs to 90 with the liquids | Push |
| 3 | **Lift-off**<br>"Gas blasts down, so the rocket goes up." | The pad on the desk, seen from 35 degrees above, gantry on the left | Cotton wool swells out of the engine | Rises 2 units |
| 4 | **The gravity turn**<br>"Then it tips over, to race sideways." | The rocket hangs on fishing line above the desk | It is tilted by the line, the shadow shows the bend | Pans right |
| 5 | **Staging**<br>"Tank empty? Drop it. Lighter is faster." | The mug comes into view | The empty stage drops into the coffee, drops fly | Follows the fall, returns |
| 6 | **Orbit**<br>"At 7.8 km/s, it falls around the Earth." | Desk globe on a wooden foot | The upper stage runs on a wire ring round the globe | Locked |

## The look, as rules

- Blur above and below a narrow focus band.
- Saturation +35%.
- Single warm sun with long soft shadows.

## How it moves

High angle, tiny camera moves. Little people and cars loop on tiny paths.

## Pitfalls

- A tilt-shift needs a high camera angle or it looks like a mistake.

## Use it

- **Play it live:** `npm run play`, then open `http://localhost:4173/showcase/player.html?pack=3d-and-cinematic/miniature-room&play`
- **Render it again:** `node scripts/render-story.mjs miniature-room --stills --video`
- **With an agent:** install the pack ([how](../../../docs/install-agents.md)) and ask for a video in the *Miniature diorama* look, or paste this:

```text
Make a vertical video (9:16, 30 fps) about <TOPIC> in the "Miniature diorama" look from reel-skills.
Read styles/3d-and-cinematic/miniature-room/SKILL.md and story.js first and reuse their drawing functions.
The example's idea: Somebody built this at night at the desk. Physics class with household objects. Find the version of that idea that fits <TOPIC>; do not put the rocket in unless the topic is rockets.
Palette: #b98f68 desk wood, #7cc04a felt grass, #e2372f tower and fins, #f7f2e6 hull, #37aef2 oxygen, #ffab1f fuel, #2f8f9a mug.
Type: Segoe UI Semibold, 50 px, white with a soft shadow. Values hang on real objects.
Light: Desk lamp from the left, warm, with one clear shadow per object; window fill from the right.
Material: Painted wood, felt, cotton wool, ceramic. Saturation raised by 35%, blur above and below a 25% focus band.
Camera: 35 degrees from above, moves of less than 1 unit.
Transition: Fade, 0.35 s.
Sound: Lo-fi bed at 96 bpm, pops; splash and bonk for the mug.
Write a six-line storyboard (shot, action, camera) and show it to me before you write code. Then render one still per scene, look at every still, fix what is wrong, and only then render the video.
```

## Sources

- Finn notes G09

<sub>Generated from `pack.json` by `npm run build`. Edit `pack.json` or `story.js`, not this file.</sub>
