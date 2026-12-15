# Riset: skill animasi Blender 3 untuk Roblox

> Dokumen ini riset mentah. Untuk dikerjakan, pakai
> [../.claude/skills/roblox-blender-animation/SKILL.md](../.claude/skills/roblox-blender-animation/SKILL.md) —
> skill produksi yang sudah memuat isi dokumen ini plus modeling, gate, script
> pemeriksa Blender, dan template.

Peta skill dari nol sampai bisa dipakai kerja, plus setting teknis dan jebakan yang paling sering bikin orang menyerah di hari pertama.

Sumber: dokumentasi resmi Roblox (create.roblox.com), repo Roblox di GitHub, dan repo plugin komunitas. Dicek Desember 2026.

## 5 hal yang benar-benar menentukan hasil

1. **Skill animasi (timing, pose, berat badan) menyumbang ~80% kualitas.** Tool cuma 20%. Kalau fundamentalnya lemah, hasilnya kaku walaupun export-nya sempurna.
2. **Yang dijual di Roblox adalah rotasi `Motor6D`, bukan skinning.** Animasi Roblox disimpan sebagai offset CFrame per joint. Skill intinya posing rotasi per joint.
3. **Pipa kerja: Blender → `.rbxanim` → plugin Studio → publish asset ID.** Bukan FBX. FBX dipakai untuk mesh/model.
4. **Arah dan skala adalah penyebab mayoritas kegagalan pertama.** Unit `None` + Degrees, `FBX Unit Scale`, sumbu Y-up.
5. **Looping dan root motion pembeda amatir vs pro.** Loop yang jahitannya bolong dan jalan yang "geser" adalah dua kesalahan paling kelihatan.

---

## 1. Peta tool

| Tool | Fungsi sebenarnya | Batasan |
|---|---|---|
| **Plugin resmi Roblox** (`Roblox/roblox-blender-plugin`, add-on "Upload to Roblox") | Upload mesh/collection ke Roblox lewat Open Cloud → *package* | **Bukan untuk animasi.** Butuh Blender 3.2+. Bisa auto-update via `PackageLink` |
| **Blender Rig Exporter / Animation Importer (Den_S)** — thread DevForum `34729` | Standar komunitas: export rig + animasi jadi `.rbxanim`, diimpor di Studio | Kurang aktif dirawat; di Blender 4.x tidak selalu mulus |
| **RBXMonkey (Cautioned)** — "Blender Animations Plugin" | Penerus modern: server lokal (port `31337`), live sync, import/export dua arah, bone sync → Motor6D, easing transfer | Perlu plugin Studio + add-on Blender; GPL-3.0 |
| **FBX / glTF importer Studio** | Import mesh + armature, atau animasi baked | Untuk karakter Roblox lebih ribet, tidak menghasilkan `KeyframeSequence` bersih |

**Untuk Blender 3.x:** mulai dengan **Den_S** (paling banyak tutorial, cocok untuk 3.x), pindah ke **RBXMonkey** kalau butuh live sync atau sudah di Blender 4.x. Plugin resmi hanya untuk upload mesh.

---

## 2. Fondasi Blender 3 sebelum menyentuh animasi

### 2.1 Navigasi & transform
Orbit / pan / zoom, numpad view, `Home`, local vs global axis, `G` `R` `S` + sumbu + angka. **Pivot point** (`Median` / `Individual Origins` / `3D Cursor`) — ini yang bikin animasi "kenapa muter aneh". Snapping (`Shift+Tab`), dan kenapa snapping sebaiknya dimatikan saat animasi halus.

### 2.2 Tooling animasi
- **Dope Sheet** — timing (kapan).
- **Graph Editor** — interpolasi/feel (bagaimana). Ini yang paling membedakan animator pro.
- **Action Editor** — banyak animasi dalam satu file.
- **NLA Editor** — menyusun/menggabungkan strip, baking.
- **Pose Library** — simpan pose kunci untuk dipakai ulang.
- **FPS scene = 30** biar sinkron dengan Animation Editor Roblox.
- **Playblast** viewport untuk review timing tanpa render.

### 2.3 Curve & interpolasi
Keyframe type `Bezier` / `Linear` / `Constant`; handle `Auto Clamped` vs `Aligned`. **F-Curve modifier** (`Cycles`, `Noise`) untuk loop otomatis. **Euler vs Quaternion** — kuaternion lebih aman untuk rotasi besar, tapi grafiknya susah dibaca. Pilih satu gaya per rig.

### 2.4 Constraint (level naik)
IK untuk kaki/tangan hemat waktu besar saat foot planting. `Copy Rotation`, `Limit Rotation`, `Damped Track`. **Tapi banyak constraint tidak ikut ke Roblox** — aturannya: constraint untuk membantu posing, lalu **bake** jadi keyframe rotasi murni sebelum export.

### 2.5 Yang TIDAK terbawa ke Roblox
Shape keys, bendy bones, soft-body, cloth, physics, particle, hair, driver prosedural, constraint live. Yang terbawa cuma rotasi dan translasi per joint.

---

