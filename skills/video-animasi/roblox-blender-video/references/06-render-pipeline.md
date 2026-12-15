# Gate 7 — pipeline render

Render adalah satu-satunya bagian yang tidak bisa diperbaiki dengan mengubah
pikiran. Karena itu aturannya: kecil, bisa diulang, dan bisa dilanjutkan.

## 6.1 Struktur folder

```
assets/video/Teman_Halo/          ← .gitignore (biner)
├── blend/Video_Teman_Halo.blend
├── render/
│   ├── shot_010_wide/
│   │   ├── shot_010_wide_0001.png
│   │   └── ...
│   ├── shot_020_medium/
│   └── animatic/
├── audio/voice.wav  music.mp3  sfx_footstep.wav
└── out/Teman_Halo_v01.mp4
```

Satu folder per shot, bukan satu folder berisi semua frame. Alasannya: setelah
60 shot, folder campuran tidak bisa diaudit, dan `blender_render_shots.py`
menulis ke folder per shot secara otomatis.

## 6.2 Render per shot, lewat marker

Jangan render satu timeline panjang dalam satu kali jalan. Alasannya:

- Satu shot bermasalah = seluruh render harus diulang kalau digabung.
- Kamera dan collection per shot bisa di-*exclude*, jadi render lebih cepat.
- Kalau Blender crash di jam ke-4, yang hilang hanya shot yang sedang jalan.

Cara pakai `scripts/blender_render_shots.py`:

1. Timeline-mu punya marker bernama `SHOT_010_wide`, `SHOT_020_medium`, ... di
   frame awal tiap shot, dan `Bind Camera` ke kamera shot itu.
2. Script membaca semua marker `SHOT_*`, mengurutkannya berdasarkan nomor, dan
   merender rentang dari marker itu sampai marker berikutnya minus 1 frame.
3. Output: `//render/<nama_marker>/<nama_marker>_####.png`.
4. `Use Overwrite = OFF` + `Placeholders = ON`: frame yang sudah ada dilewati,
   jadi menjalankan ulang setelah crash melanjutkan dari frame terakhir.

Setelan yang dipakai script (bisa diubah di bagian atas file): resolusi, persen,
format PNG, dan opsi `SKIP_EXISTING`.

## 6.3 Render ke PNG, jangan ke MP4

Blender manual menyatakan ini langsung: merender langsung ke format video
berisiko — kalau ada masalah di tengah render, file bisa jadi tidak bisa diputar
dan semuanya harus diulang. PNG sequence:

- bisa dilanjutkan dari frame mana pun;
- bisa di-encode ulang dengan setting berbeda tanpa render ulang;
- bisa diperiksa satu-satu (frame aneh ketahuan sebelum jadi video).

Format: `PNG`, `RGB`, `8-bit`, `Compression 15%`. 8-bit cukup untuk upload;
pakai `OpenEXR` hanya kalau akan melakukan color grading serius.

## 6.4 Menggabung PNG jadi MP4

**Cara A — Blender Video Sequencer (tanpa tool lain):**

1. Workspace `Video Editing` → `Add → Image/Sequence` → pilih semua PNG shot
   (atau satu strip per shot, diurutkan).
2. `Output Properties`: `Frame Rate` = fps video, resolusi = resolusi shot.
3. `Output → Media Type = Video`, container `MPEG-4`, codec `H.264`,
   `Output Quality = High Quality`, audio `AAC`, 48 kHz, stereo.
4. `Render → Render Animation`.

Blender VSE juga tempat menambahkan audio, teks, dan transisi — cukup untuk video
pendek, dan tidak perlu install apa pun.

**Cara B — ffmpeg (lebih cepat, lebih bisa diulang):**

```bash
# satu shot
ffmpeg -framerate 30 -i shot_010_wide_%04d.png \
  -c:v libx264 -crf 18 -pix_fmt yuv420p -movflags +faststart shot_010.mp4

# gabung semua shot sesuai urutan (buat daftar dulu)
printf "file '%s'\n" shot_*.mp4 > list.txt
ffmpeg -f concat -safe 0 -i list.txt -c copy Teman_Halo_silent.mp4

# tambah audio tanpa encode ulang video
ffmpeg -i Teman_Halo_silent.mp4 -i audio/mix.wav \
  -c:v copy -c:a aac -b:a 384k -shortest Teman_Halo_v01.mp4
```

