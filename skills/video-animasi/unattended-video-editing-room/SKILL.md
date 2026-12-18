---
name: unattended-video-editing-room
description: "Pipeline post-production lokal otomatis untuk potong jeda sunyi, caption per kata, deteksi scene, inspeksi frame visual, dan ekspor lewat OTIO/NLE MCP/FFmpeg."
---

# Unattended Local Video Editing Room

Pipeline post-production otomatis berbasis agen lokal untuk mengubah footage mentah menjadi hasil edit siap tayang (**Footage → silence cut → word timing → scene cuts → grade → render**) tanpa editing manual yang repetitif.

> **Sumber tren X (Nov–Des 2026):**
> - [@plusxbt](https://x.com/plusxbt/status/2122312123183235554) — *14-Repo Unattended Claude Code Video Editing Room*
> - [@SenorEmperor](https://x.com/SenorEmperor/status/2130584479031042240) — *28-Repo Local Video Production Stack*

## Kapan Menggunakan Skill Ini
- Mengedit talking-head, tutorial, podcast, atau vlog mentah secara otomatis di mesin lokal.
- Membutuhkan pemotongan *dead air* otomatis, subtitle karaoke per kata (*word-level timestamps*), dan pertukaran timeline ke DaVinci Resolve / Premiere Pro / Final Cut Pro.

## Prasyarat (Lokal)
- Python 3.10+, Node.js 20+, dan `ffmpeg` / `ffprobe` di PATH.
- Opsional: GPU NVIDIA/Apple Silicon untuk mempercepat `WhisperX`; DaVinci Resolve / Premiere Pro / FCP bila memakai integrasi NLE MCP.

## Arsitektur Stack & Tool Utama

| Tahap | Tool / Repo Referensi | Fungsi |
|---|---|---|
| 1. Silence & Dead-Air Cut | `Silero VAD` (`snakers4/silero-vad`), `auto-editor` (`WyattBlue/auto-editor`) | Mendeteksi segmen suara aktif dan memangkas jeda sunyi otomatis |
| 2. Word-Level Caption | `WhisperX` (`m-bain/whisperX`) | Transkripsi + *forced alignment* timestamp per kata + *speaker diarization* |
| 3. Scene & Shot Detection | `PySceneDetect` (`Breakthrough/PySceneDetect`) | Memecah footage panjang berdasarkan perubahan shot/adegan |
| 4. Visual Frame QA | `Claude Eyes` (`moritzkremb/claude-eyes`) / inspeksi frame via `ffmpeg` | Memeriksa hasil potongan secara visual (framing, artefak, subtitle terpotong) |
| 5. Timeline Interchange | `OpenTimelineIO` (`AcademySoftwareFoundation/OpenTimelineIO`) | Format timeline netral (`.otio` / FCPXML / EDL) lintas NLE |
| 6. NLE Control via MCP | `davinci-resolve-mcp`, `premiere-pro-mcp`, `fcp-mcp-server`, `pyCapCut` | Mengirim timeline, color grade, dan marker langsung ke NLE |
| 7. Rendering & Finishing | `ffmpeg-skill` (`kajisho5/ffmpeg-skill`), `editly` (`mifi/editly`), `FFmpeg` | Normalisasi audio (EBU R128), burn-in subtitle, dan encoding MP4 final |

## Alur Eksekusi

1. **Ingest & Probe Footage**
   - Jalankan `ffprobe` untuk membaca resolusi, FPS, codec, dan stream audio sumber.
2. **Silence Removal & Rough Cut**
   - Gunakan `auto-editor` atau `Silero VAD` untuk menghasilkan daftar segmen aktif (hindari memotong napas terlalu ketat; sisakan margin 120–180 ms).
3. **Word Timing & Diarization**
   - Jalankan `WhisperX` pada audio yang sudah dipotong untuk memperoleh JSON timestamp per kata dan label pembicara.
4. **Scene Split & Timeline Assembly**
   - Jalankan `PySceneDetect` untuk menandai batas adegan, lalu susun timeline di `OpenTimelineIO` (`.otio`) atau langsung lewat `editly` / NLE MCP.
5. **Visual QA Gate**
   - Ekstrak sample frame di titik transisi, awal, tengah, dan akhir memakai `ffmpeg`, lalu cek apakah teks aman dari *safe area* dan tidak ada frame hitam/beku.
6. **Final Render & Audio Loudness**
   - Terapkan `loudnorm` (-14 LUFS untuk Shorts/YouTube), encode `libx264` `yuv420p` + `-movflags +faststart`, lalu validasi ulang dengan `ffprobe`.

## Checklist QA Sebelum Export Final
- [ ] Tidak ada potongan ucapan yang terpotong di tengah suku kata.
- [ ] Sinkronisasi subtitle per kata tidak meleset >100 ms.
- [ ] Audio bersih, tidak clipping, dan target loudness konsisten.
- [ ] Tidak ada frame hitam atau freeze di titik sambungan cut.
