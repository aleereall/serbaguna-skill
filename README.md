# Serbaguna Skill

<!-- BADGES:START -->
![Total Skills](https://img.shields.io/badge/skills-246-blue?style=flat-square)
![Kategori](https://img.shields.io/badge/kategori-10-informational?style=flat-square)
![License: MIT](https://img.shields.io/badge/license-MIT-green?style=flat-square)
<!-- BADGES:END -->

Koleksi terkurasi berisi **custom skills, workflow, dan playbook** serbaguna untuk AI agent — mencakup produksi video & animasi 3D, software engineering, produktivitas, desain, game dev, audio, hingga keamanan.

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
├── workflows/              # Workflow end-to-end terstruktur per kategori (video, keamanan & kreator sosmed)
├── reports/                # Digest riset tren skill & workflow berkala dari X
├── scripts/
│   └── build-catalog.mjs   # Generator & validator otomatis katalog skill
├── .github/workflows/
│   └── validate-skills.yml # CI validasi skill & sinkronisasi katalog
└── CATALOG.md              # Indeks lengkap semua skill (searchable)
```

## Kategori Skill

<!-- CATALOG:START -->
| Kategori | Jumlah | Cakupan |
|---|---:|---|
| [Video & Animasi](skills/video-animasi/) | 104 | Blender, 3D/WebGL, Roblox animation, motion design, Remotion, FFmpeg, AI video |
| [Pengembangan Software](skills/pengembangan-software/) | 48 | Coding workflow, arsitektur, testing, tooling, dan automasi |
| [Produktivitas](skills/produktivitas/) | 27 | Riset, catatan, dokumentasi, dan alur kerja harian |
| [Desain Grafis](skills/desain-grafis/) | 19 | UI/UX, aset visual, ilustrasi, dan sistem desain |
| [Bisnis & Pemasaran](skills/bisnis-pemasaran/) | 10 | Strategi produk, riset pasar, dan growth |
| [Musik & Audio](skills/musik-audio/) | 7 | Produksi audio, musik, dan pemrosesan suara |
| [Game Dev](skills/game-dev/) | 5 | Pengembangan game, pipeline aset, dan tooling |
| [Keamanan](skills/keamanan/) | 12 | Audit keamanan, hardening, dan praktik aman |
| [Penulisan & Konten](skills/penulisan-konten/) | 9 | Copywriting, skrip, dan alur konten |
| [Lainnya](skills/lainnya/) | 5 | Utilitas dan eksperimen lintas kategori |
| **Total** | **246** | [Lihat katalog lengkap semua skill →](CATALOG.md) |
<!-- CATALOG:END -->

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

## GitHub Actions Workflow

| Workflow | Trigger | Fungsi |
|---|---|---|
| [`validate-skills.yml`](.github/workflows/validate-skills.yml) | Otomatis saat `push` / `pull_request` | Memvalidasi kelengkapan `SKILL.md` + `skill.yaml`, cek file sampah/secret, dan memastikan katalog selalu sinkron |

## Catatan

- Tiap `SKILL.md` mencantumkan sumber aslinya (repo GitHub / dokumentasi / referensi). Tool pihak ketiga tetap mengikuti lisensinya masing-masing.
- Jangan menaruh secret (API key, token, private key) di dalam file skill.

## Lisensi

Dirilis di bawah lisensi [MIT](LICENSE).
