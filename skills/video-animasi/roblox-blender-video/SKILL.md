---
name: roblox-blender-video
description: >
  Produksi video animasi 3D Roblox lewat Blender, end to end: konsep & hook,
  storyboard, shot list, karakter Roblox masuk Blender lengkap dengan tekstur,
  blocking & akting, bahasa kamera, lighting & material gaya Roblox, render
  EEVEE/Cycles per shot, gabung PNG jadi MP4, audio & lip sync, sampai
  spesifikasi upload YouTube/Shorts/TikTok. Pakai skill ini kalau tugasnya video
  animasi Roblox, cinematic, film pendek animasi, animasi Shorts/TikTok, render
  Blender, EEVEE, render farm, lip sync, thumbnail, atau OBS capture Studio.
  Use for any rendered Roblox animation video produced in Blender.
---

# Video animasi Roblox di Blender — skill produksi

Hasil akhir skill ini adalah **file video yang ditonton orang**, bukan aset yang
dipanggil game. Itu mengubah hampir semua keputusan teknis, jadi baca tabel ini
dulu sebelum menganggap skill ini sama dengan skill saudaranya.

| | `roblox-blender-animation` (game) | skill ini (video) |
|---|---|---|
| Yang menilai | pemain, dari 10–30 stud, sambil bergerak | penonton, dari layar 6 inci, diam |
| Root motion | dilarang | **boleh**, malah sering wajib |
| Constraint, IK, physics, driver, shape key | harus di-bake, tidak terbawa | **semua boleh** — yang keluar cuma piksel |
| Kamera | kamera pemain | kamu yang menentukan, per shot |
| Lighting & material | material Studio | kamu yang menentukan (ini yang bikin "bagus") |
| Wajah / ekspresi | hampir tak terlihat | bagian dari cerita |
| Durasi | 1–4 detik, loop | 8 detik sampai beberapa menit |
| Output | asset ID `rbxassetid://` | file MP4 H.264 |
| Biaya salah | animasi aneh di game | render ulang: 30 menit–8 jam |

Kalau tugasnya justru animasi untuk dipanggil `AnimationTrack` di game, **berhenti
di sini** dan pakai `roblox-blender-animation`. Kalau ragu: apakah hasilnya akan
diunggah ke YouTube/TikTok? Kalau ya, ini skill yang benar.

## Cara pakai skill ini

1. Tentukan kamu ada di gate berapa. Jangan lompat gate — video jelek hampir
   selalu karena gate 0–4 dilewati, bukan karena render settings.
2. Buka **satu** file `references/` yang relevan dengan gate itu, bukan semuanya.
3. Jalankan script pemeriksa di `scripts/` sebelum pindah gate.
4. Jangan bilang "selesai" sebelum gate 8 lulus.

| Gate | Pertanyaan yang harus terjawab | Referensi |
|---|---|---|
| 0. Konsep | Video ini untuk siapa, di mana ditonton, apa yang harus diingat setelah 2 detik pertama? | `00-concept-to-storyboard.md` |
| 1. Storyboard | Ada berapa shot, berapa detik masing-masing, apa yang berubah di tiap shot? | `00-concept-to-storyboard.md` |
| 2. Aset | Karakter dan set sudah di Blender, tekstur lengkap, skala benar? | `01-rigs-and-assets.md` |
| 3. Staging | Framing, kedalaman, dan siluet kebaca di layar kecil? | `02-scene-staging.md` |
| 4. Kamera | Lensa, gerak, dan potongan shot punya alasan? | `03-camera-language.md` |
| 5. Animasi | Pose dan timing kebaca; aktingnya bercerita? | `04-animation-for-video.md` |
| 6. Cahaya | Kelihatan seperti Roblox, bukan plastik abu-abu? | `05-lighting-and-render.md` |
| 7. Render | Semua shot ke-render, tidak ada frame hilang, bisa di-resume? | `06-render-pipeline.md` |
| 8. Rakit & unggah | Audio sync, teks, encode sesuai platform, judul & thumbnail? | `07-sound-and-edit.md`, `08-publish-and-specs.md` |

