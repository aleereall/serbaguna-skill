---
name: reel-skills-choose-style
description: Pick a video look from the reel-skills catalogue. Use when the user wants a vertical video but has not chosen a style, asks "what style should this be", or gives a topic and wants options. Asks up to four questions, then shows three candidates with their storyboards.
---

# Choose a style

Do not guess a style and start building. Ask, shortlist, show, then build.

## Step 1: four questions (ask only what the user has not already said)
1. **What is the video about?** Numbers and trends, how something works, a story, a product or tool, an opinion, a feeling.
2. **What tone?** Serious, warm, playful, nostalgic, premium, eerie.
3. **Is there a voice?** Voice-over with word times, music only, or silent.
4. **Where does it run?** Every example here renders on a normal laptop with Chrome and ffmpeg. 3D looks are slower without a graphics card.

## Step 2: shortlist from this table

| If the video is about | Try, in this order |
|---|---|
| A price, rate or trend over time | `line-graph`, `bar-race`, `stat-reveal` |
| A big number or a comparison | `stat-reveal`, `versus`, `data-3d` |
| A sequence of events, a history | `timeline-rail`, `retro-collage`, `vox-editorial` |
| A route, a journey, a place | `map-route`, `paper-relief-map`, `terrain-flyover`, `low-poly-city` |
| How a machine works inside | `cutaway-xray`, `blueprint`, `hero-object-doc`, `pixel-science-3d` |
| How a system or process works | `isometric-2-5d`, `process-3d-host`, `miniature-room`, `shape-morph` |
| A formula, a proof, randomness | `math-manim`, `chalkboard`, `probability-physics` |
| A story with characters | `cartoon-3d`, `claymation`, `billboard-2-5d`, `stickman`, `cartoon-explainer` |
| A quick funny explainer | `boil-line`, `sticker-explainer`, `tool-reel-host`, `variety-captions`, `stickman` |
| A list of tools or products | `tool-reel-host`, `sticker-explainer`, `ui-launch`, `flat-vector` |
| One physical product | `product-spin`, `hero-object-doc`, `glossy-space` |
| A mystery, an investigation, an accident | `case-file-moody`, `liminal-horror`, `landing-replay` |
| Nostalgia, games, old tech | `ps1-lowpoly`, `pixel-16bit`, `synthwave-vhs`, `ps2-y2k`, `crt-matrix`, `pixel-diorama` |
| A game-world story for a young audience | `game-story-shorts`, `roblox-blocky`, `lego-brick` |
| Code or software | `code-live-split`, `ascii-art`, `cyber-hud`, `ui-launch` |
| A quote, lyric video, or poetic statement | `zine-lyric-collage`, `kinetic-quote`, `kinetic-black`, `glitch-cut` |
| A brand moment or an intro | `logo-reveal`, `liquid-motion`, `aurora-glass`, `glow-particles` |
| Culture, craft, an essay | `zine-lyric-collage`, `cut-paper`, `ink-zine`, `retro-collage`, `collage-annotated`, `single-line-art`, `dot-matrix-art` |
| Music or rhythm | `audio-viz`, `bauhaus-beat`, `synthwave-vhs` |
| A city, night life, atmosphere | `city-night-glow`, `low-poly-city`, `liminal-horror` |

Then filter:
- **No voice and no music:** avoid `audio-viz`, `bauhaus-beat`, `kinetic-black`, `kinetic-quote`, `variety-captions`. They live on sound or speech.
- **A serious subject:** avoid `variety-captions`, `cartoon-explainer`, `stickman`, `glitch-cut`, `roblox-blocky`.
- **No graphics card:** 2D looks first. 3D looks work with the software renderer, but a 24 second video can take many minutes.

## Step 3: show three
Show the storyboard of each candidate (`storyboard.jpg` in its folder) with one line on why it fits and one honest line on its risk, taken from "Skip it when" and the pitfalls. Say whether the pack is *shipped* (the author published videos in it), *showcase* (rendered in the repo only) or *inferred* (method worked out from reference reels).

In the repo, `npm run play` opens a page that plays several styles side by side.

## Step 4: build
When the user has picked, load the `SKILL.md` of that pack, then `reel-skills-house-rules` and `reel-skills-qa-gate`, and follow them.

