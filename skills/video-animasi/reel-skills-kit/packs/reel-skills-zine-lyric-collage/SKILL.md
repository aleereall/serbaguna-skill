---
name: reel-skills-zine-lyric-collage
description: Mixed-media analog zine and paper collage kinetic typography look for vertical (9:16) lyric videos and emotional edits. Warm creased kraft paper, halftone photocopy cutouts pinned with masking tape, 4-layer editorial/handwritten type, animated red wax crayon underlines/circles/strikethroughs, and giant photo-masked cutout hero letters. Good for: Lyric videos, poetic confessions, indie music edits, opinion essays. Not for: Clean corporate or dense data explainers.
---

# Zine lyric collage

Mixed-media analog zine and paper collage kinetic typography on creased warm kraft paper: halftone photocopy cutouts pinned with translucent masking tape, oversized condensed headlines with ghost echoes, handwritten marker beats, animated red wax crayon annotations, and climax giant cutout letters masked with monochrome halftone photos.

- **Use it when:** Lyric videos, emotional/indie edits, poetic quotes, storytelling with strong beat contrast ("Side A → breathing note → Side B Final Cut").
- **Skip it when:** Clean corporate content, dense charts, or anything needing smooth glossy 3D polish.

## Files in this folder
- `storyboard.jpg` and `preview.png`: the finished look across all six beats. Inspect before planning.
- `story.js`: complete deterministic Canvas 2D recipe (`kraftPaper`, `zineHeader`, `maskingTape`, `crayonLine`, `crayonCircle`, `crayonArrow`, `halftonePhoto`, `maskedCutoutWord`, `ghostType`, `tornBlackStrip`).
- `pack.json`: structured art direction and beat spec.

## Art direction
| Colour | Use |
|---|---|
| `#ddd5c7` | warm uncoated newsprint / kraft paper base |
| `#cfc5b2` | aged paper vignette and fold crease shadow |
| `#151311` | photocopy ink black, condensed headlines, torn label strip |
| `#c94a3e` | red wax crayon underlines, circles, arrows, strikethroughs, brush script |
| `#e8dec6` | translucent beige masking tape and subtle paper backing strips |
| `#28a3b8` | micro cyan print registration dot accent |

- **Typography (4-layer system):**
  1. **Primary Display / Lyrics:** Heavy tall condensed sans-serif (`Impact, "Arial Narrow", sans-serif`), black `#151311`, slightly tilted (`-3°` to `+3°`), paired with a faded ghost echo (`0.14–0.18` opacity) offset behind it.
  2. **Climax Masked Letters:** Giant individual cutout block letters (`175–220 px`, stretched tall `scaleY 1.25`), each letter rotated independently (`-2.5°` to `+2.5°`), clipping a different high-contrast monochrome halftone photo inside each glyph with tiny masking tape pieces stuck across letter corners.
  3. **Intimate Handwritten Beats:** Casual italic/script marker (`"Segoe Script", "Brush Script MT", Georgia, serif`) in ink black or red brush script for softer vocal phrasing.
  4. **Editorial Zine Metadata:** Small distressed monospace (`"Courier New", monospace`, `14–16 px`, tracking `2 px`), slightly tilted (`+1.5°`), anchored at the top margin (`ISSUE 09 // SIDE A`, `NOTE // 02:14 AM`, `ISSUE 09 // SIDE B // FINAL CUT`) above a thin hairline rule flanked by `+` corner registration crosshairs.
- **Light & Material:** Flat copy-stand print light. Warm textured kraft paper with organic fibers, fine ink dust speckles, soft radial vignette, and realistic diagonal/vertical **paper fold creases**. Monochrome photos rendered with fine photocopy halftone dots, rough torn deckle edges, and soft drop shadows (`rgba(20,14,8,0.34)`).
- **Camera:** Mostly locked copy-stand framing with subtle `1.5–2%` creep or micro poster-paste jitter at `10 fps`. Contrasts dense collage frames with a sudden minimal breathing frame (`NOTE // 02:14 AM`) before the climax lockup.
- **Transition:** Hard rhythmic cuts (`cut`) on vocal/beat hits, optionally punctuated by `tear` or 1-frame paper flash on major section flips (`SIDE A` → `SIDE B`).
- **Sound:** Sync to the exact song/vocal timestamps (or lo-fi / indie beat at 96–116 bpm), with subtle paper slap / tape rip / wax pencil scratch SFX on key arrivals.

## The look (keep these in every scene, not only the first)
- Warm creased kraft/newsprint paper with grain, speckles, vignette, and a visible paper fold shadow.
- Corner `+` registration crosshairs and tilted monospace issue/timestamp metadata at the top margin.
- Every graphic piece feels physically pasted: slight rotation (`1°–4°`), translucent masking tape, or torn deckle edge.
- Restrained 3-color discipline: kraft paper + photocopy black ink + single red wax crayon accent (`#c94a3e`).
- At least one **minimal breathing beat** (mostly empty paper + tiny timestamp + handwriting) so dense collages and the giant photo-masked climax word hit much harder.

