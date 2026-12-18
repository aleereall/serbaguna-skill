---
name: video-agent-skills
description: "Plugin Claude Code open-source (Melvynx/video-agent-skills) untuk Shorts & Reels - skrip/hook, edit klip pendek, caption, transisi, penataan B-roll, dan workflow yang bisa dipakai ulang lintas proyek via /studio-setup."
---

# Video Agent Skills (Shorts & Reels Studio for Claude Code)

Plugin skill untuk mengubah coding agent menjadi "studio" video pendek: dari skrip dan hook sampai klip 9:16 dengan caption, transisi, dan B-roll — lalu menyimpan workflow tersebut agar bisa dipakai ulang di proyek berikutnya.

> **Sumber tren X:** [@CryptooGG_](https://x.com/CryptooGG_/status/2131292510735528414) — Dec 11, 2026 · 4,1K views · 83 bookmarks
>
> **Repo:** https://github.com/Melvynx/video-agent-skills

## Prasyarat
- Node.js (untuk `npx skills`) dan Claude Code (atau harness lain yang didukung — cek README).
- FFmpeg terpasang; footage mentah milik sendiri atau berlisensi.
- Baca isi skill sebelum memasang (lihat [`agent-skill-supply-chain-vetting`](../../keamanan/agent-skill-supply-chain-vetting/SKILL.md)).

## Instalasi
```bash
npx skills add Melvynx/video-agent-skills -a claude-code
```
Lalu di dalam Claude Code jalankan:
```
/studio-setup
```
untuk menyiapkan struktur folder proyek (footage, aset, output) dan preferensi gaya.

## Langkah Kerja
1. **Setup studio** (`/studio-setup`): tentukan rasio (9:16), fps, gaya caption, font, dan folder B-roll.
2. **Skrip & hook**: minta 3 varian hook 3 detik; pilih dan skor dengan [`short-form-hook-scoring`](../../penulisan-konten/short-form-hook-scoring/SKILL.md).
3. **Import footage**: taruh rekaman mentah di folder input; biarkan agent mentranskrip dan memotong jeda/filler.
4. **Caption & transisi**: caption per kata (gaya karaoke) dan transisi ringan; hindari efek berlebihan di 3 detik pertama.
5. **B-roll**: agent mencocokkan kata kunci transkrip dengan klip B-roll di folder aset (gunakan aset sendiri/berlisensi, mis. via [`openverse`](../openverse/SKILL.md)).
6. **Render & QC**: render 1080×1920, cek loudness dan safe area dengan [`ffmpeg`](../ffmpeg/SKILL.md).
7. **Simpan workflow**: simpan preset/langkah yang berhasil sebagai workflow ulang pakai untuk seri konten berikutnya.

## Catatan
- Untuk memotong video panjang jadi banyak klip otomatis, pasangkan dengan [`autoclip-shorts-factory`](../autoclip-shorts-factory/SKILL.md).
- Repo relatif baru; pin ke commit tertentu agar hasil konsisten.
