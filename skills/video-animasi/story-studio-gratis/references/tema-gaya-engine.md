# Tema, Gaya, dan Engine

Semua tema di bawah dirender engine lokal yang terpasang di Antigravity ini. Paket gaya
`reel-skills-*` dibuka lewat skill `reel-skills-kit` (lookup pack) atau dipilih lewat
`reel-skills-choose-style`.

## Tema cerita (narasi)

| Tema | Isi | Engine utama |
|---|---|---|
| Cerita Narasi | legenda, misteri, kisah hidup | `cartoon-audio-short` / reel-skills `cartoon-3d` |
| POV Hidup | "POV: kamu hidup sebagai…" lahir sampai akhir | reel-skills `stat-reveal` |
| Sejarah | dokumenter tahun, peta, fakta unik | reel-skills `timeline-rail`, `map-route` / `cartoon-audio-short` |
| Teks Besar | penjelasan singkat, teks raksasa | reel-skills `kinetic-quote`, `kinetic-black` |
| Ensiklopedia Alam | hewan/serangga, fakta macro | `coded-diorama-short` (format "rumah ideal hewan") / reel-skills |
| Bedah Usaha | dari mana usaha sehari-hari untung | reel-skills `chalkboard` |
| Bedah Mesin | cara kerja benda nyata dibelah | `anatomy-film` |
| Bandingkan Produk | isi/bahan produk murah vs mahal | `formula-film` |
| Dialog Tokoh | tokoh bicara bergantian | `cartoon-audio-short` (kartu tokoh) |
| Cerita Anak | dongeng narator + dialog tokoh | `cartoon-audio-short` / reel-skills `cartoon-explainer` |
| Fakta Angka | statistik, angka besar per beat | reel-skills `stat-reveal` |
| Komedi pendek | skit 18 detik | `cartoon-audio-short` |
| Promo Produk | menu/produk, harga asli dari user | `sulap-motion` (promo/iklan) |
| Lirik / quote | lirik diketik sebagai kode | `lyric-code-video` |
| Series Bersambung | part 1, 2, 3… cliffhanger + rekap | engine tema asalnya |

## Tema animasi mini 9:16 (konsep, render lokal)

Penyelamatan Mini (figurin ditolong tangan raksasa), Dapur Mini (masak miniatur + SFX ASMR synth),
Restorasi Benda (pekerja mini perbaiki benda rusak), Makanan Bernyawa (bahan makanan jadi tokoh),
Buah Bicara (buah/sayur ceritakan manfaat), Aku Adalah (organ/kuman/benda bercerita), Edukasi Anak.
Maksimal ±12 scene nyambung per video. Engine: `coded-diorama-short` (diorama 3D toon) atau
`cartoon-audio-short`. Catatan: ini animasi terprogram, bukan AI video — sebut jujur ke user.

## Gaya visual → engine

- Stickman berwarna, kartun flat, whiteboard, kolase kertas, cat air, pixel art, komik noir →
  paket `reel-skills-*` (67 gaya vertikal) atau `typemotion` (47 gaya Remotion).
- Animasi 3D toon berkarakter → `toon-3d-reels` (TypeMotion), `cartoon-audio-short`, atau `segment-zero`.
- Clay 3D, blok 3D, diorama isometrik, sejarah 3D, kartun cel, wayang, boneka kertas, peta relief →
  `motion-format` (14 gaya + 34 Bonus SFX) atau `typemotion` (`typemotion-wayang`, `typemotion-lowpoly`, `typemotion-voxel`, dll.).
- Motion 3D sinematik / promo / 2D 60fps → `kreatorlab-motion-3d` (29 gaya), `kreatorlab-motion-graphics` (42 gaya),
  `sulap-motion` (90 gaya), atau `kinetic-mograph-master` (Remotion kamera estafet).
- Film cerita 3D Blender → `kreatorlab-blender` (HUSH / KALEM).
- Diorama 3D toon satu set yang terisi bertahap → `coded-diorama-short`.
- Figur isometrik teknis yang dibelah / kupas label bahan → `anatomy` + `anatomy-film` / `formula-film`.
- Lirik diketik sebagai kode → `kreatorlab-ketik` atau `lyric-code-video`.
- Edit talking head / podcast → `kreatorlab-video-editor` (36 gaya).
- Gaya realistis/foto dokumenter: hanya pendekatan poster/ilustrasi lokal (atau subagent
  `image-generator` bila user setuju) — tidak ada video AI realistis di jalur gratis ini.

## Konsistensi tokoh

Tulis character bible sekali per proyek: nama, umur kesan, wajah/rambut, baju + warna khas, sifat,
suara. Simpan di folder proyek (`characters.md`) dan pakai ulang persis di tiap scene/part. Bila user
sudah punya tokoh tersimpan, minta/ambil file character bible-nya dan utamakan itu untuk series.
