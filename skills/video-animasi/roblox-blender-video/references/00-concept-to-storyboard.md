# Gate 0–1 — konsep, cerita, storyboard, shot list

Video gagal di sini, bukan di Blender. Render 40 jam tidak menyelamatkan shot
list yang tidak punya alasan.

## 0.1 Tiga pertanyaan sebelum menulis apa pun

1. **Ditonton di mana?** YouTube 16:9 (orang menonton sengaja, bersedia 3 menit),
   Shorts/TikTok 9:16 (dilewati dalam 1 detik), atau Discord/grup (konteks sudah
   ada, hook tidak perlu sekeras Shorts). Jawaban ini menentukan durasi **dan**
   aspect ratio, dan keduanya murah diubah sekarang, mahal diubah nanti.
2. **Apa satu hal yang harus diingat penonton?** Satu kalimat. "NPC kecil yang
   kesepian akhirnya dilambai balik." Kalau tidak bisa satu kalimat, ceritanya
   belum ada.
3. **Apa yang berubah dari awal ke akhir?** Kalau tidak ada yang berubah, itu
   bukan cerita, itu demo teknis. Demo teknis boleh — tapi jangan diberi struktur
   cerita dan heran kalau membosankan.

## 0.2 Hook: dua detik pertama

Untuk 9:16, dua detik pertama menentukan semuanya. Yang bekerja:

| Hook | Contoh | Kenapa bekerja |
|---|---|---|
| Gerakan besar | karakter terlempar, pintu dibanting | mata menangkap gerak sebelum memahami apa pun |
| Wajah + emosi jelas | mata terbelalak, close-up | wajah diproses paling cepat |
| Pertanyaan visual | kotak misterius di tengah jalan | otak butuh jawaban |
| Kontras | NPC kaku di kota yang penuh | langsung terasa ada yang salah |

Yang tidak bekerja: title card panjang, logo, "hi guys", landscape shot indah
tanpa tokoh, fade from black 2 detik penuh.

Aturan praktis: **shot pertama jangan pernah establishing shot** kecuali video ini
memang tentang tempat. Mulai dari subjek, baru jelaskan tempatnya di shot kedua.

## 0.3 Struktur menurut durasi

| Durasi | Struktur | Shot |
|---|---|---|
| 10–15 detik | hook → satu kejadian → reaksi | 3–5 |
| 20–30 detik | hook → setup (3 detik) → escalation (2 beat) → punchline | 5–8 |
| 45–60 detik | hook → setup → komplikasi → titik terendah → akhir | 8–14 |
| 2–4 menit | adegan: setiap 15–20 detik harus ada perubahan (lokasi, tokoh, info) | 25–60 |

Angka yang sering dipakai untuk Shorts: **12–25 detik**. Di bawah 10 detik,
penonton belum sempat peduli. Di atas 30 detik, retensi jatuh kecuali ada
perubahan tiap 5 detik.

## 0.4 Beat → shot

Beat = satu perubahan yang bisa dilihat. Aturannya:

- **Satu shot = satu informasi.** Kalau satu shot harus menyampaikan dua hal,
  biasanya jadi dua shot.
- Shot yang tidak mengubah apa pun (tidak ada aksi, tidak ada informasi baru)
  adalah shot yang dibuang. Ini 90% dari "kok videoku lambat".
- Ganti shot untuk alasan: subjek baru, emosi baru, tempat baru, skala baru,
  atau waktu melompat.

## 0.5 Durasi shot

| Shot | Durasi wajar | Catatan |
|---|---|---|
| Aksi cepat / impact | 6–12 frame | di bawah 6 frame tidak terbaca |
| Reaksi, dialog pendek | 1–2 detik | boleh lebih lama kalau aktingnya bagus |
| Shot atmosfer / establishing | 1,5–3 detik | di 9:16 sering dipotong jadi 1 detik |
| Shot statis tanpa gerak | maksimal 3 detik | setelah itu penonton mulai scroll |

Rata-rata video Roblox yang enak ditonton: **2–3 detik per shot**. Kalau
shot list-mu rata-rata 6 detik, kemungkinan besar isinya bisa dipotong separuh.

Jangan bikin shot lebih pendek dari 12 frame hanya karena "biar dinamis".
Di layar HP, shot 8 frame terbaca sebagai kedipan, bukan potongan.

## 0.6 Storyboard yang cukup

Tidak perlu bagus. Yang perlu ada per kotak:

1. **Siluet** — kotak tokoh, arah hadap, tinggi kamera (dilihat dari atas/datar).
2. **Framing** — di mana subjek di dalam bingkai, apa yang memotong tepi.
3. **Panah gerak** — arah kamera dan arah tokoh.
4. **Satu baris aksi** — "Teman menoleh, melihat pemain".

Alat: kertas, Procreate, atau `templates/shot-list.md` kalau tidak mau menggambar
sama sekali. Shot list teks lebih baik daripada storyboard yang tidak pernah
dibuat.

## 0.7 Animatic — gate yang tidak boleh dilewati

Animatic = versi kasar yang **panjang dan timing-nya sudah benar**, gambarnya
belum.

Resep:

1. Render semua shot dengan **Workbench** atau EEVEE 8 sampel, resolusi 480p,
   tanpa motion blur, tanpa DOF.
2. Rakit sesuai shot list dengan audio asli (voice/musik).
3. Tonton **sekali tanpa berhenti**, di HP, sambil berdiri.
4. Catat: di detik ke berapa kamu mulai bosan? Shot mana yang ingin kamu lewati?
5. Buang shot itu. Biasanya 20% shot bisa hilang tanpa ada yang hilang dari cerita.

Animatic adalah cara termurah menemukan bahwa ceritanya tidak jalan. Render final
adalah cara termahal.

## 0.8 Naskah dan bahasa

- Dialog ditulis seperti orang bicara, bukan seperti caption. Baca keras; kalau
  lidah tersandung, tulis ulang.
- Kecepatan bicara wajar: **2,5–3 kata per detik**. 30 kata ≈ 11 detik.
- Satu kalimat = satu ide. Kalimat panjang memaksa penonton membaca, bukan menonton.
- Bahasa di video dan di caption boleh beda: video pakai bahasa yang paling
  natural untuk tokohnya.

## 0.9 Isi formulir brief

`templates/video-brief.md` — ada versi kosong dan contoh terisi (Teman, 15 detik).
Isi sekarang, bukan nanti. Brief yang ditulis setelah render selalu terdengar
seperti pembenaran.

## 0.10 Checklist gate 0–1

- [ ] Tahu platform & aspect ratio (16:9, 9:16, atau 1:1)
- [ ] Tahu durasi target, dalam detik, satu angka
- [ ] Bisa menyebut satu hal yang harus diingat penonton, satu kalimat
- [ ] Ada satu perubahan dari awal ke akhir
- [ ] Hook di 2 detik pertama sudah ditentukan (dan bukan establishing shot)
- [ ] Shot list lengkap: nomor, durasi, ukuran shot, aksi, audio
- [ ] Total durasi shot list ± 10% dari durasi target
- [ ] Tidak ada shot yang "tidak mengubah apa pun"
- [ ] Animatic sudah ditonton utuh, minimal sekali
