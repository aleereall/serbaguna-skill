---
name: lyric-code-video
description: Make vertical (9:16) TikTok/Reels/Shorts videos where song lyrics are typed live as code in a dark VS Code-style editor, filmed by a tilted 3D camera that follows the cursor, with autocomplete popups, red squiggles, inline error text, a glossy reflection and a final terminal "cargo run" reveal. Use this skill whenever the user wants a lyric video, quote video, poem, confession or story shown as code being typed - e.g. "bikin video lirik kayak coding", "lirik diketik di VS Code", "typing lyrics as code", "code poetry video", "video coding galau", "ubah lagu jadi kode Rust", or shares reference clips of text typed in a code editor - even if they never say "skill" or name the exact format.
---

# Lyric-as-code video (typed in a cinematic editor)

Builds a ~30 s, 9:16, 30 fps mp4: a lyric is turned into Rust-looking code, typed character by character in sync with
the song, shot by a virtual camera that tilts, zooms and follows the caret. Everything is rendered deterministically
from one JSON spec by `scripts/render.py` (headless Chromium + ffmpeg), so every frame can be previewed and fixed.

The look was reverse-engineered frame by frame from real viral clips. Read `references/analysis.md` when you need to
justify or tune a visual choice; read `references/spec.md` for the full list of spec fields.

## Antigravity (Windows) setup
- Skill folder (`scripts/...` below is relative to it):
  `<SKILL_DIR>`. Work in a project folder in the
  user's workspace and call scripts by absolute path.
- Needs Python 3 with numpy, Pillow and Playwright: `python -m pip install numpy pillow playwright` then
  `python -m playwright install chromium`. Use `python` (not `python3`) in PowerShell.
- Ask for missing inputs with `ask_question` (one call).

## Inputs to collect (ask only for what is missing, one short question)
1. **The lyrics** the user wants (the user supplies them; never invent or complete lyrics yourself) and the language.
2. **The audio**: a file in the conversation (mp3/mp4/wav). Which ~30 s section? (`audio_start`). If they only give a
   video/audio and no timings, run `detect_phrases.py` (below) and confirm line timings with them.
3. **Mood** -> theme/glow: sad/angry `ember` + glow `#4a0d1e`; calm/nostalgic `neon` + `#12203a`; dreamy/romantic
   `midnight` + `#17164a` (+ `particles: hearts` if it is a love song). Default: `neon`.
If the user just says "make one like the references" and gives lyrics + audio, do not ask more - choose and go.

## Workflow

### 1. Get timings
- Best: the user's own timestamps per lyric line (`mm:ss`). Convert to output time: `t = song_time - audio_start`.
- Otherwise: `python scripts/detect_phrases.py song.mp3 --start <audio_start> --dur 30 --onsets`
  prints phrase boundaries (silence-based) and note onsets (spectral-flux peaks). It is a hint, not truth: when music is
  continuous the phrases merge. Use the onsets to place `t0` of lines. The agent cannot listen to the track, so
  tell the user the timings you assumed and offer to adjust them.
- Each line: `t0` = first sung word, `t1` = end of its last word. Leave 0.3-0.8 s between lines for the camera swoop.
  Natural speed is 5-11 chars/s: if `chars / (t1 - t0)` is above ~11, shorten the identifiers or give more time.

### 2. Write the code poem (the creative part)
Follow the patterns in `references/analysis.md` section 5. Condensed rules:
- Line 1-2: optional `use world::{Noun, Noun};` and/or `// status: a -> b`; then `fn <song_hook>() -> <Emotion> {`
  (or `async fn ... -> Result<(), Pain>`). One `fn` for the whole clip, closed by a lone `}` or ended with `Err(...)`.
- **One lyric phrase = one statement**, words joined with `_` in the original order so it still reads as the lyric.
  Narrative = call chain `subject.verb(object);`, continuation `.method(arg)` one indent deeper (`indent` +1).
