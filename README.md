# Koleksi Skill Muse

![Total Skills](https://img.shields.io/badge/skills-222-blue?style=flat-square)
![Kategori](https://img.shields.io/badge/kategori-10-informational?style=flat-square)
![License: MIT](https://img.shields.io/badge/license-MIT-green?style=flat-square)

Kumpulan **222 skill custom** untuk Muse (Meta AI agent) — workflow, panduan, dan playbook yang dikumpulkan dari riset GitHub, X, dan sumber lain, lalu dibedah kritis sebelum dipasang.

Skill bawaan Muse (57 skill) **tidak** termasuk di repo ini — yang ada di sini hanya skill custom.

## Kategori

| Kategori | Jumlah | Cakupan |
|---|---:|---|
| [Video & Animasi](video-animasi/) | 94 | Blender, 3D/WebGL, motion design, Remotion, FFmpeg, AI video |
| [Pengembangan Software](pengembangan-software/) | 48 | Coding workflow, arsitektur, testing, tooling, dan automasi |
| [Produktivitas](produktivitas/) | 27 | Riset, catatan, dokumentasi, dan alur kerja harian |
| [Desain Grafis](desain-grafis/) | 19 | UI/UX, aset visual, ilustrasi, dan sistem desain |
| [Bisnis & Pemasaran](bisnis-pemasaran/) | 7 | Strategi produk, riset pasar, dan growth |
| [Musik & Audio](musik-audio/) | 7 | Produksi audio, musik, dan pemrosesan suara |
| [Game Dev](game-dev/) | 5 | Pengembangan game, pipeline aset, dan tooling |
| [Keamanan](keamanan/) | 5 | Audit keamanan, hardening, dan praktik aman |
| [Penulisan & Konten](penulisan-konten/) | 5 | Copywriting, skrip, dan alur konten |
| [Lainnya](lainnya/) | 5 | Utilitas dan eksperimen lintas kategori |
| **Total** | **222** | |

## Cara pakai

Clone repo ini terlebih dahulu:

```bash
git clone https://github.com/aleereall/muse-skills.git
```

Lalu pasang skill yang dibutuhkan:

1. Pilih skill yang mau dipakai, salin foldernya ke `~/workspace/custom-skills/` di mesin Muse kamu.
2. Pastikan file `skill.yaml` di dalam folder skill itu punya `include_in_prompt: false` (semua skill di repo ini sudah begitu).
3. Baca `SKILL.md` di folder skill untuk cara pakai, batasan, dan sumber aslinya.

## Catatan

- Tiap `SKILL.md` mencantumkan sumber aslinya (repo GitHub / postingan / dokumentasi). Tool pihak ketiga tetap mengikuti lisensinya masing-masing — repo ini hanya berisi panduan pemakaian yang ditulis ulang.
- Beberapa skill adalah panduan saja (butuh GPU / laptop / akun berbayar untuk jalan) — keterangannya ada di `SKILL.md` masing-masing.
- Jangan taruh secret (API key, token, private key) di dalam file skill.

## Lisensi

Dirilis di bawah lisensi [MIT](LICENSE).
