# Shot list — video

Beda dengan `shot-list.md` di skill `roblox-blender-animation`: di sini ada kolom
kamera, audio, dan render, karena shot-nya dirender, bukan dipanggil game.

## Cara pakai

1. Isi satu baris per shot, urut.
2. Nomor 3 digit, jarak 10 (`010`, `020`, ...) supaya bisa menyisipkan shot
   tanpa menomori ulang.
3. Nama marker di Blender = `SHOT_<nomor>_<nama>`. Harus sama persis, karena
   `blender_render_shots.py` membaca nama itu.
4. Kolom "audio" diisi sekarang; jangan menunggu sampai edit.

## Tabel

| # | Nama shot | Durasi (s) | Frame | Ukuran | Kamera (lensa / tinggi / gerak) | Aksi | Audio | Catatan |
|---|---|---|---|---|---|---|---|---|
| 010 | `wide_lambai` | 2.0 | 0–59 | wide | 50mm / mata / statis | Teman melambai ke jalan kosong | angin, langkah jauh | shot pembuka = hook |
| 020 | `medium_kosong` | 1.5 | 60–104 | medium | 50mm / mata / dolly in pelan | Teman menurunkan tangan | musik masuk | perlihatkan kesepian |
| 030 | `close_muka` | 1.5 | 105–149 | close | 85mm / mata / statis | wajah sedih, kedip | hening, musik turun | ganti decal wajah |
| 040 | `pov_pemain` | 2.0 | 150–209 | medium | 35mm / rendah / handheld | pemain berjalan mendekat | langkah | getaran kamera |
| 050 | `medium_lambai_balik` | 2.0 | 210–269 | medium | 50mm / mata / statis | pemain melambai, Teman melambai | musik naik | momen utama |
| 060 | `wide_akhir` | 1.0 | 270–299 | wide | 50mm / tinggi / statis | dua tokoh duduk di bangku | musik selesai | outro, judul di sini |
| | **total** | **10.0** | **300** | | | | | |

(Durasi target di contoh brief 15 detik; setelah animatic, 5 detik dibuang —
inilah gunanya animatic.)

## Aturan yang dicek setelah tabel terisi

- [ ] Total durasi ± 10% dari target di brief
- [ ] Tidak ada shot lebih pendek dari 12 frame
- [ ] Rata-rata durasi 2–3 detik (kalau 5+ detik, potong)
- [ ] Setiap shot mengubah sesuatu (aksi, informasi, emosi, tempat)
- [ ] Shot pertama bukan establishing shot
- [ ] Maksimal 2 ketinggian kamera dipakai
- [ ] Maksimal 3 lensa dipakai
- [ ] Setiap shot punya satu gerakan atau sengaja statis
- [ ] Nama shot di tabel = nama marker di Blender
- [ ] Nomor frame tidak tumpang tindih

## Kolom yang sering diisi asal (dan akibatnya)

| Kolom | Kalau diisi asal |
|---|---|
| Durasi | video jadi lambat; harus potong ulang di edit, shot sudah dirender |
| Ukuran shot | semua shot terasa sama; penonton bosan di detik 5 |
| Gerak kamera | semua shot dolly; tidak ada yang terasa penting |
| Audio | harus menggeser animasi setelah lip sync selesai |
| Catatan | lupa bahwa shot 30 butuh decal wajah baru, ketahuan saat render |
