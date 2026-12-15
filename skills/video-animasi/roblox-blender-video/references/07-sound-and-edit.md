# Gate 8a — audio dan penyuntingan

Video animasi yang bagus dengan audio buruk terasa amatir. Video biasa dengan
audio bagus terasa profesional. Audio lebih murah diperbaiki.

## 7.1 Urutan kerja: audio dulu

```
naskah → rekam voice → import ke Blender → animasi (lip sync dari voice)
       → SFX → musik → mix → baru setelah itu final render
```

Kalau audio datang belakangan, dua hal pasti terjadi: lip sync digeser semua,
dan timing shot berubah.

## 7.2 Voice

| Hal | Angka / cara |
|---|---|
| Format | WAV mono 48 kHz (bukan MP3; MP3 memotong awal kalimat) |
| Level dialog | puncak −6 dBFS, rata-rata −16 sampai −18 LUFS |
| Ruang rekam | selimut/handuk di sekitar mikrofon lebih berguna daripada mikrofon mahal |
| Jarak mikrofon | 10–15 cm, sedikit di luar garis lurus mulut |
| Bahasa | satu bahasa per video, konsisten |

Rekam per baris kalimat, bukan satu take panjang. Kalau satu kata salah, ulangi
baris itu, jangan potong tengah — potongan di tengah kata selalu terdengar.

Kalau karakternya tidak bisa bersuara (NPC kaku), alternatif yang sering lebih
baik: **tanpa dialog**, hanya musik + SFX + ekspresi. Video Roblox tanpa dialog
lebih mudah ditonton lintas bahasa.

## 7.3 Level dan mix

| Elemen | Level relatif |
|---|---|
| Dialog | acuan 0 dB |
| SFX aksi (impact, pintu) | −6 sampai −3 dB di bawah dialog saat bersamaan |
| SFX latar (langkah, angin) | −18 sampai −12 dB |
| Musik di bawah dialog | −18 sampai −14 dB |
| Musik tanpa dialog | −6 sampai −3 dB |

Aturan praktis: **kalau musik membuat dialog susah didengar, musiknya terlalu
keras.** Turunkan musik, jangan naikkan dialog — dialog yang dinaikkan jadi
pecah.

Selalu tonton sekali di **speaker HP**. Banyak penonton menonton tanpa headphone,
dan bass berat di HP hanya jadi suara "blup".

## 7.4 SFX yang wajib ada

Bahkan video 15 detik butuh empat lapis:

1. **Footstep** — di frame kontak kaki. Kalau tidak ada, karakter terasa melayang.
2. **Room tone / ambience** — suara latar halus sepanjang shot. Tanpa ini, video
   terasa "bolong" di antara dialog.
3. **Aksi** — impact, whoosh, klik, pintu. Satu per kejadian, jangan ditumpuk.
4. **Musik** — satu tema, masuk setelah hook (0,5–1 detik), keluar di akhir.

Sumber gratis yang aman untuk lisensi: pustaka dari YouTube Audio Library,
Freesound (cek lisensi per file), dan Pixabay. Catat sumber setiap file di
`audio/CREDITS.txt` — ini 10 detik pekerjaan yang menyelamatkan video dari
takedown.

## 7.5 Menyusun edit

Struktur yang bekerja untuk hampir semua video pendek:

| Bagian | Porsi durasi | Isi |
|---|---|---|
| Hook | 0–2 detik | gerakan/wajah, tanpa judul |
| Setup | 2–5 detik | siapa, di mana (satu shot cukup) |
| Eskalasi | 5–15 detik | dua beat yang meningkat |
| Punchline | 2–3 detik | perubahan yang dijanjikan di hook |
| Outro | 1–2 detik | judul/nama channel, jangan lebih |

Yang harus dihindari:

- **Intro logo/title.** Membuang 2 dari 15 detik untuk sesuatu yang tidak
  ditonton siapa pun.
- **Fade to black antar shot.** Memotong langsung lebih baik; fade mematikan
  energi.
- **Transisi "keren"** (spin, zoom blur, glitch). Satu saja per video, dan hanya
  kalau ada alasan cerita.
- **Shot yang sama dua kali** untuk "menegaskan". Penonton sudah melihatnya.

## 7.6 Teks dan caption

- Ukuran minimal: tinggi huruf ± 1/12 tinggi frame (di 1920: ± 160 px).
- Kontras tinggi: putih dengan outline hitam 5–10 px, atau kotak gelap di
  belakangnya.
- Safe area 9:16: jangan taruh teks di 220 px teratas dan 420 px terbawah.
- Satu baris maksimal 30–35 karakter; lebih dari itu tidak terbaca di HP.
- Caption otomatis (auto-caption) menghemat waktu, tapi selalu periksa nama
  tokoh dan istilah Roblox — sering salah.

## 7.7 Thumbnail

- Ambil **frame dari video**, jangan buat gambar terpisah yang tidak muncul di
  video — penonton merasa tertipu.
- Satu wajah besar dengan emosi jelas, atau satu objek misterius.
- Teks maksimal 3 kata, kalau perlu.
- Untuk Shorts, thumbnail sering tidak dipakai; yang menentukan adalah frame
  pertama. Jadi komposisi frame pertama = thumbnail.

## 7.8 Checklist gate 8a

- [ ] Voice direkam sebagai WAV sebelum animasi
- [ ] Lip sync dalam ± 2 frame
- [ ] Ada footstep, ambience, aksi, musik
- [ ] Dialog terdengar jelas di speaker HP, bukan hanya headphone
- [ ] Tidak ada intro logo; hook ada di 2 detik pertama
- [ ] Tidak ada fade to black antar shot kecuali ada alasan
- [ ] Teks di dalam safe area, ukuran besar
- [ ] Semua aset audio tercatat di `audio/CREDITS.txt`
- [ ] Judul file `judul_v01.mp4`, nomor naik tiap ekspor