`-crf 18` = kualitas tinggi (angka lebih kecil = lebih bagus & lebih besar).
`-pix_fmt yuv420p` wajib untuk kompatibilitas pemutar. `-movflags +faststart`
membuat video bisa diputar sebelum selesai diunduh — ini salah satu syarat
YouTube.

## 6.5 Render farm

Kalau satu video butuh lebih dari beberapa jam render di mesin sendiri, farm
lebih murah daripada listrik dan waktu.

| Opsi | Model | Catatan |
|---|---|---|
| **SheepIt** | gratis, komunitas, antrean; "bayar" dengan merender proyek orang lain | situsnya menyebut mendukung Cycles, EEVEE, dan Workbench; sebagian pengguna melaporkan proyek EEVEE lebih lambat/antre lebih panjang — uji satu shot dulu |
| **Farm berbayar** (Super Renders Farm, Blendergrid, RenderStreet, dan sejenisnya) | bayar per jam GPU | harga & dukungan EEVEE berubah; cek halaman mereka sebelum berjanji soal biaya |
| **Cloud desktop** (VM GPU dengan Blender terpasang) | bayar per jam, kendali penuh | paling fleksibel; bisa dipakai untuk seluruh pipeline, bukan hanya render |
| **Komputer teman** | gratis | paling sering gagal karena versi Blender & tekstur tidak cocok |

Tiga syarat sebelum mengunggah proyek ke farm, dan ketiganya sering dilupakan:

1. **Pack resources** (`File → External Data → Pack Resources`). Tanpa ini,
   frame keluar abu-abu tanpa error.
2. **Versi Blender sama** dengan yang dipakai farm. Buka file di versi lain bisa
   mengubah shading.
3. **Path output relatif** (`//render/...`), bukan absolut.

Untuk video Roblox yang biasanya hanya 15–60 detik dan EEVEE, farm sering tidak
perlu: 300–1800 frame EEVEE masih bisa diselesaikan semalam di satu GPU.

## 6.6 Kalau tidak ada komputer

Tiga jalan, urut dari yang paling menghasilkan:

1. **Cloud desktop / VM GPU.** Blender dijalankan di mesin sewaan, diakses dari
   HP atau tablet lewat remote desktop. Pipeline sama persis dengan dokumen ini;
   yang berubah hanya di mana Blender-nya hidup. Ini satu-satunya cara
   mengerjakan jalur A tanpa PC.
2. **Render farm untuk file .blend yang sudah jadi.** Membutuhkan seseorang
   (atau mesin) yang membuat dan mengunggah file-nya sekali. Setelah itu render
   dan unduhan hasilnya bisa dari HP.
3. **Jalur B: Studio + Moon Animator + screen capture.** Tidak butuh Blender
   sama sekali. Animasi dibuat di Studio, direkam dengan perekam layar (OBS di
   komputer; perekam bawaan di HP), lalu diedit. Kualitas kamera dan lighting
   terbatas, tapi hasilnya terasa asli Roblox dan bisa selesai hari itu.

Yang **tidak** cocok: GitHub Actions. Runner-nya tidak punya GPU, dan EEVEE butuh
GPU — workflow-nya akan gagal atau jatuh ke CPU yang sangat lambat. Jangan
menghabiskan waktu membangun jalur itu.

## 6.7 Sebelum menekan Render Animation

- [ ] `blender_video_preflight.py` lulus (fps, resolusi, engine, sampel, tekstur)
- [ ] Satu frame final sudah dirender dan dilihat (bukan viewport)
- [ ] Nama file output mengarah ke folder shot yang benar
- [ ] `Overwrite` OFF, `Placeholders` ON
- [ ] Ruang disk cukup: 1080p PNG ± 1,5–3 MB per frame → 900 frame ≈ 2–3 GB
- [ ] Komputer tidak akan sleep (`caffeinate` di macOS, mode daya tinggi di
      Windows), kalau tidak render berhenti di tengah

## 6.8 Setelah render selesai

1. Hitung frame tiap shot: `ls shot_010_wide/*.png | wc -l`. Angka ini harus
   sama dengan `frame_end − frame_start + 1`. Kalau kurang, render ulang shot itu
   dengan `Overwrite` OFF — yang sudah ada akan dilewati.
2. Lihat frame pertama, tengah, terakhir setiap shot. Tiga frame sudah cukup
   untuk menangkap 90% kesalahan.
3. Baru encode. Jangan encode sambil render masih jalan.
