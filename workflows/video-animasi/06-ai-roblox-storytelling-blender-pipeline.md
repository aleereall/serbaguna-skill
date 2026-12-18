# Workflow 06: AI-Directed Roblox Storytelling & 3D Blender Pipeline

> **Kategori:** Video & Animasi  
> **Cocok untuk:** Film pendek cerita Roblox 9:16 (*strange-rule stories*, komedi/horor/twist ~2 menit) yang dibangun & dirender 3D di Blender tanpa perlu merekam manual di Roblox Studio, sekaligus jalur lanjut ke rig R15 & Roblox Studio.

## Skill yang Dirangkai
1. [`blockframe-roblox-story`](../../skills/video-animasi/blockframe-roblox-story/SKILL.md) — Pipeline 11 tahap dari hook viral, ide aturan aneh, naskah 4-beat, karakter 3D konsisten, dunia 5 lapis, hingga render PNG sequence Blender 5.x + caption
2. [`roblox-blender-video`](../../skills/video-animasi/roblox-blender-video/SKILL.md) — Pendalaman akting, bahasa kamera, lighting EEVEE/Cycles, dan lip-sync
3. [`roblox-blender-animation`](../../skills/video-animasi/roblox-blender-animation/SKILL.md) — Opsional jika ingin mengekspor animasi R15 kembali ke Roblox Studio (`.rbxanim` / FBX)
4. [`short-video-content`](../../skills/video-animasi/short-video-content/SKILL.md) & [`ffmpeg`](../../skills/video-animasi/ffmpeg/SKILL.md) — Packaging retensi, audio mix, dan spesifikasi upload multi-platform

## Diagram Alur

```mermaid
flowchart LR
    A[Strange-Rule + Stakes Idea] --> B[1. Naskah 4-Beat & Voiceover]
    B --> C[2. Reusable 3D Blocky Rig]
    C --> D[3. 5-Layer World + Preview Still Gate]
    D --> E[4. Blocking, Ekspresi & Kamera]
    E --> F[5. Render PNG Sequence EEVEE/CUDA]
    F --> G[6. Assemble MP4 + Word Caption + Publish Kit]
```

## Langkah Eksekusi Berurutan

1. **Hook & Naskah Retensi (`blockframe-roblox-story`)**
   - Rumuskan 3 ide memakai formula *Strange-Rule + Problem + Personal-Stakes*, pilih 1, lalu susun naskah 4-beat (~2 menit) dengan twist terbayar.
   - Siapkan file VO (rekaman sendiri atau TTS setelah persetujuan biaya).
2. **Bangun Karakter Sekali & Pakai Ulang**
   - Kunci desain karakter (`character_lock.json`) lalu bangun rig 3D blocky konsisten memakai `bloxframe_rig_kit.py` (atau rig R15 dari `roblox-blender-video`) agar identitas karakter identik di semua scene.
3. **Preview-First Gate (Wajib Sebelum Render Penuh)**
   - Render turnaround karakter dan key still tiap lingkungan 5 lapis (EEVEE / Cycles CUDA), inspeksi visual, dan minta persetujuan sebelum lanjut ke animasi penuh.
4. **Render PNG Sequence & Revisi Bedah**
   - Render ke urutan PNG (`out/frames/frame_####.png`) sehingga revisi satu scene cukup re-render rentang frame terkait saja (`--start` / `--end`).
5. **Assembly, Caption & Multi-Platform Packaging**
   - Rakit PNG + audio + word caption kuning ber-outline lewat `bloxframe_assemble.py` / `FFmpeg` (1080×1920, 30 fps) lalu siapkan judul, deskripsi, dan hook untuk TikTok, YouTube Shorts, dan Instagram Reels.
