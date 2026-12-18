---
name: tutorial-to-editing-skill
description: "Ubah tutorial editing YouTube (Reels, faceless, Shorts) menjadi SKILL.md yang bisa dipakai ulang - ambil transkrip, ekstrak langkah & setting persis, normalisasi jadi resep FFmpeg/NLE, uji di footage sendiri, dan cantumkan atribusi kreator."
---

# Tutorial-to-Skill (Turn a YouTube Editing Tutorial into a Reusable Agent Skill)

Pola yang sedang dipakai kreator di X: biarkan agent "menonton" tutorial editing dari awal sampai akhir, ekstrak langkah dan setting persisnya, lalu simpan sebagai **skill** agar gaya edit itu bisa diulang untuk Reels atau video faceless berikutnya.

> **Sumber tren X:**
> - [@vampScally](https://x.com/vampScally/status/2131445058024984928) — Dec 12, 2026 · Claude Code menyerap tutorial editing YouTube lalu menyimpannya sebagai skill untuk memotong Reels & video faceless.
> - [@faveeexd](https://x.com/faveeexd/status/2130917784435707931) — Dec 10, 2026 · 187K views · 4,4K bookmarks — contoh gaya yang layak dijadikan skill: animasi peta dokumenter ala Vox dengan Claude.

## Prasyarat
- Agent dengan akses file/terminal (Claude Code, Codex, Antigravity).
- Transkrip: [`youtube-transcript-api`](../../bisnis-pemasaran/youtube-transcript-api/SKILL.md) (tanpa API key) atau [`yt-dlp`](../../bisnis-pemasaran/yt-dlp/SKILL.md) `--write-auto-subs --skip-download`.
- Opsional untuk langkah visual: beberapa frame kunci (`ffmpeg -ss <t> -frames:v 1`) dari video yang boleh Anda unduh sesuai ToS.
- FFmpeg / NLE untuk uji coba.

## Langkah Kerja
1. **Pilih tutorial** yang langkahnya konkret (setting angka, urutan efek), bukan sekadar inspirasi.
2. **Ambil transkrip ber-timestamp**; jika tutorial banyak "klik di sini", ambil frame pada timestamp tersebut untuk membaca nilai di layar.
3. **Ekstraksi terstruktur** — minta agent mengisi tabel: `langkah | tool/efek | parameter persis | alasan | timestamp sumber`.
4. **Normalisasi** ke tool yang Anda punya: terjemahkan ke perintah FFmpeg, preset NLE, atau kode Remotion/HyperFrames; tandai langkah yang tidak bisa diotomatisasi.
5. **Tulis `SKILL.md`** baru: Kapan dipakai, prasyarat, langkah bernomor, parameter default, contoh perintah, dan **atribusi** (judul + URL tutorial + nama kreator).
6. **Uji pada footage sendiri**; bandingkan hasil dengan frame referensi tutorial, perbaiki parameter (satu variabel per iterasi).
7. **Simpan & versi**: commit skill ke repo skill pribadi; catat versi tutorial yang dirujuk.

## Etika & Hak Cipta
- Yang disimpan adalah **langkah teknik** dan atribusi, bukan menyalin ulang tutorial secara utuh atau aset berbayar kreator (preset/LUT/template yang dijual).
- Jangan mengunduh video jika ToS/hak cipta tidak mengizinkan; transkrip + catatan manual sudah cukup untuk sebagian besar tutorial.

## Terkait
- [`video-agent-skills`](../../video-animasi/video-agent-skills/SKILL.md)
- [`rea-video`](../../video-animasi/rea-video/SKILL.md) — reverse-engineer video shot-by-shot