Rule of thumb: pick the cheapest style that still serves the idea. Cut paper, kinetic type and flat vector take an afternoon; a lit 3D scene takes a day.

## Installed style packs (all 67)

Every style pack is installed locally in `../reel-skills-kit/packs/reel-skills-<id>/` (`SKILL.md`, `story.js`, `pack.json`, `storyboard.jpg`, `preview.png`). After choosing a style, read its `SKILL.md` and `story.js` before building.

### Data & charts (10)

| Style ID | Title | Tagline | Path |
|---|---|---|---|
| `bar-race` | Bar chart race | Bars overtake each other step by step while the year ticks as a huge ghost number. | [SKILL.md](../reel-skills-kit/packs/reel-skills-bar-race/SKILL.md) |
| `data-3d` | Data in 3D | Extruded bars or stacks in perspective with a slow camera drift. | [SKILL.md](../reel-skills-kit/packs/reel-skills-data-3d/SKILL.md) |
| `kinetic-black` | Kinetic type on black | Black canvas, huge type that lands word by word with the voice, one word in the accent colour. | [SKILL.md](../reel-skills-kit/packs/reel-skills-kinetic-black/SKILL.md) |
| `line-graph` | Line graph | One line draws itself across a chart, event dots get callouts, the headline number counts with the line head. | [SKILL.md](../reel-skills-kit/packs/reel-skills-line-graph/SKILL.md) |
| `map-route` | Map route | A glowing route draws across a dark map; pins pop on arrival and an ETA chip updates. | [SKILL.md](../reel-skills-kit/packs/reel-skills-map-route/SKILL.md) |
| `math-manim` | Math lecture | Equation, curve and construction lines drawn like a short proof. | [SKILL.md](../reel-skills-kit/packs/reel-skills-math-manim/SKILL.md) |
| `probability-physics` | Probability & physics sim | Thousands of simulated paths fan out and the pile becomes the distribution. | [SKILL.md](../reel-skills-kit/packs/reel-skills-probability-physics/SKILL.md) |
| `stat-reveal` | Stat reveal | One giant number with a unit, backed by a crowd of icons that makes the scale physical. | [SKILL.md](../reel-skills-kit/packs/reel-skills-stat-reveal/SKILL.md) |
| `timeline-rail` | Timeline rail | A vertical rail where the current event glows and the others dim. | [SKILL.md](../reel-skills-kit/packs/reel-skills-timeline-rail/SKILL.md) |
| `versus` | Versus | Two sides, two colours, one metric at a time. | [SKILL.md](../reel-skills-kit/packs/reel-skills-versus/SKILL.md) |

### Paper, print & hand (11)

| Style ID | Title | Tagline | Path |
|---|---|---|---|
| `collage-annotated` | Annotated collage | Vintage paper cut-outs, each moving part boxed like an object detector with its animation parameter. | [SKILL.md](../reel-skills-kit/packs/reel-skills-collage-annotated/SKILL.md) |
| `blueprint` | Blueprint | Cyanotype blue, white drafting lines, dimension arrows, centre lines and a title block. | [SKILL.md](../reel-skills-kit/packs/reel-skills-blueprint/SKILL.md) |
| `boil-line` | Boiling line | Hand-drawn outlines that wobble every frame over flat colour that sits slightly off the ink. | [SKILL.md](../reel-skills-kit/packs/reel-skills-boil-line/SKILL.md) |
| `chalkboard` | Chalkboard | White chalk with a dusty edge on a dark green board, smudges and handwriting. | [SKILL.md](../reel-skills-kit/packs/reel-skills-chalkboard/SKILL.md) |
| `cut-paper` | Cut paper | Every shape is a sheet of paper with a hard drop shadow, torn edges and visible grain. | [SKILL.md](../reel-skills-kit/packs/reel-skills-cut-paper/SKILL.md) |
| `ink-zine` | Ink zine (riso) | Three inks printed one after another on cream paper, slightly off register. | [SKILL.md](../reel-skills-kit/packs/reel-skills-ink-zine/SKILL.md) |
| `paper-relief-map` | Paper relief map | Contours as stacked sheets of paper with real shadows, a dotted route, a pop-up label. | [SKILL.md](../reel-skills-kit/packs/reel-skills-paper-relief-map/SKILL.md) |
| `retro-collage` | Retro collage | Torn newsprint, a halftone photo cut-out, tape, a stamped red circle and a wrong-sized headline. | [SKILL.md](../reel-skills-kit/packs/reel-skills-retro-collage/SKILL.md) |
| `single-line-art` | Single line art | The whole picture is one hairline that never lifts; the dot at its end is the pen. | [SKILL.md](../reel-skills-kit/packs/reel-skills-single-line-art/SKILL.md) |
| `vox-editorial` | Vox editorial collage | Separate hand-cut paper pieces on a bold flat colour, assembled piece by piece: headline strips slap in, props fly in, the camera whips between beats. | [SKILL.md](../reel-skills-kit/packs/reel-skills-vox-editorial/SKILL.md) |
| `zine-lyric-collage` | Zine lyric collage | Creased kraft paper, halftone photo cutouts with masking tape, 4-layer kinetic type, red wax crayon marks and giant photo-masked cutout letters. | [SKILL.md](../reel-skills-kit/packs/reel-skills-zine-lyric-collage/SKILL.md) |

