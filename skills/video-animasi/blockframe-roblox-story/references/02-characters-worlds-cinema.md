# Characters, Worlds & Cinematic Direction — Lessons 5–7 + Visual Pack

Distilled from **BlockFrame Academy Lessons 5–7** (`Consistent Characters`, `Beautiful Worlds`, `Cinematic`) AND forensic visual analysis of the **7 BlockFrame example animation loops** (`Unlucky City`, `Gold/Black Pill`, `Backroom City`, `Rich Town`, `Zombie Bunker`, `Xmas Town`, `Hero Montage`).

---

## 1. Visual DNA Observed in Real BlockFrame Example Renders

Inspecting the actual rendered 9:16 example loops reveals the exact look that makes BlockFrame videos pop on mobile feeds:
- **Aspect & Framing:** Strict **9:16 vertical** (`1080×1920`, `30 fps`), bold leading lines pulling the eye straight down streets, hallways, or auditoriums.
- **Roblox Blocky Silhouette:** Crisp beveled R6/R15-inspired blocky limbs, cylindrical/rounded-cube heads with clean painted 2D/decal-style expressive eyes & brows, chunky modular hair pieces, distinct color-blocked hoodies/jackets/suits, and clear back silhouettes (e.g. backpacks, hair ridges) for over-the-shoulder shots.
- **High-Contrast Stylized Lighting + Bloom:**
  - *Bright Daylight (`Unlucky City`):* Vibrant azure sky, crisp sunlit pastel buildings, saturated green foliage, floating emissive UI popups (`+$100`, `+$500`), chunky cartoon raincloud props, soft contact shadows.
  - *Dramatic Neon/Stage (`Gold or Black Pill`):* Deep dark-violet hall, dramatic spotlights & rim light, glossy reflective floors, intense golden/purple emissive capsules, red glowing `RESTRICTED` wall signs.
  - *Liminal Contrast (`Backroom City`):* Cheerful colorful blocky miniature houses fenced inside towering pale-yellow ribbed backroom walls under a massive grid of glowing recessed ceiling panels.
  - *Claustrophobic Thriller (`Zombie Bunker`):* Metallic wet-sheen floor reflections, hazard yellow-and-black stripes, giant circular vault door (`BUNKER 100`), volumetric mist/light spill when the vault opens.
  - *Magical Night (`Xmas Town`):* Deep indigo starry sky, glowing green aurora ribbons, multi-color string lights arcing across snow streets, warm lit cottage windows, glowing golden tree star.
  - *High-Contrast Satire (`Rich Town`):* Towering pale blue sky-scrapers behind a gleaming gold-tiled palace with glowing diamond windows contrasted against muddy foreground wooden shacks.
- **Captions:** Centered / slightly lower-center **single-word or 2-word punchy captions**, bold sans-serif, bright **yellow (`#FFE838`) fill with thick black outline (`3–4px`)** — readable instantly even on small phones!

---

## 2. Character Consistency Protocol (Lesson 5)

Never let a character morph hair, outfit, or body proportions between shots.

### Step A — Lock the Character Identity Sheet (6 Required Fields)
Before generating any scene, specify all 6 traits:
1. **Hairstyle & Color** (e.g., spiky dark brown hair, neat black side-part, bob cut with beanie)
2. **Clothing (Top + Bottom + Shoes)** (e.g., red zip jacket over white tee, grey cargo pants, black sneakers)
3. **Exact Colors** (hex codes or named RGB palette so materials stay identical)
4. **Body Shape & Proportions** (teenager / adult / tall boss / smaller sibling — height scale factor)
5. **Facial Features & Default Expression** (eyes, eyebrows, mouth shape, default mood: e.g., confident grin, wide worried eyes)
6. **Signature Small Detail** (white stripe on sleeve, grey backpack, golden badge, red scarf)

### Step B — Mandatory Character Preview Check
Render a front + 3/4 turnaround preview first and check:
- [ ] Hairstyle matches spec?
- [ ] Outfit pieces & exact colors match (no accidental blue-to-red drift)?
- [ ] Face & body proportions look cohesive?
- [ ] Signature detail clearly visible?
Iterate preview until **APPROVED**.

