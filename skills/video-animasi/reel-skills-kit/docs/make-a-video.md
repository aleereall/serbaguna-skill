# Make a video

The same steps for every style, by hand or with an agent.

```
idea -> script -> voice and word times -> storyboard -> one still per scene -> render -> QA gate
```

## 1. Idea

One sentence: who is this for, and what should they know or feel afterwards?

## 2. Script

- One idea per scene, one sentence per idea. Six sentences make about 24 to 40 seconds.
- Open with a question, a claim or a number. The first second decides.
- Every number gets a source and a date in your notes.

## 3. Voice and word times

Record or generate the voice first, cut silences longer than 0.4 s, then get the start and end of every word (many text-to-speech services return them; speech-to-text with word times works too). The picture is built on these times. Without a voice, the kit spreads the words over the first 2.5 seconds of each scene.

## 4. Storyboard

This step separates a video from a slideshow. Copy the method of the pack you picked, not its subject:

1. Read the **idea** line in the pack's `README.md`. Each style has something only it can do: chalk can be wiped, a bar race can be overtaken, a blueprint has dimension lines. Find what yours can do for your topic.
2. For each scene write **shot** (what is where, how big), **action** (the one thing that changes while the line is read) and **camera**.
3. Check that the first frame already looks finished. It is the cover.

## 5. Build

Copy `template/` next to `kit/` and `scripts/` (inside this repo, or inside the installed `reel-skills-kit/`):

```
my-video/
  index.html    loads the kit, nothing to change
  brief.js      your lines, timing, facts
  story.js      one drawing function per scene
```

Take palette, textures, drawing functions, caption style, transition and sound from the pack's `story.js`. All options are in the [reference](reference.md).

Two rules make every render repeatable: draw only from the clock you are given (`k.u`, `k.p`, `k.t`), and use `RS.hash` or `RS.rng` instead of `Math.random()`.

## 6. Look at stills

```bash
node scripts/render-video.mjs my-video/index.html --stills 1,5,9,13 --stills-dir out/stills
```

Open every still at full size, next to the pack's `storyboard.jpg`. Text clipped? Caption over the subject? Nothing to look at? Fix it now. Rendering first and looking later wastes the most time.

## 7. Render

```bash
# 1080 x 1920, drawn at that size, with sound
node scripts/render-video.mjs my-video/index.html --out out/my-video.mp4 --size 1080x1920 --query scale=1.5 --gpu
```

`--audio mix.wav` uses your own mix of voice and music instead of the built-in sound.

## 8. QA gate

```bash
node scripts/qa-video.mjs out/my-video.mp4 --sheet out/sheet.jpg
```

Then the list for human eyes in [core/qa-gate](../core/qa-gate/SKILL.md). Fix, render, run it again.

## Other tools

The kit is one way to do it. The packs also work as a brief for HyperFrames, Remotion, Blender, Manim or a game engine; each pack lists alternatives that suit it, and [tooling.md](tooling.md) has links by job. Keep the rules, the palette and the storyboard method.
