# Render sheet — catatan setting per shot

Satu baris per shot. Diisi **sebelum** render, dipakai untuk menghitung waktu,
dan untuk reproduksi kalau ada yang perlu dirender ulang.

## 1. Setelan global (sekali per video)

| Item | Nilai | Catatan |
|---|---|---|
| Engine | EEVEE | Cycles hanya untuk shot tertentu |
| Resolusi | 1920×1080 / 1080×1920 | sesuai platform |
| FPS | 30 | jangan diubah setelah animasi jadi |
| Format | PNG, RGB, 8-bit, compression 15 | bukan MP4 |
| Path output | `//render/<nama_marker>/` | relatif, bukan absolut |
| Overwrite | OFF | supaya bisa dilanjutkan |
| Placeholders | ON | penanda frame yang belum jadi |
| Color management | AgX / Medium High Contrast | sama untuk semua shot |
| Motion blur | ON, shutter 0.5, steps 1–2 | OFF untuk animatic |
| Tekstur | Pack Resources | wajib sebelum pindah mesin |

## 2. Tabel per shot

| Shot | Frame | Engine | Sampel | Raytracing | Volumetrik | DOF (f-stop) | Karakter | Perkiraan/frame | Perkiraan total |
|---|---|---|---|---|---|---|---|---|---|
| 010 | 0–59 | EEVEE | 48 | OFF | OFF | mati | 1 | 1,5 s | 1,5 mnt |
| 020 | 60–104 | EEVEE | 48 | OFF | OFF | f/4 | 1 | 1,8 s | 1,4 mnt |
| 030 | 105–149 | EEVEE | 64 | OFF | OFF | f/2.8 | 1 | 2,4 s | 1,8 mnt |
| 040 | 150–209 | EEVEE | 48 | ON (lantai basah) | OFF | mati | 2 | 3,0 s | 3,0 mnt |
| 050 | 210–269 | EEVEE | 48 | OFF | OFF | mati | 2 | 2,0 s | 2,0 mnt |
| 060 | 270–299 | EEVEE | 64 | OFF | OFF | mati | 2 | 2,2 s | 1,1 mnt |
| | **total** | | | | | | | | **± 10,8 mnt** |

Angka per-frame di atas hanya contoh. Isi dengan hasil **satu frame uji** per
shot: render satu frame, catat waktunya, kalikan jumlah frame. Itu satu-satunya
estimasi yang bisa dipercaya.

## 3. Hitungan sebelum menekan Render Animation

```
waktu total  = Σ (frame per shot × detik per frame) / 60        [menit]
ruang disk   = Σ frame × 2 MB (PNG 1080p)                       [MB]
```

Kalau waktu total > 4 jam: turunkan sampel ke 32, matikan raytracing/volumetrik
yang tidak perlu, atau pindahkan ke farm. Kalau ruang disk < 2× kebutuhan, pindah
folder render ke drive lain.

## 4. Checklist setelah render, sebelum encode

- [ ] Jumlah PNG tiap shot = `frame_end − frame_start + 1`
- [ ] Tidak ada frame hitam di awal/akhir tiap shot (kamera belum ter-bind?)
- [ ] Frame pertama, tengah, terakhir tiap shot dilihat
- [ ] Tidak ada noise berkedip antar frame (kalau ada: sampel naik atau denoise)
- [ ] Motion blur tidak membuat objek cepat jadi bubur
- [ ] Warna konsisten antar shot
- [ ] Nama folder shot = nama marker = nomor di shot list
- [ ] Encode dengan ffmpeg atau Blender VSE: H.264, CRF 18, yuv420p, faststart
- [ ] Simpan file master terpisah dari file unggahan
