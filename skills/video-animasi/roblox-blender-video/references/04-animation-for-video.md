# Gate 5 — animasi untuk video

Prinsipnya sama dengan animasi game (baca `roblox-blender-animation` →
`references/03-animation-craft.md` untuk blocking/spline/polish), tapi ada empat
kebebasan baru dan satu tuntutan baru.

## 4.1 Apa yang berubah dibanding animasi game

| | Game | Video |
|---|---|---|
| Root motion | dilarang | **boleh** — karakter berjalan melewati frame |
| Constraint, IK, driver | harus di-bake | **tidak perlu** di-bake; yang diekspor cuma piksel |
| Shape key (ekspresi wajah) | tidak terbawa Roblox | **dipakai penuh** |
| Physics, cloth, particle | tidak ikut | ikut, selama EEVEE/Cycles mendukungnya |
| Fokus pembacaannya | 10–30 stud, sambil bergerak | layar penuh, diam |
| Akting | isyarat besar saja | mata, kepala, jeda ikut terbaca |

Konsekuensi praktis: untuk video, kamu **boleh** memakai IK kaki, target tangan,
dan baking hanya kalau itu memudahkan. Jangan buang waktu mengekspor atau
membersihkan data yang tidak akan pernah dipakai render.

## 4.2 Berjalan di tempat vs berjalan sungguhan

Karena root motion sekarang boleh, ada dua cara memindahkan karakter:

| Cara | Kapan dipakai | Cara mengerjakan |
|---|---|---|
| Animasi di tempat + objek armature digerakkan | kalau karakter harus menempuh jarak di dalam shot | animate `Armature` (atau empty induknya) pada sumbu jalan; animasi kaki tetap di tempat |
| Root bone bergerak di dalam action | kalau butuh sinkron sempurna antara langkah dan jarak | keyframe root/`HumanoidRootPart`, lalu pastikan kaki menapak |

Untuk pemula: cara pertama. Animasi jalan di tempat (loop 1 detik), lalu
gerakkan armature dengan `Linear` interpolation sepanjang shot. Kalau kakinya
selip, sesuaikan kecepatan armature dengan panjang langkah — bukan mengulang
animasi.

**Kaki menapak tetap wajib.** Ini tidak berubah dari animasi game: kaki yang
menopang tidak boleh bergeser relatif ke dunia. Cara paling murah: IK pada kaki
dengan target empty di lantai, kunci empty selama fase stance.

## 4.3 Akting: yang membuat penonton percaya

Untuk video, akting dibaca lebih detail. Tiga lapis, urut dampak:

1. **Tubuh** — postur. Berdiri tegak vs condong vs merosot. Ini yang dibaca
   pertama, bahkan sebelum wajah terlihat.
2. **Kepala** — arah pandang. Kepala bergerak 2–4 frame **sebelum** badan; itu
   yang membuat karakter terasa punya niat.
3. **Wajah** — ekspresi. Kalau kamera tidak pernah dekat, ini opsional.

Resep adegan dialog 2 detik:

```
frame 0     : pose diam, pandangan ke lawan bicara
frame 0–3   : kepala menoleh (overlap: badan menyusul di frame 4)
frame 4–14  : bicara (mulut + anggukan kecil)
frame 14–18 : jeda, pandangan turun (ini yang membuat terasa berpikir)
frame 18–26 : reaksi — bahu turun atau kepala menggeleng
```

Jeda adalah bagian dari akting. Animasi yang terus bergerak tanpa jeda terasa
seperti robot yang tidak mendengarkan.

## 4.4 Timing: angka yang dipakai di video

| Kejadian | Frame @30fps |
|---|---|
| Anticipation sebelum aksi besar | 4–8 |
| Overshoot setelah gerakan berhenti | 2–3 |
| Settle (kembali ke posisi diam) | 3–6 |
| Overlap kepala terhadap badan | 2–4 |
| Blink | 2 frame tertutup + 2 frame buka |
| Jeda sebelum reaksi | 6–12 |
| Kontak mata bertahan sebelum menoleh | 8–20 |

Napas: 4 detik per siklus untuk karakter yang tenang, 2,5 detik kalau gugup.
Kedip setiap 3–5 detik. Keduanya kecil, keduanya membuat karakter terasa hidup
di shot statis.

## 4.5 Kebebasan yang harus dipakai: ekspresi

Tiga cara, dari paling murah:

1. **Ganti gambar wajah (paling Roblox).** Karakter R6/R15 memakai decal wajah
   sebagai `Image Texture`. Siapkan 4–8 wajah (netral, senang, kaget, sedih,
   marah, bicara-terbuka, bicara-tertutup) dan tukar material/UV-nya per shot.
   Hasilnya sangat "Roblox", dan hanya butuh beberapa keyframe `Constant`.