## 3. Anatomi rig Roblox

### R6 vs R15

| | R6 | R15 |
|---|---|---|
| Part | 6 | 15 (+ `HumanoidRootPart`) |
| Nama part | `Head`, `Torso`, `Left Arm`, … — **pakai spasi** | `UpperTorso`, `LeftLowerArm`, … (tanpa spasi) |
| Rentang gerak | Kaku | Bebas (siku, lutut, pergelangan) |
| Clothing berlapis | ❌ | ✅ |

Pilih R15 kalau tidak ada alasan khusus.

### Joint Motor6D R15
`Root`, `Waist`, `Neck`, `LeftShoulder`, `LeftElbow`, `LeftWrist`, `RightShoulder`, `RightElbow`, `RightWrist`, `LeftHip`, `LeftKnee`, `LeftAnkle`, `RightHip`, `RightKnee`, `RightAnkle`.

Bone di Blender harus dinamai sesuai part tujuan — plugin memetakan nama bone → nama part. Meleset satu huruf = animasi hilang sebagian di Studio, tanpa error yang jelas.

### Struktural
- `HumanoidRootPart` adalah assembly root; yang harus tetap di tempat saat joint beranimasi.
- `HumanoidRootPart` **boleh** dianimasikan untuk lompat/terlempar, tapi untuk loop locomotion biarkan di tempat. Gerak maju tugas script.
- Roblox tidak punya root bone seperti Unreal; root di sini = `HumanoidRootPart`.

---

## 4. Peta skill

### Level 1 — Gerakan yang enak dilihat (2–4 minggu)

| Skill | Latihan konkret |
|---|---|
| 12 Principles (timing, ease, anticipation, follow-through, overlap) | Bola mental 3 versi: 2 keyframe, 5, 8. Bandingkan `Linear` vs `Bezier` |
| Pose-to-pose (blocking) | Walk 4 pose (contact/down/pass/up) pakai `Constant`, cek silhouette |
| Line of action & silhouette | Screenshot pose, kecilkan jadi 100px — masih kebaca? |
| Staging | Uji di viewport kecil dan dari kamera belakang |
| Keyframe economy | Target: walk 1 detik ≤ 8 keyframe per bone |

**Deliverable:** 1 idle loop 2 detik + 1 walk loop 1 detik yang tidak goyang.

### Level 2 — Karakter yang hidup (1–2 bulan)

Weight shift & center of gravity · foot planting (kaki menapak diam di dunia) · overlap & drag · follow-through & settle · breakdown pose · arc.

**Deliverable:** run loop, jump 3 fase, emote duduk.

### Level 3 — Spesifik Roblox (2–4 minggu, paling sering dilewatkan)

| Skill | Detail |
|---|---|
| Loop sewing | Frame pertama = terakhir; Roblox tidak menginterpolasi akhir→awal |
| Idle variation + `Weight` | Di `Animate` script, `Weight.Value` menentukan frekuensi varian |
| Animation priority | `Core < Idle < Movement < Action < Action2 < Action3 < Action4` |
| Marker / event | `AnimationTrack:GetMarkerReachedSignal("FootStep")` untuk SFX/VFX |
| Keyframe `End` | Wajib kalau animasi menggantikan default (run/jump/idle), case-sensitive |
| Override `Animate` | Tukar `run.RunAnim.AnimationId` dst. dari Script |
| Budget performa | Banyak NPC = jaga keyframe sedikit, pakai `Optimize Keyframes` |

### Level 4 — Profesional

Acting & personality · referensi/rotoscope · animation direction (set konsisten) · pipeline & penamaan · optimization & QA · monetisasi (Creator Store / jasa).

---

## 5. Workflow end-to-end

**A — Persiapan (sekali)**
1. Blender 3.x (3.6 LTS paling stabil untuk jalur Den_S; 3.2+ wajib untuk plugin resmi).
2. Scene: Units `None` + `Degrees`; FPS `30`.
3. Install plugin + plugin Studio-nya. Restart.
4. Folder kerja: `assets/rigs`, `assets/animations`, `assets/exports`, `assets/references`.

**B — Rigging**
5. Rig dari Studio (Rig Generator) → pindah ke Blender lewat plugin.
6. Verifikasi: nama bone, `HumanoidRootPart` di origin, skala 1, rotasi 0.
7. Pose Mode, cek semua bone bisa dirotasi.

**C — Animasi**
8. Blocking `Constant` di frame besar.
9. Breakdown + timing.
10. Spline/Bezier di Graph Editor, polish overlap & settle.
11. Nama action jelas (`R15_Walk_01`), simpan `.blend` per animasi.

**D — Export**
12. Plugin export `.rbxanim` → plugin Studio Import → `KeyframeSequence` → Publish → asset ID → dipakai script.

Jalur FBX (kalau memang perlu): `Path Mode = Copy` + Embed Textures, `Apply Scalings = FBX Unit Scale`, `Add Leaf Bones = OFF`, `Bake Animation` hanya kalau ada keyframe. Import Studio: World Up `Top`, World Forward `Front`, Scale Unit `Stud`.

