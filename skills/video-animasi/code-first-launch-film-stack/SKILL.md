---
name: code-first-launch-film-stack
description: "Workflow end-to-end membuat video launch komersial berbasis kode (Remotion, HyperFrames, Motionsites-AI, Three.js, anti-slop polish gates, dan FFmpeg)."
---

# Code-First Launch Film & Commercial Motion Stack

Alur produksi video promosi, launch film, dan motion graphics kelas komersial sepenuhnya lewat kode tanpa After Effects—menggabungkan *design-taste gates* agar hasil tidak terlihat seperti "AI slop".

> **Sumber tren X (Nov–Des 2026):**
> - [@flxrnc](https://x.com/flxrnc/status/2124231511499026436) — *18-Repo Agentic Animation & Launch-Film Pipeline* (5.2K likes, 13.2K bookmarks)
> - [@Y0urDumble](https://x.com/Y0urDumble/status/2126764498581131625) — *16-Repo Code-First Video, 3D & AI Video Stack* (3.6K likes)
> - [@0xMovez](https://x.com/0xMovez/status/2131886817352024288) — *20-Repo Motion Studio Workflow* (2.2K likes)
> - [@tivollem](https://x.com/tivollem/status/2132552452755030402) — *Motionsites-AI Commercial Motion Skill* (1.1K likes)

## Kapan Menggunakan Skill Ini
- Membuat video peluncuran produk (*product launch film*), demo SaaS, atau iklan animasi UI/3D dengan kualitas tipografi dan pacing profesional.
- Membutuhkan hasil yang deterministik (bisa direvisi per frame/scene lewat Git tanpa render ulang acak ala *prompt gacha*).

## 4 Lapisan Stack Produksi

1. **Lapisan Motion & Choreography**
   - `GSAP` (`greensock/GSAP`), `Motion`, `Anime.js`, `Theatre.js`
   - Aturan gerak: `LottieFiles/motion-design-skill`, `Motionsites-AI`, `huashu-motion`
2. **Lapisan Visual 3D & Generatif (Opsional)**
   - `Three.js`, `React Three Fiber`, `Blender MCP` (`ahujasid/blender-mcp`), `OpenScreen` (rekam demo layar bersih)
   - Aset generatif terarah: `ComfyUI`, `Wan 2.1`, `LTX-Video` (hanya untuk *hero B-roll*, bukan teks UI)
3. **Lapisan Anti-Slop & Taste Gates**
   - `Impeccable`, `Taste Skill` (`Leonxlnx/taste-skill`), `Hallmark`, `Open Design`
   - Cek konsistensi palet, grid tipografi, kontras, dan kurva easing sebelum render panjang
4. **Lapisan Composition, Audio & Render**
   - Renderer: `Remotion` (+ `remotion-dev/skills`), `HyperFrames` (`heygen-com/hyperframes`), atau `Motion Canvas`
   - Audio & Timing: Voiceover + `Whisper` word timing + beat sync → mux & encode final via `FFmpeg`

## Alur Kerja 5 Tahap

1. **Script & Beat Sheet (≤ 45 detik untuk launch/short)**
   - Pecah menjadi scene 3–6 detik: *Hook visual → Masalah → Demo produk nyata → Bukti/Metrik → CTA*.
2. **Design System & Anti-Slop Lock**
   - Tetapkan maksimal 1 pasang font, 1 warna aksen, dan gaya kurva easing sebelum menulis animasi.
3. **Build per Scene Deterministik**
   - Tulis tiap scene sebagai fungsi murni dari nomor frame (`frame` di Remotion atau `timeline.seek(t)` di HyperFrames) agar tidak ada *drift* saat render headless.
4. **Visual Review Loop (2 Ronde)**
   - Render *contact sheet* / keyframe tiap scene; periksa overflow teks, kontras, ritme transisi, dan *hierarchy* fokus mata.
5. **Score, Mix & Export**
   - Sinkronkan transisi utama ke beat audio/SFX, normalisasi loudness, render MP4 (`yuv420p`, `faststart`), lalu cek durasi dan stream via `ffprobe`.
