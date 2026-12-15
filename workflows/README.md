# Workflows Terstruktur per Kategori

Kumpulan **workflow end-to-end** yang merangkai beberapa skill di repo [`serbaguna-skill`](../README.md) menjadi alur kerja praktis dari awal hingga selesai, dikelompokkan rapi sesuai kategori.

## Daftar Kategori Workflow

### 1. Video & Animasi (`workflows/video-animasi/`)
| Workflow | Ringkasan | Skill Terkait |
|---|---|---|
| [01 — Post-Production Otomatis: Cut, Caption & Export](video-animasi/01-post-production-auto-cut-caption.md) | Ubah footage mentah jadi video siap tayang (silence cut, word caption, scene cut, NLE/FFmpeg, QC) | `unattended-video-editing-room`, `local-ai-video-dubbing-clipping`, `ffmpeg`, `davinci-mcp` |
| [02 — Code-First Launch Film & Motion Graphics](video-animasi/02-code-first-launch-film.md) | Buat launch film/promo komersial berbasis kode tanpa After Effects dengan anti-slop QA gate | `code-first-launch-film-stack`, `remotion-skills`, `hyperframes`, `motion-design-skill`, `ffmpeg` |

### 2. Keamanan — Bug Bounty & White Hat (`workflows/keamanan/`)
| Workflow | Ringkasan | Skill Terkait |
|---|---|---|
| [01 — Authorized Bug Bounty 5-Phase Pipeline](keamanan/01-authorized-bug-bounty-5-phase.md) | Alur riset bug bounty etis & *scope-enforced* dari Scope Lock sampai laporan triage-ready | `agentic-bug-hunter-workflow`, `anti-slop-security-triage`, `amass`, `bug-bounty-latest`, `sandboxed-multi-agent-security-assessment` |
| [02 — White-Hat PR AppSec & Sandbox Loop](keamanan/02-whitehat-pr-appsec-loop.md) | Siklus audit keamanan otomatis di setiap Pull Request lengkap dengan laporan *untested surface* | `pr-appsec-verification-loop`, `anti-slop-security-triage` |

---

[← Kembali ke README utama](../README.md) · [Lihat Katalog Skill](../CATALOG.md)
