---
name: story-studio-gratis
description: Studio video cerita gratis ala aplikasi 1-klik — dari satu ide jadi naskah, storyboard, voiceover Indonesia, video animasi vertikal 9:16 (atau thumbnail 16:9), judul/deskripsi/hashtag, memakai engine lokal yang terpasang (cartoon-audio-short, sulap-motion, anatomy-film, coded-diorama-short, paket gaya reel-skills). Tema story, POV, sejarah, dongeng anak, fakta, dialog, series bersambung, animasi mini. Use when user minta bikin video cerita/dongeng/sejarah/fakta dari ide singkat, atau menyebut studio video 1 klik.
---

# Story Studio Gratis

Orkestrator "ide → video cerita siap upload" tanpa biaya kredit wajib. Skill ini tidak merender
sendiri: ia menulis naskah + storyboard, lalu merutekan render ke engine lokal yang terpasang.
(Asal: skill pribadi "story-studio-gratis"; diadaptasi untuk Antigravity di plugin konten-studio.)

## Cara pakai (buat user)

Satu baris cukup:

> Bikin video story: [ide], tema [sejarah/dongeng/fakta/POV], [durasi], buat [Reels/Shorts]

Template lengkap + contoh: `references/alur-dan-template.md`, `examples/contoh-perintah.md`.
Daftar tema/gaya/engine: `references/tema-gaya-engine.md`.

## Alur 4 langkah (buat agent)

1. **Ide & tema** — parse ide, tema, durasi, platform, bahasa, karakter. Yang kosong pakai default,
   jangan interogasi. Satu video satu ide. Bila benar-benar ada yang wajib ditanya, pakai satu
   `ask_question`.
2. **Naskah** — hook konflik/misteri di 3 detik pertama, beat per 2–4 detik, punchline/moral/CTA di
   akhir (boleh pakai formula dari skill `voynann-naskah`). Fakta & sejarah: cek dengan `search_web`,
   pisahkan fakta dari klaim/legenda. Series: akhiri part di cliffhanger, part berikut dibuka rekap
   "Sebelumnya…" dan tokoh yang sama.
3. **Scene + suara** — character bible singkat (nama, wajah, baju, warna khas) ditulis sekali, disimpan
   di folder proyek, dipakai ulang tiap scene/part. Suara:
   - VO user sendiri (paling bagus), atau
   - TTS gratis `edge-tts` (Python: `python -m pip install edge-tts`; suara `id-ID-ArdiNeural` /
     `id-ID-GadisNeural`, ada word timing), atau
   - ElevenLabs hanya dengan persetujuan eksplisit user setelah perkiraan biaya disebut.
   Caption besar, SFX seperlunya, tanpa musik berlisensi (user tempel audio trending 10–20% saat upload).
   Pilih engine dari tabel di `references/tema-gaya-engine.md`, lalu baca SKILL.md engine itu.
4. **Ekspor + paket upload** — draft 720x1280 dulu, tunjukkan contact sheet/stills (lihat dengan
   `read_file`), QA frame kunci + audio (target −14 s.d. −16 LUFS, tanpa clipping; pakai
   `reel-skills-qa-gate` bila cocok), cacat visual disebut jujur. Antar sebagai link `file:///`:
   video + cover 1080x1920 + thumbnail 1280x720 bila YouTube + judul/deskripsi/hashtag siap tempel.
   Final 1080x1920 hanya setelah user setujui draft.

## Default

- Format 9:16, draft 720x1280, final 1080x1920. Render dijalankan di laptop user (CPU/GPU lokal);
  render panjang lewat `run_command` di background.
- Durasi: skit 18 dtk; fakta/dongeng/sejarah ±60 dtk; cerita panjang dibuat per part/bab.
- Watermark: hanya bila user minta (teks + posisi dari user).
- Bahasa naskah bisa ID/EN/dll; kualitas TTS bahasa selain Indonesia/Inggris bervariasi, sebut apa adanya.

## Batasan jujur

- Bukan AI video bergerak (Veo dsb.): hasilnya animasi terprogram — tokoh bergerak, tapi bukan footage
  realistis. Jangan janjikan "unlimited AI video", jangan sarankan VPN.
- Video 10–20 menit: naskah + storyboard bisa, render penuh sangat lama — tawarkan pecah jadi series
  part ±60 detik.
- Upload/jadwal otomatis ke YouTube/Facebook/Instagram tidak tersedia — paket upload siap tempel,
  upload manual oleh user.
- Tidak ada spend (ElevenLabs, Gemini API berbayar, dll.) tanpa persetujuan eksplisit user setelah harga disebut.
- Hanya pakai engine yang benar-benar terpasang. Paket berbayar milik pihak lain tidak dipakai kecuali user
  memasangnya sendiri dengan lisensi sah.