---

## 6. Tabel setting

| Setting | Nilai | Kenapa |
|---|---|---|
| Scene Units → Unit System | `None` | 1 unit Blender = 1 stud |
| Scene Units → Rotation | `Degrees` | Konsisten dengan Roblox |
| Scene FPS | `30` | Sinkron Animation Editor |
| FBX Apply Scalings | `FBX Unit Scale` | Cegah model raksasa/kecil |
| FBX Add Leaf Bones | `OFF` | Leaf bone bikin joint nyasar |
| Studio World Up | `Top` | Blender Z-up → Studio Y-up |
| Studio World Forward | `Front` | Arah hadap benar |
| Studio Scale Unit | `Stud` | Skala konsisten |

Studio → Blender: Scale `1`, Forward Axis `Z`, Up Axis `Y`.

Easing Blender → Roblox: Linear→`Linear`, Constant→`Constant`, Bezier halus→`CubicV2`, spring→`Elastic`, pantulan→`Bounce`. Detail handle curve tidak terbawa; rapikan lagi di Animation Editor.

---

## 7. 20 jebakan umum

| Gejala | Sebab | Solusi |
|---|---|---|
| Karakter jadi raksasa/kecil | Skala FBX | `FBX Unit Scale`, unit `None` |
| Karakter rebahan/nyungsep | Sumbu up | Export Forward `Z` Up `Y`; import World Up `Top` |
| Sebagian tubuh tidak gerak | Nama bone ≠ nama part | Cocokkan persis (R6 pakai spasi) |
| Kaki melayang | Rig tidak di origin | Reset transform, `HumanoidRootPart` jadi assembly root |
| Animasi geser tiap loop | Root motion ikut | Hapus keyframe translasi `HumanoidRootPart` |
| Loop patah | Frame akhir ≠ awal | Copy pose frame 0 ke akhir |
| Animasi tidak muncul di game | Belum publish / ID salah / priority salah | Publish → salin ID → cek priority |
| Default tidak tergantikan | Keyframe akhir tidak `End` | Rename `End` (case-sensitive) |
| Terlalu cepat/lambat | FPS beda | Set 30 fps, cek durasi |
| Kaku/robotik | Semua linear | `CubicV2` + breakdown |
| Sendi muter 180° | Euler flip | Quaternion atau sumbu tunggal per joint |
| Hyperextend | Tidak ada limit | Batasi manual (constraint tidak terbawa) |
| Constraint hilang | Tidak diexport | Bake ke keyframe |
| Berat/patah di HP | Keyframe padat | `Optimize Keyframes`, kurangi bone |
| Bone duplikat | `Add Leaf Bones` aktif | Matikan |
| Emote tidak jalan | Priority terlalu rendah | Naikkan ke `Action`+ |
| Animasi terpotong saat lompat | State menimpa | Atur priority & transisi |
| Marker tidak terpanggil | Nama beda | Samakan nama persis |
| Suara kaki double | Marker dobel | Satu marker per kontak |
| Blender 4.x error | API berubah | Tetap 3.6 LTS, atau RBXMonkey |

---

## 8. Kurikulum 6 minggu (1–1,5 jam/hari)

**Minggu 1** — setup, hotkey, Graph Editor, bola mental.
**Minggu 2** — walk & run (walk 1 detik loop mulus tanpa kaki selip).
**Minggu 3** — idle, jump 3 fase, fall, land; transisi mulus.
**Minggu 4** — emote: wave, dance 4 beat, sit. Personality.
**Minggu 5** — set lengkap 9 animasi + integrasi Studio, ganti default lewat `Animate`.
**Minggu 6** — QA mobile & banyak NPC, rekam 3 GIF, tulis breakdown.

**Portofolio paling menjual:** satu animation set R15 lengkap + 1 emote custom, plus video blocking → polish.

---

## 9. Referensi

**Resmi Roblox**
- Blender guide: https://create.roblox.com/docs/art/blender
- Export settings: https://create.roblox.com/docs/art/modeling/export-requirements
- Animation: https://create.roblox.com/docs/animation
- Animation Editor: https://create.roblox.com/docs/animation/editor
- Use animations: https://create.roblox.com/docs/animation/using
- Animation events: https://create.roblox.com/docs/animation/events
- Rig Generator: https://create.roblox.com/docs/studio/rig-builder
- KeyframeSequence: https://create.roblox.com/docs/reference/engine/classes/KeyframeSequence

**Tool**
- Plugin resmi Roblox: https://github.com/Roblox/roblox-blender-plugin
- RBXMonkey: https://github.com/Cautioned/Blender-Animations-Plugin
- Den_S plugin: https://devforum.roblox.com/t/blender-rig-exporteranimation-importer/34729
- Blender manual — animation: https://docs.blender.org/manual/en/latest/animation/index.html
- Blender 3.6 LTS: https://www.blender.org/download/lts/

**Catatan:** label menu Blender bisa beda sedikit antar versi 3.x. Klaim soal Den_S di Blender 4.x berasal dari catatan komunitas, bukan pengujian langsung.
