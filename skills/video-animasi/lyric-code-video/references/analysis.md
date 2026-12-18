# Frame-by-frame analysis of the reference videos

Source: 3 reference clips (576x1024, 30 fps, ~30 s, full-volume song snippet) plus the user's own first attempt
(1080x1920, 30 fps, 30 s). Frames were sampled at 2 fps into contact sheets and key frames inspected at full
resolution. No hard cuts exist in any clip (scene-detect found none): each clip is ONE continuous virtual camera shot.

## Contents
1. What the clip is
2. Timeline of a typical 30 s clip
3. Visual anatomy (what is on screen)
4. Camera
5. The "code poem" writing patterns
6. Audio
7. The user's baseline attempt vs. the references (what to fix)

## 1. What the clip is
A song lyric is "typed live" as Rust-looking code in a dark VS Code-style editor, filmed by a handheld-feeling
3D camera that is glued to the caret. Each sung phrase becomes one statement. Autocomplete popups, red squiggles
and inline diagnostics act as a second voice that comments on the lyric. The emotional punchline lands in the last
line (an `Err(...)`, a `}`) and in the terminal output when the camera pulls back.

## 2. Timeline of a typical 30 s clip
| time | what happens |
|---|---|
| 0.0-1.0 s | Fade in from black. Editor is small and tilted in the middle of the frame, tab bar + breadcrumb visible, first characters appear. Camera pushes in fast (ease-out). |
| 1-27 s | Line-by-line typing synced to the vocal. 8-12 lines in total. 2.5-3.5 s per line, 5-11 chars/s, bursty (slower after `(` `.` `_`). Between lines the camera swoops to the new line (~0.3-0.4 s, with slight motion blur and a small roll "kick"). |
| ~3-5 s (one clip) | One line is typed, hesitates, then **backspaced to nothing** (a "thought you delete"). Next line then starts on the same row. |
| mid | 2-4 autocomplete popups, each followed by the picked word getting a soft green/teal "chip" background. |
| mid | 1-3 red squiggles under the emotional word; caret turns pink-red while on that line. |
| mid/end | 2-3 inline diagnostics (ghost text) at the end of lines, either grey ("warning: ...") or red chip. |
| last 1.2-1.5 s | Camera pulls back to ~1x, straightens (almost flat), blur goes away: the whole file is readable with line numbers and git bars, a terminal panel appears below with `cargo run --release` and the output / error. Fade to black. |

## 3. Visual anatomy
- **Canvas**: 9:16, near-black background (#03050a), faint coloured glow at the bottom (dark red for sad/angry, navy
  or violet for calm). Heavy vignette. One clip has slow-floating outline hearts (particles) at 20-45 % opacity, slightly blurred.
- **Editor header** (small, above first line): active tab with orange "RS" file icon, filename, orange dirty dot ●
  and a thin pink top border; a second dim tab; breadcrumb `user › src › file.rs › fn name()`.
- **Gutter**: line numbers (dim, active one brighter) and a thin vertical git bar left of the numbers - green
  for new lines, red for lines with an error/diagnostic.
- **Font**: JetBrains-Mono-like, medium/semibold weight, ~54 px at 1080 width, ligatures off. Roughly 14-16 characters
  fit across the screen at working zoom, so long lines run off the edge and scroll with the caret.
- **Colour**: every word has its own hue (orange, cyan, purple, green, pink, yellow, blue, teal) - rainbow, not a
  single theme colour. Keywords purple, strings yellow-orange, comments italic grey-blue, types/CamelCase green,
  `Err` pink, dots muted blue, brackets rainbow-by-depth (yellow, purple, cyan). Active-line text has a soft glow.
- **Active line**: sits on a lighter translucent band with a thin bright bottom edge. A **mirrored reflection** of
  the line (flipped, ~20 % opacity, slightly blurred, fading out downward) sits right under it like a glossy floor.
- **Depth of field**: the line above the active one is ~60 % opacity and soft; two lines up ~40 % and blurrier;
  by 4-5 lines up it is a faint smear. Lines below the caret do not exist (the file grows downward only).
- **Caret**: solid thick white bar (~7 px at 1080 width) with glow while typing; blinks (~0.55 s on) when idle;
  pink-red while the current line contains an error word.
- **Autocomplete popup**: dark glass rounded box under the word being typed, 2-3 rows. Row 1 selected (teal-blue
  highlight, bold white) = the lyric word; other rows dim. Right-aligned detail column carries the subtext:
  type-ish words like `fn -> <Emotion>`, `Option`, `Result`, `deprecated`, `unreachable`. Appears after 2 typed chars of the
  word, stays until ~0.4 s after the word is complete, then the word gets the chip.
