# AI Toolkit, Master Prompts & Iteration Loop — Lessons 4, 8 & 11

Distilled from **BlockFrame Academy Lessons 4, 8 & 11** (`AI Creator Toolkit`, `AI Prompts`, `From Zero to Finished Roblox Movie`), adapted cleanly for **Antigravity + Blender 5.3 + FFmpeg** (+ optional ElevenLabs).

---

## 1. Original 3-Tool Stack vs Unified Antigravity Stack

| Original Course Role | Original Tool | Antigravity Local Equivalent |
|---|---|---|
| Idea brainstorming, 2-min script, voice description, 8-field animation production prompt, publishing copy | ChatGPT | **Antigravity (this agent)** — writes & saves clean Markdown/JSON specs directly in the project folder |
| Voiceover MP3 (timing anchor for animation) | ElevenLabs (or alternative TTS) | User's own `.mp3` recording, OR ElevenLabs API via `$env:ELEVENLABS_API_KEY` (explicit cost approval first!), OR silent timed pilot |
| Local 3D scene building, character reuse, preview stills, animation & rendering | Claude Desktop → Code → Local + Blender | **Antigravity + Blender 5.3 (`blender.exe -b -P ...`) + `scripts/bloxframe_rig_kit.py`** |

> **Why this works cleanly:** You don't need to hand-code complex prompts from scratch. Describe your vision in plain Indonesian or English; the agent converts it into a structured 8-field Production Spec, renders preview stills first, waits for approval, builds the full Blender 3D animation synced to your MP3 narration, and supports surgical scene-by-scene fixes.

---

## 2. Prompt Library (Original Reconstructed Starter Prompts)

### Prompt A — Story Idea Brainstormer
> Generate 10 original Roblox storytelling concepts for 9:16 vertical videos.
> Each concept MUST follow the 3-step formula:
> 1. **Strange Rule** (one unexpected twist on a normal place or everyday routine)
> 2. **Immediate Problem / Countdown** (raises urgency within 5 seconds)
> 3. **Personal Dilemma + Foreshadowed Twist**
> Keep every premise crystal-clear in 2 sentences. Mix genres: Mystery, Sci-Fi, Thriller, Adventure, and Absurd Comedy.

### Prompt B — 2-Minute Voiceover Script Writer (~280–330 Words)
> Turn this concept into a complete Roblox narration script (~2 minutes spoken, ~280–330 words):
> - **Concept / Strange Rule:** `[insert]`
> - **POV:** `[2nd person "you/your" OR 1st person "I/my" / Indonesian "aku/gue"]`
> - **Setting:** `[insert]`
> - **Main Character:** `[name, age, core trait]`
> - **Ending Type:** `[Standalone satisfying payoff OR Series earned cliffhanger]`
>
> Requirements:
> 1. Opening 2 sentences must hit **Curiosity + Stakes + Clarity** immediately.
> 2. Escalate tension step by step (never dump the whole mystery at once).
> 3. Plant 1–2 subtle clues early that pay off in a logical, surprising **Twist** around 65–75% mark.
> 4. Every paragraph must represent a distinct visual beat (no filler or generic summary).
> 5. Write naturally for spoken voiceover — short punchy sentences, clear pause beats.

### Prompt C — Voice Design Brief (Lesson 4 Trick for ElevenLabs)
When choosing or designing a custom narrator voice in ElevenLabs:
> Describe the ideal narrator voice for this story (`[genre & mood]`):
> - **Age & Gender:** e.g., early-20s male / mid-20s female
> - **Tone & Texture:** e.g., calm, slightly hushed, crisp enunciation, subtle underlying dread (for Mystery) OR warm, bright, punchy comedic timing (for Comedy)
> - **Accent & Pacing:** e.g., neutral conversational American English / natural Jakarta Indonesian, ~150 WPM, clean 0.4s dramatic beats before twists
> - **Delivery Rule:** No robotic monotone; vary pitch subtly on key reveal words.

### Prompt D — 8-Field Master Animation Production Prompt (Lessons 4, 8 & 11)
Always generate and save this as `02_production_spec.md` before building Blender scenes:

