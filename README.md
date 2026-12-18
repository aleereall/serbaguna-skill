# Serbaguna Skill

<!-- BADGES:START -->
![Total Skills](https://img.shields.io/badge/skills-274-blue?style=flat-square)
![Kategori](https://img.shields.io/badge/kategori-10-informational?style=flat-square)
![License: MIT](https://img.shields.io/badge/license-MIT-green?style=flat-square)
<!-- BADGES:END -->

Koleksi terkurasi berisi **custom skills, workflow end-to-end, dan installer universal lintas AI agent** — mencakup produksi video & animasi 3D, motion graphics 60 FPS, software engineering, produktivitas, desain grafis, bisnis, game dev, audio, hingga keamanan.

Seluruh skill mengikuti standar terbuka **Agent Skills** (`SKILL.md` dengan YAML frontmatter `name` & `description`) plus `skill.yaml`, sehingga **langsung siap pakai di Antigravity, Claude Code, Codex CLI, Cursor, Gemini CLI, OpenCode, Windsurf**, maupun agent lain yang mendukung `.agents/skills/`.

## Struktur Repo

```text
serbaguna-skill/
├── skills/                     # Semua skill dikelompokkan rapi dalam 10 kategori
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
├── workflows/                  # Workflow end-to-end terstruktur per kategori
├── reports/                    # Digest riset tren skill & workflow berkala
├── scripts/
│   ├── build-catalog.mjs       # Generator & validator katalog + frontmatter lintas-agent
│   └── install-skills.mjs      # Installer universal lintas AI agent (zero dependency)
├── install.sh / install.ps1    # Wrapper 1-perintah untuk macOS/Linux & Windows
├── AGENTS.md / CLAUDE.md       # Panduan otomatis saat repo dibuka oleh AI agent
├── .github/workflows/
│   └── validate-skills.yml     # CI validasi skill, frontmatter, secret & installer
└── CATALOG.md                  # Indeks lengkap semua skill (searchable)
```

## Kategori Skill

<!-- CATALOG:START -->
| Kategori | Jumlah | Cakupan |
|---|---:|---|
| [Video & Animasi](skills/video-animasi/) | 131 | Blender, 3D/WebGL, Roblox animation, motion design, Remotion, FFmpeg, AI video |
| [Pengembangan Software](skills/pengembangan-software/) | 48 | Coding workflow, arsitektur, testing, tooling, dan automasi |
| [Produktivitas](skills/produktivitas/) | 27 | Riset, catatan, dokumentasi, dan alur kerja harian |
| [Desain Grafis](skills/desain-grafis/) | 20 | UI/UX, aset visual, ilustrasi, dan sistem desain |
| [Bisnis & Pemasaran](skills/bisnis-pemasaran/) | 10 | Strategi produk, riset pasar, dan growth |
| [Musik & Audio](skills/musik-audio/) | 7 | Produksi audio, musik, dan pemrosesan suara |
| [Game Dev](skills/game-dev/) | 5 | Pengembangan game, pipeline aset, dan tooling |
| [Keamanan](skills/keamanan/) | 12 | Audit keamanan, hardening, dan praktik aman |
| [Penulisan & Konten](skills/penulisan-konten/) | 9 | Copywriting, skrip, dan alur konten |
| [Lainnya](skills/lainnya/) | 5 | Utilitas dan eksperimen lintas kategori |
| **Total** | **274** | [Lihat katalog lengkap semua skill →](CATALOG.md) |
<!-- CATALOG:END -->

## Cara Pasang (Siap Pakai di Semua Agent)

Clone repo ini (membutuhkan Node.js 18+):

```bash
git clone https://github.com/aleereall/serbaguna-skill.git
cd serbaguna-skill
```

### 1 Perintah untuk Semua Agent (`install.sh` / `install.ps1`)

| Target Agent | Direktori Global | Perintah Cepat (macOS / Linux) | Perintah Cepat (Windows PowerShell) |
|---|---|---|---|
| **Semua Agent Sekaligus** | Semua path di bawah | `./install.sh --agent all --all` | `.\install.ps1 --agent all --all` |
| **Google Antigravity** | `~/.gemini/config/plugins/serbaguna-skill/skills/` | `./install.sh --agent antigravity --all` | `.\install.ps1 --agent antigravity --all` |
| **Claude Code** | `~/.claude/skills/` | `./install.sh --agent claude --all` | `.\install.ps1 --agent claude --all` |
| **OpenAI Codex CLI** | `~/.codex/skills/` | `./install.sh --agent codex --all` | `.\install.ps1 --agent codex --all` |
| **Gemini CLI** | `~/.gemini/skills/` | `./install.sh --agent gemini --all` | `.\install.ps1 --agent gemini --all` |
| **Cursor** | `~/.cursor/skills/` | `./install.sh --agent cursor --all` | `.\install.ps1 --agent cursor --all` |
| **OpenCode** | `~/.config/opencode/skills/` | `./install.sh --agent opencode --all` | `.\install.ps1 --agent opencode --all` |
| **Windsurf** | `~/.codeium/windsurf/skills/` | `./install.sh --agent windsurf --all` | `.\install.ps1 --agent windsurf --all` |
| **Standar Universal** | `~/.agents/skills/` | `./install.sh --agent agents --all` | `.\install.ps1 --agent agents --all` |

Contoh pemasangan selektif (per kategori, per skill, atau scope proyek):

```bash
# Lihat daftar kategori & jumlah skill
node scripts/install-skills.mjs --list

# Pasang hanya kategori video-animasi & desain-grafis ke Claude Code + Codex
node scripts/install-skills.mjs --agent claude,codex --category video-animasi,desain-grafis

# Pasang skill tertentu ke folder proyek saat ini (.agents/skills/)
node scripts/install-skills.mjs --agent agents --scope project --skill sulap-motion,hyperframes,brand-intake
```

## Workflows Terstruktur

Lihat [`workflows/README.md`](workflows/README.md) untuk **12 workflow end-to-end** siap eksekusi (Video & Animasi 60 FPS / Vertical Shorts / Roblox Blender, Keamanan & Bug Bounty, serta Kreator Konten Multi-Platform).

## Workflow Kontribusi & Validasi

Setiap skill berada di `skills/<kategori>/<nama-skill>/` dan wajib memiliki:
- `SKILL.md` — dokumentasi & instruksi eksekusi skill **dengan YAML frontmatter (`name`, `description`)**
- `skill.yaml` — metadata katalog (`name`, `title`, `description`, `category`, `include_in_prompt: false`)

Setelah menambah atau mengubah skill, jalankan:

```bash
node scripts/build-catalog.mjs --fix-frontmatter   # Sinkronkan frontmatter, README & CATALOG
node scripts/build-catalog.mjs --check             # Validasi penuh (sama seperti CI)
```

## GitHub Actions CI

| Workflow | Trigger | Fungsi |
|---|---|---|
| [`validate-skills.yml`](.github/workflows/validate-skills.yml) | Otomatis saat `push` / `pull_request` / manual | Validasi `SKILL.md` + YAML frontmatter lintas-agent + `skill.yaml`, scan file sampah/secret/path pribadi/ukuran >50 MB, sinkronisasi katalog, dan smoke test installer |

## Catatan & Lisensi

- Tiap `SKILL.md` / `LICENSE*` mencantumkan sumber & lisensi pihak ketiga (MIT / Apache-2.0) yang tetap dihormati.
- Jangan menaruh secret (API key, token, private key) atau paket berlisensi pribadi/berbayar di repo publik ini.
- Repo utama dirilis di bawah lisensi [MIT](LICENSE).
