// Every generated text file of the repo, as data: pages() returns { 'path/from/root': 'content' }.
// scripts/build.mjs writes them, scripts/validate.mjs checks that the files on disk are the same. Nothing here touches the disk except reading.
import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { ROOT, families, loadPacks } from '../../catalog/index.mjs';
import '../../story/rocket.js';

const STORY = globalThis.ROCKET_STORY, read = (f) => readFileSync(join(ROOT, f), 'utf8').replace(/\r\n/g, '\n'), json = (f, d) => (existsSync(join(ROOT, f)) ? JSON.parse(read(f)) : d);
const list = (a) => a.map((x) => `- ${x}`).join('\n'), cellText = (s) => String(s).replace(/\|/g, '/').replace(/\n/g, ' ');
const dot = (s) => (/[.!?]$/.test(s) ? s : s + '.');
const beatName = Object.fromEntries(STORY.beats.map((b) => [b.id, b.name])), plain = (b) => b.line.replace(/\*/g, ''), beatLine = Object.fromEntries(STORY.beats.map((b) => [b.id, plain(b)]));

/** how far this look has been taken, in one word and in one sentence */
export const status = (p) => (p.authorTested ? 'shipped' : 'showcase');
const statusLine = (p) => (p.authorTested ? 'The author has published real videos in this look, and the rocket story is rendered in this repo.' : 'The rocket story is rendered in this repo, with sound. Nobody has reported a published video in this look yet.');
const INFERRED = 'How this look is made was worked out from reference reels, not from a published source.';

const palette = (d) => `| Colour | Use |\n|---|---|\n${d.palette.map((c) => `| \`${c.hex}\` | ${cellText(c.use)} |`).join('\n')}`;
const direction = (d) => [['Type', d.type], ['Light', d.light], ['Material', d.material], ['Camera', d.camera], ['Transition', d.transition], ['Sound', d.sound]].map(([k, v]) => `- **${k}:** ${v}`).join('\n');
const scenes = (d) => `| # | Beat | Shot | Action | Camera |\n|---|---|---|---|---|\n${d.scenes.map((s, i) => `| ${i + 1} | **${beatName[s.beat]}**<br>"${cellText(beatLine[s.beat])}" | ${cellText(s.shot)} | ${cellText(s.action)} | ${cellText(s.camera)} |`).join('\n')}`;

/** a prompt a person can paste into any coding agent that has the repo */
const prompt = (p) => {
  const d = p.direction;
  return [`Make a vertical video (9:16, 30 fps) about <TOPIC> in the "${p.title}" look from reel-skills.`, `Read styles/${p.family}/${p.id}/SKILL.md and story.js first and reuse their drawing functions.`,
    `The example's idea: ${dot(d.concept)} Find the version of that idea that fits <TOPIC>; do not put the rocket in unless the topic is rockets.`,
    `Palette: ${d.palette.map((c) => `${c.hex} ${c.use}`).join(', ')}.`, `Type: ${dot(d.type)}`, `Light: ${dot(d.light)}`, `Material: ${dot(d.material)}`, `Camera: ${dot(d.camera)}`, `Transition: ${dot(d.transition)}`, `Sound: ${dot(d.sound)}`,
    `Write a six-line storyboard (shot, action, camera) and show it to me before you write code. Then render one still per scene, look at every still, fix what is wrong, and only then render the video.`].join('\n');
};

