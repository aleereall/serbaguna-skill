---
name: local-ai-video-dubbing-clipping
description: "Pipeline lokal penuh untuk voice cloning, pembersihan audio, lip-sync, terjemahan video otomatis, dan pemotongan video panjang jadi Shorts/Reels."
---

# Local AI Video Dubbing, Lip-Sync & Long-to-Short Clipping

Panduan workflow lokal end-to-end untuk mengolah video panjang menjadi klip pendek vertikal (Shorts/Reels/TikTok), lengkap dengan pembersihan suara, dubbing/terjemahan lintas bahasa, lip-sync, dan upscaling tanpa bergantung pada SaaS berbayar.

> **Sumber tren X (Des 2026):**
> - [@SenorEmperor](https://x.com/SenorEmperor/status/2130584479031042240) — *28-Repo Local Video Production Stack for Muse / MCP Agents*

## Kapan Menggunakan Skill Ini
- Mengubah podcast, webinar, atau video YouTube berdurasi panjang menjadi klip vertikal 9:16 secara semi-otomatis.
- Melakukan lokalisasi/dubbing video ke bahasa lain secara lokal lengkap dengan sinkronisasi gerak bibir (*lip-sync*).
- Menambahkan musik latar/SFX bebas royalti yang dihasilkan lokal.

## Prasyarat
- Mesin lokal dengan GPU (minimal 8–12 GB VRAM disarankan untuk `MuseTalk`, `index-tts`, `ACE-Step 1.5`, dan `sam2`).
- `ffmpeg`, Python 3.10+, dan ruang disk cukup untuk bobot model lokal.

## Komponen Stack Lokal

| Tahap | Tool / Repo Referensi | Kegunaan |
|---|---|---|
| Audio Cleanup | `DeepFilterNet` (`Rikorose/DeepFilterNet`) | Denoise & pembersihan vokal dari noise ruangan |
| Speech / Voice Cloning | `index-tts` (`index-tts/index-tts`) | Sintesis suara lokal / voiceover natural |
| Lip-Sync | `MuseTalk` (`TMElyralab/MuseTalk`) | Menyelaraskan gerak bibir karakter/pembicara dengan audio dubbing |
| Translation & Subtitle | `VideoLingo` (`Huanshere/VideoLingo`), `WhisperX` | Transkripsi, terjemahan konteks, dan penyelarasan subtitle |
| Long-to-Short Clipping | `FunClip` (`modelscope/FunClip`), `openshorts` (`mutonby/openshorts`) | Memilih segmen berpotensi tinggi & memotong otomatis ke rasio 9:16 |
| Segmentasi & Upscaling | `SAM 2` (`facebookresearch/sam2`), `video2x` (`k4yt3x/video2x`) | Masking subjek untuk *reframe* / teks di belakang objek + upscale resolusi |
| Musik & SFX Lokal | `ACE-Step 1.5` (`ACE-Music/ACE-Step`), `Stable Audio` | Generate BGM/SFX lokal (cek lisensi komersial masing-masing model) |

## Langkah Eksekusi

1. **Ekstrak & Bersihkan Audio**
   - Pisahkan audio sumber via `ffmpeg`, lalu proses dengan `DeepFilterNet` sebelum transkripsi agar akurasi ASR meningkat.
2. **Transkripsi & Pilih Segmen Klip**
   - Jalankan `WhisperX` / `FunClip` untuk memetakan topik dan mencari momen *hook* kuat (durasi 20–60 detik).
3. **Reframe ke 9:16**
   - Gunakan `openshorts` atau `SAM 2` untuk melacak posisi pembicara sehingga crop vertikal tetap fokus ke wajah/subjek.
4. **Lokalisasi / Dubbing (Opsional)**
   - Terjemahkan skrip dengan `VideoLingo` (jaga panjang suku kata mendekati durasi asli), render suara lewat `index-tts`, lalu sinkronkan bibir dengan `MuseTalk`.
5. **Upscale, Caption & Mux Final**
   - Jika sumber beresolusi rendah, upscale dengan `video2x`. Tambahkan BGM pelan (-22 s/d -18 dB di bawah vokal), burn-in caption di *safe area*, lalu render MP4 H.264.

## Catatan Etika & Lisensi
- Gunakan *voice cloning* dan *lip-sync* hanya pada suara/wajah milik sendiri atau dengan izin tertulis pemiliknya.
- Selalu verifikasi lisensi bobot model musik/TTS sebelum digunakan untuk konten komersial/monetisasi.
