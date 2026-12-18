---
name: blockframe-roblox-story
description: >-
  End-to-end AI-directed Roblox storytelling and 3D Blender movie pipeline based on
  BlockFrame Academy (11 lessons). Covers viral 3-ingredient hooks, Strange-Rule +
  Problem + Personal-Stakes idea generation, 4-beat retention scripts (~2 min),
  voiceover design (ElevenLabs or user MP3), 8-field animation production specs,
  consistent reusable 3D blocky Roblox characters, 5-layer atmospheric worlds,
  cinematic camera & expression direction, preview-still approval gates, GPU-aware
  Blender 5.3 EEVEE/CUDA PNG-sequence rendering, yellow-outlined word captions, and
  TikTok/YouTube Shorts/Instagram Reels publishing kits. Use when the user mentions
  "BlockFrame", "Blox Frame", "cerita Roblox AI", "Roblox storytelling", "film pendek
  Roblox di Blender", "buat cerita Roblox aturan aneh", or wants an AI-directed 9:16
  blocky Roblox story video from idea to upload. For manual studio-imported R15 game
  rigs or advanced hand-animated shots, combine with `roblox-blender-video`; for
  in-game `.rbxanim` AnimationTracks, use `roblox-blender-animation`.
---

# BlockFrame Academy — AI Roblox Storytelling Pipeline

You direct the story; Blender + Python builds, lights, animates, and renders the 3D blocky world locally in **9:16 vertical (1080×1920, 30 fps)** (or 16:9 on request) — with **zero manual Roblox Studio recording**.

> **Complementary installed skills:**
> - Need deep manual Blender rig/UV/Moon Animator/OBS workflows? Pair with `roblox-blender-video`.
> - Need in-game Roblox Studio `AnimationTrack` exports? Switch to `roblox-blender-animation`.
> - Want the fast chant-break "In this town" or Indonesian kampung family Blender style? Consider `kreatorlab-blender`.

## Progressive Reference Map (read only what the current step needs)

Base directory: `<SKILL_DIR>/`

| Stage | Read This Reference | Script / Deliverable |
|---|---|---|
| Preflight & Setup | `references/03-prompts-toolkit-pipeline.md` | `scripts/bloxframe_preflight.py` |
| Steps 1–2: Idea, Hook & Script | `references/01-story-hook-ideas.md` | `01_story_script.md` |
| Step 3: Voiceover MP3 | `references/03-prompts-toolkit-pipeline.md` | `audio/narration.mp3` |
| Step 4: Characters, Worlds & Master Spec | `references/02-characters-worlds-cinema.md`, `references/03-prompts-toolkit-pipeline.md` | `02_production_spec.md`, `cast.json` |
| Step 5: Preview Stills Gate (**MANDATORY**) | `references/02-characters-worlds-cinema.md` | `scripts/bloxframe_rig_kit.py` → `out/previews/*.png` |
| Steps 6–7: Full Animation, Render & QC | `references/04-blender5-render-packaging.md` | `scene_build.py`, `scripts/bloxframe_assemble.py` |
| Step 8: Thumbnail & 3-Platform Publishing | `references/04-blender5-render-packaging.md`, `references/05-creator-checklist.md` | `03_publish_kit.md`, `out/final_9x16.mp4` |

---

## The 8-Step Production Workflow (Never Skip Gates)

Create every project in its own subfolder inside the active workspace or `./projects/<story-slug>/` (never inside the plugin directory).

### Step 0 — Preflight Machine & Hardware Check (Once per Project)
Run `scripts/bloxframe_preflight.py` via Blender headless to confirm:
- Blender path (`C:\Program Files\Blender Foundation\Blender 5.3\blender.exe` or newer)
- Render engine (`BLENDER_EEVEE` default for fast stylized Roblox look; `CYCLES` + `CUDA` when photoreal reflections/GI are needed — check OptiX driver compatibility before enabling OptiX)
- `ffmpeg` and `ffprobe` availability

```powershell
$blender = "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"
& $blender -b --factory-startup -P "<SKILL_DIR>/scripts/bloxframe_preflight.py"
```

