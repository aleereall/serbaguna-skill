# Workflow 05: Vertical Shorts Studio (Zero AI Video Credits)

> **Kategori:** Video & Animasi  
> **Cocok untuk:** Produksi harian YouTube Shorts, TikTok, dan Instagram Reels 9:16 (1080×1920) yang dirender 100% lokal lewat kode (Three.js, HTML/GSAP, SVG, Chromium + FFmpeg) tanpa biaya kredit AI video generator.

## Skill yang Dirangkai
- **Orkestrator:** [`story-studio-gratis`](../../skills/video-animasi/story-studio-gratis/SKILL.md)
- **Router & Engine Gaya:**
  - [`sulap-motion`](../../skills/video-animasi/sulap-motion/SKILL.md) — 90 gaya motion graphics (promo, explainer, kuis, manga, grafik, 3D)
  - [`reel-skills-choose-style`](../../skills/video-animasi/reel-skills-choose-style/SKILL.md) + [`reel-skills-kit`](../../skills/video-animasi/reel-skills-kit/SKILL.md) — 67 style packs 9:16 deterministik + [`reel-skills-house-rules`](../../skills/video-animasi/reel-skills-house-rules/SKILL.md) + [`reel-skills-word-highlight-caption`](../../skills/video-animasi/reel-skills-word-highlight-caption/SKILL.md) + [`reel-skills-host-corner`](../../skills/video-animasi/reel-skills-host-corner/SKILL.md)
  - [`anatomy-film`](../../skills/video-animasi/anatomy-film/SKILL.md) & [`anatomy`](../../skills/video-animasi/anatomy/SKILL.md) — Video bedah cara kerja benda/mesin isometrik
  - [`formula-film`](../../skills/video-animasi/formula-film/SKILL.md) — Video kupas label & komposisi bahan produk (murah vs mahal / INCI)
  - [`cartoon-audio-short`](../../skills/video-animasi/cartoon-audio-short/SKILL.md) & [`coded-diorama-short`](../../skills/video-animasi/coded-diorama-short/SKILL.md) — Cerita kartun 3D & diorama 3D bertahap
  - [`lyric-code-video`](../../skills/video-animasi/lyric-code-video/SKILL.md) — Video lirik/puisi diketik sebagai kode 3D VS Code
  - [`map-explainer`](../../skills/video-animasi/map-explainer/SKILL.md) — Video explainer peta satelit animasi
- **QA & Troubleshooting:** [`reel-skills-qa-gate`](../../skills/video-animasi/reel-skills-qa-gate/SKILL.md) & [`reel-skills-failure-log`](../../skills/video-animasi/reel-skills-failure-log/SKILL.md)

## Diagram Alur

```mermaid
flowchart TD
    A[1 Ide / Topik / VO] --> B{Pilih Format Visual}
    B -->|Explainer 90 Gaya / Promo| C[sulap-motion]
    B -->|Katalog 67 Gaya 9:16| D[reel-skills-choose-style + reel-skills-kit]
    B -->|Bedah Mesin / Produk| E[anatomy-film / formula-film]
    B -->|Cerita 3D / Diorama| F[cartoon-audio-short / coded-diorama-short]
    B -->|Lirik Kode / Peta| G[lyric-code-video / map-explainer]
    C & D & E & F & G --> H[Contact Sheet & Safe-Area Check]
    H --> I[Render 1080x1920 + Karaoke Caption]
    I --> J[reel-skills-qa-gate: Format, Loudness, Frozen/Black Frame]
```

## Langkah Eksekusi Berurutan

1. **Tentukan Format & Naskah Singkat**
   - Mulai dari 1 ide/topik (30–90 detik) menggunakan `story-studio-gratis` atau `short-video-content`.
   - Pilih engine lokal sesuai format visual pada diagram di atas.
2. **Terapkan House Rules & Word Timestamps**
   - Ikuti safe area 9:16 (`reel-skills-house-rules`) agar caption dan elemen penting tidak tertutup UI TikTok/Reels/Shorts.
   - Ekstrak timestamp per kata dari VO untuk subtitle karaoke (`reel-skills-word-highlight-caption`).
3. **Preview Still / Contact Sheet**
   - Render beberapa frame kunci (awal, tengah, puncak, akhir) sebelum render penuh; cek `reel-skills-failure-log` jika preview dan render berbeda.
4. **Render Lokal & QA Gate**
   - Render MP4 lokal (Node/Python + Chromium + FFmpeg) dan jalankan `reel-skills-qa-gate` untuk memeriksa resolusi, loudness, frozen frame, dan black frame sebelum unggah.