- **Squiggle**: red wavy underline, only on the emotional key word, appears right after it's completed.
- **Ghost / error-lens text**: after a line is done (+0.3 s) a rounded chip appears ~40 px right of the code. Grey
  for warnings ("warning: ..."), red-tinted for errors. Content is a short human feeling in the song's language.

## 4. Camera
- Perspective camera (~1100 px), whole editor sheet tilted: roll about -4 to -9 degrees (lines climb to the right),
  yaw +/-10, pitch ~9. All three drift slowly (periods 14-30 s) so the shot never sits still.
- Zoom ~2.2x of the 1080-wide design: the caret region fills the frame; caret sits right of centre (~65-70 % of
  width) so newly typed text has room; at line start the text hugs the left third.
- The camera follows the caret with a ~0.15 s low-pass: a gentle drag on each character, a swoop on each new row.
- On each new line: roll kick of +/-2-3 degrees decaying over ~0.45 s, plus light motion blur while moving fast.
- Intro: scale 0.58 -> 2.2 over ~1.1 s (ease-out). Outro: scale -> ~0.9-1.0 (fit width), roll -> -2.5, yaw -> 0.

## 5. The "code poem" writing patterns
These are structural patterns; the lyrics themselves always come from the user.
- **Skeleton** (Rust): optional `use world::{Noun, Noun};` line and/or a `// status: a -> b` comment, then a
  `fn song_title() -> Feeling {` or `async fn ...() -> Result<(), Pain> {` signature. Title/hook of the song becomes the
  function name. Return type is the emotion the song resolves to (Light, Luka, Rindu...).
- **One phrase -> one statement.** Words become snake_case identifiers (`i_do`, `its_bright`); the sentence order stays
  intact so it can still be read as the lyric.
- **Narrative as a call chain**: `subject.verb(object);`. A continuation of the sentence drops to the next row as
  `.method(arg)` indented one more level (4 cols). Cascading indents give the diagonal staircase seen on screen.
- **Quoted words stay strings**: a spoken/important phrase goes in `"..."`; a plain word can be the argument.
- **Emotion keywords get the visual effects**: the single most painful word per verse gets the squiggle; the line where
  the speaker lies to themselves (`i_am_fine`) is the one that is typed then deleted.
- **Popup = doubt**. Offer 2-3 alternatives where #1 is the lyric word and the others are the road not taken
  (`the_exit`, `forget_you`); detail column words are code-flavoured emotion: `Escape`, `Option`, `unreachable`,
  `deprecated`, `fn -> Pain`. 2-4 per clip, placed on the words the singer leans on.
- **Ghost text = subtitle of the subtext**: 2-3 per clip; what the narrator doesn't say aloud ("distance keeps growing").
- **Last line = punch**: `Err("...")` (red ghost chip optional) or a lone `}`. Terminal repeats it as
  `error: <that_word> exited with code 1` (sad) or `status: ok` (happy ending).
- Language: keep the song's language inside identifiers/strings (Indonesian, Javanese, English all appear). Keywords
  and syntax stay English/Rust. The code does NOT need to compile.

## 6. Audio
Full-volume song snippet (mean ~-10 to -12 dB, peaks 0 dB), AAC 44.1 kHz stereo, starts immediately (no silence),
usually the chorus or the most-quoted verse. Typing is paced by the vocal: each lyric line starts on its first sung
word and finishes with the last. No typing SFX in any reference.

## 7. User's baseline attempt vs. references (what to fix)
Baseline `serba_salah_vscode_9x16.mp4`: 1080x1920, 30 s, ~12 statements inside one fn, almost single-colour (orange) palette.
| baseline | reference style |
|---|---|
| Editor occupies ~1/3 of the frame width and sits top-left; text ~30 px tall. | Text fills frame width at ~2.2x zoom, caret near the centre. |
| Camera nearly static (tiny tilt drift). | Continuous 3D camera: roll/yaw/pitch drift, caret-follow, swoop on new lines, intro push-in, outro pull-back. |
| Whole file visible all the time, all lines equally sharp. | Only active line sharp; depth-of-field falloff above; reflection below. |
| Active line plain white until committed, then single orange. | Every word coloured live as it's typed, glow on the active line. |
| One squiggle on a repeated phrase; no popups, ghost text, chips, caret colour change, backspace moment. | 2-4 popups + chips, 1-3 squiggles with pink caret, 2-3 ghost diagnostics, one deleted line. |
| No terminal/outro; ends mid-typing. | Pull-back reveal with terminal output and fade to black. |
| Flat black background. | Faint coloured glow + vignette (+ optional particles). |
