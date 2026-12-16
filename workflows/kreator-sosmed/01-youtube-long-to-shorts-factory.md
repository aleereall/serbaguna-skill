# Workflow 01: YouTube Long-Form → Multi-Platform Shorts Factory

> **Kategori:** Kreator Konten (YouTube · TikTok · Instagram Reels · Facebook Reels)  
> **Tujuan:** Mengubah **1 topik pilar mingguan** menjadi **1 video YouTube panjang (16:9)** + **8–14 klip pendek platform-native (9:16)** secara terstruktur.

## Skill yang Dirangkai
1. [`creator-outlier-research`](../../skills/bisnis-pemasaran/creator-outlier-research/SKILL.md)
2. [`youtube-retention-scripting`](../../skills/penulisan-konten/youtube-retention-scripting/SKILL.md)
3. [`autoclip-shorts-factory`](../../skills/video-animasi/autoclip-shorts-factory/SKILL.md) & [`unattended-video-editing-room`](../../skills/video-animasi/unattended-video-editing-room/SKILL.md)
4. [`short-form-hook-scoring`](../../skills/penulisan-konten/short-form-hook-scoring/SKILL.md)
5. [`multi-platform-creator-distribution`](../../skills/bisnis-pemasaran/multi-platform-creator-distribution/SKILL.md)

## Diagram Alur

```mermaid
flowchart LR
    A[1. Riset Outlier & Komentar] --> B[2. Packaging Judul + Thumbnail]
    B --> C[3. Skrip 45-dtk Curiosity Loop]
    C --> D[4. Produksi & Edit Master 16:9]
    D --> E[5. AutoClip → 8-14 Klip 9:16]
    E --> F[6. Hook Audit & Score 0-100]
    F --> G[7. Distribusi Native: YT · TikTok · IG · FB]
```

## Langkah Eksekusi Berurutan

1. **Riset Berbasis Bukti (Outlier + Comment Mining)**
   - Ambil 1 topik dengan permintaan nyata dari `creator-outlier-research` (rasio views outlier tinggi atau pertanyaan berulang di komentar).
2. **Kunci Packaging Sebelum Menulis Skrip**
   - Buat 3 opsi pasangan Judul (≤ 55 karakter) + Konsep Thumbnail (`youtube-retention-scripting`) yang saling melengkapi.
3. **Tulis Skrip Retensi Long-Form**
   - Susun intro 0–15 detik yang langsung memvalidasi janji judul/thumbnail, diikuti blok 45–90 detik ber-curiosity loop + visual cue.
4. **Produksi & Edit Master 16:9**
   - Potong jeda sunyi & rapikan pacing dengan `unattended-video-editing-room`, lalu render master 16:9 bersih (`ffmpeg`, -14 LUFS).
5. **Repurpose ke 8–14 Klip Vertikal 9:16**
   - Ekstrak segmen highlight 25–55 detik yang berdiri sendiri memakai `autoclip-shorts-factory` (`AutoClip` / `MakeMyClip` / `openshorts`), reframe 9:16, dan pasang subtitle *safe-area*.
6. **Pre-Upload Scoring (Gate ≥ 85/100)**
   - Audit setiap klip dengan rubrik `short-form-hook-scoring` (Hook 3 detik, Hold, Payoff, Share/Save trigger, anti-AI-slop).
7. **Distribusi Native Lintas 4 Platform**
   - Siapkan metadata terpisah untuk **YouTube Shorts**, **TikTok**, **Instagram Reels**, dan **Facebook Reels** tanpa watermark lintas platform, lalu jadwalkan via API resmi / `Mixpost` (`multi-platform-creator-distribution`).
