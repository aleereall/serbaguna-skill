# Workflow 03: Footage Cleanup → Versioned Shorts Studio

> **Kategori:** Video & Animasi  
> **Tujuan:** Dari rekaman mentah (milik sendiri) menjadi klip 9:16 yang bersih, konsisten gayanya, dan setiap versinya tercatat bersama prompt + feedback.

## Skill yang Dirangkai
1. [`ai-footage-cleanup-restoration`](../../skills/video-animasi/ai-footage-cleanup-restoration/SKILL.md) — hapus objek, pisah vokal, upscale
2. [`tutorial-to-editing-skill`](../../skills/penulisan-konten/tutorial-to-editing-skill/SKILL.md) — simpan gaya edit referensi jadi skill
3. [`video-agent-skills`](../../skills/video-animasi/video-agent-skills/SKILL.md) — studio Shorts/Reels (hook, caption, B-roll)
4. [`agentic-video-versioning`](../../skills/video-animasi/agentic-video-versioning/SKILL.md) — versi + feedback + preferensi
5. [`create-logo-motion`](../../skills/video-animasi/create-logo-motion/SKILL.md) — intro/outro logo brand
6. [`ffmpeg`](../../skills/video-animasi/ffmpeg/SKILL.md) — delivery & QC

## Diagram Alur

```mermaid
flowchart LR
    A[Footage mentah] --> B[1. Cleanup: SAM 2 + ProPainter, demucs, upscale]
    R[Tutorial referensi] --> S[2. Tutorial jadi SKILL.md gaya edit]
    B --> C[3. Studio Shorts: hook, cut, caption, B-roll]
    S --> C
    L[3b. Logo motion intro/outro] --> C
    C --> D[4. Render v00N + simpan prompt]
    D --> E[5. Review: komentar per timestamp]
    E -->|feedback ke PREFERENCES.md| C
    E -->|Lolos| F[6. QC FFmpeg dan export per platform]
```

## Langkah Eksekusi Berurutan
1. **Cleanup footage** — jalankan `ai-footage-cleanup-restoration` per shot: mask objek mengganggu (milik sendiri), inpaint, `demucs` untuk vokal bersih, upscale terakhir bila perlu.
2. **Tangkap gaya edit** — jika ada tutorial gaya yang ingin ditiru, ubah jadi skill dengan `tutorial-to-editing-skill` (dengan atribusi). Simpan sebagai preset.
3. **Studio Shorts** — `/studio-setup` (sekali), lalu hook 3 detik → cut jeda → caption per kata → B-roll berlisensi. Tambahkan intro/outro logo dari `create-logo-motion` (≤ 1 detik di Shorts agar tidak membunuh retensi).
4. **Versi** — setiap render disimpan sebagai `v00N` bersama prompt dan file komposisi (v2.video atau pola git lokal).
5. **Review loop** — reviewer menulis komentar per timestamp; agent merangkumnya ke `PREFERENCES.md`; ulangi langkah 3 dengan satu perubahan utama per versi.
6. **Delivery** — `ffmpeg` loudnorm (−14 LUFS untuk platform sosial), 1080×1920 libx264 yuv420p `+faststart`, cek safe area caption.

## Definition of Done
- [ ] Tidak ada objek/noise mengganggu dan audio sinkron.
- [ ] Hook muncul ≤ 3 detik, caption di dalam safe area.
- [ ] Riwayat versi + `PREFERENCES.md` ter-commit.
- [ ] File final lolos QC `ffprobe` dan lisensi aset (ProPainter non-komersial!) sudah dicek.
