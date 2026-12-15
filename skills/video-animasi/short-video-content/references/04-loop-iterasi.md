# Gate 6 — ukur dan ulangi

Status: kerangka metode (praktik umum). Bagian yang menyebut fitur YouTube
mengacu ke `03-spesifikasi-dan-metrik.md` (terverifikasi).

## 4.1 Prinsip

Satu video tidak membuktikan apa-apa. Pola baru muncul setelah beberapa video
dengan **satu variabel berbeda** dan sisanya sebisa mungkin sama.

## 4.2 Apa yang diukur

| Metrik | Dari mana | Dipakai untuk |
|---|---|---|
| Tayangan | YouTube Analytics (Shorts: mulai/putar ulang sejak 31 Mar 2025) | jangkauan kasar |
| Penayangan tak dilewati | YouTube Analytics | berapa yang bertahan dari awal |
| Grafik retensi | YouTube Analytics, tingkat video | titik penonton pergi |
| Intro (30 detik pertama) | laporan momen penting; hanya video ≥ 60 detik dan ≥ 100 tayangan | kualitas awal untuk video panjang |
| Lonjakan | sama | bagian yang diulang atau dibagikan |
| Rata-rata durasi tonton | YouTube Analytics | sebanding dengan durasi video? |

TikTok dan Instagram menyediakan metrik sendiri; belum diverifikasi di sini,
jadi catat nama metrik persisnya dari aplikasi ketika dipakai pertama kali.

## 4.3 Membaca grafik retensi

- **Jatuh tajam di 1–2 detik awal**: hook salah atau tidak sesuai harapan.
  Ubah frame awal dan teks hook; jangan ubah isi dulu.
- **Turun bertahap lalu datar**: wajar; yang tersisa adalah penonton yang
  peduli. Perpendek bagian tengah.
- **Jatuh di satu titik tertentu**: shot di titik itu yang bermasalah (lambat,
  membingungkan, atau punchline sudah ketebak).
- **Lonjakan**: bagian ditonton ulang. Bisa bagus (lucu, memuaskan) atau
  buruk (tidak jelas). Tonton sendiri dan putuskan.
- **Penonton bertahan sampai akhir tapi sedikit**: isinya baik, pembukaan atau
  judul kurang menarik orang masuk.

## 4.4 Aturan eksperimen

1. Pilih **satu** variabel: hook, durasi, jam unggah, gaya caption, musik,
   atau judul.
2. Buat minimal 3 video per varian sebelum menyimpulkan, kalau frekuensi
   unggah memungkinkan.
3. Tulis hipotesis **sebelum** unggah: "Kalau hook diganti jadi aksi, retensi
   di detik 2 naik."
4. Catat hasil di `templates/experiment-log.md`, termasuk hasil yang negatif.
5. Beri waktu data terkumpul. YouTube menyebut data retensi butuh 1–2 hari
   diproses.
6. Jangan mengubah dua hal sekaligus lalu mengklaim tahu penyebabnya.

## 4.5 Menyimpulkan dengan jujur

- Sampel kecil, banyak noise. "Naik 20% dari 40 tayangan" bukan temuan.
- Jangkauan bisa bergerak karena faktor di luar videomu (waktu, tren,
  rekomendasi). Itu sebabnya perbandingan antar beberapa video lebih
  berguna daripada satu video.
- Catat konteks: tanggal, jam, apakah ada tren yang ikut.
- Kalau hasilnya tidak jelas, tulis "tidak jelas", bukan memilih yang kebetulan
  lebih tinggi.

## 4.6 Siklus

```
hipotesis ─► buat varian ─► unggah ─► tunggu data ─► baca retensi
     ▲                                                    │
     └──────────── catat di experiment-log ◄──────────────┘
```

Setiap 5–10 video, baca ulang log: pola mana yang muncul berulang? Naikkan jadi
aturan di brief berikutnya; yang tidak berulang tetap hipotesis.

## 4.7 Memperbarui skill ini

Kalau pengguna menempelkan data nyata (post X di `x-post-log.md`, atau hasil
`experiment-log.md`), perbarui `01-hook-dan-struktur.md` dengan menandai tiap
perubahan: sumber, tanggal, dan jumlah sampel. Teknik yang hanya punya satu
sumber ditulis "klaim satu sumber".