function packReadme(p) {
  const d = p.direction, up = '../../../';
  return `# ${p.title}

${p.tagline}

[![Storyboard of the rocket story in the ${p.title} look: pad, tanks, lift-off, turn, staging, orbit](storyboard.jpg)](${up}showcase/rocket/${p.id}.mp4)

**[Watch the 24 second example](${up}showcase/rocket/${p.id}.mp4)** (with sound) · [the code that draws it](story.js) · [the script every style follows](${up}story/rocket.js)

| | |
|---|---|
| Family | ${families[p.family].title} |
| Status | **${status(p)}**${p.inferred ? ' · **inferred**' : ''}. ${statusLine(p)}${p.inferred ? ' ' + INFERRED : ''} |
| The example runs on | ${p.stack.join(' · ')} |
| You could also build it with | ${(p.alternatives || []).join(' · ')} |
| Cost | ${p.cost} |

**Use it when:** ${p.best}
**Skip it when:** ${p.avoid}

## The idea

${d.concept}

## Art direction

${palette(d)}

${direction(d)}

## Storyboard

${scenes(d)}

## The look, as rules

${list(p.rules)}

## How it moves

${p.motion}

## Pitfalls

${list(p.pitfalls)}

## Use it

- **Play it live:** \`npm run play\`, then open \`http://localhost:4173/showcase/player.html?pack=${p.family}/${p.id}&play\`
- **Render it again:** \`node scripts/render-story.mjs ${p.id} --stills --video\`
- **With an agent:** install the pack ([how](${up}docs/install-agents.md)) and ask for a video in the *${p.title}* look, or paste this:

\`\`\`text
${prompt(p)}
\`\`\`
${p.studies ? `\n## Also in this look\n\n${p.studies.map((s) => `- [studies/${s}](${up}studies/${s}/): a separate motion study, ${STUDY[s]}. [Video](${up}studies/videos/${s}.mp4)`).join('\n')}\n` : ''}
## Sources

${list(p.sources)}

<sub>Generated from \`pack.json\` by \`npm run build\`. Edit \`pack.json\` or \`story.js\`, not this file.</sub>
`;
}
/** one line per folder in studies/ */
export const STUDY = {
  'pixel-engine': 'a car engine cut open in pixel art, with a live HUD', 'stick-launch': 'a 2.5D stickman who forgets the fuel', 'brick-rocket': 'a toy-brick rocket that builds itself',
  'voxel-hens': 'a first-person voxel walk to a house full of hens', 'roblox-bunker': 'two blocky avatars in a neon corridor', 'vox-collage': 'a paper-collage explainer assembled from cut-out pieces',
  'tool-reel-host': 'a tool listicle with a rigged dummy host',
};

function packSkill(p) {
  const d = p.direction, brief = `${p.title} look for vertical (9:16) video. ${p.tagline} Good for: ${p.best} Not for: ${p.avoid}`;
  return `---
name: reel-skills-${p.id}
description: ${brief.replace(/\s+/g, ' ')}
---

# ${p.title}

${p.tagline}

- **Use it when:** ${p.best}
- **Skip it when:** ${p.avoid}

## Files in this folder
- \`storyboard.jpg\` and \`preview.png\`: the finished look, six scenes of one example story. Look at both before you plan.
- \`story.js\`: the code of that example. It is the recipe: palette, textures, drawing functions, staging, caption style, sound.
- \`pack.json\`: the same facts as this file, as data.

## Art direction
${palette(d)}

${direction(d)}

## The look (keep these in every scene, not only the first)
${list(p.rules)}

## How it moves
${p.motion}

## How the example tells a story in this look
Idea: ${d.concept}

${scenes(d)}

Take the method from it, not the subject: one idea per scene, one thing that changes on screen while the line is read, and a picture that could only exist in this look. Do not put a rocket in a video that is not about rockets.

## Build it
1. Write the script and time it on a real voice or a word list. One sentence per scene.
2. Write a storyboard with shot, action and camera for each scene, like the table above. Show it to the user.
3. Copy \`reel-skills-kit/\` into the project (it holds the runtime, the renderer and a working template) and follow \`reel-skills-kit/template/README.md\`. Reuse the drawing functions from \`story.js\`. The example runs on: ${p.stack.join('; ')}.${p.alternatives?.length ? ` Other ways that work: ${p.alternatives.join('; ')}.` : ''}
4. Render one still per scene and look at each one at full size. Compare with \`storyboard.jpg\`. Fix before you render the video.
5. Run the QA gate (skill \`reel-skills-qa-gate\`) and the house rules (skill \`reel-skills-house-rules\`) before you call it done.

## Pitfalls
${list(p.pitfalls)}

## Status
${status(p)}: ${statusLine(p)}${p.inferred ? ' ' + INFERRED + ' Verify on a short test clip first.' : ''}
`;
}

