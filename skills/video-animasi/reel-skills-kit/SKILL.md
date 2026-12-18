---
name: reel-skills-kit
description: >-
  Runtime, local Node/Chrome/FFmpeg renderer, QA validator, starter template,
  and direct lookup for all 67 reel-skills vertical (9:16) video animation packs.
  Use when rendering a reel-skills video, copying the starter template, reading
  a specific style pack's code (story.js / SKILL.md), or running render-video.mjs
  and qa-video.mjs.
---

# Reel Skills Kit & Renderer

This folder contains the complete zero-dependency runtime, renderer, QA checker,
and starter template from [satyaxbt/reel-skills](https://github.com/satyaxbt/reel-skills).
All 67 style packs live alongside this skill at `packs/reel-skills-<style-id>/`.

## When to use

- You already know which of the 67 styles you want (e.g. `zine-lyric-collage`, `cut-paper`, `ps1-lowpoly`, `blueprint`, `chalkboard`, `line-graph`, `math-manim`, `claymation`, `vox-editorial`). If you haven't chosen a style yet, activate `reel-skills-choose-style` first.
- You want to scaffold a new vertical 9:16 video project from `template/` and render stills or MP4 locally via Node.js + Chrome/Edge + FFmpeg.

## Workflow

1. Read `reel-skills-house-rules` first.
2. Read the chosen style pack's `packs/reel-skills-<style-id>/SKILL.md`, `story.js`, and inspect `storyboard.jpg` / `preview.png`.
3. Copy `kit/`, `scripts/`, and `template/` from this folder into the user's project directory (do not edit files directly inside the plugin folder).
4. Edit `brief.js` (script & timing) and `story.js` (scene drawing functions using deterministic clock `k.t`, `k.u`, `k.p`).
5. Render scene stills first and inspect them before rendering full video:
   ```powershell
   node scripts/render-video.mjs template/index.html --stills 2.6,7.5,12 --stills-dir out/stills
   ```
6. Render final 1080x1920 vertical MP4:
   ```powershell
   node scripts/render-video.mjs template/index.html --out out/my-video.mp4 --size 1080x1920 --query scale=1.5
   ```
7. Run the QA gate (`reel-skills-qa-gate`):
   ```powershell
   node scripts/qa-video.mjs out/my-video.mp4 --sheet out/sheet.jpg
   ```

## Key files in this folder

- [template/README.md](./template/README.md) — Starter project walkthrough
- [docs/reference.md](./docs/reference.md) — Full `RS.define` API, drawing helpers, CLI flags
- [docs/make-a-video.md](./docs/make-a-video.md) — Step-by-step video authoring guide
- [docs/RIGGING.md](./docs/RIGGING.md) — Multi-part character rigging guide
- `kit/` — Shared Canvas 2D/3D runtime (`story-kit.js`, `story-3d.js`, `pixel-font.js`, `word-captions.js`, `vendor/three.min.js`)
- `scripts/render-video.mjs` — Headless Chrome/Edge + FFmpeg deterministic renderer
- `scripts/qa-video.mjs` — Automated format, loudness, black-frame, and frozen-frame checker
