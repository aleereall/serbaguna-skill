---
name: ai-footage-cleanup-restoration
description: "Rangkaian lokal untuk membersihkan footage sebelum edit - hapus objek/watermark sendiri dengan SAM 2 + ProPainter, pisah vokal/musik dengan demucs, hapus latar dengan rembg, upscale Real-ESRGAN, lalu QC FFmpeg; butuh GPU untuk hasil cepat."
---

# AI Footage Cleanup & Restoration (Object Removal, Stems, Upscale)

Lapisan "polish" yang sering dilewatkan dalam stack editing AI: membersihkan footage **sebelum** dipotong dan diberi caption. Skill ini merangkai tool open-source yang muncul di thread stack editing gratis di X menjadi satu alur yang bisa dijalankan agent.

> **Sumber tren X (Nov–Des 2026):**
> - [@0xPromptz](https://x.com/0xPromptz/status/2130696547520127299) — Dec 9, 2026 · 20,6K views · 448 bookmarks · stack 20 repo "Shoot → cut → subtitle → polish → post" (ProPainter, SAM 2, demucs, Real-ESRGAN, rembg, dll.)
> - [@Y0urDumble](https://x.com/Y0urDumble/status/2126764498581131625) — Nov 29, 2026 · 301K views · 7,6K bookmarks · peta 16 repo motion/3D/AI video/render

## Komponen
| Tahap | Tool | Repo | Skill terkait di repo ini |
|---|---|---|---|
| Segmentasi/tracking objek | SAM 2 | https://github.com/facebookresearch/sam2 | [`sam-2`](../../desain-grafis/sam-2/SKILL.md) |
| Video inpainting (hapus objek) | ProPainter | https://github.com/sczhou/ProPainter | — (baru) |
| Pisah vokal/musik/noise | demucs | https://github.com/adefossez/demucs | [`demucs`](../../musik-audio/demucs/SKILL.md) |
| Hapus latar (frame/gambar) | rembg | https://github.com/danielgatis/rembg | [`rembg`](../../desain-grafis/rembg/SKILL.md) |
| Upscale | Real-ESRGAN | https://github.com/xinntao/Real-ESRGAN | [`upscayl`](../../desain-grafis/upscayl/SKILL.md) |
| Mux & QC | FFmpeg | https://ffmpeg.org | [`ffmpeg`](../ffmpeg/SKILL.md) |

> **Lisensi:** cek masing-masing repo. ProPainter memakai lisensi non-komersial (NTU S-Lab License) — jangan dipakai untuk pekerjaan klien/monetisasi tanpa izin pemiliknya.

## Prasyarat
- Python 3.10+, FFmpeg, dan GPU NVIDIA (CUDA) untuk SAM 2/ProPainter/Real-ESRGAN dengan kecepatan wajar; CPU hanya realistis untuk klip sangat pendek.
- Footage milik sendiri atau berlisensi. **Jangan** menghapus watermark/kredit dari konten orang lain.

## Langkah Kerja
1. **Ekstrak** audio dan frame: `ffmpeg -i in.mp4 -vn -c:a pcm_s16le audio.wav` dan `ffmpeg -i in.mp4 frames/%05d.png` (atau proses langsung video jika tool mendukung).
2. **Audio**: `demucs --two-stems=vocals audio.wav` → simpan `vocals.wav` (bersih dari musik latar), atur ulang musik berlisensi nanti.
3. **Masker objek**: SAM 2 — klik/kotak pada objek yang mau dihapus di frame pertama, propagasi ke seluruh klip → folder mask.
4. **Inpainting**: ProPainter dengan frame + mask → frame bersih. Cek tepi objek dan flicker.
5. **Latar** (opsional): rembg untuk thumbnail/still atau komposit talking head di latar baru.
6. **Upscale** (opsional): Real-ESRGAN untuk footage lama/resolusi rendah; upscale terakhir agar tidak memperbesar artefak.
7. **Rakit ulang**: `ffmpeg -framerate 30 -i clean/%05d.png -i vocals.wav -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest -movflags +faststart clean.mp4`.
8. **QC**: bandingkan sebelum/sesudah, cek sinkron audio dan artefak; lanjut ke editing ([`unattended-video-editing-room`](../unattended-video-editing-room/SKILL.md) atau [`video-agent-skills`](../video-agent-skills/SKILL.md)).

## Tips
- Proses per shot pendek, bukan seluruh video, untuk menghemat VRAM.
- Ubah satu variabel per iterasi (mask, resolusi, model) — lihat [`video-production-playbook`](../video-production-playbook/SKILL.md).