## How it moves
Cutouts and condensed headlines slap onto the paper with punchy 2–4 frame settles (snappy ease-out, slight 10 fps analog poster-jitter). Red wax crayon strokes (underlines, circles, arrows, diagonal connectors, double strikethroughs) draw on smoothly over `0.25–0.45 s` with waxy multi-pass texture. Climax cutout letters land one by one (`0.08–0.12 s` stagger) while the halftone imagery inside stays sharp. Hold the final strikethrough lockup for at least `0.6 s`.

## Narrative beat blueprint ("Side A → Note → Side B Final Cut")
| # | Beat / Header | Composition | Motion & Crayon Cue |
|---|---|---|---|
| 1 | `ISSUE 09 // SIDE A` | Tilted oversized lyric headline + taped halftone cassette with spilled tape | Headline slaps in, red crayon underline + downward arrow draw in |
| 2 | `P. 02 // WALK AWAY` | Bold condensed lyric overlapping faded ghost echo + taped halftone footbridge silhouette | Ghost text lags behind main word, bridge cutout slaps on with masking tape |
| 3 | `P. 04 // DO NOT DIAL` | Key phrase circled roughly in red crayon + red brush script + taped halftone payphone + cyan/red dots | Crayon circle draws around phrase, red brush word wipes in |
| 4 | `NOTE // 02:14 AM` | Minimal breathing paper with vertical fold crease + casual handwritten marker words | Brief empty-paper pause (`0.5 s`), handwritten lines appear linked by diagonal red crayon stroke |
| 5 | `ISSUE 09 // SIDE B // FINAL CUT` | Faint taped sub-header + **giant photo-masked cutout letters** + red crayon underline + bold lower lockup | Cutout letters slap in one-by-one with tape corners, red crayon underline sweeps across |
| 6 | `ISSUE 09 // SIDE B // FINAL CUT` | Climax lockup holds with corner crop marks + torn black paper strip at bottom | Torn black strip slaps onto lower third, aggressive double red crayon strikethrough slashes across |

## Build it
1. Lock the song/audio timestamps first (or write 6 short emotional/poetic lines, 2–5 words per beat, plus 1 punchy 3–6 letter climax word for Beat 5 and 1 short closing strip for Beat 6).
2. Copy `reel-skills-kit/` (`kit/`, `scripts/`, `template/`) into your project folder and copy this pack's `story.js` into `template/story.js`.
3. Customize the `ZINE_LINES` object at the top of `story.js` (or feed `STORY.beats` from `brief.js`) with your own original lyrics/quotes and custom halftone photos (optional `<img>` / procedural Canvas).
4. Render stills first and inspect every beat:
   ```powershell
   node scripts/render-video.mjs template/index.html --stills 1.5,5.0,8.5,11.5,14.8,17.4 --stills-dir out/stills --size 1080x1920 --query scale=1.5
   ```
5. Render final 1080x1920 MP4 (with `--audio your-track.mp3` if syncing to a song) and pass `reel-skills-qa-gate`.

### Building in Remotion or HyperFrames (Alternative)
If you need ultra-tight millisecond vocal sync with real uploaded photos or custom Google Fonts (`Anton`, `Bebas Neue`, `Space Mono`, `Caveat`):
- Use SVG `<clipPath>` / CSS `background-clip: text` on individually rotated `<span>` letters to clip high-contrast halftone-filtered photos inside each climax letter.
- Animate SVG `<path>` `stroke-dashoffset` layered 3x with subtle `feTurbulence` displacement filter (`baseFrequency="0.9" scale="2.5"`) for authentic red wax crayon strokes.
- Keep global paper grain + fold shadow overlay in `multiply` blend mode at `8–10 fps` stepped frame updates.

## Pitfalls
- Never use clean digital flat red lines (`border-bottom: 3px solid red`); always roughen crayon strokes with multi-pass wobble and wax grain.
- Keep photo-masked cutout letters dark enough (high-contrast monochrome halftone) so every letter remains immediately legible against the warm kraft paper.
- Respect vertical safe areas: keep `ISSUE` headers around `y = 75–95` (in 720x1280 space) or clear of top UI chrome if posting where platform UI overlaps, and keep bottom torn strips above `y = 1040` (above bottom 20% TikTok caption overlay).
- Never copy another creator's lyrics or copyrighted photos without permission; always use original text and original/public-domain/procedural imagery.

## Status
shipped: Built and verified locally with `reel-skills-kit` (`render-video.mjs` + Chrome + FFmpeg).
