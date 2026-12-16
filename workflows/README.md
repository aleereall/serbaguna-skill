# Workflows Terstruktur per Kategori

Kumpulan **workflow end-to-end** yang merangkai beberapa skill di repo [`serbaguna-skill`](../README.md) menjadi alur kerja praktis dari awal hingga selesai, dikelompokkan rapi sesuai kategori.

## Daftar Kategori Workflow

### 1. Video & Animasi (`workflows/video-animasi/`)
| Workflow | Ringkasan | Skill Terkait |
|---|---|---|
| [01 — Post-Production Otomatis: Cut, Caption & Export](video-animasi/01-post-production-auto-cut-caption.md) | Ubah footage mentah jadi video siap tayang (silence cut, word caption, scene cut, NLE/FFmpeg, QC) | `unattended-video-editing-room`, `local-ai-video-dubbing-clipping`, `ffmpeg`, `davinci-mcp` |
| [02 — Code-First Launch Film & Motion Graphics](video-animasi/02-code-first-launch-film.md) | Buat launch film/promo komersial berbasis kode tanpa After Effects dengan anti-slop QA gate | `code-first-launch-film-stack`, `remotion-skills`, `hyperframes`, `motion-design-skill`, `ffmpeg` |
| [03 — Footage Cleanup → Versioned Shorts Studio](video-animasi/03-footage-cleanup-versioned-shorts-studio.md) | Bersihkan footage (hapus objek, pisah vokal, upscale), tangkap gaya edit dari tutorial, produksi Shorts, dan simpan tiap versi + feedback | `ai-footage-cleanup-restoration`, `tutorial-to-editing-skill`, `video-agent-skills`, `agentic-video-versioning`, `create-logo-motion`, `ffmpeg` |

### 2. Keamanan — Bug Bounty & White Hat (`workflows/keamanan/`)
| Workflow | Ringkasan | Skill Terkait |
|---|---|---|
| [01 — Authorized Bug Bounty 5-Phase Pipeline](keamanan/01-authorized-bug-bounty-5-phase.md) | Alur riset bug bounty etis & *scope-enforced* dari Scope Lock sampai laporan triage-ready | `agentic-bug-hunter-workflow`, `anti-slop-security-triage`, `amass`, `bug-bounty-latest`, `sandboxed-multi-agent-security-assessment` |
| [02 — White-Hat PR AppSec & Sandbox Loop](keamanan/02-whitehat-pr-appsec-loop.md) | Siklus audit keamanan otomatis di setiap Pull Request lengkap dengan laporan *untested surface* | `pr-appsec-verification-loop`, `anti-slop-security-triage` |
| [03 — Pre-Ship Codebase Security Audit](keamanan/03-pre-ship-codebase-security-audit.md) | Vetting skill + guardrail, audit multi-fase di sandbox dengan verifikasi agent kedua, validasi staging ber-RoE, triage, dan fix + regresi | `agent-skill-supply-chain-vetting`, `cloudflare-security-audit-skill`, `authorized-ai-pentest-roe`, `anti-slop-security-triage`, `pr-appsec-verification-loop` |

### 3. Kreator Konten — YouTube, TikTok, Instagram & Facebook (`workflows/kreator-sosmed/`)
| Workflow | Ringkasan | Skill Terkait |
|---|---|---|
| [01 — YouTube Long-Form → Multi-Platform Shorts Factory](kreator-sosmed/01-youtube-long-to-shorts-factory.md) | Ubah 1 topik pilar jadi 1 video YouTube panjang + 8–14 klip native lintas YT Shorts, TikTok, IG & FB Reels | `creator-outlier-research`, `youtube-retention-scripting`, `autoclip-shorts-factory`, `short-form-hook-scoring`, `multi-platform-creator-distribution` |
| [02 — TikTok, IG Reels & FB Reels Viral Iteration Loop](kreator-sosmed/02-tiktok-ig-fb-reels-viral-loop.md) | Siklus mingguan audit 30 post, mining outlier & komentar, hook 3 detik + skor 0–100, distribusi native, dan evaluasi retensi | `creator-outlier-research`, `short-form-hook-scoring`, `short-video-content`, `multi-platform-creator-distribution` |
| [03 — YouTube Daily Outlier Radar → Weekly Channel Ops](kreator-sosmed/03-youtube-daily-outlier-weekly-ops.md) | Radar outlier harian via YouTube Data API, ritme mingguan 1 long + 1 simple + 3 Shorts, packaging, distribusi native, dan comment mining 48 jam | `youtube-outlier-daily-monitor`, `youtube-channel-ops-suite`, `youtube-retention-scripting`, `short-form-hook-scoring`, `video-agent-skills`, `multi-platform-creator-distribution` |

---

[← Kembali ke README utama](../README.md) · [Lihat Katalog Skill](../CATALOG.md)
