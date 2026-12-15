# Workflow 02: Code-First Launch Film & Motion Graphics

> **Kategori:** Video & Animasi  
> **Cocok untuk:** Video peluncuran produk SaaS/AI, explainer visual, demo aplikasi, dan iklan motion graphics deterministik tanpa After Effects.

## Skill yang Dirangkai
1. [`code-first-launch-film-stack`](../../skills/video-animasi/code-first-launch-film-stack/SKILL.md)
2. [`remotion-skills`](../../skills/video-animasi/remotion-skills/SKILL.md) atau [`hyperframes`](../../skills/video-animasi/hyperframes/SKILL.md)
3. [`motion-design-skill`](../../skills/video-animasi/motion-design-skill/SKILL.md) & [`taste-skill`](../../skills/video-animasi/taste-skill/SKILL.md)
4. [`video-production-playbook`](../../skills/video-animasi/video-production-playbook/SKILL.md) & [`video-encoding-quality`](../../skills/video-animasi/video-encoding-quality/SKILL.md)

## Diagram Alur

```mermaid
flowchart LR
    A[Brief & Script] --> B[1. Beat Sheet 3-6 dtk/Scene]
    B --> C[2. Design System & Anti-Slop Lock]
    C --> D[3. Build Scene Deterministik]
    D --> E[4. Contact Sheet Review - 2 Ronde]
    E --> F[5. Audio Beat Sync & SFX]
    F --> G[6. Render MP4 & VMAF/ffprobe QC]
```

## Langkah Eksekusi Berurutan

1. **Hook & Beat Sheet**
   - Tulis naskah singkat dan pecah ke beat 3–6 detik per scene (*Hook → Problem → Product Demo → Proof → CTA*).
   - Tentukan apakah scene butuh aset 3D (`Three.js` / `Blender MCP`) atau rekaman layar bersih (`OpenScreen`).
2. **Design System & Anti-Slop Gate**
   - Kunci palet warna, tipografi (maksimal 2 font), grid layout, dan kurva easing (`motion-design-skill` / `taste-skill`) sebelum mulai coding animasi.
3. **Implementasi Scene Frame-Pure**
   - Gunakan **Remotion** (React) atau **HyperFrames** (HTML + GSAP `seek(t)`) agar setiap frame 100% deterministik.
   - Hindari transisi generik berulang; ubah satu variabel desain per iterasi.
4. **Visual Review Loop (2 Ronde)**
   - Render keyframe/contact sheet dari tiap scene untuk audit tipografi, kontras, *whitespace*, dan keselarasan visual.
5. **Audio, Beat Sync & SFX**
   - Buat voiceover + timestamp kata (`Whisper`) dan deteksi beat (`librosa`) agar cut utama mendarat tepat di ketukan musik.
6. **Final Render & Delivery QC**
   - Render master MP4 via Remotion/HyperFrames + `FFmpeg` (`yuv420p`, `faststart`, loudness normalisasi).
   - Verifikasi hasil dengan `ffprobe` (dan skor VMAF jika memakai `video-encoding-quality`).