QA akhir: `09-qa-checklist.md`. Gejala aneh: `10-troubleshooting.md`. Yang
terverifikasi vs inferensi: `11-riset-status.md`.

Pendukung: `templates/video-brief.md` (formulir konsep), `templates/shot-list.md`
(tabel shot), `templates/render-sheet.md` (setting render per shot).
Script: `blender_video_preflight.py`, `blender_render_shots.py`,
`blender_camera_shake.py`.

## Tiga jalur produksi — pilih di awal

| Jalur | Cocok untuk | Kelebihan | Kekurangan |
|---|---|---|---|
| **A. Blender penuh** | video utama, Shorts, cinematic, konten YouTube | kontrol penuh atas kamera, cahaya, render; kualitas paling tinggi | butuh PC/laptop dengan GPU; render bisa berjam-jam |
| **B. Studio + Moon Animator + screen capture** | konten cepat, gaya "in-game", kerja dari HP | tidak butuh Blender sama sekali; hasil langsung terasa Roblox karena memang Roblox | kamera terbatas, UI Studio suka ikut ke-capture, resolusi & FPS tergantung perangkat |
| **C. Hybrid** | gameplay clip, trailer game sendiri | animasi Blender + rekaman gameplay dalam satu video | dua pipeline yang harus disambung warnanya |

Aturannya sederhana: **kalau video ini butuh kamera yang bergerak dengan alasan
sinematik, jalur A.** Kalau butuh cepat dan "terasa asli Roblox", jalur B. Jangan
memaksakan A di perangkat yang tidak sanggup render — hasilnya video 20 detik
yang butuh dua hari.

## Aturan yang tidak bisa ditawar

1. **Satu fps untuk seluruh video, ditentukan di awal.** 24 untuk terasa film,
   30 untuk terasa game/Roblox. Jangan campur; jangan mengubah fps setelah
   animasi jadi — semua timing ikut bergeser.
2. **1 unit Blender = 1 stud.** `Unit System = None`, `Rotation = Degrees`.
   Karakter R15 dewasa ≈ 5 stud. Kamera, set, dan props harus ikut skala ini,
   bukan skala meter.
3. **Tekstur harus di-pack sebelum render dipindah mesin.**
   `File → External Data → Pack Resources`. Tanpa ini, render farm dan komputer
   lain menghasilkan frame abu-abu tanpa error.
4. **Render per shot, ke PNG sequence. Jangan render langsung ke MP4.** Kalau
   Blender mati di frame 812 dari 900, PNG sequence bisa dilanjutkan; MP4 harus
   diulang dari nol. (Blender manual menyarankan hal yang sama.)
5. **Animatic dulu, final belakangan.** Semua shot di-render kasar (Workbench
   atau EEVEE 8 sampel, 480p) dan ditonton utuh dengan audio sebelum satu frame
   final dirender.
6. **Aspect ratio menentukan komposisi, bukan sekadar crop.** 9:16 bukan 16:9
   yang dipotong tengah — subjek harus digeser dan headroom dihitung ulang.
7. **Kamera tidak bergerak tanpa alasan.** Satu shot satu gerakan. Kalau shot
   statis sudah cukup, biarkan statis.
8. **Klip pendek lebih baik daripada klip panjang yang membosankan.** Untuk
   Shorts, 12–25 detik adalah tempat aman. Kalau ceritanya 40 detik, potong jadi
   dua video.
9. **Kamera dekat = clip start kecil.** `Clip Start` bawaan 0.1 stud memotong
   wajah pada close-up; set 0.02–0.05 untuk shot wajah.
10. **Kalau belum di-render, jangan bilang sudah terlihat benar.** Pratinjau
    viewport bukan hasil render: motion blur, DOF, dan noise hanya benar-benar
    kelihatan setelah satu frame final keluar.

## Alur kerja