// ---- gallery --------------------------------------------------------------------------------------------------------------------------------
const PER_ROW = 5;
function gallery(prefix, withVideo) {
  const packs = loadPacks(); let out = '';
  for (const [id, f] of Object.entries(families)) {
    const l = packs.filter((p) => p.family === id), cell = (p) => `<td align="center" valign="top" width="20%"><a href="${prefix}styles/${p.family}/${p.id}/"><img src="${prefix}styles/${p.family}/${p.id}/thumb.jpg" width="150" alt="${p.title.replace(/&/g, '&amp;')}"></a><br><sub><b>${p.title.replace(/&/g, '&amp;')}</b>${withVideo ? `<br><a href="${prefix}showcase/rocket/${p.id}.mp4">video</a>` : ''}${p.authorTested ? ' · shipped' : ''}${p.inferred ? ' · inferred' : ''}</sub></td>`;
    out += `\n### ${f.title} (${l.length})\n\n${f.blurb}\n\n<table>\n`; for (let i = 0; i < l.length; i += PER_ROW) out += `<tr>${l.slice(i, i + PER_ROW).map(cell).join('')}</tr>\n`; out += '</table>\n';
  }
  return out;
}
const START = '<!-- gallery:start -->', END = '<!-- gallery:end -->';
const inject = (text, block) => { const a = text.indexOf(START), b = text.indexOf(END); if (a < 0 || b < a) throw new Error('README.md has lost its gallery markers'); return text.slice(0, a) + START + '\n' + block + '\n' + text.slice(b); };

function storyboards() {
  let out = `# All storyboards\n\nThe same six beats in every style. Each strip reads left to right: ${STORY.beats.map((b) => b.name.toLowerCase()).join(', ')}. Click a strip to play the video. To play several at once, open [showcase/index.html](../showcase/index.html).\n`;
  for (const [id, f] of Object.entries(families)) { out += `\n## ${f.title}\n`; for (const p of loadPacks().filter((x) => x.family === id)) out += `\n**[${p.title}](../styles/${p.family}/${p.id}/)**: ${p.direction.concept}\n\n<a href="../showcase/rocket/${p.id}.mp4"><img src="../styles/${p.family}/${p.id}/storyboard.jpg" alt="${p.title.replace(/&/g, '&amp;')} storyboard" width="100%"></a>\n`; }
  return out;
}

// ---- provenance ------------------------------------------------------------------------------------------------------------------------------
const basis = (p) => (p.sourceEntry ? `raw entry #${p.sourceEntry}` : p.sources.some((x) => /^Author|Reference reel|supplied by the author/i.test(x)) ? 'author reference' : p.sources.some((x) => /mg-styles-15|its-applied-ai/i.test(x)) ? 'research list' : 'repo / library');
function provenance() {
  let out = `# Provenance of the style packs

Where each look comes from. Nothing from a source is copied: no code, art, footage or text.

- **raw entry**: the look has a numbered entry on the its-applied-ai styles page, part of the author's research.
- **research list**: the look is named in one of the research lists (mg-styles-15, its-applied-ai).
- **author reference**: worked out from a reel or a production kit of the author. Packs marked *inferred* rest on this alone.
- **repo / library**: built around a named open-source repo or library.
`;
  for (const [id, f] of Object.entries(families)) out += `\n## ${f.title}\n\n| Pack | Status | Basis | Sources |\n|---|---|---|---|\n${loadPacks().filter((p) => p.family === id).map((p) => `| [\`${p.id}\`](../styles/${p.family}/${p.id}/) | ${status(p)}${p.inferred ? ', inferred' : ''} | ${basis(p)} | ${p.sources.map(cellText).join('; ')} |`).join('\n')}\n`;
  return out + '\n<sub>Generated by `npm run build`.</sub>\n';
}

// ---- audit matrix ----------------------------------------------------------------------------------------------------------------------------
function audit() {
  const a = json('catalog/audit.json', {}), qa = json('catalog/qa.json', { videos: {} }), packs = loadPacks(), v = qa.videos;
  const check = (p) => { const r = v[p.id]; return r ? `${r.verdict}<br>${r.lufs} LUFS, ${r.peak} dBTP` : 'not measured'; };
  const passed = packs.filter((p) => v[p.id]?.verdict === 'pass').length, soft = packs.filter((p) => v[p.id]?.verdict.startsWith('pass,')).length;
  let out = `# Format audit

