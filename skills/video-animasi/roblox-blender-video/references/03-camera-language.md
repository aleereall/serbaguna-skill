# Gate 4 — bahasa kamera

Kamera adalah hal yang paling membedakan video bagus dari video amatir, dan
paling murah diperbaiki: mengubah lensa dan posisi kamera tidak butuh render
ulang animasi.

## 3.1 Angka dasar

Blender memakai sensor 36 mm sebagai bawaan. Untuk karakter setinggi 5 stud:

| Lensa | Terasa seperti | Cocok untuk | Jarak kamera (medium shot) |
|---|---|---|---|
| 24–28 mm | lebar, agak distortif, ruang terasa besar | aksi, ruangan, gerak cepat | 5–8 stud |
| 35 mm | natural-lebar | shot umum, dua tokoh bicara | 7–10 stud |
| 50 mm | netral, paling "mata manusia" | dialog, shot standar | 9–14 stud |
| 85 mm | kompresi, latar menyatu | close-up, emosi | 14–20 stud |
| 135 mm | sangat kompresi, dangkal | detail, isolasi subjek | 22–35 stud |

Untuk video Roblox, **50 mm adalah titik start yang paling aman**. 24 mm membuat
karakter blocky terlihat bengkok di tepi; 135 mm sulit dipakai karena ruang
setnya kecil.

Setelan kamera yang sering terlupa:

| Setelan | Nilai | Kenapa |
|---|---|---|
| `Clip Start` | 0.02–0.05 stud | bawaan 0.1 memotong wajah pada close-up |
| `Clip End` | 500–1000 | terlalu kecil memotong latar jauh |
| `Sensor Fit` | `Auto` atau `Horizontal` | konsisten antar shot |
| `Shift X/Y` | 0 (pakai posisi kamera) | shift dipakai hanya untuk reframe halus |

## 3.2 Ukuran shot

Ukur dalam tinggi karakter, bukan meter:

| Shot | Isi frame | Tinggi karakter di frame |
|---|---|---|
| Extreme wide | lingkungan mendominasi | 1/8 |
| Wide / full | seluruh badan + ruang | 1/2 |
| Medium | pinggang ke atas | 2/3 |
| Close-up | dada ke atas | 1 penuh (kepala besar) |
| Extreme close-up | mata dan hidung | kepala terpotong tepi |

Urutan yang enak dibaca: wide → medium → close → cut. Jangan melompat
wide → extreme close lalu balik; penonton kehilangan ruang.

## 3.3 Gerak kamera

| Gerak | Efek | Panjang wajar | Catatan |
|---|---|---|---|
| Statis | tenang, penonton melihat akting | seluruh shot | paling sering benar |
| Pan | mengikuti, menjelaskan ruang | 1–3 detik | pelan; 0,3 stud/frame sudah terasa cepat |
| Dolly in | meningkatnya tekanan/kedekatan | 2–4 detik | 0,02–0,05 stud/frame |
| Dolly out | kelepasan, kesepian | 2–4 detik | bagus untuk penutup |
| Orbit | memperlihatkan bentuk | 2–5 detik | maksimal 30° per shot |
| Handheld | dokumenter, gugup | seluruh shot | amplitudo 0,02–0,05 stud, lihat §3.5 |
| Tilt / crane | skala, reveal | 1–3 detik | jangan dipakai dua kali berturut-turut |

Aturan: **satu shot, satu gerakan.** Dolly + orbit + tilt dalam satu shot terasa
seperti operator mabuk.

Gerakan harus punya awal dan akhir yang jelas — mulai dari diam, bergerak,
berhenti. Kamera yang sudah bergerak sejak frame pertama dan masih bergerak di
frame terakhir menyulitkan potongan berikutnya.

## 3.4 Depth of field

- `f/2.0–2.8` untuk close-up: latar melebur, subjek menonjol.
- `f/4–5.6` untuk medium: tokoh tajam, latar sedikit lembut.
- `f/8` atau DOF mati untuk wide/aksi: semuanya harus terbaca.

Selalu set `Focus Object` ke empty yang ditempel di mata tokoh (atau ke kepala),
jangan fokus manual per shot — mata harus tajam, bukan ujung hidung.