### Step C — Build Once, Reuse Everywhere
Create the character as **one reusable 3D model/rig** in Blender (`bloxframe_rig_kit.py` or linked `.blend` collection) and place/pose that exact rig across every shot (forest, classroom, corridor, rooftop). Preserve proportions, realistic movement pivots (hips/shoulders/elbows/knees/head), and swap only facial expression + pose keyframes.

---

## 3. Original 6 Character Reference Blueprints (Reconstructed Starter Cast)

All 6 can be instantiated directly via `scripts/bloxframe_rig_kit.py`:

| ID | Archetype | Hair | Outfit & Hex Palette | Signature Detail | Default Mood |
|---|---|---|---|---|---|
| `kai_hero` | Relatable Teen Protagonist | Messy medium brown (`#4A3222`) | Royal blue open jacket (`#2563EB`), white shirt (`#F8FAFC`), dark slate pants (`#1E293B`), white-sole sneakers | Vertical white shirt placket | `curious` / `neutral` |
| `max_rival` | Bold Best Friend / Rebel | Spiky jet black (`#111827`) | Crimson jacket (`#DC2626`), charcoal tee (`#374151`), grey cargo pants (`#6B7280`), black sneakers | White stripe on sleeves | `happy` (confident grin) |
| `mia_sister` | Younger Sibling / Witness | Dark chestnut bob (`#5C3A21`) | Coral-pink hoodie (`#EC4899`), navy skirt/pants (`#1E3A8A`), white sneakers | Smaller scale (`0.82x` height) | `surprised` / `worried` |
| `director_gold` | Mysterious Authority / Host | Slicked black hair (`#0F172A`) | Crisp white dress uniform (`#F8FAFC`) with gold trim (`#F59E0B`), dark trousers | Golden epaulets + glowing podium | `suspicious` / calm smirk |
| `scout_survivor` | Bunker / Thriller Explorer | Spiky dark brown (`#3E2723`) | Olive green tactical sleeves (`#65A30D`), dark vest (`#1F2937`), brown boots (`#57361E`) | Bulky grey-slate backpack + red collar | `scared` / alert |
| `winter_traveler` | Adventure / Holiday Lead | Brown hair + knit beanie (`#EF4444`) | Teal winter parka (`#0F766E`), striped red-white scarf, navy snow pants | Red-and-white blocky scarf | `amazed` / warm smile |

---

## 4. The 5-Layer World Brief (Lesson 6)

Empty grey floors kill storytelling before the first line finishes. Every world brief must specify **all 5 visual layers**:

1. **Architecture:** Building shapes, floor/street geometry, props, landmarks, scale markers (e.g., narrow tenements, towering glass skyscrapers, bunker blast doors, glass lab chambers).
2. **Color Palette:** 1 dominant background tone + 1 midtone + 1 high-contrast emissive accent color (avoid muddy rainbow chaos).
3. **Lighting:** Key light direction & warmth vs ambient fill + practical lights (streetlamps, window grids, overhead fluorescent panels, neon signs, moonlight).
4. **Weather:** Clear blue sky, rain streaks + wet reflective puddles, falling snow, drifting fog, dust particles.
5. **Atmosphere / Mood:** Emotional promise (eerie claustrophobia, bustling cartoonish optimism, cold sci-fi awe, festive magic).

*Weak:* `"A dark city."`
*Strong:* `"Narrow rain-slick streets with wet mirror puddles, flickering cool-blue streetlamps, dense weathered brick apartments with warm yellow lit windows, and thick slate-blue fog drifting between skyscrapers."`

### Mandatory World Preview Gate
Before full animation, render 2–3 key environment angles and check:
- [ ] Matches target story mood?
- [ ] Buildings/props detailed enough (no empty horizon void)?
- [ ] Lighting creates depth & clear separation between character and background?

---

## 5. Original 6 Environment Blueprints (Reconstructed Starter Worlds)

Each maps directly to presets in `scripts/bloxframe_rig_kit.py`:

