# Gate 8b — encode, unggah, dan aturan

## 8.1 Spesifikasi YouTube (terverifikasi dari halaman bantuan resmi)

| Item | Nilai |
|---|---|
| Container | MP4 (tanpa edit list, `moov` atom di depan / "fast start") |
| Video codec | H.264, progressive, High profile, 2 B-frame berurutan, closed GOP (setengah fps), CABAC, VBR, chroma 4:2:0 |
| Audio codec | AAC-LC (atau Opus), stereo, 48 kHz |
| Frame rate | sama dengan yang dirender (24/25/30/48/50/60) |
| Bitrate 1080p | 8 Mbps (24–30 fps), 12 Mbps (48–60 fps) |
| Bitrate 720p | 5 Mbps (24–30 fps), 7,5 Mbps (48–60 fps) |
| Ruang warna | BT.709 untuk SDR |
| Aspect ratio | 16:9 standar; vertikal & persegi diterima dan pemutar menyesuaikan |

Yang perlu diterjemahkan ke ffmpeg:

```bash
ffmpeg -i master.mov -c:v libx264 -profile:v high -level 4.1 \
  -crf 18 -pix_fmt yuv420p -g 30 -bf 2 \
  -c:a aac -b:a 384k -ar 48000 -ac 2 \
  -movflags +faststart Teman_Halo_v01_1080p.mp4
```

`-g 30` = GOP 1 detik pada 30 fps (setengah fps = GOP 15, tapi 30 lebih aman
untuk kompatibilitas). `-bf 2` = 2 B-frame. `-crf 18` menghasilkan bitrate sekitar
8–12 Mbps untuk konten animasi bersih seperti Roblox.

## 8.2 Shorts, TikTok, Reels

| Platform | Resolusi | Aspect | Durasi | Catatan |
|---|---|---|---|---|
| YouTube Shorts | 1080×1920 | 9:16 | sampai 3 menit | di atas 1 menit harus tetap vertikal |
| TikTok | 1080×1920 | 9:16 | sampai 10 menit (praktis: 15–60 detik) | UI menutup ± 220 px atas & ± 420 px bawah |
| Instagram Reels | 1080×1920 | 9:16 | sampai ± 3 menit | 9:16 wajib, crop keras |

Angka durasi dan UI platform berubah tanpa pemberitahuan — cek aplikasinya
sebelum mengunci rencana. Yang tidak berubah: **render vertikal, bukan crop**.

Encode vertikal: sama seperti di atas dengan `-vf scale=1080:1920` hanya kalau
sumbernya sudah 1080×1920 (jangan scale dari 16:9 — itu crop).

## 8.3 Sebelum unggah: periksa hasil encode

- [ ] Ukuran file dan durasi masuk akal (10 detik 1080p ≈ 10–20 MB)
- [ ] Video diputar di HP, di aplikasi yang akan dipakai menonton
- [ ] Audio tidak pecah di bagian paling keras
- [ ] Tidak ada frame hitam/putih di awal atau akhir
- [ ] Warna tidak berubah drastis dibanding Blender (kalau iya, cek color
      management dan color space)

Warna yang terlihat "pucat" setelah unggah biasanya karena video dirender dengan
view transform yang tidak diharapkan platform (`Standard` di Blender, lalu
dianggap BT.709). Solusi paling aman: render dengan AgX, ekspor dengan
`-pix_fmt yuv420p`, dan tambahkan `-color_primaries bt709 -color_trc bt709
-colorspace bt709` kalau yakin ruang warnanya BT.709.

## 8.4 Judul, deskripsi, tag

- Judul: sebut apa yang terjadi, bukan nama proyekmu. "NPC kecil akhirnya
  dilambai balik" mengalahkan "TemanTown Test Render 3".
- 40–60 karakter untuk judul yang terbaca di HP.
- Deskripsi: 1–2 kalimat konteks + alat yang dipakai (banyak penonton bertanya).
- Tag/kata kunci: 3–5, relevan. Untuk Roblox: nama game/franchise yang benar,
  bukan yang populer tapi tidak berhubungan.
- Kalau ini konten untuk anak: set "Made for Kids" dengan benar. Ini kewajiban
  hukum di beberapa negara, bukan preferensi.

## 8.5 Jangan lupa: ini video Roblox

Penonton Roblox punya ekspektasi tertentu:

- Karakter yang mereka kenal (R6/R15, avatar blocky) lebih cepat diterima
  daripada karakter realistis.
- Gaya "cutscene in-game" lebih mudah dipercaya daripada sinematik fotoreal.
- Frame pertama sebaiknya langsung menampilkan karakter dan situasi Roblox,
  bukan pemandangan generik.

## 8.6 Hak pakai aset — bagian yang sering diabaikan

| Sumber | Boleh dipakai? |
|---|---|
| Karakter buatanmu sendiri | ya, bebas |
| Avatar pemain lain | **tidak**, tanpa izin |
| Aset Marketplace gratis | tergantung lisensi item; banyak yang hanya untuk dipakai di Roblox, bukan di video |
| Aset game orang lain (map, model) | **tidak**, tanpa izin; ini pelanggaran hak cipta, bukan hanya pelanggaran aturan Roblox |
| Musik dari YouTube Audio Library | ya, aman untuk monetisasi di YouTube |
| Musik populer | **tidak**, walaupun hanya 10 detik; video bisa di-takedown atau audio-nya dibisukan |

Aturan praktis: kalau tidak yakin, jangan pakai. Mengganti satu model dengan
kotak bertekstur memakan 10 menit; menyelesaikan sengketa hak cipta memakan
berminggu-minggu.

Catat semua sumber di `assets/video/<judul>/CREDITS.md`. Ini juga memudahkan
kalau nanti kamu mau memakai ulang shot-nya.

## 8.7 Setelah unggah

- Tonton versi yang sudah diunggah, di HP, sekali. Platform kadang mengubah
  warna dan memotong tepi.
- Catat retensi (YouTube Studio) atau waktu tonton rata-rata (TikTok). Titik
  penonton berhenti menonton = shot yang harus dipendekkan di video berikutnya.
- Simpan file master (`out/<judul>_master.mov` tanpa kompresi lossy) dan folder
  PNG-nya sampai video berikutnya selesai. Encode ulang selalu lebih murah
  daripada render ulang.
