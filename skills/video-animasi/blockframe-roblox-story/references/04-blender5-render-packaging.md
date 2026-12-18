# Blender 5.3 Rendering, Captions & 3-Platform Publishing — Lessons 9–10

Distilled from **BlockFrame Academy Lessons 9–10** (`Rendering`, `Thumbnails & Publishing`), combined with **verified Blender 5.3 settings on Windows** and exact visual specs from the example videos.

---

## 1. How Blender Rendering Works & Hardware Optimization (Lesson 9)

3D scenes (meshes, rigs, lights, cameras) must be rasterized/raytraced into individual **frames** (PNG images) and then muxed with audio into MP4. A 2-minute video at **30 fps** = **3,600 frames**.

### Verified Blender 5.3 Engine & GPU Rules (Windows)
1. **Engine Name in Blender 5.x:** Always use **`BLENDER_EEVEE`** (Blender 5.0+ removed the temporary `BLENDER_EEVEE_NEXT` name).
2. **Default Choice — `BLENDER_EEVEE` (Recommended for 95% of Roblox Stories):**
   - Renders crisp stylized Roblox blocky worlds with soft shadows, reflections, volumetric fog, and emissive bloom in **~0.3–1.5 seconds per frame** on a midrange RTX GPU (e.g., RTX 3050 Laptop GPU) — turning a 2-minute 9:16 movie from multi-hour Cycles waits into a ~20–45 minute local render.
   - Recommended EEVEE settings:
     - Resolution: `1080×1920` (100% final; `540×960` at 50% for preview/animatic)
     - FPS: `30`
     - Samples (`taa_render_samples`): `16` for preview stills, `32–48` for final production
     - Raytracing / shadows: enabled cleanly without over-cranking trace steps
     - Compositor: subtle Glare (`FOG_GLOW`) node so neon signs, pills, windows, alarms, and aurora pop like the BlockFrame examples!
3. **High-Realism Option — `CYCLES` GPU (`CUDA` vs `OPTIX`):**
   - Always check GPU backend with `scripts/bloxframe_preflight.py`.
   - On NVIDIA RTX cards whose installed driver triggers an `OptiX initialization failed` warning, force **`CUDA`** (verified working on RTX 3050 Laptop GPU) rather than falling back to slow CPU!
   - Optimization levers (Lesson 9):
     - Enable **Denoising** (`use_denoising = True`, `OpenImageDenoise`)
     - Enable **Adaptive Sampling** (`use_adaptive_sampling = True`, threshold `0.02–0.05`)
     - Cap **Render Samples** (`64–128` with denoiser instead of `512+`)
     - Cap **Light Bounces** (`max_bounces = 4`, `diffuse_bounces = 2`, `glossy_bounces = 2`)
4. **Local vs Cloud Rendering Decision:**
   - **Local GPU:** Free, zero upload overhead, ideal for EEVEE and short/medium Cycles scenes.
   - **Cloud Render Farm (external paid service):** Only worth considering for massive multi-character Cycles movies exceeding local VRAM/time budget; requires user's own account & explicit budget approval (Antigravity never accesses paid render farms automatically).

### PNG Sequence & Progress Tracking Rule (Lesson 9)
- **Never render straight to MP4 from Blender.** Always output PNG sequences (`out/frames/frame_0001.png` ...).
- Benefits:
  1. Crash-proof: resume cleanly from the last existing PNG (`use_overwrite = False`).
  2. Check progress accurately without cancelling (`rendered_count / total_frames` + average seconds/frame = ETA).
  3. **Fix Only What's Broken:** Re-render just Scene 6 (`--start 720 --end 870`), then re-assemble MP4 in seconds with FFmpeg!

### Mandatory Watch-First QC Checklist (Before Any Upload)
Inspect the rendered MP4 & generated QA contact sheet (`out/qa_sheet.jpg`):
- [ ] Character moves naturally (no clipping through floors/walls/furniture)?
- [ ] Audio narration matches on-screen visual beats accurately?
- [ ] Zero missing frames, black flashes, or frozen animations?
- [ ] Lighting & expressions match every scene's emotion?
- [ ] Same character appearance from Frame 1 to Final Frame?

---

## 2. BlockFrame Caption & Audio Mix Spec

