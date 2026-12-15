# Status riset — apa yang diketahui, apa yang tidak

Tujuan awal: mengumpulkan post X yang ramai soal skill video animasi dan skill
membuat konten, lalu menyusun skill dari pola yang benar-benar dipakai orang.
Dokumen ini mencatat apa yang tercapai dan apa yang tidak, supaya tidak ada
yang mengira data X sudah dipakai.

## 1. Percobaan akses X (Desember 2026)

| Percobaan | Hasil |
|---|---|
| `x.com/search?q=...&f=top` lewat browser | dialihkan ke layar login; tidak ada hasil terbaca |
| `x.com/explore` | sama, layar login |
| Mirror Nitter | halaman pemberitahuan: ditutup setelah surat somasi X Corp (Agustus & September 2026) |
| Mirror XCancel | HTTP 451, layanan ditangguhkan |
| Mesin pencari (Bing) dengan `site:x.com` | hanya mengembalikan halaman beranda dan bantuan X, bukan post |
| X API | berbayar (pay-per-use) dan butuh kunci; tidak tersedia di sini |

Kesimpulan: **nol post X terbaca.** Tidak ada handle, angka engagement, atau
kutipan post di skill ini, dan tidak boleh ada yang ditambahkan dari ingatan.

## 2. Yang terverifikasi (halaman resmi YouTube, dibaca langsung)

Rinciannya ada di `03-spesifikasi-dan-metrik.md`. Ringkasnya:

- Shorts: vertikal atau persegi, hingga 3 menit, upload maksimum 1080p.
- Tayangan Shorts dihitung setiap video mulai diputar atau diputar ulang sejak
  31 Maret 2025; metrik lama jadi "Penayangan tak dilewati".
- Monetisasi (YPP): 1.000 subscriber + 4.000 jam tonton publik (12 bulan) atau
  1.000 subscriber + 10 juta tayangan Shorts yang memenuhi syarat (90 hari).
  Perubahan persyaratan berlaku 1 Februari 2027.
- Laporan retensi punya empat penanda: intro (persentase yang masih menonton
  setelah 30 detik pertama), momen terbaik, lonjakan, penurunan.

## 3. Yang praktik umum, belum diuji

Isi `01-hook-dan-struktur.md` dan `02-jalur-produksi.md` bertumpu pada praktik
umum produksi video pendek dan pada skill `roblox-blender-video`. Ini masuk
akal tapi belum dicocokkan dengan data. Perlakukan sebagai hipotesis awal.

## 4. Cara mengisi bagian yang kosong (untuk pengguna yang login ke X)

Operator pencarian lanjutan X yang umum dipakai (belum diuji dari sini, karena
pencarian butuh login):

```
AI video workflow min_faves:1000 filter:videos lang:en
"how I made" animation thread min_faves:500
cara bikin video animasi min_faves:200 lang:id
konten kreator hook retensi min_faves:200 lang:id
Blender animation tutorial min_faves:1000 filter:videos
Roblox animation min_faves:300 filter:videos
```

Langkah:

1. Buka tab **Top**, bukan Latest.
2. Ambil 10–20 post. Prioritaskan yang berisi langkah konkret (angka, alat,
   urutan), bukan sekadar hasil jadi.
3. Catat ke `templates/x-post-log.md`: handle, tanggal, URL, engagement, isi
   teknik yang bisa dieksekusi.
4. Tempel tabelnya ke chat. Skill ini lalu diperbarui: teknik yang muncul di
   banyak post dinaikkan jadi aturan, teknik yang hanya muncul sekali tetap
   berstatus "klaim satu sumber".

Peringatan membaca data X:

- Engagement tinggi bukan bukti teknik itu bekerja. Bisa karena akunnya besar,
  karena giveaway ("repost dan komentar untuk dapat prompt"), atau karena
  hasil videonya yang menarik, bukan alurnya.
- Thread "cara saya membuat X" sering menyembunyikan langkah yang membuat
  hasilnya bagus (banyak percobaan, seleksi manual). Tanyakan: berapa kali
  dicoba, berapa yang dibuang?
- Klaim "cuma 5 menit" atau "otomatis penuh" perlu dicurigai sampai ada alur
  yang bisa direproduksi.
- Tanggal penting. Tool video AI berganti generasi dalam hitungan bulan; thread
  yang lebih tua dari satu generasi model biasanya sudah usang.

## 5. Daftar pertanyaan riset yang belum terjawab

| Pertanyaan | Kenapa penting |
|---|---|
| Alur video AI apa yang paling banyak dibagikan, dan berapa seleksi manualnya? | menentukan realistis tidaknya jalur video AI di `02-jalur-produksi.md` |
| Format hook apa yang berulang di post konten dengan engagement tinggi? | memvalidasi atau membantah tabel hook di `01-hook-dan-struktur.md` |
| Skill apa yang orang sebut paling sering (editing, naskah, prompt, thumbnail)? | menentukan bagian skill ini yang perlu diperdalam |
| Apakah ada tren animasi Roblox/game yang spesifik di X? | menentukan arah project TemanTown |
