---
name: youtube-channel-ops-suite
description: "Loop operasional channel YouTube berbasis agent - skrip dengan 21 formula hook + skor, cut list dari transkrip, comment mining + draf balasan sesuai nada kreator, rencana mingguan 1 long + 1 simple + 3 Shorts, packaging judul-thumbnail, dan scan outlier niche."
---

# YouTube Channel Ops Suite (Script, Edit List, Comment Mining, Weekly Plan)

Kumpulan perintah skill yang menutup **seluruh loop channel YouTube** — bukan hanya skrip. Polanya diambil dari plugin "youtube agent skill" (11 skill) yang viral di X, ditulis ulang di sini sebagai prosedur yang bisa dijalankan agent mana pun.

> **Sumber tren X:**
> - [@TemsYanik](https://x.com/TemsYanik/status/2119835571409305753) — Nov 9, 2026 · 35,6K views · 947 bookmarks — plugin Claude Code 11 skill: `/yt-script`, `/yt-edit`, `/yt-comment`, `/yt-plan`, `/yt-package`, `/yt-viral` (nama repo tidak terlihat jelas di postingan; cari di thread aslinya sebelum memasang versi orisinal).
> - [@HeyThani](https://x.com/HeyThani/status/2127721338282352981) — Dec 1, 2026 · 2,1M views · 10,8K bookmarks — pipeline YouTube/Shorts: riset niche → hook/retensi → judul/thumbnail.

## Prasyarat
- Coding/chat agent (Claude, Codex, Antigravity).
- Transkrip video: [`youtube-transcript-api`](../../bisnis-pemasaran/youtube-transcript-api/SKILL.md) atau transkrip lokal (WhisperX).
- Data komentar/analytics lewat **YouTube Data API v3 / YouTube Studio** milik channel sendiri (API key/OAuth disimpan di env lokal; patuhi ToS, jangan scraping agresif).

## Perintah & Langkah Kerja
### 1. `/yt-script` — Skrip dengan hook terukur
- Tulis 5 hook dari formula berbeda (pertanyaan, angka, kontras, janji, cerita in-medias-res, dll.).
- Skor tiap hook 1–10 untuk kejelasan, rasa penasaran, relevansi judul-thumbnail; pilih tertinggi.
- Struktur lanjut mengikuti [`youtube-retention-scripting`](../youtube-retention-scripting/SKILL.md).

### 2. `/yt-edit` — Cut list dari transkrip
- Input: transkrip ber-timestamp dari rekaman mentah.
- Tandai jeda panjang, filler ("eh", "jadi…"), kalimat diulang, dan bagian lambat.
- Output: tabel `start – end – alasan – aksi (cut/tighten/B-roll)` untuk dieksekusi di NLE atau [`unattended-video-editing-room`](../../video-animasi/unattended-video-editing-room/SKILL.md).

### 3. `/yt-comment` — Comment mining & balasan
- Kelompokkan komentar: pertanyaan, permintaan topik, keberatan/koreksi, pujian, spam.
- Pertanyaan berulang → daftar ide video berikutnya (cantumkan jumlah komentar sebagai bukti).
- Draf balasan dengan nada kreator (ambil contoh 10 balasan lama sebagai referensi gaya); **manusia tetap menyetujui sebelum posting**.

### 4. `/yt-plan` — Rencana mingguan
- Template: 1 video panjang utama, 1 video sederhana (Q&A/reaksi), 3 Shorts turunan.
- Isi kolom: topik, sumber bukti (outlier/komentar), hook, tanggal rekam, tanggal tayang.

### 5. `/yt-package` — Judul + thumbnail sebagai satu kesatuan
- 10 opsi judul ≤ 60 karakter; 3 konsep thumbnail (≤ 4 kata teks, satu fokus visual, kontras tinggi).
- Pastikan judul dan thumbnail saling melengkapi, tidak mengulang kata yang sama.
- Uji dengan fitur *Test & Compare* YouTube Studio bila tersedia.

### 6. `/yt-viral` — Scan outlier niche
- Lihat [`youtube-outlier-daily-monitor`](../../bisnis-pemasaran/youtube-outlier-daily-monitor/SKILL.md) untuk skor outlier dan atribusi formula hook.

## Output Mingguan yang Diharapkan
`weekly-plan.md`, `script-<slug>.md`, `cutlist-<slug>.csv`, `comment-insights.md`, `packaging-<slug>.md`.
