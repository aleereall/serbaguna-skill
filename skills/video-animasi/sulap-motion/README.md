# Sulap Motion (adaptasi Antigravity)

Skill pembuat video motion graphic lewat chat: promo/iklan, opener/bumper, kinetic typography, demo aplikasi,
dan explainer dalam 90 gaya, rasio 16:9 / 9:16 / 1:1. Animasi berupa `index.html` (HTML + CSS + GSAP/three.js),
diekspor jadi MP4 bersuara dengan `scripts/render_mp4.py` (Python stdlib + Chrome/Edge + ffmpeg).

- Versi dasar: Sulap Motion v1.7.7 (MIT), turunan **Bang Motion v1.19.0** oleh Bang Tutorial (MIT,
  https://github.com/bangtutorial/bang-motion). Lihat `CREDITS.md` dan `LICENSE`.
- GSAP di `assets/lib` memakai GSAP Standard "no-charge" license (lihat `assets/lib/LISENSI.txt`).
- Diadaptasi untuk Antigravity di Windows dalam plugin `konten-studio`: tool `ask_question`, `run_command`,
  `read_file`; ElevenLabs hanya lewat `$env:ELEVENLABS_API_KEY`; hasil diserahkan sebagai link file.

Cara pakai: cukup minta di chat, misalnya
"Bikin video promo 20 detik 9:16 untuk kedai kopi Senja, ada voiceover."