| Preset ID | Inspired Aesthetic | Architecture | Palette | Lighting & Atmosphere | Best Story Hooks |
|---|---|---|---|---|---|
| `bright_city` | *Unlucky City* | Wide main avenue, striped shop awnings, pastel mid-rises, glass skyline towers, blocky cars & trees | Sky `#60A5FA`, road `#1E293B`, pastel facades, neon green/gold popups | Crisp bright sun + clean blue sky + light haze | Absurd rules, money/luck challenges, comedy |
| `rainy_mystery_street` | Lesson 6 / Midnight Town | Narrow urban canyon, apartment facades with glowing window grids, streetlamps, wet asphalt | Midnight indigo `#0F172A`, cool streetlamp cyan `#38BDF8`, warm window amber `#FBBF24` | Flickering blue lamps + warm shop sign + fog + puddles | Curfew mysteries, missing-person thrillers |
| `pill_auditorium` | *Gold or Black Pill* | Circular stage podium, giant glowing screen, tiered audience hall, dark `RESTRICTED` exit door | Deep violet-black `#0B0719`, gold `#FACC15`, electric purple `#A855F7`, danger red `#EF4444` | Spotlights from ceiling + glossy floor reflections + bloom | Binary choices, dystopian tests, moral dilemmas |
| `backroom_town` | *Backroom City* | Colorful suburban houses & fortified gate enclosed by towering yellow ribbed walls + grid ceiling lights | Warm carpet ochre `#C2A653`, bright house primaries, stark white `#FFFBEB` ceiling panels | Uniform overhead fluorescent grid + eerie corridor shadows | Liminal mysteries, trapped-town reveals |
| `bunker_corridor` | *Zombie Bunker* | Ribbed steel hallway, side pipes, hazard stripes, massive circular vault door with gold wheel | Gunmetal `#334155`, hazard yellow `#EAB308`, steel-blue glow `#67E8F9`, alarm red `#DC2626` | Overhead bulkhead lights + specular wet concrete + bright backlit doorway mist | Survival thrillers, countdown lockouts |
| `aurora_winter_town` | *Xmas Town* | Snow-covered straight avenue, twin rows of peaked timber cottages, giant decorated pine centerpiece | Deep night `#1E293B`, aurora emerald `#34D399`, snow `#F8FAFC`, multi-color string bulbs | Overhead moon + green aurora sky gradient + warm cottage glow + string-light bloom | Magical journeys, holiday mysteries, adventures |

---

## 6. Cinematic Camera & Expression Rules (Lesson 7)

The difference between "flat gameplay recording" and "animated Roblox movie" is **camera language + truthful facial acting**:

1. **Let the Face Tell the Truth:**
   - Never keep a default happy smile when a character hears bad news, feels dread, or discovers a clue.
   - Sync expression switches (`neutral`, `happy`, `sad`, `scared`, `shocked`, `angry`, `suspicious`) + subtle head tilts/mouth movement to every spoken beat.
2. **Match Camera Distance to Emotion:**
   - **Close-Up (`50–70mm`):** Emotional conversations, shock reveals, subtle eyebrow drops, reading a cursed note/photo (`Clip Start = 0.03` so faces never clip!).
   - **Medium / Two-Shot (`35–50mm`):** Dialogue exchanges, character interactions, showing hand gestures and outfits clearly.
   - **Wide Establishing / Aerial Slow Drift (`24–32mm`):** Always give a brand-new major location a 2–3 second wide or elevated aerial shot so viewers feel the world's scale before cutting down to the character.
3. **Purposeful Camera Motion (Never Aimless Shake):**
   - *Tense reveal / dread* → **Slow push-in zoom** toward the character's face or clue object (clock at 3:17, scratched photo).
   - *Running / escape / action* → **Smooth tracking shot** following the character while keeping key obstacles readable (never chaotic unreadable camera shake).
   - *Serious confession / heavy silence* → **Completely still locked camera** — stillness magnifies emotional weight.
4. **Director's Review Loop (Don't Micro-Prompt Every Degree):**
   - Describe the *story intent* per beat first; review rendered stills/cuts like a director and give crisp notes (*"Scene 3: bring camera closer during the reveal"*, *"Scene 5: open with an aerial view over the city"*, *"Scene 8: change expression from neutral to terrified"*).
