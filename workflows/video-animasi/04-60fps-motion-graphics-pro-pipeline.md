# Workflow 04: 60 FPS Motion Graphics Pro Pipeline

> **Kategori:** Video & Animasi + Desain Grafis  
> **Cocok untuk:** Video peluncuran SaaS/produk, UI showcase 60 FPS, explainer komersial, kinetic typography, dan animasi brand konsisten berbasis Remotion atau HyperFrames.

## Skill yang Dirangkai
1. [`brand-intake`](../../skills/desain-grafis/brand-intake/SKILL.md) — Mengunci sistem brand & gerak (`brand.md` + `MOTION.md`)
2. [`reference-to-motion`](../../skills/video-animasi/reference-to-motion/SKILL.md) atau [`reverse-any-video`](../../skills/video-animasi/reverse-any-video/SKILL.md) — Membedah referensi gerak frame-by-frame
3. [`motion-art-direction`](../../skills/video-animasi/motion-art-direction/SKILL.md) & [`kinetic-mograph-master`](../../skills/video-animasi/kinetic-mograph-master/SKILL.md) — Menetapkan bahasa gerak, kurva speed-ramp, dan fisika *overlapping keyframe*
4. [`motion-graphics`](../../skills/video-animasi/motion-graphics/SKILL.md), [`cinematic-camera`](../../skills/video-animasi/cinematic-camera/SKILL.md), [`kinetic-typography`](../../skills/video-animasi/kinetic-typography/SKILL.md), [`motion-effects`](../../skills/video-animasi/motion-effects/SKILL.md), dan [`remotion-best-practices`](../../skills/video-animasi/remotion-best-practices/SKILL.md)
5. [`beat-sync-editing`](../../skills/video-animasi/beat-sync-editing/SKILL.md) & [`ffmpeg`](../../skills/video-animasi/ffmpeg/SKILL.md) — Sinkronisasi cut ke BPM dan mastering audio/MP4

## Diagram Alur

```mermaid
flowchart LR
    A[Brief + 3-5 Frame Brand] --> B[1. Brand & Motion System Lock]
    B --> C[2. Bedah Referensi & Art Direction]
    C --> D[3. Build Scene 60 FPS Remotion/HyperFrames]
    D --> E[4. Beat-Sync Pacing & Audio Master]
    E --> F[5. Keyframe Still QA Gate]
    F --> G[6. Render Master H.264 60 FPS]
```

## Langkah Eksekusi Berurutan

1. **Brand & Motion System Lock (`brand-intake`)**
   - Kumpulkan 3–5 referensi visual brand lalu hasilkan `brand.md` dan `MOTION.md` (warna, tipografi, personality, batas easing).
2. **Bedah Referensi & Art Direction (`reference-to-motion` + `motion-art-direction`)**
   - Jika ada video acuan, ekstrak contact sheet dan pecah timing tiap scene.
   - Kunci satu sel *Tone/Energy*, maksimal 2 kurva easing, 1 keluarga transisi (tanpa black flash), dan hierarki 3 tingkat (*Hero / Support / Texture*).
3. **Implementasi Scene 60 FPS (`motion-graphics` + `cinematic-camera` + `kinetic-typography` + `kinetic-mograph-master`)**
   - Bangun dunia kamera kontinu (*shared-world camera* atau *overlapping whip-slide*) agar gerak terasa organik dan tidak kaku seperti slide presentasi.
   - Gunakan `motion-effects` untuk modul antarmuka/grafik 8 detik looping (`window.seek(t)`) dan `remotion-best-practices` untuk kepastian deterministik.
4. **Beat-Sync & Mastering Audio (`beat-sync-editing` + `ffmpeg`)**
   - Hitung frame cut berbasis `(60 / BPM) * 60` (dibulatkan kumulatif), dan master audio ke 48 kHz Stereo PCM dengan fade bersih.
5. **Pre-Render Visual QA Gate**
   - Jalankan `npx tsc --noEmit`, render 4–6 still transisi kunci, lalu inspeksi visual (tipografi, kontras, margin aman, dan fokus DOF).
6. **Render Final 60 FPS**
   - Ekspor H.264 (`yuv420p`, `crf=16`, `faststart`) dan lakukan verifikasi akhir lewat `ffprobe`.