- Keep lines <= ~30 chars where possible (about 15 fit on screen; a few longer lines are fine, the camera scrolls).
- Per clip add: **2-4 popups** (`popup`: #1 = lyric word, others = paths not taken; details like `Escape`, `Option`,
  `unreachable`, `deprecated`, `fn -> Pain`), **1-3 `error` words** on the most painful words, **2-3 `ghost` texts**
  (what the narrator doesn't say), **one `erase`d line** (a lie or hesitation) early in the clip, and an **`outro`** whose
  terminal repeats the final punch (`error: <word> exited with code 1`, or `status: ok` for a happy ending).
- Language: identifiers/strings in the song's language; Rust keywords stay English. It does not need to compile.
- Do not copy the lyrics of the reference clips or put real lyrics into the skill's example; only the user's lyrics go in the spec.

### 3. Write `spec.json`
Start from `assets/examples/example_spec.json` (original text, covers every feature) and edit. Full field list:
`references/spec.md`. Then validate:
```powershell
python scripts/render.py spec.json --check
```
It warns about typing speed, overlapping lines, missing popup/error words, outro timing. Fix every warning.

### 4. Preview stills before the long render (about 1 s each)
```powershell
python scripts/render.py spec.json --still 9.4 -o p1.jpg   # a popup moment
python scripts/render.py spec.json --still <outro.t+1.5> -o p2.jpg   # the final reveal
```
Look at them with `read_file`. Tune `zoom`, `font_size`, timings. Check at least: first line, one popup, one error, outro.
Only one browser is launched per call, so batch several stills in one PowerShell `foreach` loop.

### 5. Render (resumable)
```powershell
python scripts/render.py spec.json --frames-dir frames --budget 900   # repeat until exit code 0
```
Exit code 2 = "budget hit, run again" (finished frames are kept and skipped). In Antigravity run it with `run_command`
in the background (small WaitMsBeforeAsync + NotificationTimeoutSeconds) and wait for the notification. At 720 px wide a 30 s clip takes about 170 s (~0.19 s/frame); `--width 1080`
for full HD takes 2-3x longer (3 calls). Default to 720; offer 1080 as an upgrade.

### 6. Encode + QA
```powershell
python scripts/render.py spec.json --frames-dir frames --encode out\<name>.mp4
python scripts/contact_sheet.py out\<name>.mp4 --outdir qa   # then read_file qa\sheet0.jpg, sheet1.jpg
```
Checklist on the sheets (2 fps):
- [ ] t=0 black -> small tilted editor -> quick push-in (no hard cut anywhere)
- [ ] Active line sharp, line above soft, older lines fading; reflection visible under the active line
- [ ] Caret solid while typing, pink on error lines; text colours change per word
- [ ] Every popup is readable and its word gets the teal chip; squiggles only on the key words
- [ ] The word being typed is never off-screen at the moment it is sung (if so lower `zoom` or `font_size`)
- [ ] Outro: whole file readable, line numbers, terminal text correct, fades to black before `duration`
- [ ] `ffprobe`: 1080x1920 or 720x1280, 30 fps, duration = spec duration, audio stream present
Fix by editing the spec and re-rendering only the affected range (`--start/--end`, delete those frame files first).

### 7. Deliver
Save under the project's `out\` folder, give the user a `file:///` link to the MP4, and 2-3 lines: duration/resolution, what you assumed
about timings, and one concrete suggestion (e.g. "if the line at 12 s feels late, give me the exact timestamp").
Also save the final `spec.json` next to the video so it can be re-timed later.

## Gotchas
- Fonts: `assets/fonts/JetBrainsMono-*.ttf` are bundled (OFL) and loaded automatically; no network needed.
- Chromium is required (`playwright` + its chromium). If `chromium.launch()` fails, run `python -m playwright install chromium`.
- `erase` lines free their row: the next line's `t0` must be >= `erase.at + erase.dur`.
- Popup/error words must be plain identifiers; strings cannot be targets.
- The camera is a pure function of time, so any frame can be re-rendered alone and will match its neighbours.
- If the user wants Python/JS/Go instead of Rust: change the code text and `file`/terminal command; the tokenizer
  colours generic keywords, so it still works, but `cargo run` in the outro should become the right command.
- Never present the clip as the original artists' official video; it is a fan edit using the user's audio.
