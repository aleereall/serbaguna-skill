# Resep animasi Teman — angka per frame

> Alur lengkap (model → rig → cek → export → runtime) ada di
> [../.claude/skills/roblox-blender-animation/SKILL.md](../.claude/skills/roblox-blender-animation/SKILL.md).
> Dokumen ini hanya angka per frame untuk tiga animasi di project ini.

Tiga animasi yang dipakai NPC di project ini. Semua angka pakai **30 fps** dan **derajat**, dengan sumbu lokal bone.

| Animasi | Frame | Durasi | Looping | Priority |
|---|---|---|---|---|
| Idle | 120 | 4 detik | ON | Idle |
| Walk | 32 | ~1,07 detik | ON | Movement |
| Wave | 60 | 2 detik | OFF | Action |

## Persiapan rig (sekali saja)

1. Studio → tab **Avatar** / **Home** → **Character** → **R15**.
2. Export rig ke Blender lewat plugin animasi (Den_S atau RBXMonkey).
3. Di Blender: **Properties → Scene → Units → Unit System = `None`**, **Rotation = `Degrees`**; **Output → FPS = `30`**.
4. Rotation mode armature: **Quaternion**.

**Konvensi sumbu** yang dipakai di bawah:

| Sumbu | Gerakan |
|---|---|
| X | ayun depan ↔ belakang (sagitasi) — lengan & kaki |
| Y | twist / aksial — pinggang, pergelangan |
| Z | buka ↔ tutup samping (frontal) — lambaian |

Arah positif/negatif bisa kebalik tergantung rig dan sisi kiri/kanan. **Tes satu bone dulu**: putar `LeftUpperArm` +20° di X, lihat maju atau mundur. Kebalik? Balik semua tanda di tabel, jangan bikin tiga animasi dengan tanda salah.

---

## 1. Idle — 120 frame

Ini animasi yang paling lama dilihat pemain, jadi paling penting. Tujuannya bukan gerakan besar, tapi "hidup".

| Frame | Bone | Aksi |
|---|---|---|
| 0 | semua | Kaki selebar bahu, lengan menggantung sedikit menekuk |
| 0 | `LeftLowerArm`, `RightLowerArm` | elbow 8° — jangan lurus sempurna, lurus = robotik |
| 0 | `UpperTorso` | X 2° (condong sedikit) |
| 0 | `Head` | X -2° |
| 30 | `LowerTorso` | naik **+0.03 stud** (tarik napas) |
| 30 | `UpperTorso` | X 0°, Z 1.5° (dada mengembang) |
| 30 | `Head` | X -3.5° (dagu naik tipis) |
| 30 | `LeftUpperArm`, `RightUpperArm` | Z 2° |
| 60 | `LowerTorso` | Y geser **+0.04 stud** ke kiri (weight shift) |
| 60 | `LeftUpperLeg`, `RightUpperLeg` | Z ∓2° |
| 60 | `Head` | Y 6° (lihat sedikit ke samping) |
| 90 | `LowerTorso` | turun, geser balik ke tengah |
| 120 | semua | **identik frame 0** — copy paste posenya |

Napas 4 detik, bukan 2. Napas cepat = karakter terlihat panik. Weight shift 4 cm sudah cukup terasa.

Frame 120 wajib sama persis dengan frame 0. Kalau tidak, loop-nya kedutan tiap 4 detik.

---

## 2. Walk — 32 frame

Jalan santai warga town. 32 frame (bukan 30) supaya pembagiannya rapi: contact / down / pass / up tiap 4 frame.

| Frame | Pose | `LeftUpperLeg` | `LeftLowerLeg` | `LeftFoot` | `RightUpperLeg` | `RightLowerLeg` | `RightFoot` | `LowerTorso` Y |
|---|---|---|---|---|---|---|---|---|
| 0 | Contact kiri | **+22°** | 8° | -5° (tumit dulu) | **-20°** | 20° | +15° (jinjit) | -0.05 |
| 4 | Down | +12° | **22°** (serap benturan) | 0° | -28° | 30° | +25° | **-0.18** |
| 8 | Pass | 0° | 5° | 0° | +5° | **55°** (angkat) | -10° | -0.06 |
| 12 | Up | -10° | 8° | +12° (dorong) | +22° | 25° | -8° | **+0.02** |
| 16 | Contact kanan | mirror frame 0 | | | | | | -0.05 |
| 20 | Down | mirror 4 | | | | | | -0.18 |
| 24 | Pass | mirror 8 | | | | | | -0.06 |
| 28 | Up | mirror 12 | | | | | | +0.02 |
| 32 | = frame 0 | | | | | | | -0.05 |

Lengan bergerak **berlawanan** kaki:

