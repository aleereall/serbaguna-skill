# Gate 5 — spesifikasi, unggah, metrik

Bagian 3.1–3.4 **terverifikasi** dari halaman bantuan resmi YouTube yang dibaca
langsung pada Desember 2026 (versi terjemahan Indonesia; halaman itu sendiri
memperingatkan terjemahan AI bisa keliru, jadi cek ulang versi Inggris sebelum
keputusan bisnis). Bagian 3.5 ke bawah belum terverifikasi.

## 3.1 YouTube Shorts

| Item | Nilai | Sumber |
|---|---|---|
| Durasi | hingga 3 menit | answer/10059070, answer/12779649 |
| Rasio | persegi atau vertikal | answer/12779649 |
| Resolusi upload maksimum | 1080p | answer/10059070 |
| Judul | maks. 100 karakter | answer/10059070 |
| Unggah banyak sekaligus | hingga 15 Shorts, tiap draf harus dilengkapi | answer/12779649 |
| Default privasi | 13–17 tahun: pribadi; 18+: publik | answer/10059070 |
| Hitung tayangan | sejak 31 Maret 2025: tiap video mulai diputar atau diputar ulang, tanpa syarat durasi tonton minimum | answer/10059070 |
| Metrik lama | berganti nama jadi "Penayangan tak dilewati" di Analytics | answer/10059070 |
| Hak cipta | materi berhak cipta bisa kena klaim Content ID, takedown, atau teguran hak cipta | answer/12779649 |

YouTube juga menyarankan: jangan menambah padding atau kotak hitam ke video
sendiri (merusak penyesuaian pemutar). Render langsung dalam rasio tujuan.

## 3.2 Encoding yang direkomendasikan YouTube (answer/1722171)

- Container MP4, tanpa edit list, `moov` atom di depan (fast start).
- Video H.264, progresif, profil High, 2 B-frame berurutan, GOP tertutup
  (setengah frame rate), CABAC, bitrate variabel, chroma 4:2:0.
- Audio AAC-LC (atau Opus), stereo atau lebih, 48 kHz.
- Frame rate: sama dengan yang direkam/dirender (24, 25, 30, 48, 50, 60).
- Ruang warna SDR: BT.709.
- Bitrate video SDR: 1080p = 8 Mbps (24–30 fps) / 12 Mbps (48–60 fps);
  720p = 5 / 7,5 Mbps; 1440p = 16 / 24 Mbps; 4K = 35–45 / 53–68 Mbps.
- Bitrate audio: mono 128 kbps, stereo 384 kbps, 5.1 512 kbps.

Contoh ffmpeg (turunan dari spesifikasi di atas; belum dijalankan di sini):

```bash
ffmpeg -i master.mov -c:v libx264 -profile:v high -crf 18 -pix_fmt yuv420p \
  -bf 2 -g 30 -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -c:a aac -b:a 384k -ar 48000 -ac 2 -movflags +faststart out_v01.mp4
```

Untuk video vertikal, sumbernya sudah 1080×1920; jangan di-scale dari 16:9.

## 3.3 Monetisasi YouTube (answer/72851)

Jalur memenuhi syarat, salah satu:

1. 1.000 subscriber + 4.000 jam tonton publik yang memenuhi syarat dalam 12
   bulan terakhir; atau
2. 1.000 subscriber + 10 juta tayangan Shorts yang memenuhi syarat dalam 90
   hari terakhir.

Catatan dari halaman yang sama: jam tonton dari Shorts di Feed Shorts tidak
dihitung ke 4.000 jam; ada persyaratan tambahan (verifikasi 2 langkah, tanpa
teguran Pedoman Komunitas aktif, akun AdSense); peninjauan sekitar 1 bulan;
halaman menyebut perubahan persyaratan berlaku mulai **1 Februari 2027**,
dengan persetujuan syarat baru di YouTube Studio paling lambat 31 Januari 2027.
Syarat ini berubah; baca halaman resminya saat dibutuhkan.

## 3.4 Cara YouTube menampilkan retensi (answer/9314415)

Laporan "momen penting retensi" hanya muncul untuk video **minimal 60 detik**
dan **minimal 100 tayangan**; data butuh 1–2 hari diproses. Empat penanda:

| Penanda | Arti | Tindakan yang disarankan YouTube |
|---|---|---|
| Intro | persentase yang masih menonton setelah 30 detik pertama | selaraskan thumbnail/judul dengan isi; coba gaya 30 detik awal yang berbeda |
| Momen terbaik | bagian yang hampir tak ada yang berhenti | kalau di akhir video, pindahkan konten menarik ke awal; buat konten baru dari momen itu |
| Lonjakan | bagian yang ditonton ulang atau dibagikan | pelajari kenapa; bisa juga tanda bagian itu membingungkan |
| Penurunan | bagian yang dilewati atau tempat penonton berhenti | tinjau segmen itu |

Konsekuensi untuk video pendek: Shorts di bawah 60 detik **tidak** mendapat
laporan momen ini. Untuk video pendek, gunakan grafik retensi standar dan
bandingkan antar video (lihat `04-loop-iterasi.md`).

## 3.5 TikTok dan Instagram Reels — belum terverifikasi

Halaman resmi yang dicoba (TikTok Business creative best practices, Instagram
Creators Best Practices) tidak memuat isi yang bisa dibaca. Karena itu tidak
ada angka durasi, resolusi, atau area aman untuk dua platform ini yang
berstatus terverifikasi di skill ini.

Yang aman: vertikal 9:16, 1080×1920, tanpa letterbox. Untuk sisanya: unggah
draf privat dan lihat langsung di aplikasi, lalu catat hasilnya di sini beserta
tanggal.

## 3.6 Judul, deskripsi, thumbnail

Praktik umum (belum diuji):

- Judul menyebut apa yang terjadi, bukan nama proyek.
- Judul dan frame awal tidak boleh menjanjikan sesuatu yang tidak ada di video.
  YouTube sendiri mengaitkan persentase intro dengan kecocokan antara
  thumbnail/judul dan isi (3.4).
- Deskripsi: 1–2 kalimat konteks + alat yang dipakai.
- Konten untuk anak: setel "Dibuat untuk Anak-Anak" dengan benar. Ini
  pilihan wajib di alur unggah YouTube (answer/10059070).

## 3.7 Checklist gate 5

- [ ] Rasio dan resolusi sesuai platform tujuan (vertikal untuk Shorts)
- [ ] Encode sesuai 3.2; frame rate sama dengan sumber
- [ ] Diputar di HP, di aplikasi tujuan, sekali
- [ ] Judul tidak melebihi 100 karakter (YouTube)
- [ ] Setelan "Dibuat untuk Anak-Anak" benar
- [ ] Musik/aset aman hak pakainya; sumber tercatat
- [ ] Draf privat dicek di aplikasi untuk area aman teks
