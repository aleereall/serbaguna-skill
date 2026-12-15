# Gate 3–4 — jalur produksi, edit, audio

Status: **praktik umum / inferensi.** Tidak ada angka dari post X. Nama model
dan tool video AI berganti cepat; cek halaman resminya sebelum merencanakan.

## 2.1 Pilih jalur dengan tiga pertanyaan

1. Alat apa yang benar-benar ada? (HP saja, laptop, PC dengan GPU, akun tool AI)
2. Seberapa konsisten karakter harus tampil? (satu karakter berulang vs sekali pakai)
3. Seberapa banyak kontrol kamera dan akting yang dibutuhkan?

| Jalur | Cocok untuk | Kekuatan | Kelemahan |
|---|---|---|---|
| **A. Video AI (teks/gambar → klip)** | visual cepat, konsep, b-roll | tanpa modeling, cepat dicoba | karakter sulit konsisten antar klip; kontrol akting rendah; butuh banyak percobaan dan seleksi; biaya/kuota per klip |
| **B. Blender** (skill `roblox-blender-video`) | karakter tetap, kamera sinematik, kualitas tertinggi | kontrol penuh, bisa diulang | butuh GPU untuk render; kurva belajar; waktu berjam-jam |
| **C. Remotion** (folder `video/`) | animasi geometris/teks, tanpa GPU, bisa dikode | deterministik, versi di git, jalan di Chrome headless | gaya blocky/vektor, bukan fotoreal |
| **D. Screen capture + edit** | in-game, tutorial, reaksi | tercepat, terasa asli | kualitas tergantung perangkat; UI ikut ke-capture |
| **E. Campuran** | trailer, cerita panjang | pakai kekuatan tiap jalur | warna dan gaya harus disamakan |

Aturan praktis: **mulai dari jalur paling murah yang masih menyampaikan
janji video.** Naik ke jalur mahal hanya kalau uji kasar membuktikan ceritanya
jalan.

## 2.2 Jalur A — video AI (alur umum)

Ini alur umum, bukan resep dari satu sumber:

1. Tulis shot list dulu (gate 2). Setiap shot = satu klip pendek.
2. Satu **gambar acuan karakter** (atau deskripsi tertulis tetap) dipakai di
   semua prompt supaya tampilan seragam.
3. Prompt per shot memuat: subjek, aksi (satu aksi), lokasi, ukuran shot,
   gerak kamera (satu), pencahayaan, gaya. Jangan menumpuk banyak aksi dalam
   satu klip.
4. Hasilkan beberapa variasi per shot; **pilih dan buang**. Catat berapa
   percobaan yang dibutuhkan, itu biaya sebenarnya.
5. Pangkas tiap klip ke bagian terbaik; sambung di editor.
6. Samakan warna dan kecepatan; tambahkan audio sendiri (suara AI sering
   tidak cocok dengan gambar).

Risiko yang perlu dicek per hasil: jari/wajah/teks yang rusak, objek berubah
bentuk antar frame, gerak yang tidak fisik, kaki tidak menapak.

Aturan lisensi: baca ketentuan komersial tool dan ketentuan platform tujuan
soal pelabelan konten buatan AI. Isinya berubah; cek tanggal.

## 2.3 Jalur B/C — pointer ke skill dan folder yang sudah ada

- Blender: ikuti gate di `.claude/skills/roblox-blender-video/SKILL.md`.
- Remotion: lihat `video/README.md`. Cocok untuk iterasi cepat karena timing
  ada di `video/src/shots.ts`.
- Kalau memakai Remotion untuk konten baru: ubah `shots.ts` dan `poses.ts`,
  render ke 1080×1920, 30 fps (sama dengan skill video).

## 2.4 Edit

Urutan kerja yang menghemat waktu:

1. **Susun kasar**: urutan shot + audio utama, tanpa efek.
2. **Potong ketat**: buang jeda awal dan akhir tiap klip. Potong pada gerak,
   bukan di tengah diam.
3. **Ritme**: periksa panjang tiap shot dibanding 1.4; pendekkan yang tidak
   punya informasi baru.
4. **Caption** (lihat `01-hook-dan-struktur.md` 1.7).
5. **Warna dan level audio** terakhir.
6. Tonton di HP, sekali, tanpa berhenti.

Jangan menambah transisi dekoratif kecuali ada alasan cerita. Potongan lurus
hampir selalu cukup.

## 2.5 Audio

| Elemen | Aturan awal |
|---|---|
| Suara/dialog | paling jelas; bersihkan noise sebelum mixing |
| Musik | di bawah suara; pakai sumber yang boleh dipakai (lihat 2.6) |
| SFX | pada momen aksi (impact, langkah, whoosh); sedikit tapi tepat |
| Level | tidak ada bagian pecah; periksa di speaker HP, bukan hanya headphone |
| Sinkron | gerak dan suara jatuh pada frame yang sama; geser SFX 1–2 frame bila terasa terlambat |

Angka loudness target (LUFS) berbeda antar platform dan saya belum
memverifikasinya dari sumber resmi, jadi tidak dicantumkan. Aturan yang aman:
bandingkan dengan video lain di platform yang sama di perangkat yang sama.

## 2.6 Hak pakai

| Sumber | Status |
|---|---|
| Karya sendiri | aman |
| Musik/library yang lisensinya jelas mengizinkan penggunaan di platform tujuan | aman, simpan buktinya |
| Musik populer, klip film/game orang lain, avatar orang lain | berisiko: klaim Content ID, pembisuan, takedown; YouTube menyebut ini di halaman upload Shorts (terverifikasi) |
| Aset game dengan lisensi "hanya untuk dipakai di dalam game" | anggap tidak boleh di video, sampai dibaca lisensinya |

Catat sumber semua aset di `CREDITS.md` di folder proyek video.

## 2.7 Checklist gate 3–4

- [ ] Jalur dipilih dengan alasan (bukan karena tool-nya baru)
- [ ] Kalau jalur A: ada gambar/deskripsi acuan karakter tetap
- [ ] Jumlah percobaan per shot dicatat
- [ ] Potongan ketat; tidak ada jeda mati
- [ ] Caption terbaca tanpa suara
- [ ] Audio tidak pecah di speaker HP
- [ ] Semua aset punya sumber dan hak pakai tercatat
