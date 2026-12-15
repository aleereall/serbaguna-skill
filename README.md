# Serbaguna Skill

<!-- BADGES:START -->
![Total Skills](https://img.shields.io/badge/skills-224-blue?style=flat-square)
![Kategori](https://img.shields.io/badge/kategori-10-informational?style=flat-square)
![Projects](https://img.shields.io/badge/projects-1-purple?style=flat-square)
![License: MIT](https://img.shields.io/badge/license-MIT-green?style=flat-square)
<!-- BADGES:END -->

Koleksi terkurasi berisi **custom skills, workflow, playbook, dan project referensi** serbaguna untuk AI agent — mencakup produksi video & animasi 3D, software engineering, produktivitas, desain, game dev, audio, hingga keamanan.

## Struktur Repo

```text
serbaguna-skill/
├── skills/                 # Semua skill dikelompokkan dalam 10 kategori
│   ├── video-animasi/
│   ├── pengembangan-software/
│   ├── produktivitas/
│   ├── desain-grafis/
│   ├── bisnis-pemasaran/
│   ├── musik-audio/
│   ├── game-dev/
│   ├── keamanan/
│   ├── penulisan-konten/
│   └── lainnya/
├── projects/               # Contoh project & template siap pakai
│   └── temantown/          # NPC town Roblox (R15) + pipeline Blender & Remotion
├── scripts/
│   └── build-catalog.mjs   # Generator & validator otomatis katalog skill
├── .github/workflows/      # CI validasi skill + workflow render/smoke TemanTown
└── CATALOG.md              # Indeks lengkap semua skill (searchable)
```

## Kategori Skill

<!-- CATALOG:START -->
| Kategori | Jumlah | Cakupan |
|---|---:|---|
| [Video & Animasi](skills/video-animasi/) | 96 | Blender, 3D/WebGL, Roblox animation, motion design, Remotion, FFmpeg, AI video |
| [Pengembangan Software](skills/pengembangan-software/) | 48 | Coding workflow, arsitektur, testing, tooling, dan automasi |
| [Produktivitas](skills/produktivitas/) | 27 | Riset, catatan, dokumentasi, dan alur kerja harian |
| [Desain Grafis](skills/desain-grafis/) | 19 | UI/UX, aset visual, ilustrasi, dan sistem desain |
| [Bisnis & Pemasaran](skills/bisnis-pemasaran/) | 7 | Strategi produk, riset pasar, dan growth |
| [Musik & Audio](skills/musik-audio/) | 7 | Produksi audio, musik, dan pemrosesan suara |
| [Game Dev](skills/game-dev/) | 5 | Pengembangan game, pipeline aset, dan tooling |
| [Keamanan](skills/keamanan/) | 5 | Audit keamanan, hardening, dan praktik aman |
| [Penulisan & Konten](skills/penulisan-konten/) | 5 | Copywriting, skrip, dan alur konten |
| [Lainnya](skills/lainnya/) | 5 | Utilitas dan eksperimen lintas kategori |
| **Total** | **224** | [Lihat katalog lengkap semua skill →](CATALOG.md) |
<!-- CATALOG:END -->

## Project Referensi

| Project | Deskripsi | Lokasi |
|---|---|---|
| **TemanTown** | NPC town Roblox (R15) lengkap dengan modul Luau/Rojo, resep animasi Blender → Studio, dan project video Remotion 9:16 tanpa GPU | [`projects/temantown/`](projects/temantown/) |

## Cara Pakai

Clone repo ini:

```bash
git clone https://github.com/aleereall/serbaguna-skill.git
```

### Memasang Skill
1. Buka [`CATALOG.md`](CATALOG.md) atau folder [`skills/`](skills/) untuk memilih skill yang dibutuhkan.
2. Salin folder skill pilihanmu ke direktori custom skills di agent yang kamu pakai (misalnya `~/workspace/custom-skills/`, `.agents/skills/`, atau `.claude/skills/`).
3. Baca `SKILL.md` di dalam folder skill untuk panduan lengkap, prasyarat (GPU/CPU/tool lokal), dan sumber aslinya.

### Menambah atau Memperbarui Skill (Workflow Kontribusi)
Setiap skill berada di `skills/<kategori>/<nama-skill>/` dan wajib memiliki:
- `SKILL.md` — dokumentasi & instruksi eksekusi skill
- `skill.yaml` — metadata (`name`, `title`, `description`, `category`, `include_in_prompt: false`)

Setelah menambah/mengubah skill, jalankan generator katalog agar `README.md`, `CATALOG.md`, dan README tiap kategori otomatis sinkron:

```bash
node scripts/build-catalog.mjs
```

Untuk memvalidasi struktur dan memastikan tidak ada file sampah atau secret yang ikut masuk:

```bash
node scripts/build-catalog.mjs --check
```

## GitHub Actions Workflows

| Workflow | Trigger | Fungsi |
|---|---|---|
| [`validate-skills.yml`](.github/workflows/validate-skills.yml) | Otomatis saat `push` / `pull_request` | Memvalidasi kelengkapan `SKILL.md` + `skill.yaml`, cek secret/file sampah, dan memastikan katalog sinkron |
| [`temantown-blender-smoke.yml`](.github/workflows/temantown-blender-smoke.yml) | Manual (`workflow_dispatch`) | Smoke test headless Blender untuk skrip skill `roblox-blender-animation` & `roblox-blender-video` |
| [`temantown-render-video.yml`](.github/workflows/temantown-render-video.yml) | Manual (`workflow_dispatch`) | Render video Remotion 9:16 `projects/temantown/video/` di runner Linux tanpa GPU |

## Catatan

- Tiap `SKILL.md` mencantumkan sumber aslinya (repo GitHub / dokumentasi / referensi). Tool pihak ketiga tetap mengikuti lisensinya masing-masing.
- Jangan menaruh secret (API key, token, private key) di dalam file skill atau project.

## Lisensi

Dirilis di bawah lisensi [MIT](LICENSE).
