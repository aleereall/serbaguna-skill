# BlockFrame 8-Step Creator Checklist & Source Audit

Reconstructed printable checklist covering every stage from **Idea → Published 3-Platform Release**, plus transparent audit notes on the source archive.

---

## 8-Step Production & QC Checklist (Use on Every Video)

### Step 1 — Workspace & Preflight
- [ ] Project folder created inside active workspace or `scratch/<story-slug>/` (never inside plugin directory)
- [ ] `scripts/bloxframe_preflight.py` passed (Blender 5.3+, `BLENDER_EEVEE` / Cycles `CUDA` verified, `ffmpeg` + `ffprobe` OK)

### Step 2 — Story Idea & Hook
- [ ] Built on **Strange Rule + Problem + Personal Stakes** (or `Normal + 1 Change`)
- [ ] Opening line passes all 3 hook checks: **Curiosity**, **Stakes**, and **Clarity** (understood in ≤ 5 s)

### Step 3 — Script (~2 Min / 260–340 Words)
- [ ] Follows **4-Beat Retention Formula**: Hook → Escalating Tension → Foreshadowed Twist → Right Ending
- [ ] At least 1–2 subtle clues planted early so the twist feels earned, not random
- [ ] Scene Purpose Audit passed (every beat adds info, raises danger, or moves to ending)
- [ ] Draft 1 revised & polished (no robotic filler); approved by creator

### Step 4 — Voiceover MP3 (Timing Anchor)
- [ ] Narrator tone matches genre (calm tension for mystery, expressive for comedy, warm dramatic for adventure)
- [ ] Full MP3 listened to / checked (clean pacing, no mispronounced words, clean pauses)
- [ ] Exact duration probed via `ffprobe` and mapped to `beat_sheet.json` (every major sentence has a matching visual beat)

### Step 5 — Character Lock, World Brief & Production Spec
- [ ] Every character locked on 6 traits (hair, clothing, hex colors, proportions, default face, signature small detail)
- [ ] Every location defined with 5 layers (Architecture, Colors, Lighting, Weather, Atmosphere)
- [ ] Complete 8-Field Production Spec saved (`02_production_spec.md`) for reproducibility

### Step 6 — Mandatory Preview Stills Gate
- [ ] Fast `540×960` preview stills rendered for character turnaround + key environments + close-up expression
- [ ] Agent visually inspected every preview via `read_file`
- [ ] Creator explicitly approved previews before full animation render

### Step 7 — Full Animation, PNG Render & Watch-First QC
- [ ] Same reusable 3D character rig used across every scene (zero appearance drift)
- [ ] Expressions match dialogue emotion (no smiling during sad/scary moments)
- [ ] New big locations get establishing wide/aerial moments; emotional beats get close-ups (`Clip Start = 0.03`)
- [ ] Rendered to PNG sequence (`out/frames/frame_####.png`) using GPU (`BLENDER_EEVEE` or Cycles `CUDA`)
- [ ] Assembled with `scripts/bloxframe_assemble.py` (`1080×1920`, `30 fps`, H.264 `yuv420p`, `-14 LUFS` audio, optional yellow/black-outline captions)
- [ ] Full QA contact sheet & video watched start-to-finish (zero black/frozen/missing frames; any single broken scene fixed surgically by frame range)

### Step 8 — Packaging & 3-Platform Publishing
- [ ] Consistent username & profile picture across TikTok, YouTube Shorts, and Instagram Reels
- [ ] Eye-catching 9:16 thumbnail/cover chosen (clear focal subject, uncluttered, readable at small size)
- [ ] Platform-tailored packaging ready (`03_publish_kit.md`):
  - [ ] **TikTok:** Hook-based spoiler-free caption + 2–3 hashtags + pinned binary-choice comment
  - [ ] **YouTube Shorts:** Curiosity title + 1–2 hashtags + ~15 tags + Category `Gaming` (Game: `Roblox`) + honest audience setting
  - [ ] **Instagram Reels:** Varied opening caption + 2–3 hashtags + Poll Sticker dilemma
- [ ] Successful visual style saved as reusable preset for the next episode!

---

## Source Archive Transparency Note

- **Analyzed directly from source Drive archive (`bloxframe`):**
  - All 11 full 1080p lesson videos (~53m 16s audio + slide visuals): Lessons 1–11 (`The Hook`, `Story Ideas`, `Keep Them Watching`, `AI Creator Toolkit`, `Consistent Characters`, `Beautiful Worlds`, `Cinematic`, `AI Prompts`, `Rendering`, `Publishing`, `Finished Roblox Movie`).
  - All 7 vertical 9:16 example render loops (`Unlucky City`, `Gold/Black Pill`, `Backroom City`, `Rich Town`, `Zombie Bunker`, `Xmas Town`, `Hero Montage`).
  - Course curriculum & marketing metadata (`home.html`, `course.html`, `course-945.json`).
- **Not present in source Drive archive (`RESULT.md`):**
  - The 5 companion Creator Pack PDFs and WebVTT subtitles.
  - All starter prompt libraries, 8 hook formulas, 30 story ideas, 6 character/world blueprints, 8-step checklist, and all 3 executable Blender 5.3 / FFmpeg scripts in this plugin are **original engineering reconstructions** built to make the curriculum immediately executable locally in Antigravity.
