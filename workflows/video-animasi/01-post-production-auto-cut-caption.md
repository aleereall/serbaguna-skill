# Workflow 01: Post-Production Otomatis (Cut, Caption & Export)

> **Kategori:** Video & Animasi  
> **Cocok untuk:** Talking-head, podcast, tutorial, vlog, dan repurposing video panjang ke Shorts/Reels/TikTok.

## Skill yang Dirangkai
1. [`unattended-video-editing-room`](../../skills/video-animasi/unattended-video-editing-room/SKILL.md)
2. [`local-ai-video-dubbing-clipping`](../../skills/video-animasi/local-ai-video-dubbing-clipping/SKILL.md)
3. [`ffmpeg`](../../skills/video-animasi/ffmpeg/SKILL.md)
4. [`davinci-mcp`](../../skills/video-animasi/davinci-mcp/SKILL.md) *(opsional jika finishing di DaVinci Resolve)*

## Diagram Alur

```mermaid
flowchart LR
    A[Footage Mentah] --> B[1. Probe & Audio Cleanup]
    B --> C[2. Silence Cut - VAD / auto-editor]
    C --> D[3. Word Captions - WhisperX]
    D --> E[4. Scene Split & Reframe 9:16]
    E --> F[5. NLE MCP / OTIO atau FFmpeg Assembly]
    F --> G[6. Visual & Audio QA Gate]
    G --> H[MP4 Final Siap Upload]
```

## Langkah Eksekusi Berurutan

1. **Ingest & Audio Cleanup**
   - Jalankan `ffprobe` untuk memastikan resolusi, FPS, dan format audio sumber.
   - Bersihkan noise ruangan dengan `DeepFilterNet` sebelum masuk tahap potong/transkripsi.
2. **Pemotongan Jeda Sunyi (Rough Cut)**
   - Gunakan `auto-editor` / `Silero VAD` dengan margin 120–180 ms agar intonasi bicara tetap natural.
3. **Word-Level Captions & Highlight**
   - Jalankan `WhisperX` untuk menghasilkan timestamp per kata + diarization pembicara.
   - Kelompokkan subtitle 2–4 kata per baris di area aman (*safe area* vertikal).
4. **Scene Detection & Clipping (Jika Long-to-Short)**
   - Deteksi pergantian shot dengan `PySceneDetect` dan pilih segmen 20–60 detik terbaik via `FunClip` / `openshorts`.
   - Jika butuh dubbing/terjemahan lokal, jalankan `VideoLingo` → `index-tts` → `MuseTalk`.
5. **Timeline Interchange atau Render Langsung**
   - **Jalur NLE:** Ekspor `.otio` (`OpenTimelineIO`) lalu kirim ke DaVinci Resolve (`davinci-mcp`) / Premiere / FCP untuk grading.
   - **Jalur Otomatis:** Gabungkan klip, BGM (-20 dB di bawah vokal), dan subtitle via `ffmpeg-skill` / `editly`.
6. **Final QA Gate**
   - Normalisasi loudness `-14 LUFS`, encode `libx264` `yuv420p` + `+faststart`.
   - Cek frame awal, tengah, transisi, dan akhir (bebas frame hitam, bebas teks terpotong, sinkronisasi audio akurat).