### Step 1 — Idea Generation (Strange Rule + Problem + Personal Stakes)
Read `references/01-story-hook-ideas.md`.
- Do **not** start with a generic character or plot ("Today I explored my city").
- Start with **1) A Strange World Rule** (or **Normal Thing + One Unexpected Change**), add **2) A Concrete Problem / Deadline**, and **3) Make It Personal** (force a hard decision for the narrator).
- If the user has no topic yet, pitch **3 original concepts** (each with Hook, Strange Rule, Escalation, Twist) from distinct genres (Mystery, Sci-Fi/Dystopia, Thriller, Comedy/Absurd, Adventure) and let them choose or remix.

### Step 2 — Retention Script (~2 Minutes / 260–340 Words, 2nd or 1st Person)
Read `references/01-story-hook-ideas.md`.
Build every script on the **4-Beat Retention Formula**:
1. **Viral Hook (0–5 s):** Must contain all 3 ingredients — **Curiosity** (unusual anomaly), **Stakes** (deadline/danger/loss), and **Clarity** (who, where, problem understood in one breath).
2. **Escalating Tension:** Never reveal everything at once; start manageable and make every new clue/detail worse.
3. **Foreshadowed Twist:** Rethinks earlier events, **never random** — plant at least 1–2 small clues early so the reveal clicks logically.
4. **Right Ending:**
   - *Standalone video:* Deliver a complete, rewarding payoff that answers the central mystery.
   - *Multi-part series:* End on an earned cliffhanger (a major discovery or impossible moral choice — never a random mid-sentence cutoff).
- **Scene Purpose Audit:** Every beat must reveal new info, raise danger, or push toward the ending. Cut filler.
- **Draft & Rewrite Gate:** Treat Draft 1 as raw material. Polish predictable lines, tighten pacing, and present `01_story_script.md` for user approval before voice generation.

### Step 3 — Narration Voiceover MP3 (Timing Anchor)
Read `references/03-prompts-toolkit-pipeline.md`.
- Match voice tone to genre:
  - *Mystery / Thriller:* Calm, measured, subtle tension, crisp pauses before reveals.
  - *Comedy / Absurd:* Expressive, punchy cadence, quick beats.
  - *Drama / Adventure:* Warm cinematic narrator, dynamic emphasis.
- **Voice options (ask user first):**
  1. User provides their own recorded or ElevenLabs `.mp3` → save to `audio/narration.mp3`.
  2. Generate via ElevenLabs API (using `$env:ELEVENLABS_API_KEY` — **never** ask user to paste key in chat; state character count & estimated credit cost and get explicit approval first).
  3. Silent/timed pilot first (estimated duration from word count at ~150 WPM) if testing visuals before spending TTS credits.
- Always probe exact duration (`ffprobe`) and map every major sentence to a timestamped visual beat (`beat_sheet.json`) so **every sentence has a matching visual moment**.

### Step 4 — Character Lock, 5-Layer World Brief & 8-Field Production Spec
Read `references/02-characters-worlds-cinema.md` and `references/03-prompts-toolkit-pipeline.md`.
Before writing a single scene frame, lock:
1. **Character Identity Sheet (`cast.json`):** Exact hairstyle, hair color, skin tone, top/jacket, pants, shoes, body proportions, signature small detail (e.g., white sleeve stripe, backpack, badge), and default expression — built ONCE as a reusable Blender 3D rig via `bloxframe_rig_kit.py` and reused in every shot.
2. **5-Layer World Brief:** For every location specify: **Architecture**, **Color Palette**, **Lighting**, **Weather**, and **Atmosphere/Mood** (never generic "dark city" — specify wet streets, flickering blue lamps, tall fogged towers, puddles).
3. **Cinematic Camera & Expression Plan:**
   - *New major location* → Wide establishing or slow aerial drift to sell scale.
   - *Emotional dialogue / reveal* → Close-up with matching facial expression (`neutral`, `happy`, `sad`, `scared`, `shocked`, `angry`, `suspicious`) — never smiling during bad news!
   - *Tension peak* → Slow push-in zoom toward face or clue prop.
   - *Chase / action* → Smooth tracking follow that keeps key action readable (no chaotic unreadable shake).
   - *Serious confession / dread* → Hold camera still for gravity.