```
brief (gate 0) → storyboard + shot list (gate 1)
   ↓
aset & set masuk Blender, pack tekstur (gate 2)
   ↓
greybox staging + kamera (gate 3–4)  →  scripts/blender_video_preflight.py
   ↓
blocking → spline → polish (gate 5)   →  scripts/blender_camera_shake.py (kalau perlu)
   ↓
lighting + material (gate 6)
   ↓
animatic 480p, tonton, buang 20%      ← wajib, jangan dilewati
   ↓
scripts/blender_render_shots.py (gate 7)   ← per shot, PNG, resumable
   ↓
rakit + audio + teks (gate 8) → encode → unggah
```

## Struktur paket

```
.claude/skills/roblox-blender-video/
├── SKILL.md                          ← kamu di sini
├── references/
│   ├── 00-concept-to-storyboard.md   hook, struktur, beat, shot list, animatic
│   ├── 01-rigs-and-assets.md         karakter Roblox → Blender, tekstur, skala, set
│   ├── 02-scene-staging.md           komposisi, kedalaman, siluet, skala set
│   ├── 03-camera-language.md         lensa, ukuran shot, gerak, DOF, cut
│   ├── 04-animation-for-video.md     akting, timing, kaki menapak, lip sync
│   ├── 05-lighting-and-render.md     EEVEE vs Cycles, angka, resep "Roblox look"
│   ├── 06-render-pipeline.md         per shot, resume, encode, render farm
│   ├── 07-sound-and-edit.md          voice, SFX, musik, level, susunan edit
│   ├── 08-publish-and-specs.md       spesifikasi YouTube/Shorts/TikTok, IP
│   ├── 09-qa-checklist.md            daftar centang terakhir
│   ├── 10-troubleshooting.md         gejala → sebab → solusi
│   └── 11-riset-status.md            apa yang terverifikasi, apa yang inferensi
├── templates/
│   ├── video-brief.md                formulir konsep (ada contoh terisi)
│   ├── shot-list.md                  tabel shot
│   └── render-sheet.md               setting render per shot + checklist
└── scripts/
    ├── blender_video_preflight.py    cek fps, resolusi, engine, sampel, tekstur, kamera
    ├── blender_render_shots.py       render per marker shot, PNG, resumable
    └── blender_camera_shake.py       bake getaran kamera handheld
```

## Cara menjalankan script

Ketiganya **di dalam Blender**: workspace `Scripting` → `Open` → pilih file `.py`
→ `Run Script`. Output di `Window → Toggle System Console` (Windows/Linux) atau
terminal tempat Blender dijalankan (macOS).

`[!!]` memblokir render, `[~]` informasi, `[--]` dilewati. Tidak ada yang
mengubah scene, kecuali `blender_camera_shake.py` — script itu sengaja menulis
keyframe, jadi simpan file dulu atau jalankan pada salinan kamera.

`blender_render_shots.py` membaca **marker timeline**. Namai marker seperti
`SHOT_010_intro`, `SHOT_020_reveal` di awal tiap shot, lalu script merender tiap
rentang marker ke `//render/<nama_marker>/`. Urutan shot ditentukan oleh **posisi
frame** marker, bukan nomornya — nomor hanya untuk kamu (dan untuk mengurutkan
hasil di folder). Frame yang sudah ada tidak dirender ulang, jadi menjalankan
ulang setelah crash aman.

## Konvensi project ini (TemanTown)

- Folder kerja: `assets/video/<judul>/` dengan subfolder `blend/`, `shots/`,
  `audio/`, `out/`. Binernya di-`.gitignore` (sama seperti rig dan animasi).
- Nama shot **3 digit**: `shot_010`, `shot_020`, `shot_030`. Jarak 10 memberi
  ruang menyisipkan shot tanpa menomori ulang semuanya.
- Nama file final: `<judul>_v01.mp4`, naik nomor tiap ekspor. Jangan timpa.
- Karakter dan set yang dipakai ulang (Teman, waypoint town) disimpan sebagai
  `.blend` terpisah lalu di-*append*, bukan di-copy antar file.