```markdown
# ANIMATION PRODUCTION SPEC — <TITLE>

## 1. FORMAT & AUDIO ANCHOR
- Aspect Ratio: 9:16 vertical (1080x1920), 30 fps
- Audio File: audio/narration.mp3 (exact duration: <XX.X>s -> <N> total frames)
- Rule: Every major spoken sentence maps to a dedicated visual beat/shot.

## 2. STORYLINE & BEAT SHEET
| Scene | Time (s) | Frames | Spoken Line(s) | On-Screen Action | Purpose |
|---|---|---|---|---|---|
| S01 | 0.0–4.5 | 1–135 | "..." | ... | Hook |

## 3. CHARACTERS (REUSABLE 3D RIGS — LOCKED ACROSS ALL SCENES)
- **Hero (`kai_hero`):** Teen blocky Roblox character, messy brown hair, royal blue jacket over white tee, dark slate pants, white-sole sneakers, vertical white placket detail. Built once and reused in every shot with consistent proportions.
- **Supporting Cast:** ...

## 4. LOCATIONS & 5-LAYER ENVIRONMENT BRIEFS
- **Location 1:**
  - Architecture: ...
  - Color Palette: ...
  - Lighting: ...
  - Weather: ...
  - Atmosphere: ...

## 5. BACKGROUNDS & FOREGROUND DEPTH
- Distant skyline / sky dome / fog wall + mid-ground set + foreground framing props (never an empty void).

## 6. ANIMATION & ACTING DETAILS
- Natural pivot-based limb walks/runs, subtle idle breathing/head turns, props held cleanly, and facial expression switches synced to emotional beats (`neutral`, `scared`, `shocked`, `sad`, `suspicious`, `happy`).

## 7. CAMERA ANGLES & MOVEMENTS
- Establishing new location: Wide / slow aerial drift.
- Emotional lines / reveals: Close-up (`55mm`, `clip_start=0.03`).
- Tension peak: Slow smooth push-in zoom.
- Action / chase: Smooth tracking follow (readable, non-chaotic).
- Serious dread: Locked static camera.

## 8. VISUAL STYLE, LIGHTING & TRANSITIONS
- Stylized Roblox blocky 3D rendered in Blender 5.3 (`BLENDER_EEVEE`, bloom/glare on emissive accents, crisp shadows).
- Clean hard cuts on narrative beats; fade-to-black only for time jumps or major twist reveals.
- Captions: Bold yellow (`#FFE838`) centered/lower-center word-pop with thick black outline (`3–4px`).
```

---

## 3. Preview-First Gate & Surgical Fix Protocol (Lessons 4, 5, 6, 8, 9)

### Gate 1 — Mandatory Preview Stills (Before Full Render)
1. Render **Character Turnaround Still** (front + 3/4 view) and **Hero Environment Stills** at `540×960` fast EEVEE.
2. Inspect via `read_file` and verify every locked detail.
3. Show the stills to the user and obtain explicit approval before generating the full movie timeline.

### Gate 2 — Surgical Fix-Iteration Prompting (Never Restart From Zero)
When a preview still or rendered scene looks off, write a targeted surgical fix instruction covering **only the affected scene(s)**:

```markdown
FIX INSTRUCTIONS — SCENE <N> ONLY (Frames <start>–<end>)
- Problem observed: <e.g., character movement looks stiff; lighting too bright; camera too far for reveal>
- Exact change:
  1. Lighting: Lower ambient fill by 40%, strengthen cool blue rim lamp, increase fog density.
  2. Camera: Move closer to 55mm close-up framed on chest-to-head; add slow 1.5s push-in.
  3. Acting: Switch expression from `neutral` to `shocked` at frame <F>; add subtle recoil lean.
- Preserve: Keep exact locked character model, outfit colors, and all other scenes unchanged.
- Action: Re-render ONLY frames <start>–<end> and re-mux final MP4.
```

### Style-Save Trick (Lesson 8)
Whenever a project achieves a visual look the user loves (lighting ratios, world shader, camera lenses, color palette, caption styling), save it as `style_preset_<name>.json` in their workspace so Episode 2, 3, and beyond keep an instantly recognizable channel look.
