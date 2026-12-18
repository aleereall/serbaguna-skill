# Rigging a character for code-driven video

How to give a character a body that moves on a timeline, with no animation software in the loop for the 2D case. The runnable example is **Bolt**, a dummy robot in [`kits/mascot-puppet`](../kits/mascot-puppet/). It is drawn from shapes, so there are no art files and no one's character to worry about.

![Bolt rig sheet](../kits/mascot-puppet/preview.png)

Open [example.html](../kits/mascot-puppet/example.html) in a browser to see it live, or render it again with `node scripts/render-video.mjs kits/mascot-puppet/example.html --stills 0 --png --stills-dir out/puppet`.

## Pick a rig

| | A. 2D layered puppet | B. 3D in Blender, exported to GLB | C. Procedural 3D in Three.js |
|---|---|---|---|
| Built from | about 30 transparent PNG layers on one canvas, or shapes in code | model + armature + shape keys | code only, no model file |
| Motion | tweened joints | animation clips + morph targets | a table of poses + a pose player |
| View | almost always front | any, camera can orbit | any |
| Face | swap eye / brow / mouth layers | shape keys (morph targets) | a small canvas texture redrawn on change |
| Render cost | very low | medium (EEVEE seconds per frame) | low to medium |
| Use when | a host in the corner, listicles, talking head | story characters interacting with props | PS1 / low-poly looks, characters you want to change from code |
| In this repo | **runnable example** | guide only | guide only |

Rule for all three: **every motion is a function of the timeline time `t`.** No wall clock, no `requestAnimationFrame` state, no unseeded randomness. Then rendering twice gives identical frames.

---

## A. The 2D puppet

### A1. Material
- One canvas size (we use 2048 × 2048 for art files). Every layer is an RGBA PNG already aligned to that canvas, placed at (0, 0). No per-layer offsets.
- Layers: `body`, `head`, one set each of `eyes_*`, `brows_*`, `mouth_*`, then arms. A jointed arm is two layers: `arm_*_upper` and `arm_*_lower`.
- **L and R mean left and right on screen**, not the character's own left and right.
- Exactly one eye state, one brow state and one mouth is visible at any time.
- A `layers.json` records draw order (bottom to top), pivots, anchors, the viseme map and the blink sequence.

Draw order: `arm_upper` (**behind** the body, so the shoulder seam stays clean) → `body` → `arm_lower` and hand (in front) → `head` → `eyes` → `brows` → `mouth`. Bolt does exactly this in `draw()`.

### A2. Making layers
1. Make one character sheet (hand drawn or generated): front view, half body.
2. Cut each part out with a background remover. Anime styles need an anime-trained model.
3. Align every cut-out to the same canvas in code, never by eye.
4. Derive new layers from existing ones where possible: a raised arm is the pointing arm rotated about the shoulder; a one-eye wink is the eye layer split at its midpoint.
5. If you use baked shadow layers, regenerate them whenever a layer changes.

### A3. Pivots
All in canvas pixels:

| Pivot | Moves |
|---|---|
| neck | the head with its eyes, brows and mouth (test at ±10°) |
| shoulder L / R | the upper arm |
| elbow L / R | the lower arm. **A child of the shoulder**, so it rotates with it |
| root (hips) | breathing and body sway |

Test each pivot by rotating ±10°. If a gap opens at the joint, the pivot is wrong or the layers overlap too little.

### A4. A jointed arm is two numbers
Each arm is `[raise, bend]` in degrees (see `armPoints` in `puppet.js`):
- `raise`: 0 = hanging, 90 = straight out sideways, 180 = straight up.
- `bend`: elbow, relative to the upper arm. Positive curls the forearm upward.
- Clamp `raise`: below about −15° the upper arm disappears behind the torso. For crossing motions, bend the elbow instead.

Useful presets (`[raise, bend]`): `rest [0,0]`, `relaxed [6,22]`, `open [28,38]`, `out [70,0]`, `present [52,-38]`, `wave [150,28]`, `shrug [42,52]`.

Use a hand-drawn pose (pointing, thumbs-up) **only when the hand shape matters**. A jointed forearm has a single open hand.

### A5. Outline and shadow
- Put the outline on the **whole silhouette**, not per layer, or seams show.
- Bake shadows into their own layers. Browsers drop CSS masks and filters while a child is fading, which turns arm shadows into grey blocks.
- Because of the silhouette filter, **layers inside the rig must be fully opaque.** A half-transparent arm looks like a dark grey limb. Layers are on or off.

### A6. How arms move (the rules that make it look alive)
Arm motion never teleports and never cross-fades:
1. Anticipation, 3 frames: the old arm pulls back about 6% of the swing.
2. The old arm swings 45% toward the new direction in 3 frames (ease-in).
3. **Swap the layer on the fastest frame.**
4. The new arm starts at −55% of the swing and settles in 10 frames with an overshoot (back-out, about 1.8).
5. The body squashes 0.985 then 1.01 over 3 frames and leans the way it looks. The head leads by 4 frames.

For jointed arms: the shoulder leads, the elbow follows 2 frames later with overshoot, 7 to 14 frames depending on the angle. A held arm still sways gently (shoulder ±1.2° over 2.3 s, elbow ±2.5° over 1.9 s).