DOF di EEVEE hanya bekerja lewat kamera, dan hasil final bisa berbeda dari
viewport. Render satu frame untuk memastikan fokusnya benar-benar di mata.

## 3.5 Getaran kamera (handheld)

Getaran yang bagus: kecil, tidak periodik, dan tidak menggeser framing secara
keseluruhan.

Angka awal:

| Parameter | Nilai |
|---|---|
| Amplitudo posisi | 0,02–0,05 stud |
| Skala noise (jarak antar puncak) | 15–40 frame |
| Amplitudo rotasi | 0,2–0,5° |
| Roll | maksimal 0,3° |

Pakai `scripts/blender_camera_shake.py` — script itu membakar getaran ke keyframe
(action baru, action lama tetap ada) sehingga hasil render deterministik dan
tidak berubah tiap kali frame dievaluasi.

Jangan memberi getaran ke semua shot. Getaran dipakai saat kamera "dipegang
seseorang" — biasanya shot aksi atau POV. Shot tenang justru butuh kamera diam.

## 3.6 Kontinuitas antar shot

Tiga aturan yang menyelamatkan video:

1. **Garis 180°.** Kalau tokoh A di kiri dan B di kanan, jangan memotong ke shot
   yang membalik posisi mereka tanpa alasan. Mata penonton langsung bingung.
2. **Eyeline.** Kalau tokoh melihat ke kanan bawah di shot 1, di shot 2 dia harus
   masih melihat ke arah yang sama (kamera di sisi yang sama).
3. **Cut on action.** Potong di tengah gerakan (bukan setelah gerakan selesai);
   hasilnya terasa mulus karena mata sedang mengikuti gerak.

Aturan 30°: kalau dua shot berurutan memakai subjek yang sama, ubah sudut kamera
minimal 30°, atau ganti ukuran shot. Kalau tidak, hasilnya terasa seperti
kesalahan edit (jump cut).

## 3.7 Aspect ratio: 16:9 vs 9:16

Jangan meng-crop video 16:9 yang sudah jadi. Komposisinya tidak akan pernah
benar.

| | 16:9 (1920×1080) | 9:16 (1080×1920) |
|---|---|---|
| Subjek | bisa di 1/3 kiri atau kanan | selalu tengah horizontal |
| Headroom | 0,5–1 stud | lebih banyak, 1–2 stud |
| Shot favorit | wide, dua tokoh | close-up, satu tokoh |
| Gerak kamera | pan horizontal | dolly in/out, tilt vertikal |
| Jumlah shot per 15 detik | 4–6 | 6–9 (lebih cepat) |

Kalau butuh dua versi, render dua kali dengan dua set kamera — bukan crop. Ini
pekerjaan tambahan 10 menit (ganti kamera per shot), dan hasilnya jauh lebih baik.

## 3.8 Kamera per shot, diikat dengan marker

Cara yang paling tidak merepotkan:

1. Satu kamera per shot: `CAM_010_wide`, `CAM_020_medium`, ...
2. Timeline: setiap shot punya rentang frame sendiri, dengan marker di frame
   awalnya: `SHOT_010_wide`.
3. Marker → `Bind Camera` ke kamera shot itu. Selama rentang marker aktif,
   kamera itulah yang dipakai render.

Hasilnya: satu file, satu timeline, dan `blender_render_shots.py` bisa merender
per rentang marker.

Frame tidak perlu mulai dari 1 untuk tiap shot. Rentang yang tidak tumpang tindih
sudah cukup, dan lebih mudah menambah shot di tengah (frame 250–400 bisa jadi
shot 3a, shot 3b pakai 401–520).

## 3.9 Checklist gate 4

- [ ] Satu lensa dominan untuk seluruh video (biasanya 50 mm)
- [ ] `Clip Start` ≤ 0.05 untuk shot dekat
- [ ] Satu kamera per shot, dinamai sesuai nomor shot
- [ ] Satu gerakan per shot, dengan awal dan akhir yang jelas
- [ ] DOF menyala hanya di shot yang butuh, fokus di mata
- [ ] Garis 180° dan eyeline konsisten antar shot berurutan
- [ ] Setiap potongan mengubah sudut ≥ 30° atau ukuran shot
- [ ] Kalau ada versi 9:16, ia dikomposisi ulang, bukan di-crop