### Flat, sticker & explainer (9)

| Style ID | Title | Tagline | Path |
|---|---|---|---|
| `bauhaus-beat` | Bauhaus beat | Circle, triangle and square in primaries on a strict grid; the beat counter fills with the music. | [SKILL.md](../reel-skills-kit/packs/reel-skills-bauhaus-beat/SKILL.md) |
| `cartoon-explainer` | Cartoon explainer | Thick black outlines, a face on the subject, bouncy sky, speech bubble. | [SKILL.md](../reel-skills-kit/packs/reel-skills-cartoon-explainer/SKILL.md) |
| `flat-vector` | Flat vector | Solid colour blocks, no outlines, geometric shapes only. | [SKILL.md](../reel-skills-kit/packs/reel-skills-flat-vector/SKILL.md) |
| `isometric-2-5d` | Isometric 2.5D | A tiny world on a floating slab, 30-degree projection, no vanishing point. | [SKILL.md](../reel-skills-kit/packs/reel-skills-isometric-2-5d/SKILL.md) |
| `shape-morph` | Shape morph | One shape turns into the next; the trail shows the in-between states. | [SKILL.md](../reel-skills-kit/packs/reel-skills-shape-morph/SKILL.md) |
| `sticker-explainer` | Sticker explainer | Cut-out objects with a thick white border scattered on one big canvas with notes and arrows. | [SKILL.md](../reel-skills-kit/packs/reel-skills-sticker-explainer/SKILL.md) |
| `stickman` | Stickman | 2.5D stickman: a real perspective ground and painted backdrops that parallax, ink-drawn stick people standing in it as billboards, a camera that moves. | [SKILL.md](../reel-skills-kit/packs/reel-skills-stickman/SKILL.md) |
| `tool-reel-host` | Tool reel with a host | A creator's tool roundup: numbered cards with hard shadows, a progress bar, karaoke captions and a robot host who reacts to every card. | [SKILL.md](../reel-skills-kit/packs/reel-skills-tool-reel-host/SKILL.md) |
| `variety-captions` | Variety-show captions | Huge rounded text with layered outlines, stickers, bursts and a sound-effect word. | [SKILL.md](../reel-skills-kit/packs/reel-skills-variety-captions/SKILL.md) |

### Game & retro eras (11)

