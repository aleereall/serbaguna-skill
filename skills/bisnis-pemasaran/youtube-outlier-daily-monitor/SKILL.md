---
name: youtube-outlier-daily-monitor
description: "Agent harian yang memantau 20-30 channel niche lewat YouTube Data API v3, menghitung skor outlier (views vs median channel), mengumpulkan referensi thumbnail, dan mengirim ide video + variasi judul tiap pagi; alternatif self-host dari Viktor/TubeLab MCP."
---

# YouTube Outlier Daily Monitor (Niche Watchlist & Morning Ideas)

Versi **otomatis harian** dari riset outlier: alih-alih mencari ide manual, agent memantau daftar channel kompetitor setiap hari, mendeteksi video yang meledak lebih awal, dan mengirim ringkasan ide + judul setiap pagi.

> **Sumber tren X (Des 2026):**
> - [@EXM7777](https://x.com/EXM7777/status/2132839110717128879) — Dec 15, 2026 · 12,3K views · 349 bookmarks *(paid partnership dengan @viktor_com)* — agent memantau 27 channel niche, deteksi outlier dini, unduh thumbnail teratas untuk konsep visual, bank judul, ide tiap pagi.
> - [@mujebolnedo](https://x.com/mujebolnedo/status/2133021061600190587) — Dec 16, 2026 — TubeLab YouTube MCP (tubelab.net/youtube-mcp) untuk outlier discovery, validasi niche, riset kompetitor.
>
> Catatan: Viktor dan TubeLab adalah layanan pihak ketiga (postingan Viktor berbayar/iklan). Skill ini memberi **alternatif self-host** memakai API resmi.

## Prasyarat
- YouTube Data API v3 key (Google Cloud Console) — simpan di `.env` lokal sebagai `YOUTUBE_API_KEY`, **jangan di-commit**.
- Python 3.10+ (`google-api-python-client`) atau Node; scheduler (cron, GitHub Actions dengan *secrets*, atau Task Scheduler).
- Kuota: default 10.000 unit/hari — `search.list` mahal (100 unit), jadi pakai `playlistItems.list` pada playlist uploads channel (1 unit) + `videos.list` (1 unit).
- Kanal notifikasi (email, Telegram bot, Slack) — token disimpan sebagai secret.

## Langkah Kerja
1. **Watchlist**: `channels.csv` berisi 20–30 channel niche (ID channel, catatan format).
2. **Ambil upload terbaru**: untuk tiap channel, ambil `uploads` playlist ID (`channels.list part=contentDetails`), lalu 50 video terakhir via `playlistItems.list`.
3. **Statistik**: `videos.list part=statistics,snippet,contentDetails` (batch 50 ID per call). Simpan snapshot harian ke SQLite/CSV.
4. **Skor outlier**:
   - `outlier_score = views_video / median(views 30 video terakhir channel)`.
   - Untuk video < 7 hari, pakai kecepatan: `views per jam sejak upload` dibanding median kecepatan channel.
   - Tandai ≥ 3× sebagai outlier, ≥ 5× sebagai sangat kuat. Pisahkan Shorts (durasi ≤ 60–180 dtk) dari long-form.
5. **Referensi thumbnail**: simpan URL thumbnail outlier (`snippet.thumbnails.maxres`) ke moodboard — sebagai **referensi pola**, bukan untuk disalin.
6. **Analisa agent**: untuk tiap outlier, minta agent mengidentifikasi formula judul, sudut topik, janji di thumbnail, dan formula hook (pakai transkrip via [`youtube-transcript-api`](../youtube-transcript-api/SKILL.md)).
7. **Morning digest**: kirim 5 ide video untuk channel Anda + 3 variasi judul tiap ide + bukti (link outlier, skor).
8. **Bank judul**: simpan semua judul outlier dan pola ke `title-bank.md` untuk dipakai [`youtube-channel-ops-suite`](../../penulisan-konten/youtube-channel-ops-suite/SKILL.md).

## Kepatuhan
- Gunakan API resmi, hormati kuota & ToS YouTube API Services; jangan scraping halaman massal.
- Data publik saja; jangan menyimpan data pribadi komentator lebih dari yang diperlukan.

## Terkait
- [`creator-outlier-research`](../creator-outlier-research/SKILL.md) — riset outlier lintas platform (manual/mingguan)