Timing: change pose at phrase or item boundaries. Hold 0.5 to 1.2 s while listing, up to 2.0 s otherwise, **never over 2.5 s**.

### A7. Idle: never a statue
Always running:
- breathing: scale Y 1.000 ↔ 1.014 every 1.4 s
- body sway ±0.9° every 2.9 s
- head sway ±2.4° and 6 px every 1.7 s (different periods so they do not sync up)
- **talking head:** a small 9 to 15 px hop plus ±0.8° to 1.6° tilt on each syllable nucleus, alternating direction. Without it a character does not read as speaking on a phone.
- blink: half → closed → half → open over 4 frames, every 2.4 to 4.6 s (seeded). `Puppet.blinkAt(t, seed)` does this.

### A8. Lip sync: one mouth per frame
Input: per-letter or per-word timing from your TTS.
- Map letters to visemes: `a` → wide; `i e y f v` → E; `o` → O; `u w` → U/W; `m b p` → closed; others → small open.
- **One frame = one mouth.** Pick the most open shape among the letters that overlap that frame (vowels beat consonants; TTS letters are often 20 to 80 ms, shorter than a frame).
- Gaps shorter than 0.16 s stay small-open; longer gaps close the mouth.
- Hold each shape at least 2 frames. A closed mouth no longer than 3 frames while speaking, or it looks frozen.
- Smile 0.12 s after the last utterance.
- **QA:** fail if the mouth is closed or flickering for more than 4 frames inside a voiced stretch.

The example does the simple 3-level version: `Puppet.mouthTrack(words, fps, totalSec)` and `Puppet.mouthQA(levels)` (tested in `tests/puppet.test.mjs`).

### A9. Traps
- Tween libraries may shift the **entire** timeline when something is inserted at a negative position, delaying the whole video against the voice. Clamp every position (`Puppet.clampPosition` is the idea; clamp times too).
- Filters and masks vanish while a child fades: use baked shadow layers.
- A fading arm inside a filtered rig looks dark grey: on or off only.
- Lip sync that merges short letters into the previous segment can close the mouth for a whole phrase: compute per frame, not per segment.

---

## B. Blender armature to GLB (guide)

The recipe that worked for a chibi character:
1. **Skeleton:** `root → hips → spine → chest → head → top`, plus per side `upper → fore → hand → tip` (arm) and `thigh → shin → foot → toe` (leg). Each bone is built from two joint points and a parent.
2. **Weights:** bind by region with smooth curves (`smoothstep`) instead of hand painting. Clothing splits into hips / chest / spine by height; sleeves bind to the upper arm by their source part, then smooth for about 18 passes. The head and everything on it (eyes, brows, mouth, hair) binds 100% to the head bone. If any part has no binding rule the script stops with an error, so nothing is forgotten.
3. **Face:** shape keys on the head (surprised, worried, happy, mouth shapes). Flat black features get high roughness so they do not catch a highlight when the head turns.
4. **Poses:** a dictionary `D[bone] = world delta matrix` and an `apply(D)` that sets it on the rig. Hands to a target use IK.
5. **Export:** `.glb`. Blender renders pictures, not the final video; assemble in your video tool.
6. **In Three.js:** load the GLB, apply a 3-step toon material, drive animation clips from `t`, drive the face through morph targets, blink for 4 frames.

Cost reference from a pilot: a busy living room plus a phone-screen stage, EEVEE about 2.3 s per frame, so a 63 s video took about 75 minutes to render. Every shot should move from the first frame; a static camera makes a clip feel dead.

*No code for this part is shipped yet.*

---

## C. Procedural 3D in Three.js (guide)

The character is built from code, about 1.75 m tall, facing +Z, feet at y = 0, **no model file**.
- **Joints:** `root → hips → spine → chest → neck → head`; arms `shL/shR → elL/elR → handL/handR`; legs `hipL/hipR → kneeL/kneeR → ankleL/ankleR`. Use the same joint names for every character so one `POSES` table works for all.
- **Poses:** a table of Euler angles per joint (`idle talk wave point present explain count shrug think cheer shock …`), each mapped to a meaning (greet, point, reveal, explain, count, doubt).
- **Base stance:** a relaxed posture (hip tilt 3°, weight on one leg, knees slightly forward) that every pose inherits. Two straight poles look stiff.
- **Face:** a 128 × 128 canvas texture redrawn only when the state changes. Lip sync overrides the mouth while talking.
- **Pose player:** anticipation, overlapping action, weight shift, spring physics (earrings, hair strands, coat), eyes leading the head.
- **Body language limits:** head turn ±25°, roll ≤ 3°, resting arms 11° from the body. Excess head tilt changes how a character reads.
- **Adding a pose:** one entry in `POSES` (`joint: [x, y, z]`, optional `face`, `lift`, legs); check it in a pose lab before using it.

*No code for this part is shipped yet.*

---

## Checklist before a rig goes into a video

- [ ] One canvas and all layers aligned (A), or every part has a binding rule (B), or every joint is named the same (C).
- [ ] Pivots tested at ±10° with no gap at the joints.
- [ ] Lip sync passes the mouth QA.
- [ ] No `requestAnimationFrame`, clock or unseeded randomness.
- [ ] Negative timeline positions clamped.
- [ ] A talking character is never static (idle + talking head running).
- [ ] You looked at a full-size frame before showing anyone.