| Style ID | Title | Tagline | Path |
|---|---|---|---|
| `pixel-16bit` | 16-bit pixel art | Drawn small, snapped to a 16-colour palette with ordered dither, scaled up hard. | [SKILL.md](../reel-skills-kit/packs/reel-skills-pixel-16bit/SKILL.md) |
| `lego-brick` | Brick toy | Everything built from studded bricks and plates, glossy plastic, on a baseplate. | [SKILL.md](../reel-skills-kit/packs/reel-skills-lego-brick/SKILL.md) |
| `claymation` | Claymation | Lumpy matte plasticine, fingerprint bumps, warm soft light, slightly crooked shapes. | [SKILL.md](../reel-skills-kit/packs/reel-skills-claymation/SKILL.md) |
| `crt-matrix` | CRT matrix green | Digital rain behind, the subject built of bright characters, phosphor glow, scanlines. | [SKILL.md](../reel-skills-kit/packs/reel-skills-crt-matrix/SKILL.md) |
| `low-poly-city` | Low-poly city | Faceted towers in a few flat colours, thick fog, sunset, the subject above the skyline. | [SKILL.md](../reel-skills-kit/packs/reel-skills-low-poly-city/SKILL.md) |
| `pixel-diorama` | Pixel diorama | A floating isometric island built from blocks, drawn at 160 × 284 and snapped to the palette. | [SKILL.md](../reel-skills-kit/packs/reel-skills-pixel-diorama/SKILL.md) |
| `ps1-lowpoly` | PS1 low-poly | Cheap geometry, careful paint: 10-sided hulls with tiny hand-painted textures, vertex light, affine warp, fog, 15-bit dither. | [SKILL.md](../reel-skills-kit/packs/reel-skills-ps1-lowpoly/SKILL.md) |
| `ps2-y2k` | PS2 / Y2K chrome | Liquid chrome, acid green, silver sparkles, a fake OS window and a bitmap title. | [SKILL.md](../reel-skills-kit/packs/reel-skills-ps2-y2k/SKILL.md) |
| `roblox-blocky` | Roblox-style 3D | Soft rounded blocky avatars with dot faces on smooth plastic parts, neon trim, one strong light and bloom. | [SKILL.md](../reel-skills-kit/packs/reel-skills-roblox-blocky/SKILL.md) |
| `synthwave-vhs` | Synthwave + VHS | Striped sun, neon grid floor, silhouettes, scanlines, colour fringing and tape noise. | [SKILL.md](../reel-skills-kit/packs/reel-skills-synthwave-vhs/SKILL.md) |
| `game-story-shorts` | Voxel game shorts | Voxel world of cubes with per-block colour noise and chunky outlined HUD text. | [SKILL.md](../reel-skills-kit/packs/reel-skills-game-story-shorts/SKILL.md) |

### 3D & cinematic (13)

| Style ID | Title | Tagline | Path |
|---|---|---|---|
| `billboard-2-5d` | 2.5D billboards | Flat 2D sprites standing in a real 3D world; the camera moves and layers slide at different speeds. | [SKILL.md](../reel-skills-kit/packs/reel-skills-billboard-2-5d/SKILL.md) |
| `city-night-glow` | City night glow | Dark towers with lit windows, a halo bloom, one bright trail climbing into the sky. | [SKILL.md](../reel-skills-kit/packs/reel-skills-city-night-glow/SKILL.md) |
| `cutaway-xray` | Cutaway / X-ray | The hull is sliced open to show tanks and the engine, with glowing inner parts and labels. | [SKILL.md](../reel-skills-kit/packs/reel-skills-cutaway-xray/SKILL.md) |
| `landing-replay` | Event replay | A low-detail 3D reconstruction: the path as a dotted line, ghost positions at fixed intervals, a replay HUD. | [SKILL.md](../reel-skills-kit/packs/reel-skills-landing-replay/SKILL.md) |
| `glossy-space` | Glossy space | Chrome and pearl planets, a glass ring and a glossy toy-like subject on a deep gradient. | [SKILL.md](../reel-skills-kit/packs/reel-skills-glossy-space/SKILL.md) |
| `process-3d-host` | Glowing process + host | A translucent sphere with a tiny model inside, a backlit stage; a host sits in a corner and captions highlight per word. | [SKILL.md](../reel-skills-kit/packs/reel-skills-process-3d-host/SKILL.md) |
| `hero-object-doc` | Hero object (documentary) | One calm object on a pale seamless background with hairline callouts and small-caps labels. | [SKILL.md](../reel-skills-kit/packs/reel-skills-hero-object-doc/SKILL.md) |
| `liminal-horror` | Liminal space | An empty, over-lit corridor with a vanishing point and wrong-coloured carpet; the subject tiny and far. | [SKILL.md](../reel-skills-kit/packs/reel-skills-liminal-horror/SKILL.md) |
| `miniature-room` | Miniature diorama | Tilt-shift blur on a tiny model world, saturated colour, warm light, tiny people. | [SKILL.md](../reel-skills-kit/packs/reel-skills-miniature-room/SKILL.md) |
| `case-file-moody` | Moody case file | Low-key light, one hard beam, fog, a desaturated grade and evidence-board red string. | [SKILL.md](../reel-skills-kit/packs/reel-skills-case-file-moody/SKILL.md) |
| `product-spin` | Product spin | Glossy metal hero on a seamless dark backdrop, big soft key light and a faint floor reflection. | [SKILL.md](../reel-skills-kit/packs/reel-skills-product-spin/SKILL.md) |
| `terrain-flyover` | Terrain flyover | A big gradient sky with a sun disc, layered fog ridges in atmospheric perspective, a tiny focal subject. | [SKILL.md](../reel-skills-kit/packs/reel-skills-terrain-flyover/SKILL.md) |
| `cartoon-3d` | Toon 3D | Cel-shaded 3D with a hard terminator, ink outline, rim light and chibi proportions. | [SKILL.md](../reel-skills-kit/packs/reel-skills-cartoon-3d/SKILL.md) |

