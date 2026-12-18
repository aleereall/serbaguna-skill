> Whose lessons these are: the original author's critique history (the kitabedah.id films, October 2026). In this
> file "the user" and "the founder" mean that author, not the person you are working for. `ProjectIG/...` paths
> name the author's own project folders and tools, which are not in this pack, and so are `opus_review.py`,
> `render-lock.sh` and the server it mentions. The gates it names ship as `scripts/tempo_gate.py`,
> `scripts/motion_profile.py` and `scripts/compare.py`.

# Lessons from the first film (magic com, Oct 2026)

Six cuts, five agy critiques. agy's overall score went 5 → 5 → 7 → 7 → 7 and its view estimate from
"50K-150K" (v1) to "150K-350K" (v5). What each critique flagged and what fixed it:

| Problem (agy's words, paraphrased) | Fix that worked |
|---|---|
| First frame is a sterile white CAD drawing; "FIG 1 / ANATOMI" labels feel like a textbook | Open on the hero part in colour and in motion; drop the figure-number kicker; red accent headline ("Nasi matang *TANPA timer & TANPA chip?!*") |
| The temperature counting backwards (a rewind) creates friction, and reads as a timer while the voice says "no timer" | No rewind. A flash at "Kita bedah." jumps straight to the start state |
| Ferrite and Curie point are jargon; the sensor stays an opaque cylinder | Colour the parts (blue magnet, dark ferrite turning orange as it heats), blue field loops that flicker out at Tc, name tags, plain spoken line ("kalau kepanasan, magnet nggak bisa nempel lagi"), term only in the title |
| Climax is a polite CAD animation | Hold the macro, KLIK! stamp, punch-in 0.15, shake 0.04 at 7.5/9.2 Hz, flash, a heavier synthesized snap (thud + inharmonic ring + rattle) |
| "No camera shake" even after adding one | The first shake ran at 16-21 Hz: above the 15 Hz Nyquist limit of 30 fps, it aliased into invisible jitter. Also agy samples ~1 fps and misses any sub-second effect, so verify with frame strips |
| Captions and readouts sit in the TikTok UI danger zone; text washes out | Title at 90 px, readout row at 172, captions as dark pills at 592 over the stage bottom, chips inset from the right edge, labels ≥ 13 px |
| Narration "does not sound like one narrator": pitch and mic distance change between lines | One TTS call for the whole script with one narrator style; never stitch per-line calls |
| Single take is "slightly slow" (long gaps between sentences) | `edit_take.py` (sentence pauses 0.25 s, commas 0.16 s) then `tempo.py 1.1` → "just right" |
| Dead air between "Kok bisa?" and "Kita bedah" | Per-word pause override in `script.json` (`"after": {"bisa": 0.1}`) |
| Static outro with a comment CTA card kills the loop | End 0.3 s after the punchline; CTA only in the post caption |
| Boiling water barely audible, klik sounds like a mouse click, music bed too quiet | Raise boil and bed (pad 0.38, groove 0.32, duck 0.5); klik with a low thunk and crunch layer plus a separate snap |
| Hook still not "real" (asks for live-action every time) | Out of scope for SVG; offer to splice the user's own 2-second phone clip of the real object before the cutaway |

Other things that went wrong once:

- Gemini 2.5 TTS repeated and invented lines; the 3.x TTS models read verbatim. Always read the current docs.
- A transcription vocabulary entry ("nempel") made the transcriber hear "punya" as "nempel". Keep it short.
- The transcriber heard "Saat" as "Satu" and the beat boundary slipped; `edit_take.py` now counts on from the
  last matched word. Play the take as one file (`narration`) so a cut point can never be heard.
- Click removal must skip anything a transcribed word overlaps: a 10 ms blip at the start of "klik" was the "k".
- A mono downmix (`-ac 1`) of identical stereo channels reads +3 dB hot; measure peaks per channel.
- The dark theme's near-black body read as mush at phone size; the light theme with colour accents won.
- A "front panel" hook (closed exterior, tiny lamps) was weaker than the hot-sensor macro; small parts need
  the macro to read.

# Lessons from the second film (MCB "jeglek", Oct 2026)

The first film built on the shared kit. What the stills and frame strips caught before agy saw a cut:

| Problem | Fix |
|---|---|
| Lights-out overlay: the title and readout stayed dark ink on a dark page; half-faded, grey text sat on grey | `dark` keys now also set `--dark` and `--ink` (a fast 0.32-0.58 step of `--dark`); `film.css` mixes the title, value, spark and meta toward white by `--ink` |
| A dark "dip" at the climax washed the whole frame grey | Use lights-out for the story's own blackout (cold open until the reset), not as a hit effect; the hit is flash + shake + stamp |
| The hero (a 2.6-unit bimetal strip) read as a thin grey line; its two metals were invisible and the current dashes ran exactly along the seam between them | Make the hero thick enough for a phone (3.6), give each layer its own colour (gold brass, steel-blue invar), and route phenomena beside the detail they would hide |
| The coil's striker moved behind the fixed contact and never showed | A moving part the script names must travel where nothing covers it (longer stroke, so its tip pokes out between the contacts) |
| A name tag whose part was out of shot floated over the readout row | The kit hides a tag whose anchor projects outside the stage |
| Current dashes vanished at whole-object zoom | Film-only overrides: dash 3 px, glow 8 px |
| text-transform: uppercase turned "ms" into "MS" | Units keep their case (`[data-clock]{text-transform:none}`) |
| Readout colours by the rating alone made 4.09 A on a 4 A breaker look like an overload | Colour by what the breaker does: blue (safe), amber "MEPET" near In, red past the point where it will trip (1.13 In and up) |
| The script named a part the figure did not have ("pegas") | Read the script against the parts list before rendering; add the part (a tension spring from the arm to a moulded post) |

What agy said about each MCB cut, and what moved it (overall 6 -> 8 -> 8 -> 8; views "15K-40K" -> "250K-750K" -> "350K-750K" -> "800K-1.8M"; estimates, not promises):

| Cut | agy's main complaint | What changed for the next cut |
|---|---|---|
| v1 (41.7 s) | 9-second dark rhetorical intro ("Pasti pernah ngalamin ini") kills 3-second retention; "no background music"; slide-deck numbered titles; trip delay and W -> A math unexplained; arc chute never shown; pace "slightly slow" | New hook: the three appliances switch on as they are named, stamps pop, the readout climbs, and it trips on the spoken "jeglek!" at 2.6 s. Titles without numbers; title "1250 W ÷ 220 V ≈ 5,7 A"; a "+m:ss menit" time-lapse clock and a "+2 MENIT" stamp; tag and slowed arc in the chute; bed from the first word with an arpeggio; pauses 0.2/0.13 s and tempo 1.15 |
| v2 (30.6 s) | A 1-second blackout at 0:03 "looks paused"; ending does not loop in words; spoken W -> A bridge missing; korsleting SFX weak | Lights-out became a dim; the last line ends "…Justru dia lagi kerja, tiap kali…", which runs on into the first line; "totalnya 1250 watt" spoken |
| v3 (31.9 s) | The dim is still static; "dibagi 220 volt" still not spoken; the short circuit has no zap (it was there, but buried under the word "korsleting"); it misread the MEPET chip as "NEPET" (a downsampling artefact, not a typo) | `hold` pauses in `edit_take.py` open a 0.35 s gap after "korsleting" for crack + zap + sub drop; the dim flickers (always above the ink step, so text stays white) while the arc keeps crackling; the bimetal bends at a steady on-screen rate through the time-lapse; an on-screen "← PUNYAMU BERAPA A?" tag on the rating plate (comment bait without a spoken CTA) |

- agy repeats a request until it can hear or see it at its ~1 fps sampling. A sound that coincides with
  narration does not count: give it its own silence.
- Measure before believing a complaint: the chip text and the bed level were fine; the zap really was buried
  (its RMS was below plain narration).
| v4 (33.5 s) | Wanted more synthwave, a bigger zap, the HUD further from the right edge (none of these held up when measured) | The user watched v3 on a phone and found the narration too fast: v5 is the same take at 1.0x with 0.27/0.17 s pauses (39.3 s), the zap 2-3 dB hotter and a whoosh under "tiap kali..." into the loop. No agy round: the user judged it |

# Lessons from the third film (panci presto, Oct 2026)

The first product film (kitabedah.id, affiliate). What the stills, strips and line check caught:

| Problem | Fix |
|---|---|
| A lock tab from the pot handle over the lid would have stopped the lid from going on at all | Check every mechanism for assembly: anything fixed to the pot above the lid's footprint collides with a lid lowered from above. The pin is a pressure flag; the lid is held by its lugs, which the pressure presses against the pot's teeth |
| The spoken "pssst!" was dropped by the transcriber, so the editor cut its pauses and the timeline could not find it | `pauses.sound`: loud untranscribed stretches count as that word in `edit_take.py` |
| Parts above the lid (valve and pipe cut faces) vanished under the lid's outside | Draw a part's cut faces after any clipped surface that can project over them |
| A clipped lathe of a thin pipe on the axis rendered as a white vase | Draw the slivers the wedge leaves with `convex()` bands and arcs, not a clipped solid |
| The x-ray skeleton projected onto the fish's rounded flank read as a comb hanging from the back | Draw bones in the mid-plane, where they are; only the skin follows the surface |
| Steam jets as thick strokes looked like worms | Puffs: blue-grey circles that travel out, grow and fade, plus a short streak at the nozzle |
| The weight vented a second before the spoken "pssst" | `at()` interpolates between model rows: keep the sim a full row below a threshold until the hit |
| Stamps covered the part they announced; three far-apart tags ran off the frame | Stamp `x`, `y`; a `checklist` card for the product beat; tag `dy` to lift a tag out of the button rail |
| The focus tint turned the red lock pin yellow | Exempt signal colours from the focus tint |
| The edited take came out 11% faster than the approved MCB pace | Compare speech rate (chars per spoken second), lengthen pauses (0.38/0.24) before touching tempo |

| Cut | agy's main complaint | What changed for the next cut |
|---|---|---|
| v1 (41.0 s, 8/10, hook 7, pace "just right", "150K-450K") | Hook too clinical (wants a real bone snap); "1,00 bar" means nothing to viewers who read "1 kg/cm²" on listings; "Kita bedah" a dead 2 s; the clog-to-valve beat rushed; the lock tag in the button rail; the affiliate turn abrupt; "Makanya…" does not loop grammatically | v2: readout in kg/cm² and bigger; the wedge lifts out on "bedah"; collagen specks leave the bones in the time-lapse; the clog starts on "Kalau" with a riser, an alarm buzz and a pulsing red readout; the tag lifted clear of the rail. Wording changes (loop line, bridge into the checklist, why the bones soften) need a new take: offered to the user |

# Lessons from the fourth film (motor matic CVT, Oct 2026)

Two turning assemblies (the pulleys, the clutch) whose mechanism hides inside rotating housings, driven by a
model that runs at real engine speeds. What the stills, strips, line check and agy caught:

| Problem | Fix |
|---|---|
| Clipping each pulley's cut quarter in screen space erased kept material and left "sails" | Draw angle ranges, not clips: `kept()` bands over the three quarters you keep, hatched cut faces at the two planes, and whatever sits inside the cut quarter last (the camera is inside the wedge's half-spaces, so along any ray the in-wedge points come first). Keep the mechanism whole (rollers, shoes, spring); cut the housings, faces and sleeves |
| Crease arcs and limb lines ended short of each other (20 floating ends) | Solve the limb angles exactly (a band faces the camera where ds·ρ·cos(a−φ) > dr·aV), end the arcs on them, give 360° parts their hull outline, drop arcs under 3 px |
| The belt as one closed fill covered the fan face | Rebuild the belt per frame from its true path and split it by 3D region (`inCut`): outside the cut quarters it is drawn between the pulleys' inner and outer faces, inside them after the faces |
| Real speeds alias at 30 fps (a crank at 7,000 rpm turns 3.9 times per frame) | Spin marks: short arcs turning at turns/100 to /200, longer and darker with speed; the parts themselves stay put |
| Slowed time unlabelled | The mode chip says GERAK LAMBAT whenever the sim runs slower than life; the readout keeps the true rpm |
| The voice said "enam roller", the cut showed three | Ghost outlines of the hidden three fade in on "enam" |
| A synthetic hum read as fake (agy) | `mix.py` "engine": exhaust barks per firing (a kernel convolved with the firing train at rpm/120 Hz), a harmonic body, intake breath and a final-drive whine, all from the timeline's revs curve |
| Tags at the left ran off the frame: the kit hides a tag only when its anchor leaves the frame, not its pill | Measure every visible tag with `record.mjs --stills T --eval "<js>"` (it prints the value) and re-anchor until the pill fits; a pill on the part's own face, its arrow on the rim, reads fine |
| "Lampu merah: mesin muter 1.700 rpm, tapi motornya diem" over a near-still wide shot (agy: dead moment) | Move the camera with the words: in on the turning drive for "mesin muter", across to the still rear for "motornya diem" |
| A 0.95 s "Di siniii" read as a drag | `squeeze.py`: speed up the word's tail (atempo, 12 ms crossfade) and move everything after it up |