From visual analysis of `unlucky_city_loop`, `gold_black_pill_loop`, `backroom_city_loop`, and `hero_montage_720`:
- **Typography:** Extra-bold geometric sans-serif (`Arial Black` / `Montserrat ExtraBold` / `Impact`), 1–3 words per beat so mobile viewers read effortlessly without blocking faces.
- **Color & Outline:** Bright golden yellow (`#FFE838`, ASS `&H0038E8FF&`) with thick crisp black outline (`Outline=5`, `Shadow=2`), positioned cleanly near lower-center (`Alignment=2`, `MarginV=520`–`620` on 1080×1920 — safely above TikTok/Shorts bottom UI overlays!).
- **Audio Mix:**
  - Narration MP3 clean & clear (primary focus, ~`-14 LUFS` integrated).
  - Optional subtle dark-synth/ambient BGM ducked `-18` to `-22 dB` below voice + soft whoosh/impact SFX on scene turns and twists.
- Automated via `scripts/bloxframe_assemble.py`.

---

## 3. Thumbnail Strategy (Lesson 10)

Two proven paths — pick whichever sells the mystery fastest:
1. **Method 1 — Best Hero Frame From Your Movie (Fastest & 100% Authentic):**
   - Extract 3 candidate frames (`1080×1920`) showing: (a) a dramatic character expression, (b) a shocking prop/clue (report card, glowing pill, `BUNKER 100` vault door), or (c) an awe-inspiring environment shot.
   - Optionally overlay a bold yellow-bar 4–6 word intrigue banner in the upper safe zone (e.g., `"GRADUATED 12 YEARS BEFORE I WAS BORN?"` / `"DON'T ANSWER AFTER MIDNIGHT"`).
2. **Method 2 — Custom AI 9:16 Thumbnail:**
   - Generate via `image-generator` subagent using the locked character & world brief: vertical **9:16**, single unmistakable focal subject, uncluttered background, vivid color contrast communicating story mood at thumbnail size.

---

## 4. Multi-Platform Publishing Playbook (Lesson 10)

### Account Brand Consistency & Warm-Up
- Create accounts on **all 3 platforms**: **TikTok**, **YouTube Shorts**, and **Instagram Reels**.
- Use the **exact same username** and **exact same profile picture** across all 3 so cross-platform viewers recognize your channel immediately.
- **New Account Warm-Up (1–2 days):** Watch videos in the Roblox storytelling niche and interact naturally with content you genuinely enjoy before posting your first video (no spam following or bot-like commenting).

### Platform-Specific Packaging Rules

| Platform | Cover / Thumbnail | Title / Caption | Hashtags & Tags | Engagement Hook |
|---|---|---|---|---|
| **TikTok** | Pick dramatic mid-story frame (or clean cover frame with upper-zone hook text) | Short hook-derived mystery line — **never spoil the twist!** | **2–3 relevant tags** only (e.g. `#roblox #robloxstories #mystery`) — no tag stuffing | **Pinned Comment** asking a clear binary dilemma (*"Save yourself or protect your best friend? Reply 1 or 2"*) or native interactive poll if enabled |
| **YouTube Shorts** | Dramatic hero frame | Curiosity-driven title (≤ 60 chars) + **1–2 hashtags** (`#roblox #shorts`) | Add **~15 relevant video tags** in YouTube Studio covering character, genre, & premise; Category = **Gaming**, Game = **Roblox**; set **Made for Kids** honestly based on real target audience (never game this setting) | Pinned comment with binary choice question |
| **Instagram Reels** | Clean vertical cover frame aligned for 3:4 profile grid crop | **Slightly vary the opening sentence** from TikTok so it feels native | **2–3 relevant hashtags** tailored to the story | Use native **Poll Sticker** on the ending's dilemma (*"YOURSELF vs BEST FRIEND"*) — simple 2-tap participation |

### Caption Rewrite Rule
Take your **opening hook** and condense it into a 1-sentence intrigue caption:
- *Hook:* `"Every student at my school receives a second report card at midnight. Mine says I graduated 12 years before I was born."`
- *TikTok Caption:* `"My midnight report card says I graduated 12 years before I was born... #roblox #robloxstories #mystery"`
- *Instagram Caption:* `"Would you open a report card dated 12 years before you were born? #robloxstories #mystery"`
- *YouTube Title:* `"I Graduated 12 Years Before I Was Born #roblox #shorts"`
