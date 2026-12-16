# Workflow 03: YouTube Daily Outlier Radar → Weekly Channel Ops

> **Kategori:** Kreator Konten (YouTube + turunan Shorts/Reels/TikTok/FB Reels)  
> **Tujuan:** Ide berbasis data setiap pagi, dieksekusi dalam ritme mingguan yang tetap: 1 video panjang, 1 video sederhana, 3 Shorts — plus comment mining untuk menutup loop.

## Skill yang Dirangkai
1. [`youtube-outlier-daily-monitor`](../../skills/bisnis-pemasaran/youtube-outlier-daily-monitor/SKILL.md) — radar outlier harian (YouTube Data API v3)
2. [`youtube-channel-ops-suite`](../../skills/penulisan-konten/youtube-channel-ops-suite/SKILL.md) — script, cut list, comment mining, plan, packaging
3. [`youtube-retention-scripting`](../../skills/penulisan-konten/youtube-retention-scripting/SKILL.md) — struktur retensi long-form
4. [`short-form-hook-scoring`](../../skills/penulisan-konten/short-form-hook-scoring/SKILL.md) — skor pra-upload 0–100 untuk Shorts
5. [`video-agent-skills`](../../skills/video-animasi/video-agent-skills/SKILL.md) / [`autoclip-shorts-factory`](../../skills/video-animasi/autoclip-shorts-factory/SKILL.md) — produksi klip 9:16
6. [`multi-platform-creator-distribution`](../../skills/bisnis-pemasaran/multi-platform-creator-distribution/SKILL.md) — distribusi via API resmi

## Diagram Alur

```mermaid
flowchart TD
    A[Cron harian 06:00 WIB] --> B[1. Radar outlier: watchlist 20-30 channel]
    B --> C[2. Morning digest: 5 ide + judul + bukti]
    C --> D[3. Senin: weekly plan 1 long + 1 simple + 3 Shorts]
    D --> E[4. Script + hook score]
    E --> F[5. Rekam lalu cut list dari transkrip]
    F --> G[6. Packaging judul-thumbnail]
    G --> H[7. Shorts turunan + skor 0-100]
    H --> I[8. Distribusi native lewat API resmi]
    I --> J[9. Comment mining + analytics 48 jam]
    J -->|pertanyaan berulang jadi ide| D
```

## Langkah Eksekusi Berurutan
1. **Radar harian** — jadwalkan `youtube-outlier-daily-monitor` (cron/GitHub Actions dengan secret `YOUTUBE_API_KEY`). Hemat kuota: `playlistItems.list` + `videos.list`, hindari `search.list`.
2. **Morning digest** — 5 ide dengan skor outlier, link bukti, formula hook, dan 3 variasi judul; disimpan ke `title-bank.md`.
3. **Weekly plan (Senin)** — `/yt-plan`: pilih 1 topik pilar dari ide skor tertinggi + 1 topik dari comment mining minggu lalu.
4. **Script** — `/yt-script` (5 hook, skor) + struktur `youtube-retention-scripting`.
5. **Edit** — rekam, transkrip, `/yt-edit` → cut list → eksekusi di NLE atau pipeline otomatis.
6. **Packaging** — `/yt-package`: judul + thumbnail sebagai satu kesatuan; A/B dengan Test & Compare bila tersedia.
7. **Shorts turunan** — potong 3 momen terkuat, hook 3 detik, skor ≥ 75 dengan `short-form-hook-scoring` sebelum upload.
8. **Distribusi** — unggah native per platform (YouTube Data API, Meta Graph API, TikTok Content Posting API, atau Mixpost) — tanpa watermark lintas platform.
9. **Tutup loop (48 jam)** — `/yt-comment`: kelompokkan komentar, draf balasan (disetujui manusia), catat CTR/AVD/retensi 30 detik; pertanyaan berulang masuk backlog ide.

## Definition of Done (per minggu)
- [ ] 7 digest harian terkirim dan tersimpan.
- [ ] 1 long + 1 simple + 3 Shorts tayang sesuai jadwal.
- [ ] `comment-insights.md` dan metrik 48 jam tercatat; 2+ ide baru masuk backlog.