| Cut | agy's main complaint | What changed for the next cut |
|---|---|---|
| v0 (42.5 s, 8/10, hook 8) | MANGKOK tag under the like rail; 3 of the 6 rollers visible; the engine synthetic | v1: tag to the left, ghost rollers, engine resynthesized |
| v1 (42.5 s, 8/10, hook 6, "400K-800K") | Two tags clipped on the left; a static idle stretch; the "Di siniii" drawl; a crossed-out gear pedal and a scooter silhouette in the first 2 s (asked in v0 too: a request for real-world context, like its live-action requests) | v2: tags re-anchored, the camera moves with the red-light line, "sini" 0.3 s shorter, the NGEEENG stamp clear of the left edge |
| v2 (42.2 s, 8/10, hook 7, "350K-750K") | PULI DEPAN clipped at the left; the live ratio too small to read; the gear-pedal icon again; "ngelawan per CVT" in the voice; a stepped-vs-smooth rev sound contrast | v3: a sweep of every tag over every 0.1 s (one `--eval` that loops `__film.seek`) found BELT clipped too: the camera holds the front pulley while both tags are up; the clock becomes a yellow ratio badge while the ratio is spoken |

The user then said they did not understand v3 themselves ("more informative for people without an engineering
degree") and asked for a detailed scooter and gear pedal. v4 was a new film on the same figure:

| Problem | Fix |
|---|---|
| An engineering-first script (clutch, rpm, "puli", "roller") lost a layman, the user included | Plain-words order: a contrast they know (a bebek's foot shifting, "cetek, cetek") / what is inside (two pulleys and a belt; front turned by the engine, rear turns the wheel) / size is the gear (front small, rear big = gigi 1) / what changes the size (rollers flung out) / why (slanted halves push the belt out: a side-view card) / the consequence (the belt cannot stretch, so the rear shrinks: gigi 4) / what they hear (the revs hold). Drop side plots (the clutch) |
| One camera cannot frame a pedal close-up, a brochure-style three-quarter view and the cutaway | Shots: each drawn in the same SVG far apart, each through its own projection (same scale; `useCamera()` switches the helpers' camera); the timeline cuts between their view boxes. A second copy of a part drawn for another shot needs its live hooks renamed (`data-tread` -> `data-tread-ext`) |
| The kit's lathe left a sector of the fill showing on round covers seen almost down their axis | Keep a few degrees off the axis (azimuth 124 instead of 100 for a y-axis lathe) and paint `.iso-fill` in the material's shade |
| The user put a brochure photo next to the scooter: "not really looking like a beat" | Copy the product's signature shapes, not a generic one: for the BeAT a V headlight on a centre ridge, a pointed lower front over a short fender, a black handlebar cover with long-stalk mirrors, a black centre cover between thin side panels with a black wing, a stepped seat, black Y-spoke wheels; draw it from the photo's angle. No badges |
| Flat-fronted extrusions looked like boards | Build a V nose from two halves angled back from a ridge; shear (not rotate) them up toward the sides so the lower edge points and the headlight sweeps up. `panel()` computes true face normals, so sheared frames shade right |
| The rpm readout made no sense over another machine's shot; a stamp lingered past a cut | Kit: `hud` keys fade the readout row; stamps take `dur` |
| The ending ("motornya terus nambah kencang") over a static cutaway read as a dead moment | Cut back outside: the scooter riding off with turning wheels and speed streaks while the readout holds the revs and the speed climbs; start the replay where the revs already hold |

| Cut | agy's main complaint | What changed for the next cut |
|---|---|---|
| v4 (43.3 s, 7/10, hook 7, "300K-650K") | Wants a BeAT in the first 2 s (the bebek opening was the user's choice); static scooter shot and ending; flat "≈ GIGI 4"; ratio 0,83 not 0,82; read "molor" as "motor" (not a typo); called the hook's delivery brighter than the rest of the same take | v5: speed streaks and turning wheels on both scooter shots, the ending rides off outside, a hit on "≈ GIGI 4", the ratio reaches 0,82, a louder bed |
| v5 (43.3 s, 6/10, hook 5, "40K-120K") | Both bikes on screen from frame 0 (its third time asking); "molor" in a title again read as "motor"; the side-view card's text too small | v6: the split-screen hook below; the title says "Panjang belt tetap" instead; card text 14/19 px under a shorter title |

| Problem | Fix |
|---|---|
| A contrast hook showed only the familiar thing (the bebek's pedal) for 3 s, and agy kept asking for the subject in the first frame | Split screen: the familiar thing in a rounded card on top (a second small SVG through its own camera, `.mt-inset`, keyed by `inset`), the subject parked below in the main SVG (a view box with the subject in its lower part). The card slides away as the narration turns to the subject and comes back on the loop line; streaks fade and the wheels park there, so the last frame matches the first |
| A word agy kept misreading on screen ("molor" as "motor") | Reword the title rather than argue: "Panjang belt tetap" |
| A marked difference (the struck-out pedal) sat under the caption pill | Measure both with `--eval` (`getBoundingClientRect`) and move the caption for that shot (`capTop` keys that snap as the caption text changes, so no caption jumps on screen) rather than reframe the subject into the title's fade |

| Cut | agy's main complaint | What changed for the next cut |
|---|---|---|
| v6 (43.3 s, 7/10, hook 7, pace "just right", "250K-600K") | A bebek's stepped revs against the matic's held note at 0:36 (third time); more mechanical sounds; a left-right split with a "TANPA PEDAL" badge; captions higher (already in the safe zone) | Delivered; the sound ideas offered to the user |


# Lessons from the fifth film (token listrik, Oct 2026)

A PLN prepaid keypad meter: the mechanism is mostly information (an encrypted token), so the film pairs a real
cutaway (shunt, microcontroller, relay) with a card for the part no drawing can show.

| Problem | Fix |
|---|---|
| Encryption has no moving parts | A card over the top of the band ("Di dalam otak meteran"): the 20 digits, a padlock and the meter's key, contents shown as ??? until it opens, junk when the wrong key or a typo "opens" it, the meter's 50-token memory for a reuse, and a verdict row; the camera holds the chip it happens in below the card |
| The house goes dark but the meter does not | A second SVG with only the LCD and LEDs, above the kit's lights-out overlay (z-index 3), its view box copied from the main SVG each frame, faded in with the dark key |
| The transcriber dropped the spoken "tit, tit, tit" and put the first heard word at 0.25 s, cutting the hook | Measure the bursts in the waveform and write those words into `voice/words.json` by hand before the timeline |
| The card grew under the caption pills | Keep the card compact (top 232 px) and check every stage's height in stills |
| A relay's own side wall hid its contacts from a three-quarter camera | Cut a notch in the near wall, the way a cutaway drawing does |
| Screw slots and LED legs failed the line check | Slots as closed outlines in the head's face plane; a solder dot where a leg meets the board |
| A tag near the right edge sat in the like/comment rail | The sweep caught it; frame that shot a little to the right |
| The "used token" stamp sat on the card's memory row, the very row that proves it | Stamp the token digits instead (a used voucher); keep the proof row clear |
| The caption pill (top 592 px) covered the relay in the wide inside shot for two cuts; the sweep only checked frame edges | Lift the box (`lift(box, 0.13)`) so the named part sits above the pill; `sweep-tags.js` now flags tags and stamps on a caption |
| agy asked to trim 0.5 s from a 3 s question shot twice | The speech there was continuous, so no trim; a stronger push-in (0.94 -> 0.86) gives the shot motion instead |

| Cut | agy's main complaint | What changed for the next cut |
|---|---|---|
| v1 (44.1 s, 9/10, hook 9, pace "just right", "750K-2.5M") | Captions higher (already safe); trim 0:05-0:08; show current on the shunt; a bold stamp for the reused token; a bass drop at the blackout, a chime when power returns | v2: thicker current, "SUDAH DIPAKAI!" stamp, drop and chime |
| v2 (9/10, hook 9, uniform, "just right", "500K-1.5M") | Trim 0:05-0:08 again; bigger payload text; micro shakes (they exist); "kode cek" for the typo; a shared-key icon | v3: stamp on the token, 25 px payload, "kode cek nggak cocok", inside shot lifted above the captions, stronger push-in |


# Lessons from the sixth film (galon dispenser, Oct 2026)

A top-loading water dispenser with a 19 L galon upside down on it. The mechanism is a still balance (the air's
pressure holds the column up) broken in gulps, so the film is about water levels, bubbles and slow motion.

| Problem | Fix |
|---|---|
| Research changed the mechanism: the drawn model (Miyako) has no probe; the galon's open mouth sits at the tank's water line | Draw the plain case and drop the probe; keep the patents that say where the level settles in NOTES |
| Clear bodies (galon, tank, glass) seen through each other | Back fill, the water cut at the live level (a clip path rebuilt per frame), bubbles, a light front fill, then the outline |
| The climax bubble had to let go on the spoken "blub" | Fit the slow-down: search the model's rate so its own first bubble after "buka" lands on the word; show it on the chip (GERAK LAMBAT 4x); slow further after the hit (8x) so the bubble climbs and the ripple spreads through the next line |
| In slow motion the bubbles still rose at full speed | Age everything (bubbles, the stream's fall, the bubble swelling in the mouth, ripples) on the model's clock, stored per timeline row |
| The film must end on the glass it opened on | Swap the glass level while the camera is inside; raise the opening level until the swapped glass never drops below 0 |
| The transcriber dropped a quick spoken "blub, blub" (0.20 and 0.11 s) | `pauses.soundMin` 0.1 in script.json: edit_take.py counts the bursts as words, no hand edits |
| Cutting a phrase out of a take to bring the hook forward | agy heard the splice (an energy and pitch jump between clauses); record new takes of the shorter line instead |
| agy: "no BGM" | The bed was 88 % under 250 Hz and 17 dB under the voice from 600 Hz up. mix.py's `bright` layer (0.15) puts it 8-11 dB under the voice where a phone plays |
| The climax gulp "thin" for three cuts, while louder than the voice | 96 % of it was under 300 Hz, which a phone barely plays. Split the voice out of `audio-nomusic.wav` (least squares on a voice-only stretch) and measure the sound above 300 Hz: blub `bass` now saturates the ring (harmonics at 250-700 Hz) with a smaller sub, soft-clipped; a bed drop (`dropFrom`/`dropTo`) under the setup line |
| The glass and stream sat behind the caption pill in every wide shot, and the hook's seat ring too | Wide shots a little closer and lower (`lift(shrink(box, 0.92), -0.15)`), the hook box lifted 0.2 |
| The 10 m card: labels under the pill, 1.5 s on screen, no real scale, "10,3 m udara" read as a height of air | A three-storey house (3.2 m floors) to the same scale, revealed word by word with the galon's 0.5 m bar, the bar labelled "maksimal", the card ending above the pill, the camera panning the subject right of it |
| "Dead pauses" at four points, though no narration gap was over 0.32 s | agy samples one frame a second, so a slow push-in reads as a freeze. Give each hold an event: a hard push, a move to the part being named (the tap on "buka keran"), a move in to the bubbles on "gantian" |
| A 2.9 s logo end card after the loop line | agy: it kills the loop (its first change, 7/10); the user agreed and dropped it. Brand the product instead: the kitabedah lockup printed on the lid's front |
| The badge rendered as a dark blob | The kit's `vector-effect: non-scaling-stroke` kept the logo's strokes at screen width; `vector-effect: none` on the badge |

| Cut | agy's main complaint | What changed for the next cut |
|---|---|---|
| v1 (41.2 s, 7/10, hook 6, "slightly slow", "35K-80K") | Paradox late; the loop line repeats "tiap ambil air"; no BGM; thin blub; card clipped and brief; faint streaks; four dead moments | v2: new take and hook, loop line "tiap kamu pencet keran", bright bed, bass blub, the house card, bold arrows, ripples, the bubble's track, framing off the pill |
| v2 (35.6 s, 7/10, hook 7, "75K-180K") | Question still late; "Kita bedah" filler (kept: the channel's signature); four still holds; blub still thin; show the push reaching the mouth | v3: a new take with the shorter hook, an event at every hold, the music drop and a bigger gulp, arrows up the mouth, 8x after the blub, our badge on the lid, the end card |
| v3 (34.4 s + 2.9 s card, 7/10, hook 7, "50K-150K") | The end card kills the loop; "Kita bedah"; holds; blub thin and high | v4: no end card; the gulp's audible harmonics; darker bubble outlines |
| v4 (34.4 s, 8/10, hook 8, uniform, "150K-500K") | "Kita bedah" (kept); jump-cut the natural pauses (the user's approved pace, kept); sub-bass on the blub (it has it); a more dramatic tap press; a ticking litre readout | Delivered |


# Lessons from the seventh film (wajan teflon, Oct 2026)

"Kok telur nggak nempel di teflon?": a two-burner stove with an aluminium wajan and a non-stick pan, a fried egg in
each, and two micro samples (bare and coated metal) under their own camera. The user's v1 note was about one detail
(the eggs drawn over the pans), and the 4x review then found a dozen more of the same kind.

| Problem | Fix |
|---|---|
| Both eggs and the wajan's oil were painted over the near wall and rim | Paint an open vessel's body first, then everything inside it clipped to the mouth (the rim's inner edge projected): the near wall then hides what is behind it. Far ear before the body, near ear after |
| The pan's inside was drawn for the far half only, so its red outside showed through inside at both sides | Draw every strip of an inner surface whose face looks at the camera: on a flared wall that is the far half plus about 26 deg round each side |
| Banded tones stair-stepped round the spun wajan and the coated pan | A gradient across the wajan's mouth; a continuous satin colour per strip (by its facing to the light) for the pan, each strip with a hairline of its own colour |
| The support ring's base fill painted the whole burner well white | The kit's `ringBand` fills its convex hull: pass `hole` (the inner top edge) and set `fill-rule: evenodd` |
| White slivers under the pan and in the support fingers' hooked ends | Hull-filled lathes and prisms: a material base fill in the part's own dark tone; prisms with hooked profiles filled with their visible faces and outlined on their true silhouette |
| The pan floated 2.7 mm above the fingers | Compute the resting height: the most the finger tops rise above the pan's underside, over the radii they share |
| Spatulas cut into the curved insides, the scratch spatula ran through the yolk, and two spatulas sat in one pan | Poses as data with a numeric check in the build: clearance to the inside and rim along the whole drag, over the egg wherever it is inside the white, and every point below the rim visible through the mouth (or it would be painted over the near wall). The wooden one leaves for the scratch |
| The scratch scene: a blade at floor height over the egg | The steel blade comes down into the free floor behind the slid egg (a pose search) and scrapes sideways along its own edge; its trailing corner cuts the bright line |
| The scratch line stayed a hairline in the push-in | The kit's `.iso-svg path { vector-effect: non-scaling-stroke }` outranks a one-class rule: `.tf-svg .tf-scratch { vector-effect: none }`, 0.7 mm wide, a little irregular; push in on it, then cut to the micro groove |
| An egg's side projected as a ruler-straight edge | A finer wobble in the outline, and seeds scored by their longest straight run on screen |
| The tear read as a zigzag icon and a stair-stepped strip | A crumpled lip riding up onto the blade (drawn after the spatula) and a ragged split in front of it showing the oiled pan, with white bits stuck in it; the spatula stays in the tear until the cut back, so the lip never floats |
| Honest magnification for the coated sample | Draw it at 2 um a unit (blasted Ra about 5 um, about 50 um of coating): its scale bar reads 20 um and its title magnification halves (450x); the bare sample stays at 1 um (1,300x) |
| Research rewrote three lines | "lubang" -> "lembah"; egg sticks because its proteins bond to the metal, not only by catching in the valleys; PTFE softens and fuses (sinters) at about 400 C, it never melts ("lumer" -> "melunak dan menyatu"); one scratch does not bare the metal ("kalau goresannya dalam") |
| The transcriber dropped the hook's "srrrt" | `pauses.sound: "srrrt"` in script.json |
| Brand on the product | The kitabedah lockup printed on the pan's outer wall, wrapped round the cone in 4 mm strips each mapped through its tangent plane (overlapping 0.25 mm so no seam shows), inked a step darker for the shaded wall, no tagline |
| The loop seam jumped: the end zoomed in, the start wider, the spatula elsewhere | The last keys equal the first: the same camera box, the spatula parked, the tear gone |
| agy asked for a "the flakes can be eaten" warning badge | Rejected: a health scare the sources do not support (flakes pass through inert), and no badges |

| Cut | agy's main complaint | What changed for the next cut |
|---|---|---|
| v1 (47.8 s, 8/10, hook 8, "just right", "350K-800K") | Molecule card contrast; the loop line repeated "di wajan biasa"; a bigger 400 C moment; trim the twist's pan | v2: the user's detail note and the 4x fixes above, the research script (new take), honest scales, loop line "kayak pas..." |
| v2 (45.1 s, 9/10, hook 9, uniform, "just right", "250K-600K") | A flake-danger badge (rejected); a visible scratch before the zoom (it is there, at 1 fps it can be missed); more contrast between primer and PTFE; a warning SFX; an on-screen question | Delivered |

## Lessons from the eighth film (ban tubeless)

| Problem | Fix |
|---|---|
| Round rubber drawn with the kit's tone bands looked stepped; tyres need a deforming (flat) shape every frame | A small mesh renderer (`tubeless/mesh.mjs`): a profile turned round the axle as quads, back faces culled, depth-sorted, satin-shaded in 20 levels plus a specular, neighbouring same-colour quads merged with a hairline of their colour, the silhouette from visible/hidden neighbours. The flat tyre is the same mesh with each section point deformed |
| A tyre drawn after the rim painted its bead (inside the rim) over the rim's inside, seen through the wheel | Never draw the bead segment; split the tyre into far and near halves so the rim and spokes paint between them |
| An ellipse section cut at the rim width made a mushroom tyre; the first rim profile had its flange on the wrong side | Build the section from the bead seat up: flange inner face, lip, then a cubic lower sidewall meeting the lip at about 45 deg, a half circle crown |
| A 2.8 mm nail is a speck in a whole-wheel shot | Draw it 1.6x on the road (true size in the micro view), a yellow ring and a PAKU tag while it is the subject |
| The oblique 3D cut face read as a black blob (the cavity is most of a tyre's section) | A flat section card (the token-film card layout): the tyre on its rim, liner and bead lit on cue, pressure arrows |
| Research found no leak rate or time to flat | No clock labels with times; the readout only shows direction, labelled "dipercepat" where time is compressed. Hedge advice the sources disagree on ("jangan buru-buru cabut", "biasanya masih sempat") |
| Arrows drawn in a layer under the tread were hidden by it; SVG markers lost heads behind the nail | Draw over-the-face annotations in a group that paints after the layers; draw arrowheads as triangles |

| Cut | agy | Change |
|---|---|---|
| v1 | 8/10, hook 8 | first render |
| v2 | 8/10, hook 8 | curiosity-gap headline; "terus keluar" flash cut to the flat wheel with air from nail, bead and nipples |
| v3 | delivered | squeeze arrows on "meluk rapat-rapat"; declined an OEM badge (user rejects badges) and a 3D bead zoom |

## Lessons from the first affiliate film (Corkcicle Canteen, keranjang kuning)

Built on the anatomy-reveal 3D kit (github.com/annnguyentt/anatomy-reveal-skill: convex parts, a free root, slide and hinge groups, `apart` explode, adaptive motion blur). Narration, captions and sound came from this pipeline. Project: `ProjectIG/corkcicle/NOTES.md`.

| Problem | Fix |
|---|---|
| The user: "are you sure it looks like that? i think the shape is a bit off" (a pyramid shoulder, a hidden neck, a straight body) | Measure the maker's transparent product PNGs row by row (canvas alpha, in the browser pane; Shopify lists them at `/products/<handle>.js`). The real Canteen narrows about 15% to the base, has a rounded shoulder, a 25 mm white neck and a 43 mm cap with a dark band. Screenshot impressions were wrong twice; the pixels were right |
| The wordmark came out mirrored | In the reveal kit +x is the viewer's left at yaw 0: decal `u` reads down the face, `v` points to the face centre. Check every text decal at 10x |
| Camera keys that omitted channels let focus and panY interpolate over 7 s with a whip ease | Write every camera key with every camera channel; each object channel gets its own hold keys |
| A tapered shell needs tilted thin plates (prisms along their normals) | Loft rings of the same facet directions; pull the plate sides in by t·tan(dihedral/2) and lift each tier by t·tan(angle to the tier below) |
| The explode opened all three walls within 0.1 s | Stagger the wall delays (0.1 / 0.42 / 0.74) and key `apart` in steps on the words ("satu lapis" opens the white wall, "tapi tiga" the steel ones) |
| A second object parked off-scene sideways showed up at the top of an orbit | Park it 2 m straight down: it leaves the frame downward from every camera angle |
| agy: hook 4/10 for a CAD burst opening | A contrast from frame 0: the familiar plain plastic bottle sweating in its puddle beside the dry product, with the whip on "Botol ini?". It pays off again on "meja tetap kering" |
| agy asked for foley that was already there | Measure each hit against the voice above 300 Hz in its 0.25 s window; v1's drips and click were 11-17 dB under. Aim for -8 to +3 dB |
| Heat transfer had no picture for 6 s | Wavy arrows in object space, projected every frame onto an SVG overlay: they reach the wall, push into the vacuum gap, bounce with sparks; a "ruang hampa" tag in the gap |

| Cut | agy | Change |
|---|---|---|
| v1 (34.3 s) | 6/10, hook 4, "slightly slow", "3K-15K" | v2: the contrast hook, heat arrows and louder foley. Kept the 1.0x pace (the user's rule) and the "kopi panas 12 jam" selling point |

## Lessons from the ninth film (kerupuk mekar)

A kerupuk thrown into a wajan of hot oil, then the micro view: starch softening and water boiling to steam, plus a
drying-yard twist. Project: `ProjectIG/kerupuk/NOTES.md`.

| Problem | Fix |
|---|---|
| agy's hook score stayed at 3-5/10 while the opening framed the whole wajan with a small kerupuk at its edge (a "cartoon wok", nothing happening) | Open close on the subject itself (a third of the frame), already falling, against the most attractive backdrop: the near rim, so the golden oil sits behind it. Track it down with two view keys (`ease: "in"`, like its fall), hit on the impact word, pull out to the pot, then push in for the transformation. End on the same close box so the loop is seamless |
| The first close shot sat over the neighbouring burner: a black grate filled the frame | Pick the impact point by projecting candidate rim points and taking the one lowest on screen (the rim nearest the camera) |
| A tumbling disc spent most of the fall edge-on (a sliver) | Keep the fall to a gentle wobble (0.75 rad); spin it hard only after the bounce |
| The puff read as "2D vector scaling", and a white disc in oil looked like a fried egg white | Curl it as it puffs (a saddle plus five ruffles at the rim) and shade the top facet by facet (10 rings x 72, 24 levels, merged per level). Six rings and 12 levels showed a tone staircase |
| agy kept asking for "ASMR crunch layering" on "kriuk" | A `crunch` kind in `mix.py`: a broadband crack over a woody knock and a 62 Hz thump, then 80 micro-fractures thinning over 0.3 s, plus grit. Use it with `impact` for the sub drop and a smaller second crunch 0.3 s later |
| Research: the real puff takes 10-20 s | The hook's puff is labelled "dipercepat"; the user's "slow motion" climax could not honestly be slow motion |
| A shared render lock appeared (`~/.claude/render-lock.sh`, two slots across all chats) | Wrap every heavy render: `render-lock.sh run "<chat>" "<what>" -- node record.mjs ...` |

| Cut | agy | Change |
|---|---|---|
| v1 | 6/10, hook 5 | first render |
| v2 | 6/10, hook 5 | the throw off the rim ("TAK!"); loop line "Padahal tadinya..." |
| v3 | 5/10, hook 3 | bantat close-up; a harder hit on "mekar" |
| v4 | 5/10, hook 4, "5K-25K" | delivered: the close opening, the curled puff, the crunch. Kept "Kok bisa? Kita bedah" and the twist question that agy calls filler (house style, and the user asked for the twist) |

## Lessons from the tenth film (setrika)

A classic chrome-and-black dry iron cut open to its bimetal thermostat. Project: `ProjectIG/setrika/NOTES.md`.

| Problem | Fix |
|---|---|
| The first model (white shell, blue tube handle) read as a generic iron | Measure the real product's side view in the browser pane: the maker's PNG, canvas pixels column by column, scaled by the soleplate's length. The rebuild got the chrome cover, gold trim, black handle loop with the opening, big dial and red lamp right, and it reads as the iron Indonesian homes have |
| A handle loop with rounded rims | A side profile (x, z, fillet radius per vertex) resampled by arc length. One quad mesh runs along it by rows round the rim, plus the flat face as one path; two halves (y <= 0, y >= 0) so the near half lifts away with the cut |
| `k.extrude(ring, z, height)` drew the trim 37 mm tall | Its third argument is a height, not a top z |
| The pin went through the closed blade by 0.2 mm | The drawing took the strip's height at its last point, not under the pin. The figure and the timeline must use one formula for every threshold |
| The contact opening (1.5 mm) was too subtle for laymen | Chunkier contacts; a moving dashed current along the blades that stops dead when they part; a spark at the opening; a yellow "JARAK" marker for the dial's change |
| agy: the 2D card "looks like a slide" | No panel: lay the strips on the film's own surface (the ironing board's pattern) with a soft shadow |
| agy: the twist line ("Setrika nggak pernah tahu suhu") played over a pull-out | Keep the camera on the mechanism through the twist and punch in on its key word; cut back to the hook's shot only on the loop line |
| A static first frame | Open tight on the one glowing thing (the red lamp in black plastic), push in to the "tek", then pull out to reveal the product. End on a wider version of the same box, pushing in, so the loop continues the motion |
| Hysteresis was invisible | The readout's spark trace from the first heat-up on (the sawtooth), with the snap points as guides; idle before and after the cut back |
| The kit's lights-out overlay dims everything, including a lamp that should glow | Do not use `dark` for "the lamp glows in the dark"; frame the lamp tight instead |
| agy scored the same film 8/10 (v1), then 6/10 (v2), repeating requests v2 had already met | Judge by the frames; treat a single score as noise |


## Lessons from the eleventh film (gelas retak)

A drinking glass on the galon film's dispenser cracked by hot water, with a 14x slice of its wall. Project:
`ProjectIG/gelas/NOTES.md`.

| Problem | Fix |
|---|---|
| A kitchen scene with a kettle needed a hand to pour | Reuse an earlier film's figure that pours by itself: the galon film's dispenser and its hot tap (the project copied without its outputs) |
| An invisible stress (the inside pushes, the outside pulls) | A second camera 14x on a slice of the wall seen from above: temperature bands from red inside to pale outside, a dashed ghost for how far the hot layer wants to grow, push arrows in, pull arrows out, a meter of the outside's pull rising to its dashed limit. The crack starts where the model's pull crosses that limit, on the spoken "krek" |
| Strokes too thin in the 14x camera's group (`vector-effect: none`) | Stroke widths in SVG units, scaled for the zoom |
| Six dashed ghost bands were noise; a scratch drawn as a chevron read as an arrow | One inner overshoot ghost plus dashed outer end lines; the scratch as a nick and a scuff |
| The readout jumped to 62 C the instant the water touched | A contact temperature from the two effusivities (about 60 C at first touch, rising to the water's 90 C over about a second) and the wall by erfc: the inside-outside difference reaches about 50 C at the crack, inside the research's 40-55 C range |
| The first script overclaimed ("kenapa gelas tahan panas aman?") | Re-recorded as "nggak gampang retak", with the glass named (borosilikat); the caption hedges: not always, not crack-proof, not every "tahan panas" glass is borosilicate |
| agy v1: the slow pull-out on "Kok bisa? Kita bedah" (3-5 s) was dead air | Pull out fast to show the glass did not fall, then dive the camera into the crack on "Kita bedah" (the box interpolated linearly, so the zoom accelerates) and cut to the slice on a flash |
| agy v1: "beda suhu" was confusing | Say which difference: "°C beda dalam–luar". Beside a longer clock label the unit wrapped onto the meter: 14 px, `nowrap` and the clock's letter-spacing .04em in the project's CSS; measure both boxes with `--eval` |
| The ghosts draw the growth about 400x larger than life | The chip says "gerak lambat · dilebihkan" from the first ghost on |
| agy v1: the climax crack sound was thin | A `glasscrack` maker in mix.py. Alone it sounded dull (3/10); layered at 0.45 under crunch, clink and impact it scored 9/10 as a glass crack. A/B sound effects with agy in short files before a render, and expect its single scores to swing (the same file got 8 and 3) |
| agy wanted a brand ("Pyrex") to anchor "borosilikat" | Not all Pyrex is borosilicate. The titles carry the everyday word instead: "Gelas biasa vs *tahan panas*", then "Kaca tahan panas: *borosilikat*" |
| agy's separate critiques swung (v1 8/10, v2 7/10) while repeating notes v2 had already met | Compare cuts side by side with `scripts/compare.py --project DIR A.mp4 B.mp4`: both files in one agy call, a forced choice plus scores per part, run in both orders at once. v3 beat v1 9-7 both ways, v4 beat v3 9-8 and 9-7, and both orders named the same remaining issue each time, which made it worth fixing |
| The practical tip at the end had no picture, and the camera went back to the cracked glass, which then had to reset to whole for the loop | Run the model with the tip applied: the same slice with the glass starting at 45 C (rinsed warm), so every difference scales by (90-45)/(90-28) and the meter stops at 70 % of the crack line. Never return to a broken state that must reset for the loop; cut to the opening frame on the loop line instead |
| critique.py with `--before` scored the same v4 file 6/10; without it, 9/10 | `--before` asks whether each earlier top change landed, and a note declined on purpose ("Kita bedah", the readout, a brand name) comes back as unmet every time and drags the score down (gelas v1 8, v2 7, v4 6, all with `--before`). Score a cut without `--before`, and pick between cuts with compare.py |
| The side-by-side shot ran to both screen edges, the right slice under TikTok's profile avatar | Pad that box (0.1, not 0.02); arrows and meters drawn outside the parts it measures need room too. Check the rail zone on a real frame (x > 470, y 480-860 of 540x960) |


## Lessons from the refinement pass (16 Oct 2026: every overnight film was rushed)

The founder watched espresso v3 and called it "waaay too fast", especially "when it zoom out and like dissect each part". Opus 5.5 max refiners then reviewed espresso, meteran-air, galon-malam and pompa-air, and all four had the same faults, though every whole-film agy critique had called the pace "just right". The founder also said there is no length limit: "if the video will make the lenght longer so be it".

| Problem | Fix |
|---|---|
| The reveal after "Kita bedah" was one burst of 0.6-3.2 s: panels slide off while the camera dives, with nothing named (espresso 0.8 s, meteran-air 0.6 s, galon-malam 0.65 s, pompa-air 3.2 s). agy, judging timing alone, asked for 4.5-8 s | Stage the reveal like the Corkcicle film. First the shell lifts and hovers, then the inner layer comes apart. Each part gets a name tag held about 1.5-2 s, with a slow glide between them. Make room with longer pauses in the narration (speech stays 1.0x), or with new lines in a full re-take |
| Snap camera moves everywhere: 11 in 17 s on meteran-air (one every 0.75 s), whips at 1.2, 14.6 and 21.5 s, and pull-outs at the exact moment of the climax hit (pompa-air's JEGREK and TEK) | Glide with eased log-zoom moves, or make a hard cut. Hold the camera on the mechanism through the hit, and pull out only after it lands |
| Name tags on screen for 0.6-1.2 s, or popping on all at once (meteran-air's 4 dial tags) | Name parts one at a time, in reading order, each held long enough to read twice |
| Half the story never drawn: galon-malam's hot tank ("pemanas nyala-mati"), pompa-air's water in the pipe ("tekanan air di pipa") | Every spoken mechanism needs its own picture. Check the script line by line against the frames |
| Flat or simplified hero parts at 4x: a 2D pressure switch without rivets or terminals, gears that read as spools, a tank cut that reads as a flat aquarium box | Build the hero part in true section with its real small parts (rivets, terminals, threads, pins, teeth) and check it at 4x |
| Captions or HUD labels covering the subject (galon-malam's pill over the top tank for 8 s, pompa-air's "OFF 1,8" under the mode chip) | Frame the subject above the caption band; sweep every frame for labels under chips and pills |
| agy's whole-film critiques missed all of this: it samples about 1 frame a second, so a 0.6 s reveal is one or two frames | Judge pacing with `ProjectIG/briefs/tools/timing_agy.py`: timing, animation and detail only, against the Corkcicle film, with a 10 fps frame strip of every fast moment. Its "rushed" verdicts on the first cuts matched the founder's. Treat it as a diagnostic, not a bar: on espresso its "seconds needed" grew with whatever it was shown (a 14.5 s take-apart got "needs 25-28 s"), and it described things the film didn't show. Choose the cut with `compare.py` (both orders) and confirm in 10 fps frames that every move ends in a hold. Espresso v5's frame-to-frame motion was 1.8x the Corkcicle's median; v3's was 6.6x |
| agy stores a copy of every attached video in `~/.gemini/antigravity-cli/brain` (40-90 MB per call), 1.5 GB an hour with four refiners, which filled the disk | `agy.py` now attaches a 540-wide copy of any video over 8 MB (`shrink_refs`, cached in /private/tmp/agy-small, about 11x smaller) |

## Lessons from the twelfth film (sabun cuci piring)

A greasy plate leaning in a steel sink under a wall tap, a drop of dish soap, and a 700x cut sample of the plate's
glaze where soap molecules roll the oil up. Project: `ProjectIG/sabun/NOTES.md`.

| Problem | Fix |
|---|---|
| A plate leaning in a sink, posed by eye, rested on nothing (its upper rim stood 15 mm above the bowl's edge) | Solve the pose: the lower rim's underside on the floor and the upper rim's back on the drafted back wall; check the contact height is below the bowl's edge |
| The bowl's front rim must hide the plate's lower part | Draw everything inside the bowl clipped to the mouth's outline. A stream falling in plain view is drawn in one piece: split at the mouth, it showed a seam |
| The product was assumed to be a bottle | The maker's page showed the refill pouch, which is what homes buy. Draw that, measured from the photo's alpha (here a 0.653 rectangle). When another agent is using the browser pane, open your own tab (`tabs_create`) for the scan |
| Oil as flat translucent blobs read as "flat graphic" (agy: hook 7) | A radial amber gradient, two glints (one sliding along the edge), fried-batter crumbs and sambal specks, water beads sitting on the oil; the streaks bend round each patch |
| How soap lifts oil off a surface | Roll-up as a circular cap of fixed area whose contact angle goes from 20 to 180 degrees, then it leaves with the water. The molecules' tails are clipped to the oil once they arrive, so none poke through a thin film. A film-only card names the head and tail, each lit as it is spoken |
| The narrator said "Piringnya bersih" while oil still sat on the plate; both compare orders flagged it | Keep the off-screen subject's clock running during a cutaway: the plate cleared while the film was in the micro view, so the cut back lands on a clean plate on "bersih" |
| A twist after the climax felt like an appendix (both orders) | Bridge it on screen: foam piles up on the clean plate while the question is asked, and the camera pushes into it before the cut to the micro bubble. v5 then beat v3 9-7 and 9-6 |
| The wide shot's product touched TikTok's button rail | Measure the real frame against x 470, y 480-860 and shift the box (here 8.5 % of its width) |
| The disk fell below the shared 30 GB floor | Ask the coordinating session and hold the video render; stills and the audio mix go on. Resume on its word, with `df` before each render |
| Narration felt rushed even at 1.0x: `edit_take.py` took each pause's punctuation from the last word ENDING before the pause. The transcriber drops most commas, and its word ends run into the pauses, so many sentence and comma pauses got the 0.10 s inner gap (meteran-air v3 lost most of them) | Fixed in the shared script (16 Oct, found by the meteran-air refiner): the word before a pause is the last word that STARTED before it, and its punctuation comes from the script's caption, aligned token by token. `--dry` prints every planned pause. A hold key with punctuation ("kecil.") matches only that word |
| 3D-kit blur renders wrote 1.5-2 GB of JPEG sub-frames per cut (PNG: about 10 GB), and every new cut added more; the disk ran under its floor | `ProjectIG/briefs/tools/render_pipe.mjs` (16 Oct, by the pulpen refiner): it shoots the same sub-frames, decodes each to raw RGB in memory, sums them into one frame buffer and streams each frame's mean into x264 (CRF 15, slow). The only file written is the mp4, about 1 MB per second. Against the JPEG path: SSIM 0.996, PSNR 46.8 dB. It stops under a free-space floor (--floor-gib) |
| The SVG kit's camera tweens the viewBox linearly, so a big push-in (remote-tv's x33) crawls and then lunges. The scale changes slowly at first, then very fast at the end, which read as a snap zoom | Interpolate zoom in log space (the box's width on a log scale, its centre following), so the apparent zoom rate is even. The meteran-air, pompa-air and remote-tv refiners each did this in their own film on 16 Oct. For a scale jump that is very large, use a true 0.24 s whip instead |
| The refinement pass (16 Oct) answered "too fast" by inserting silences into the narration: meteran-air v5 45 % silence with pauses up to 2.9 s, pompa-air 43 %, kompor-gas 37 % with a 6 s pause, espresso v7 0.85 s gaps between "tangki, pompa, …". The founder: "too much delay … it should be continous". The viral matic v3 has 13 % silence and no pause over 0.46 s | The narration stays continuous (0.27 / 0.17 s pauses, one climax hold at most 0.5 s), and the picture keeps up with the words. "Too fast" was the camera and an unnamed burst reveal, not the voice. See `master-timeline.md` and gate with `scripts/tempo_gate.py` |
| The top fade looked "rough" with visible edges, worst on galon malam's night scenes (founder, 16 Oct): a solid white band to 68 % of 300 px, then a short linear ramp (Mach bands at both knees), and the figure's night tint sat *under* the fade, so the band stayed paper white over a dark picture | Kit default: an eased smootherstep ramp over 340 px, solid only to 44 %, at z-index 1, so every tint or dim layer (z-index 2) covers the band like the paper around it; the unit and the spark baseline are translucent and follow `--ink`; galon malam drives `--ink` from its night keys (light text while the night is deep). A fixed night colour in the band (tried) was wrong as soon as the tint lightened mid-film. Check the top band at full size on the darkest and lightest moments |
| The line check printed "line ends: 0" on a figure that draws its texture lines with its own classes (tabung-gas, 16 Oct): it had matched no `.iso-line` and checked nothing ("0 of 0 ends on 0 lines") | `drive.mjs` "lines" now fails when no line matches. Pass `--select` with the figure's own line classes; read the "of N ends on M lines" part, not only the 0 |

## Lessons from the Mac remake of pompa-sumur-dalam (v5, 17 Oct 2026)

The founder rejected the server's films ("this is really bad"; "not as detail, not as smooth as our video generated by
this mac"). This one had passed agy at 8/10. Project: `ProjectIG/pompa-sumur-dalam/NOTES.md` (v5 section).

| Problem | Fix |
|---|---|
| A 40 m cutaway in dark browns read as murky flat bands with hairlines on a phone | Light strata, boundaries that wave a few hundred mm, and texture at three scales faded by zoom (`ground.mjs`, `lod()` in `live.js`): coarse laminations and lenses always, pebbles and cross-beds under about 12-18 mm/px, grains and packed stones under about 3-5 mm/px, cobbles only far out (close up they read as eggs). One path per texture class, drawn in the section plane's own `matrix()`, holes cut by one clip path: 1.8 MB for the whole face |
| A dense texture zone shows its rectangle | Fade the density over 260 mm at its edges and size it from the camera's frame at the zoom where the fine layer shows |
| Thin parts vanish in wide shots (a 4" casing is 3 px at 36 mm/px; agy: "the casing is missing", "no mata jet") | Draw them as level-of-detail bands faded in by zoom: the casing 12 px wide with its sockets, the ejector and the submersible as silhouettes at its foot |
| A part drawn as flat colour blocks in section read as a block diagram | Build it as a casting: even walls, a window between tubes, bare-metal cut faces with specks, the painted back half (top and side faces) behind the cut, every bore a hollow shaded with a smooth gradient, threads at the sockets, brass parts separate (`ejector.mjs`) |
| Strip-shaded concave walls fell into four tone bands (a staircase on a big well) | One linear gradient across the screen from the kit's continuous light score (`innerHalf` in `scene.mjs`) |
| Stacked impellers read as cake plates | Cut the front half of each top shroud away so the curved vanes show (the catalogue convention), whole impellers in the back halves of their bowls |
| Motion median 0.0021-0.0026 (4-5x the Corkcicle): long glides of x30-x90 into and out of a deep well, plus detailed texture moving with them | Make every zoom over about x3 a cut on a spoken word ("Tapi", "Di sumur", "mata", "Dorongan", "ngedorong"), hold still between, calm pulsing overlays: 0.0011. Measure per second (median scene score per 1 s window) to find the hot spots. **Superseded the same afternoon:** the founder prefers blurry glides (mesin cuci lessons below); keep glides calm and land them on words rather than cutting |

## Lessons from mesin cuci 2 tabung (Mac, 3D kit, 17 Oct 2026)

A Sharp-class twin tub whose spin basket bangs "DUG" and walks the machine across the bathroom floor. agy gave v1 8/10;
a fresh Opus judge (opus_review.py) gave it 5/10, and its points held up frame by frame. Project: `ProjectIG/mesin-cuci/NOTES.md`.

| Problem | Fix |
|---|---|
| The climax motion was true to scale and invisible: a 9 mm swing at zoom 3 is a few pixels, and it hit the wall behind the basket | Put the hit where the camera sees a gap close (here the slot between the basket and the tub's cut edge, seen from the front), push in on it, and light the wall's edge and shade the gap with an overlay until contact |
| An inner tub "was missing": white beside the white basket, and with its whole near half cut away the rest hid behind the basket | Give it its own material (grey plastic) and cut only a quarter away, so it stands round the basket on both sides of the opening |
| The brake read as a glow: its pads sat on the drum's far side, and nothing moved | Check which side of a round part the camera sees before placing a mechanism. Move it to that side, make it move (a 7 mm slide onto the drum), tie the cable to the lever, and send a pulse down the cable when the lid opens |
| Readouts like "+17 cm" and "goyang 9 mm" came from our own model's made-up parameters; the judge flagged them as invented measurements | Show only sourced numbers; say the rest in words ("bergeser", "goyang makin lebar") |
| The Opus judge called about 5 s of blurred camera glides a major issue, so v2 cut on words instead | The founder preferred v1's glides: "i like blurry glides better ... always do blurry glides". Keep calm motion-blurred glides between shots; the judge's prompt no longer marks them down. For the rare hard cut, land it on a frame boundary (`F = t => Math.round(t * 30) / 30`, keys at F(t) - 0.001 and F(t) with a step ease), so no frame's sub-frames blend two shots |
| Digits and titles ghosted ("1.2⁸0 rpm", two titles at once): the label changed between a frame's motion-blur sub-frames, which are averaged | Read the label band and the caption at the frame's start time (`Math.floor(t * 30) / 30`) |
| Laundry dropping 8.6 m into a top view left onion-skin trails | Park things that drop into view low (3 m), slow the drop, and count their travel in the sub-frame planner |
| The machine's feet and the floor sat under the caption pill in the wide shots, hiding the walk | Frame wide shots with the floor contact above about y 600 of 960, and check with stills before rendering |

## Lessons from the server's klakson v9 and kopling v7 (17 Oct 2026)

| Problem | Fix |
|---|---|
| The founder found both "too stiffs": following the old Opus prompt ("long glides read as not smooth"), klakson had moved to hard cuts with one locked camera per shot and pre-rendered still pictures of the bike, and kopling to cuts instead of glides (motion median 0.0003) | Continuous animation with motion blur, like the Mac films (mesin-cuci v1, corkcicle, espresso): the camera drifts inside every shot and glides between shots, the parts keep moving, everything goes through the 3D kit's sub-frame renderer. The judge's prompt now flags stiffness instead of glides, and the server's produce.md says so |