The catalogue holds **${packs.length}** styles. Version 0.1 had one still per style, and most stills were the same rocket poster in different colours. For version 0.2 every style was directed, drawn and rendered again as a 24 second video of one shared story.

**How to read the last two columns**

- **Example**: what the pack ships now. Every pack has a \`story.js\`, six directed scenes, a storyboard, a preview and a video with sound.
- **Validation**: what was measured on the finished video by \`npm run check-videos\` (resolution, frame rate, codec, length, loudness, true peak, black frames, frozen picture). ${passed} of ${packs.length} pass with no remarks${soft ? `, ${soft} pass with a remark` : ''}. Apart from that, a person or an agent looked at stills of every beat of every style. Nobody has listened to the sound by ear as part of this audit; it was measured.
`;
  let n = 0;
  for (const [id, f] of Object.entries(families)) out += `\n## ${f.title}\n\n| # | Format | Original condition and problem | What changed | Example | Validation |\n|---|---|---|---|---|---|\n${packs.filter((p) => p.family === id).map((p) => `| ${++n} | [\`${p.id}\`](../styles/${p.family}/${p.id}/)<br>${cellText(p.title)} | ${cellText(a[p.id]?.was || '')} | ${cellText(a[p.id]?.now || '')} | [video](../showcase/rocket/${p.id}.mp4), 6 scenes | ${check(p)} |`).join('\n')}\n`;
  return out + `\n<sub>Generated by \`npm run build\` from \`catalog/audit.json\` and \`catalog/qa.json\`${qa.date ? ` (measured ${qa.date})` : ''}.</sub>\n`;
}

/** the data the comparison page needs; a script file so that the page also works when opened from disk */
const compareData = () => `// Generated by npm run build. Read by showcase/index.html.\nwindow.STYLES = ${JSON.stringify({ beats: STORY.beats.map((b) => ({ name: b.name, line: plain(b) })), beat: STORY.beat, duration: STORY.duration, families: Object.fromEntries(Object.entries(families).map(([k, f]) => [k, f.title])), packs: loadPacks().map((p) => ({ id: p.id, family: p.family, title: p.title, tagline: p.tagline, concept: p.direction.concept, palette: p.direction.palette.map((c) => c.hex) })) }, null, 1)};\n`;

export function pages() {
  const packs = loadPacks(), out = {};
  for (const p of packs) { const d = `styles/${p.family}/${p.id}/`; out[d + 'README.md'] = packReadme(p); out[d + 'SKILL.md'] = packSkill(p); }
  const n = packs.length, shipped = packs.filter((p) => p.authorTested).length, inferred = packs.filter((p) => p.inferred).length;
  const intro = `**${n} styles, one story.** Every picture is a frame of the same 24 second rocket story, drawn by the code in this repo. Click a picture for the art direction, the storyboard and the video.`;
  out['README.md'] = inject(read('README.md'), intro + '\n' + gallery('', false));
  out['docs/gallery.md'] = `# Gallery\n\n${intro} **shipped** marks the ${shipped} looks the author has published real videos in; **inferred** marks the ${inferred} looks whose method was worked out from reference reels.\n${gallery('../', true)}`;
  out['docs/storyboards.md'] = storyboards(); out['docs/provenance.md'] = provenance(); out['docs/audit.md'] = audit(); out['showcase/styles.js'] = compareData();
  return out;
}
