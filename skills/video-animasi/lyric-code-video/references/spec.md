# Spec JSON reference

`render.py` reads one JSON file. Times are seconds from the start of the OUTPUT video (not of the song).

## Top level
| key | default | meaning |
|---|---|---|
| `duration` | 30 | video length (s) |
| `fps` | 30 | frames per second |
| `audio` | none | path to song / video file to take audio from |
| `audio_start` | 0 | offset (s) into `audio` where the clip starts (so output t=0 = audio_start) |
| `theme` | `neon` | `neon` (multi-colour, default), `ember` (warm pinks/oranges), `midnight` (blues/violets) |
| `ambient` | `{"glow": theme glow, "particles": "none"}` | `glow` = hex colour of the bottom glow (dark red `#4a0d1e` = sad/angry, navy `#12203a` = calm); `particles` = `none` \| `hearts` \| `dust` |
| `file` | `main.rs` | active tab filename |
| `tab2` | `notes.rs` | second (dim) tab |
| `breadcrumb` | `["user","src"]` | folders before the filename in the breadcrumb |
| `context` | `fn main()` | last breadcrumb item (usually the function name) |
| `font_size` | 54 | code font size in design px (1080 wide). Lower = more chars on screen |
| `zoom` | 2.2 | working camera zoom. 1.8 = see ~19 chars, 2.6 = ~12 chars |
| `intro_dur` | 1.1 | seconds of push-in at start |
| `lines` | required | array of line objects (below) |
| `outro` | none | pull-back + terminal (below). Strongly recommended |

## Line object
| key | required | meaning |
|---|---|---|
| `code` | yes | the text of the line WITHOUT leading indentation |
| `t0`, `t1` | yes | first char appears at ~t0, last char at exactly t1. Sync to the vocal. 5-11 chars/s looks natural |
| `indent` | no (0) | indent level, 4 columns each. Use 1, 2, 3 for `.method(` continuation rows |
| `anchors` | no | `[[charIndex, time], ...]` pin specific characters to exact times (e.g. word starts on the beat) |
| `erase` | no | `{"at": s, "dur": s}`: after typing, hold until `at`, then backspace the whole line over `dur`. The row is then reused by the next line, so next `t0` must be >= `at+dur` |
| `popup` | no | `{"word": "x", "sel": 0, "items": [["label","detail"],...], "chip": true}`. `word` must be an identifier inside `code`. Items[sel] is shown highlighted; after the word completes it gets the chip background (`chip:false` disables) |
| `error` | no | identifier in `code` that gets the red squiggle; caret turns pink on that line; git bar turns red |
| `ghost` | no | `{"text": "...", "kind": "warn"\|"error", "delay": 0.3}` inline diagnostic after the line |
| `colors` | no | `{"word": "#hex"}` override colour of specific identifiers |

Tokenizer facts: comments `// ...` italic grey, strings `"..."` yellow, `Err/Ok/Some/None` pink, CamelCase green,
keywords (`fn use let async await pub mod impl match if else return ...`) purple, everything else rotates through the theme palette.
Popup/error words must be plain identifiers (letters, digits, `_`), not strings.

## Outro
```json
"outro": {"t": 27.6, "dur": 1.5, "prompt": "~/user/proj main*", "cmd": "cargo run --release",
          "terminal": [{"text": "   Compiling proj v0.1.0", "kind": "dim"},
                       {"text": "error: word exited with code 1", "kind": "error"}]}
```
`kind`: `dim` (grey), `error` (red), `ok` (green), `cmd` (white). Rows fade in 0.4 s apart after `t+0.6`. `t` must be after the last line finishes.
The last 0.5 s of `duration` fade to black automatically, so put `t + dur` ~ 1 s before `duration`.

## render.py flags
`--check` validate timing | `--still T -o x.jpg` one frame | `--frames-dir D` render (resumable; exit 2 = run again) |
`--width 720` (default) or `1080` | `--budget 240` seconds per call | `--start/--end` sub-range | `--encode out.mp4` mux + audio fade in/out.
Throughput measured here: ~0.19 s/frame at 720 px wide on 1 CPU, so a 30 s clip takes ~170 s at 720 px and 2-3x more at 1080 px.
