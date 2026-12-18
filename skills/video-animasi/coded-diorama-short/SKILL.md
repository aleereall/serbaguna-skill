---
name: coded-diorama-short
description: Make a ~105 s vertical (1080x1920, 30 fps) 3D-toon "build the perfect home for X" style Short with zero video/image generation - one small diorama set built from code primitives that starts empty and fills up, timed to a voiceover with word timestamps, flat toon colour + ink outline, a camera move on every sentence, pop-ins, thought-bubble pictograms, name tags and word-pop captions, rendered locally (three.js + headless Chrome/Edge + ffmpeg). Use when the user wants a coded/programmatic 3D explainer Short, a "rumah ideal untuk hewan" / setup-builder format, a diorama that fills up step by step, or wants to learn a reference Short's format and make an original one without AI video credits.
---

# Coded diorama Short (format: one set that fills up)

Method distilled from the free guide "Coded 3D Shorts with Claude" (raw/coded-3d-shorts-with-claude.pdf in the
user's Drive analysis), rewritten for Antigravity on Windows. Learn a format, never copy a creator's script, art,
characters, logo or voice.

## Format recipe (defaults; adjust if the user's reference measures differently)

| Item | Target |
|---|---|
| Length | 105-110 s, 330-400 words (~3.5 words/s), short sentences, brisk voice, almost no pauses |
| Shots | one shot per sentence (~2 s), split a sentence when two things happen; the camera never stops |
| Set | ONE small diorama (room corner + furniture + enclosure/workspace). Starts empty, every fix stays on screen |
| Loop | last frame = first frame (end on the empty set) |
| Sound | voice + short synthesized pops/whooshes/ticks; no music by default |

Beat sheet:
1. **Hook (0-14 s)** - the bare setup looks fine, then the subject does something visible that shows it is not; first fix + first name tag.
2. **Loops x4 (~12 s each)**, always 5 sentences: *when + visible problem* -> *why (one true fact)* -> *"so you add X"* (X pops in) -> *how X works (one mechanism)* -> *"that's the X"* (coloured name tag types on).
3. **False ending (50-60 %)** - "now it has everything", green ticks on every item, "except..." + one more loop.
4. **Twist (~75 %)** - something that looks like trouble but is normal; show the obvious reaction going wrong, rewind (tape glitch), then the right response.
5. **Rule (last 8 s)** - the twist as one sentence, "if your X ever does Y, do Z", a big puff, back to the empty set.

## Look rules

- Flat toon colour: 3 tones per colour by face direction; no realistic lighting; a soft dark blob is the only shadow.
- Ink outline as a post pass: a hidden pass writes surface normal + object id (+ depth); draw a dark line where they jump between neighbouring pixels. Render at 2x and downscale for smooth lines.
- Everything from boxes, cylinders, tubes, lathe profiles - no imported models. Glass = faint tint + two slanted white streaks. Time of day = colour wash over the frame (warm dusk, blue night).
- Motion: items pop in from scale 0 with overshoot behind a burst of white balls, exactly on the word that names them. The camera eases between two positions in every shot. Hits get 0.25 s of shake.
- Explain without sentences: arrows for invisible flows (air, heat), floating number labels with units, thought bubble with a pictogram for what the subject wants, ?/anger marks, green ticks, see-through walls.
- Text: captions 1-3 words, lowercase, white with dark outline, rounded bold font, just below centre, each word pops as spoken. Name tags in bright colour, lying on/next to the item, typed letter by letter. Both behind switches so a text-free version is one flag away.
- Lead subject should be a "line" creature (snake = tube on a centre line, fish = tube + fins, crab = shell + stick legs). Poses: on a path (nose follows a track), a fixed shape, or a blend of two. Furry quadrupeds need a rig - avoid as lead.

## Engine rules (non-negotiable)

1. **Picture = pure function of time.** `window.renderOut(t)` draws second `t` identically regardless of history: no clocks, no growing counters, no unseeded random. This enables stills at any time and parallel/resumable renders.
2. **No hand-typed seconds.** The voice step saves every word's start/end; `src/cues.js` turns words into named cues (`lid: W(2,'snap')`). Only cues.js may contain timing; changing the VO re-times the whole film.
3. **Self-check by contact sheet.** After every change render a still at the middle of every shot, tile them with the time stamped, and look (`read_file`). Most bugs are only visible there.

## Pipeline in Antigravity (Windows)

Project folder in the user's workspace, e.g. `<workspace>\shorts\<slug>`. Tools: Node 18+, ffmpeg, Chrome/Edge, Python 3 (`python -m pip install edge-tts pillow numpy`).

1. **Study a reference (optional)** - if the user gives `reference.mp4`: `ffmpeg -i reference.mp4 -vf "fps=2,scale=270:-1,drawtext=text='%{pts\:hms}':x=5:y=5:fontcolor=white:box=1,tile=6x5" sheet_%02d.jpg`, read every sheet with `read_file`, and report beats with times, words/s, average shot length, repeated devices, hex colours, caption style, ending. Format only.
2. **Script** -> `vo/script.json` (list of beats, each a list of sentences). Facts true and checkable (`search_web`), no medical promises, sentences < 16 words, each one showable in one shot. Show it to the user before voicing.
3. **Voice + cues** -> `vo/make_vo.py`: one edge-tts call per sentence (default `en-US-AndrewMultilingualNeural`; Indonesian: `id-ID-ArdiNeural` / `id-ID-GadisNeural`), keep word boundaries, trim silence, join with 0.17 s between sentences and 0.36 s between beats, cache per sentence, retry with pause on refusal. Output `audio/vo.wav` + `data/vo.js` (sentence + word times). Tune `--rate` (e.g. +30 %) until 105-110 s. Or use the user's own VO + `python <cartoon-kit>\tools\timing.py`.
4. **Renderer** -> `index.html` with one 1080x1920 canvas, three.js from a local copy (reuse `<SKILLS_ROOT>/cartoon-audio-short/kit/vendor/three.module.js`; the cartoon kit's `engine/main.js` already contains toon materials + a normal/depth ink pass you can adapt), `window.renderOut(t)`, 2D overlay canvas for captions/tags composited into the same frame. Add `tools/snap.mjs` (stills for a list of times, print page errors with stack) and a contact-sheet script.
5. **Set + subject** - build every prop at start, hidden until its cue. Show the user a still of the empty set and of the full set.
6. **Shot list** -> `src/timeline.js`: per shot camera start/end (position + look-at), subject action, effects. Last sentence returns to the first camera, big puff, empty set.
7. **Check loop (do not skip)** - stills at every shot middle -> sheet -> list problems (subject out of frame, intersections, flicker, cut/hidden labels, bad poses) -> fix -> repeat until one clean pass. Then fast actions every 0.15 s.
8. **Sound + render** - `make-audio.js` (or Python) synthesizes pop/tick/whoosh/thump/hiss/pour on cues and mixes with VO to `audio/mix.wav` (~ -14 LUFS). `render.js`: playwright-core or puppeteer-core with the local Chrome/Edge, call `renderOut` per frame, pipe JPEG/PNG frames to ffmpeg in 2 s chunks (resumable), concat, add audio. Run with `run_command` in the background + NotificationTimeoutSeconds. Final QA with `reel-skills-qa-gate` checks; deliver as a `file:///` link.

## Known traps -> fixes

| Symptom | Cause | Fix |
|---|---|---|
| Striped flicker on floors | coplanar surfaces | lift decals 2-3 mm; raise camera near plane |
| Subject passes through a prop | path written before the prop existed | after adding a prop, re-check every later path |
| Subject out of frame | vertical frame is only ~23 deg wide | aim at the subject; keep two subjects within ~15 deg |
| Name tag cut/hidden | at frame edge or behind a prop | put tags on the camera side; verify on the sheet |
| Nothing renders | constant read before its file ran | snap tool prints page errors with stack |
| Blocky close-up of a tube creature | sharp bend over few rings | shoot close-ups side-on on a straight part |
| VO too long | default TTS rate | raise rate until 105-110 s |
| Free TTS drops connections | rate limiting | per-sentence calls, cache, retry with pause |
| Item arrival invisible | it appears inside/behind something | stage the arrival visibly (slide in, top view) |

## One-message starter (fill the orange parts)

"Make a 105-110 s vertical Short (1080x1920, 30 fps) about: **<the perfect home for a hermit crab>**. No video or image generation; every frame drawn by code (three.js page, `window.renderOut(t)` pure function of time, headless Chrome/Edge + ffmpeg). Format: one set that starts empty and fills up; hook, loops of [problem behaviour, one fact why, 'so you add X', how X works, 'that's the X'], false ending, twist, one-line rule, loop back to the empty set. Look: flat toon, ink outline from a normal+id pass, primitives only, camera always moving, cut every sentence, pop-ins behind white puffs, pictogram thought bubbles, number labels, lowercase 1-3 word captions popping per word. After each stage render stills + a contact sheet and fix before moving on. Finish with code-synthesized SFX and a full render."
