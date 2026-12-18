---
name: autoclip-shorts-factory
description: "Pipeline cepat memotong video YouTube panjang jadi klip vertikal 9:16 otomatis (AutoClip MCP, MakeMyClip, EditorVideo MCP, dan generator Shorts) siap upload ke YT/IG/TikTok/FB."
---

# AutoClip & Short-Form Video Factory (YT → Shorts / Reels / TikTok / FB)

Pipeline praktis berbasis MCP & tool open-source untuk mengubah video YouTube/podcast panjang atau topik singkat menjadi klip vertikal **9:16** lengkap dengan *highlight detection*, subtitle, dan cover siap distribusi ke **YouTube Shorts, TikTok, Instagram Reels, dan Facebook Reels**.

> **Sumber tren X (Nov–Des 2026):**
> - [@SenorEmperor](https://x.com/SenorEmperor/status/2130108268978802759) — *AutoClip MCP & Agent Skill* (`github.com/zhouxiaoka/autoclip`)
> - [@theozguratillay](https://x.com/theozguratillay/status/2125558882781073850) — *7 Open-Source Editing & Shorts Repos for Claude/Codex* (`MakeMyClip`, `EditorVideo AI`, `Cut-as-Code`, `auto-editor`, `ffmpeg-skill`) (1.4K likes, 2.4K bookmarks)
> - [@byteonai](https://x.com/byteonai/status/2124954193807192542) — *MoneyPrinterTurbo Automated Short-Video Generator* (`github.com/harry0703/MoneyPrinterTurbo`) (940 likes, 1.4K bookmarks)

## Kapan Menggunakan Skill Ini
- Memecah 1 video YouTube/podcast/livestream (15–60 menit) menjadi 5–12 klip vertikal 9:16 secara cepat.
- Mengedit video lewat teks transkrip (*text-based editing*) untuk membuang pengulangan kalimat dan jeda sunyi tanpa membuka timeline manual.

## Pilihan Tool Open-Source & MCP

| Tool / Repo | Jalur Penggunaan | Keunggulan Utama |
|---|---|---|
| **AutoClip** (`zhouxiaoka/autoclip`) | MCP (`uvx autoclip-mcp`) / Agent Skill / Docker | Input URL YouTube atau file lokal → deteksi momen highlight → crop 9:16 + subtitle + cover |
| **MakeMyClip Editor** (`MakeMyClip/editor`) | Lokal + Whisper | Edit video berbasis teks transkrip, hapus pengulangan & jeda, ekspor ke DaVinci/Premiere/FCP |
| **EditorVideo AI** (`metiutek/editorvideo-ai`) | 83 MCP tools | Kontrol timeline programatik & *kinetic typography* untuk klip pendek |
| **Cut-as-Code** (`WhiteTowerAI`) + `auto-editor` | CLI / Skrip | Pemotongan deterministik & pemangkasan *dead air* |
| **MoneyPrinterTurbo** (`harry0703/MoneyPrinterTurbo`) | Self-host lokal | Generator video pendek faceless otomatis (skrip → VO → stock footage → subtitle → MP4 9:16) |

## Alur Eksekusi Cepat (1 Video Panjang → Banyak Klip 9:16)

1. **Ambil Sumber & Transkrip**
   - Gunakan file master lokal milik sendiri (atau `yt-dlp` / `youtube-transcript-api` untuk arsip video milik sendiri).
2. **Deteksi Highlight & Text-Based Cut**
   - Pilih segmen 25–55 detik yang berdiri sendiri (*self-contained*): punya hook kuat di 3 detik pertama dan kesimpulan utuh di akhir.
   - Pangkas jeda sunyi/pengulangan dengan `auto-editor` / `MakeMyClip`.
3. **Reframe 9:16 & Safe-Area Captions**
   - Crop ke `1080x1920` (30/60 fps) dengan pelacakan wajah agar subjek tetap di tengah.
   - Letakkan subtitle di zona aman tengah-bawah (hindari 15% atas dan 22% bawah yang tertutup UI TikTok/Reels/Shorts/FB).
4. **Export Master Bersih (Tanpa Watermark)**
   - Encode `libx264` `yuv420p` + `-movflags +faststart` + audio `-14 LUFS`, lalu siapkan metadata berbeda untuk YT Shorts, TikTok, IG Reels, dan FB Reels lewat `multi-platform-creator-distribution`.