| Frame | `LeftUpperArm` | `LeftLowerArm` | `RightUpperArm` | `RightLowerArm` |
|---|---|---|---|---|
| 0 | -18° | 12° | +18° | 25° |
| 8 | 0° | 10° | 0° | 18° |
| 16 | +18° | 25° | -18° | 12° |
| 24 | 0° | 18° | 0° | 10° |

Pinggang & kepala:

| Bone | Aksi |
|---|---|
| `LowerTorso` Z | ±4° twist, berlawanan arah panggul |
| `UpperTorso` Y | ∓3° counter-rotation |
| `Head` | tetap level — jangan ikut goyang |
| `Neck` | 2° kompensasi |

**Yang tidak boleh dilanggar:**

- Tidak ada keyframe translasi di `HumanoidRootPart`. NPC bergerak karena script, bukan animasi.
- Kaki yang menapak harus **diam** selama fase stance (frame 0→8 untuk kaki kiri). Kaki menggeser di tanah = *foot slide*, langsung terlihat amatir.
- Bounce maksimum 0.18 stud. Lebih dari itu jalannya jadi berjingkrak.

Prosesnya: blocking dengan interpolation `Constant` dulu (5 pose saja), putar berulang. Kalau di tahap blocking sudah aneh, spline tidak akan menolong. Baru setelah itu ubah ke `Bezier` dan rapikan di Graph Editor.

---

## 3. Wave — 60 frame

| Frame | Aksi |
|---|---|
| 0 | Pose idle dasar (harus mirip frame 0 idle, biar transisi mulus) |
| 6 | **Anticipation**: tangan kanan turun mundur sedikit, badan miring 3°, kepala menoleh |
| 14 | `RightUpperArm` Z 95°, `RightLowerArm` 55° |
| 20 | `RightLowerArm` 75°, `RightHand` Y +20° |
| 26 | `RightLowerArm` 55°, `RightHand` Y -20° |
| 32 | `RightLowerArm` 75°, `RightHand` Y +20° |
| 38 | `RightLowerArm` 58°, `RightHand` Y -15° |
| 46 | Tangan turun, `RightUpperArm` Z 20% |
| 52 | **Overshoot**: lengan lewat sedikit ke belakang |
| 60 | Kembali persis ke pose frame 0 |

Pada frame 14–46, tambahkan `Head` X ±3° dan `UpperTorso` Z 2°. Tanpa itu, lambaiannya terasa seperti boneka yang cuma lengannya digerakkan.

Catatan nama: semua nama di tabel ini nama **bone/part** — `RightHand`, bukan `RightWrist`. `RightWrist` itu nama `Motor6D`-nya. Salah satu nama saja = bagian tubuh itu diam tanpa satu pun error (lihat `.claude/skills/roblox-blender-animation/references/02-rigging-and-skinning.md` §2.3).

Durasi 60 frame = 2 detik; `Config.WaveSeconds` di project ini 2.4 detik supaya tidak terpotong sebelum track selesai.

---

## 4. Export & publish

Untuk tiap animasi:

1. Pastikan action aktif di Armature adalah animasi yang mau diexport — bukan action kemarin.
2. Plugin → **Export** → `assets/exports/teman_idle_01.rbxanim` (dan seterusnya).
3. Studio → plugin → **Import** → animasi masuk sebagai `KeyframeSequence` di rig.
4. Animation Editor: cek durasi, set **Looping** dan **Priority** sesuai tabel di atas.
5. `⋯` → **Publish to Roblox** → judul → **Submit** → salin **asset ID**.
6. Catat di [../assets/asset-ids.md](../assets/asset-ids.md), lalu isi `Config.Animations`.

Macet di tahap ini? 90% masalah import ada di skala, sumbu, atau nama bone — lihat tabel 20 jebakan di [01-riset-skill-blender-untuk-roblox.md](01-riset-skill-blender-untuk-roblox.md).

## 5. QA

- [ ] Idle diputar 3 kali berurutan tanpa kedutan di frame 120→0
- [ ] Walk diputar 5 kali tanpa kaki selip
- [ ] Walk tidak ada keyframe translasi di `HumanoidRootPart`
- [ ] Transisi idle → walk tidak lompat
- [ ] Wave mulai & berakhir mendekati pose idle
- [ ] Pose masih kebaca dari kamera jauh — kecilkan viewport jadi ~200px, masih kebaca?
- [ ] Dites dengan 5 NPC aktif sekaligus, frame tidak drop

## Catatan

Angka derajat di sini titik awal yang wajar, bukan hasil render — geser ±5–10° sampai enak dilihat. Untuk R6, nama part berbeda dan sendi lebih sedikit: buang `LeftLowerArm`/`LeftHand`/lutut dari daftar.