### UI, type & abstract (9)

| Style ID | Title | Tagline | Path |
|---|---|---|---|
| `audio-viz` | Audio visualiser | Radial spectrum bars around a centre disc, a mirrored waveform and a beat counter. | [SKILL.md](../reel-skills-kit/packs/reel-skills-audio-viz/SKILL.md) |
| `aurora-glass` | Aurora & glass | Huge blurred colour fields with frosted cards that blur what is behind them. | [SKILL.md](../reel-skills-kit/packs/reel-skills-aurora-glass/SKILL.md) |
| `cyber-hud` | Cyber HUD | Neon wireframe subject, target-lock brackets, radar sweep, one large readout, a faint grid. | [SKILL.md](../reel-skills-kit/packs/reel-skills-cyber-hud/SKILL.md) |
| `glitch-cut` | Glitch cut | RGB channel split, horizontal slice displacement and block corruption on a hard cut. | [SKILL.md](../reel-skills-kit/packs/reel-skills-glitch-cut/SKILL.md) |
| `glow-particles` | Glow particles | Thousands of additive points that form the subject, with a spiral tail and bloom. | [SKILL.md](../reel-skills-kit/packs/reel-skills-glow-particles/SKILL.md) |
| `kinetic-quote` | Kinetic quote | A short quote set huge, one word in colour, a lower third with name and role. | [SKILL.md](../reel-skills-kit/packs/reel-skills-kinetic-quote/SKILL.md) |
| `liquid-motion` | Liquid motion | Iridescent blobs and a ribbon with glossy reflections and slow gradients. | [SKILL.md](../reel-skills-kit/packs/reel-skills-liquid-motion/SKILL.md) |
| `logo-reveal` | Logo reveal | Mark and wordmark come out of darkness with a light sweep, ring burst and hairline underline. | [SKILL.md](../reel-skills-kit/packs/reel-skills-logo-reveal/SKILL.md) |
| `ui-launch` | UI launch | A floating dashboard card with a rising chart, KPI chips and a primary button, soft gradient, cursor about to click. | [SKILL.md](../reel-skills-kit/packs/reel-skills-ui-launch/SKILL.md) |

### Pixel, dot & ASCII (4)

| Style ID | Title | Tagline | Path |
|---|---|---|---|
| `ascii-art` | ASCII art | The frame converted to characters by brightness, one glyph per cell, light on black. | [SKILL.md](../reel-skills-kit/packs/reel-skills-ascii-art/SKILL.md) |
| `code-live-split` | Code live split | The result renders on top while the code that makes it types out underneath, a small mascot in the corner. | [SKILL.md](../reel-skills-kit/packs/reel-skills-code-live-split/SKILL.md) |
| `dot-matrix-art` | Dot-matrix art | A painting drawn into a grid of round LED dots on black, brightness mapped to dot size. | [SKILL.md](../reel-skills-kit/packs/reel-skills-dot-matrix-art/SKILL.md) |
| `pixel-science-3d` | Pixel science 3D | A small 3D render snapped to a 16-colour palette, with one pixel gauge per step and a typed subtitle. | [SKILL.md](../reel-skills-kit/packs/reel-skills-pixel-science-3d/SKILL.md) |
