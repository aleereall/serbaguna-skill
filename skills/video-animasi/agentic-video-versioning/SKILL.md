---
name: agentic-video-versioning
description: "Pola \"GitHub untuk video\" bagi coding agent (Claude Code, Codex, Antigravity) - setiap versi video disimpan bersama prompt, file, dan komentar feedback agar agent mempelajari preferensi edit dan versi publik bisa di-fork; terintegrasi HyperFrames & Remotion."
---

# Agentic Video Versioning (v2.video)

Masalah terbesar editing video dengan agent: setiap sesi mulai dari nol, feedback hilang, dan sulit membandingkan versi. Pola **video versioning** menyimpan setiap versi video bersama *prompt*, file sumber/komposisi, dan komentar feedback — sehingga agent belajar preferensi edit Anda dan versi publik bisa di-*fork* dengan satu prompt.

> **Sumber tren X:** [@rileybrown](https://x.com/rileybrown/status/2126431351914233943) — Nov 28, 2026 · 358K views · 4K likes · 7,1K bookmarks — "GitHub for agentic video editing" (`@v2video`, situs v2.video, CLI open-source di GitHub org `agentnativeinc…`; tautan repo terpotong di postingan — buka dari situs resmi v2.video).
>
> Disebut terintegrasi dengan Tesseract, [`hyperframes`](../hyperframes/SKILL.md), dan [`remotion`](../remotion/SKILL.md).

## Prasyarat
- Coding agent (Claude Code, Codex, Antigravity).
- Proyek video berbasis kode (HyperFrames/Remotion) atau EDL/OTIO dari pipeline editing.
- Node.js untuk CLI (cek README resmi untuk perintah instalasi terbaru).
- Akun v2.video hanya jika ingin hosting/fork publik; **jangan** menaruh token di repo — gunakan env lokal.

## Langkah Kerja (dengan v2.video)
1. Instal CLI dari repo resmi (ikuti README) dan login lewat alur resmi.
2. Inisialisasi proyek video; setiap render disimpan sebagai versi baru beserta prompt dan file komposisi.
3. Beri komentar feedback per versi (mis. "potong 0:04–0:06", "caption terlalu kecil").
4. Minta agent membuat versi berikutnya yang membaca riwayat komentar — preferensi (pacing, font, warna) terakumulasi.
5. Untuk versi publik: orang lain bisa fork dan memodifikasi dengan satu prompt.

## Alternatif Lokal Tanpa Layanan (pola yang sama dengan git)
```
video-project/
  comp/            # kode HyperFrames/Remotion atau timeline.otio
  prompts/v003.md  # prompt yang menghasilkan versi ini
  feedback/v003.md # komentar reviewer per timestamp
  PREFERENCES.md   # aturan gaya yang dipelajari (diperbarui tiap putaran)
  renders/         # di-.gitignore; simpan hash/URL saja
```
1. Commit `comp/`, `prompts/`, `feedback/` setiap versi dengan tag `v003`.
2. Setelah tiap review, minta agent merangkum feedback menjadi aturan di `PREFERENCES.md`.
3. Prompt versi berikutnya selalu memuat `PREFERENCES.md` + feedback terakhir.
4. Gunakan `git diff v002 v003 -- comp/` untuk melihat perubahan edit secara eksak.

## Terkait
- [`video-production-playbook`](../video-production-playbook/SKILL.md) — satu variabel per iterasi
- [`code-first-launch-film-stack`](../code-first-launch-film-stack/SKILL.md)