2. **Shape key pada mesh wajah sendiri** kalau karakternya skinned. Buat 5–8
   shape key dasar (`JawOpen`, `Smile`, `BlinkL`, `BlinkR`, `BrowUp`), lalu
   keyframe nilainya.
3. **Dynamic head FACS.** Kalau karakternya memakai dynamic head Roblox, ada 17
   pose FACS wajib (`JawDrop`, `Pucker`, `LeftEyeClosed`, `ChinRaiser`, dst.).
   Nama-nama itu adalah nama resmi Roblox dan bisa dipakai sebagai nama shape key
   supaya konsisten kalau nanti karakternya juga masuk game.

Untuk close-up ekstrem, ekspresi lebih penting daripada animasi badan. Untuk
wide shot, ekspresi tidak terlihat — jangan buang waktu.

## 4.6 Lip sync

Tiga jalur:

| Jalur | Cara | Kelebihan | Kekurangan |
|---|---|---|---|
| **A. Rhubarb Lipsync NG** | addon Blender, input audio → shape key/bone | otomatis, cepat, gratis | butuh shape key mulut (atau bone rahang) yang sudah ada |
| **B. Manual 2 pose** | keyframe `buka`/`tutup` mulut mengikuti suku kata | tidak butuh tool apa pun; cukup untuk gaya blocky | terlihat kasar di close-up |
| **C. Roblox Animation Capture (Face)** | rekam wajah lewat webcam di Studio → keyframe | ekspresi realistis tanpa animasi manual | butuh dynamic head + beta `Face Capture`; hasilnya di Studio, bukan Blender |

Urutan kerja yang benar: **rekam/ambil audio dulu**, baru animasi. Animasi yang
dibuat sebelum audio selalu perlu digeser, dan menggeser keyframe setelah spline
dirapikan itu menyakitkan.

Sinkronisasi praktis:

- Mulut **terbuka pada vokal** (a, e, i, o, u), **tertutup pada m, b, p**.
- Jangan mencocokkan setiap suku kata. Cocokkan **suku kata yang ditekan** dan
  biarkan sisanya jadi gerakan kecil.
- Toleransi mata manusia: ± 2 frame @30fps. Lebih dari itu terasa seperti film
  sulih suara jelek.
- Kalau ragu, lebih baik mulut bergerak sedikit lebih awal daripada terlambat.

## 4.7 Keramaian dan interaksi

- Maksimal **3–5 karakter** per shot. Lebih dari itu, penonton tidak tahu harus
  melihat siapa.
- Karakter latar: duplikat rig, beri action yang sama dengan offset 7–15 frame,
  dan variasi kecil (kepala menoleh beda arah). Ini menghilangkan kesan
  "semua orangnya sama".
- Kontak fisik (memegang, memeluk, memukul) paling mudah dengan **menempelkan
  prop ke tangan**, bukan menganimasikan dua rig supaya bertemu tepat. Untuk
  video, trik ini tidak pernah terlihat dari kamera.

## 4.8 Polishing di Graph Editor

- Cari kurva yang berhenti mendadak; biasanya handle `Aligned` di posisi salah.
- Pastikan tidak ada keyframe yang mengubah sesuatu yang tidak terlihat
  (pergelangan tangan 3° di shot wide) — buang, itu hanya menambah waktu render
  tanpa mengubah gambar.
- Untuk shot yang butuh getaran halus (napas, gugup), pakai F-Curve modifier
  `Noise` pada kurva — untuk video ini aman, karena tidak perlu diekspor.
- Simpan variasi gerak sebagai action terpisah (`Teman_Talk_Video_A`) supaya bisa
  dipakai ulang di shot lain dengan offset.

## 4.9 Checklist gate 5

- [ ] Audio sudah ada sebelum animasi dimulai
- [ ] Kaki menapak tidak bergeser saat fase stance
- [ ] Setiap karakter punya niat yang terbaca (kepala bergerak sebelum badan)
- [ ] Ada jeda; tidak ada shot yang bergerak terus dari frame 1 sampai akhir
- [ ] Napas dan kedip ada di shot statis yang panjang
- [ ] Ekspresi wajah dipakai di shot dekat, tidak dipakai di shot wide
- [ ] Lip sync dalam toleransi ± 2 frame
- [ ] Maksimal 5 karakter per shot
- [ ] Pose kunci masih terbaca saat frame dikecilkan jadi 200 px