- Kalau video ini memakai animasi yang juga dipakai game, angka keyframe-nya ada
  di `docs/02-resep-animasi-teman.md`. Untuk video, gerakannya boleh
  diperpanjang/diperkaya — tapi simpan sebagai action baru (`Teman_Wave_Video`)
  supaya versi game tidak ikut berubah.

## Batas kejujuran skill ini

- Script di `scripts/` ditulis untuk dijalankan **di dalam Blender**, bukan di
  sini. Belum dijalankan di mesin mana pun. Kalau ada `AttributeError`, biasanya
  nama properti Blender yang bergeser antar versi — perbaiki di tempat.
- Angka sampel, watt lampu, dan lensa di sini adalah **titik awal yang wajar**,
  bukan hasil uji. Render satu frame, lihat, baru putuskan.
- Versi Blender bergerak cepat: 5.0 keluar 18 November 2025, dan manual yang
  beredar saat skill ini ditulis adalah 5.3. Nama menu bisa berbeda di versimu;
  percayai UI-nya.
- Render farm, harga plugin, dan nama tool berubah tanpa pemberitahuan. Cek
  halaman resminya sebelum berjanji soal waktu atau biaya.
- Status klaim per klaim ada di `references/11-riset-status.md`.

## Sumber

**Dokumentasi resmi Blender** (angka & setting di skill ini)
- Render EEVEE — https://docs.blender.org/manual/en/latest/render/eevee/index.html
- Sampling EEVEE (TAA) — https://docs.blender.org/manual/en/latest/render/eevee/render_settings/sampling.html
- Motion blur EEVEE (shutter, steps) — https://docs.blender.org/manual/en/latest/render/eevee/render_settings/motion_blur.html
- Sampling & denoise Cycles — https://docs.blender.org/manual/en/latest/render/cycles/render_settings/sampling.html
- Output & encoding (PNG vs video) — https://docs.blender.org/manual/en/latest/render/output/properties/output.html
- Node yang tidak didukung EEVEE (termasuk `Shader to RGB` khusus EEVEE) —
  https://docs.blender.org/manual/en/latest/render/eevee/limitations/nodes_support.html
- Release notes Blender 5.0 — https://developer.blender.org/docs/release_notes/5.0/
- EEVEE di Blender 5.0 (id engine jadi `BLENDER_EEVEE`, AO pindah ke view layer) —
  https://developer.blender.org/docs/release_notes/5.0/eevee/
- Manual animasi (marker kamera, NLA) — https://docs.blender.org/manual/en/latest/animation/index.html

**Dokumentasi resmi Roblox**
- Blender ↔ Studio: unit, sumbu, skala, export/import —
  https://create.roblox.com/docs/art/blender
- Spesifikasi karakter (15 mesh, hierarchy R15) —
  https://create.roblox.com/docs/avatar/character-bodies/specifications
- Dynamic head: 17 pose FACS wajib — https://create.roblox.com/docs/avatar/dynamic-heads/specifications
- Animation capture (wajah via webcam, badan via video) —
  https://create.roblox.com/docs/animation/capture
- Animation Editor — https://create.roblox.com/docs/animation/editor

**Spesifikasi platform**
- YouTube, setelan encoding upload — https://support.google.com/youtube/answer/1722171

**Tool**
- Den_S, Blender rig exporter/animation importer —
  https://devforum.roblox.com/t/blender-rig-exporteranimation-importer/34729
- RBXMonkey (fork Den_S, Blender 4.x/5.x, live sync) —
  https://github.com/Cautioned/Blender-Animations-Plugin
- Plugin resmi Roblox untuk upload mesh (bukan animasi) —
  https://github.com/Roblox/roblox-blender-plugin
- Moon Animator 2 (plugin Studio, berbayar) —
  https://create.roblox.com/store/asset/4725618216/Moon-Animator-2
- Rhubarb Lipsync NG (lip sync otomatis di Blender) —
  https://github.com/Premik/blender_rhubarb_lipsync_ng
- SheepIt, render farm komunitas gratis — https://www.sheepit-renderfarm.com
