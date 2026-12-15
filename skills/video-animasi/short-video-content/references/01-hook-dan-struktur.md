# Gate 0–2 — ide, hook, struktur, shot, naskah, caption

Status: **praktik umum, belum diuji di sini.** Angka adalah titik awal. Uji
dengan `templates/experiment-log.md`.

## 1.1 Tiga pertanyaan sebelum apa pun

1. **Untuk siapa dan di mana ditonton?** Satu platform utama dulu. Platform
   menentukan rasio dan durasi, dan keduanya mahal diubah setelah produksi.
2. **Apa janjinya, satu kalimat?** "Penonton akan melihat ___." Kalau butuh
   dua kalimat, itu dua video.
3. **Apa yang berubah dari awal ke akhir?** Kalau tidak ada, itu demo, bukan
   cerita. Demo boleh, tapi jangan dikemas seperti cerita.

## 1.2 Hook

Hook adalah apa yang membuat penonton tidak men-scroll di detik pertama.
YouTube sendiri menyarankan penayang mencoba berbagai gaya pada bagian awal
video untuk menemukan yang mempertahankan penonton (halaman retensi, dibaca
Des 2026). Berikut gaya yang umum diuji:

| Gaya | Contoh | Risiko |
|---|---|---|
| Aksi langsung | karakter terlempar, benda jatuh | kalau tanpa konteks, terasa acak |
| Wajah + emosi | close-up mata terbelalak | butuh animasi wajah yang bagus |
| Pertanyaan visual | kotak misterius di tengah jalan | harus dijawab sebelum video habis |
| Kontras | satu NPC kaku di kota ramai | perlu set yang menampilkan kontrasnya |
| Hasil dulu | tampilkan hasil akhir, lalu "begini caranya" | hasil harus benar-benar menarik |
| Janji spesifik | "3 detik untuk ngerti X" | janji yang tidak ditepati = penonton pergi |

Yang hampir selalu merugikan: title card panjang, logo, "halo guys", fade dari
hitam, pemandangan tanpa tokoh.

Aturan kerja:

- Frame pertama menampilkan subjek atau aksi, bukan establishing shot.
- Teks hook (kalau ada) pendek, terbaca dalam 1 detik, di area aman (lihat 1.7).
- Tulis **tiga** hook berbeda untuk satu ide, pilih satu. Dua yang kalah bisa
  diuji di video berikutnya.

## 1.3 Struktur menurut durasi

| Durasi | Struktur | Shot |
|---|---|---|
| 10–15 detik | hook → satu kejadian → reaksi | 3–5 |
| 20–30 detik | hook → setup → eskalasi (2 beat) → punchline | 5–8 |
| 45–60 detik | hook → setup → komplikasi → titik terendah → akhir | 8–14 |
| 1–3 menit | adegan; ada perubahan (tempat, tokoh, info) tiap 15–20 detik | 25+ |

Batas atas Shorts menurut YouTube adalah 3 menit (terverifikasi), tapi batas
teknis bukan rekomendasi durasi. Mulai dari yang pendek dan lihat retensinya.

## 1.4 Beat → shot

- **Satu shot = satu informasi.** Dua informasi biasanya dua shot.
- Shot yang tidak mengubah apa pun dibuang.
- Ganti shot untuk alasan: subjek baru, emosi baru, tempat baru, skala baru,
  atau waktu melompat.
- Shot statis tanpa gerak: usahakan tidak lebih dari ±3 detik.
- Rata-rata 2–3 detik per shot adalah titik awal untuk konten animasi. Kalau
  rata-ratamu 6 detik, kemungkinan bisa dipotong separuh.

## 1.5 Loop dan akhir

- Akhiri di titik yang bisa tersambung ke awal (loop) kalau ceritanya
  memungkinkan. Ini hipotesis; platform sekarang menghitung putar ulang
  sebagai tayangan Shorts (terverifikasi untuk YouTube), jadi loop punya
  alasan teknis, tapi belum dibuktikan meningkatkan hasil.
- Jangan tutup dengan "jangan lupa subscribe" panjang. Satu ajakan pendek
  yang relevan cukup, atau tidak sama sekali.

## 1.6 Naskah dan bahasa

- Tulis seperti orang bicara. Baca keras; kalau tersandung, tulis ulang.
- Kecepatan bicara wajar sekitar 2,5–3 kata per detik. 30 kata ≈ 11 detik.
- Satu kalimat = satu ide.
- Kalau video bisu (musik saja), semua informasi harus lewat gambar dan teks.

## 1.7 Caption dan teks di layar

- Asumsikan sebagian penonton menonton tanpa suara.
- Maksimal 2 baris per tampilan, 3–7 kata per baris sebagai titik awal.
- Kontras tinggi (putih dengan outline atau latar gelap semi-transparan).
- Letakkan di area aman: UI platform menutup bagian atas dan bawah layar.
  Angka lazim ±220 px atas dan ±420 px bawah pada 1080×1920 **belum
  diverifikasi dari sumber resmi**; cek di aplikasinya dengan mengunggah
  draf privat sebelum mengunci tata letak.
- Teks muncul sinkron dengan kata yang diucapkan, bukan satu paragraf utuh.

## 1.8 Animatic / uji kasar

Sebelum produksi penuh:

1. Rakit versi kasar dengan timing dan audio asli (gambar boleh sketsa).
2. Tonton **sekali tanpa berhenti** di HP.
3. Catat detik ke berapa mulai bosan.
4. Buang shot itu. Biasanya sekitar seperlima shot bisa hilang tanpa merusak
   cerita (angka praktik dari skill `roblox-blender-video`, belum diuji ulang).

## 1.9 Checklist gate 0–2

- [ ] Platform utama dan rasio ditetapkan
- [ ] Durasi target satu angka
- [ ] Janji satu kalimat
- [ ] Ada satu perubahan awal → akhir
- [ ] Tiga kandidat hook tertulis, satu dipilih
- [ ] Frame pertama bukan establishing shot
- [ ] Shot list lengkap; tidak ada shot yang tidak mengubah apa pun
- [ ] Caption direncanakan (video terbaca tanpa suara)
- [ ] Uji kasar ditonton utuh sekali
