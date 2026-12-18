---
name: create-logo-motion
description: "Skill Codex/Claude open-source untuk animasi logo brand - eksplorasi konsep ImageGen, rekonstruksi path SVG yang bisa diedit, render frame-by-frame Python + FFmpeg (preview 1080p60, ekspor 4K 120fps) dengan kontrol config.json."
---

# Create Logo Motion (SVG Path + FFmpeg Logo Animation)

Skill agent untuk membuat **animasi logo brand** (logo reveal, ripple, stroke draw) tanpa After Effects: konsep visual → path SVG bersih → render deterministik dengan Python + FFmpeg.

> **Sumber tren X:** [@CY160909](https://x.com/CY160909/status/2133021795217465502) — Dec 16, 2026 (rilis baru, engagement masih kecil; nilai utamanya pipeline yang konkret).
>
> **Repo:** https://github.com/W-Boat/create-logo-motion (repo baru — audit isi script dan lisensi sebelum dipakai untuk klien).

## Prasyarat
- Coding agent dengan dukungan skills (Codex, Claude Code, Antigravity).
- Python 3.10+ dan FFmpeg di PATH (`ffmpeg -version`).
- Opsional: akses model image generation untuk tahap eksplorasi konsep (API key disimpan di env lokal, bukan di repo).
- File logo asli (SVG lebih baik; PNG resolusi tinggi bisa direkonstruksi).

## Langkah Kerja
1. **Pasang skill**: clone repo, salin folder skill ke direktori skills agent Anda, baca `SKILL.md` + script-nya.
2. **Brief**: jelaskan brand, mood (tenang/energik), durasi (mis. 3–5 detik), warna, dan platform (intro YouTube 16:9, Reels 9:16).
3. **Eksplorasi konsep** (ImageGen): minta 3–4 arah gaya; pilih satu.
4. **Rekonstruksi SVG**: agent mengubah logo menjadi path SVG yang bisa diedit (layer terpisah per elemen) — cek manual bentuknya terhadap logo asli.
5. **Atur `config.json`**: timing tiap fase, palet warna, kecepatan ripple/stroke, latar, fps, resolusi.
6. **Preview 1080p60** untuk review cepat; iterasi satu variabel per putaran.
7. **Ekspor final 4K 120fps** (atau 4K60 untuk upload YouTube) lalu QC dengan [`ffmpeg`](../ffmpeg/SKILL.md) (`ffprobe`, yuv420p, faststart).
8. **Varian platform**: render ulang 1080×1920 untuk Shorts/Reels dan versi transparan (ProRes 4444 / WebM alpha) untuk overlay di NLE.

## Tips
- Jaga hak cipta: hanya animasikan logo milik sendiri/klien dengan izin.
- Simpan `config.json` per brand agar varian berikutnya konsisten.
- Untuk motion yang lebih kompleks gabungkan dengan [`motion-design-skill`](../motion-design-skill/SKILL.md) (easing & timing) atau [`hyperframes`](../hyperframes/SKILL.md).