4. Save the complete **8-Field Production Prompt (`02_production_spec.md`)** + style recipe so successful visual looks can be reused across future episodes.

### Step 5 — Mandatory Preview Stills Gate (DO NOT SKIP)
- Build the reusable characters and primary environments in Blender 5.3 using `scripts/bloxframe_rig_kit.py` and render **3–6 preview stills** (`540×960` fast EEVEE stills: character front/3-4 turnaround + each hero location + 1 close-up expression test).
- **Self-inspect EVERY preview image with `read_file`** against:
  - Character lock match (hair, outfit colors, proportions, face clarity)?
  - World matches mood (detail density, lighting contrast, zero empty gray void)?
  - 9:16 vertical framing safe area (top/bottom clear for TikTok/Shorts UI & center/lower-third captions)?
- Present the preview sheet (with `file:///C:/...` link) to the user and **wait for explicit approval** (or iterate surgically on requested fixes) before full animation rendering.

### Step 6 — Build Full Scene Animation & Render (PNG Sequence)
Read `references/04-blender5-render-packaging.md`.
- Assemble the full Blender script (`build_movie.py`) driving reusable character rigs, props, lighting cues, and shot cameras timed directly to `beat_sheet.json` at **30 fps, 1080×1920** (vertical 9:16).
- **Render settings:**
  - Default engine: **`BLENDER_EEVEE`** (32–48 samples, volumetric fog where appropriate, bloom/glare compositor node for neon/emissive props like glowing pills, windows, alarms, aurora).
  - High-realism option: **`CYCLES`** with GPU **`CUDA`**, adaptive sampling, `max_bounces=4`, OpenImageDenoise ON.
  - **Always output to PNG sequence** (`out/frames/frame_0001.png`...) so progress can be tracked (`rendered / total` + ETA) and interrupted renders resume cleanly.
- Run long Blender renders in the background via `run_command` (small `WaitMsBeforeAsync` + `NotificationTimeoutSeconds`) and never cancel/restart unnecessarily while frames are advancing.

### Step 7 — Assemble MP4, Add Captions & Mandatory Watch-First QC
- Run `scripts/bloxframe_assemble.py` to combine PNG sequence + `audio/narration.mp3` (+ optional ducked BGM/SFX normalized around `-14 LUFS`) + optional **BlockFrame-style center/lower-third bold yellow captions with thick black outline** (`ASS` burn-in) into `out/<slug>_9x16.mp4` (`h264`, `yuv420p`, `30fps`, `CRF 18`).
- Generate a full QA contact sheet (`out/qa_sheet.jpg`) and inspect it with `read_file` to verify:
  - Smooth scene transitions, zero black/missing/frozen frames
  - Character consistency from first frame to last frame
  - Expression matches narration mood, lighting has no glitches
- **Surgical Fix Rule:** If scene #6 has stiff movement, bad lighting, or clipped framing, fix **only scene #6** and re-render only its frame range (`--start <f1> --end <f2>`), then re-mux with FFmpeg! Never rebuild the entire movie.

### Step 8 — Thumbnail & 3-Platform Publishing Package
Read `references/04-blender5-render-packaging.md` and `references/05-creator-checklist.md`.
Deliver `03_publish_kit.md` alongside the final MP4 containing:
1. **Thumbnail Options:** Top 3 dramatic hero frames extracted at full 1080×1920 from the movie (plus optional custom 9:16 thumbnail prompt with bold top-bar headline, clear single focal subject, uncluttered background).
2. **TikTok Package:** Hook-derived short mystery caption (no spoiler!) + 2–3 relevant hashtags (`#roblox #robloxstories #<storytag>`) + pinned binary-choice comment question.
3. **YouTube Shorts Package:** Curiosity title + 1–2 hashtags (`#roblox #shorts`) + ~15 relevant search tags + Category **Gaming** (Game: **Roblox**) + honest **Made for Kids** audience guidance.
4. **Instagram Reels Package:** Slightly varied opening caption line + 2–3 relevant hashtags + Poll Sticker binary choice prompt tied to the ending's dilemma.
5. **Channel Consistency Check:** Reminder for unified username/avatar across all 3 platforms + organic 1–2 day account warm-up for brand-new accounts.
