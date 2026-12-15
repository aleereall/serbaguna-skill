# Gate 6 — cahaya, material, dan render

Ini gate yang mengubah "video Blender" jadi "video Roblox yang bagus".

## 5.1 Pilih engine

| Engine | Untuk | Kekurangan |
|---|---|---|
| **EEVEE** | default untuk 90% shot | butuh GPU; refleksi & kaca hanya aproksimasi; `Shader to RGB` hanya ada di sini |
| **Cycles** | shot hero, kaca/air/refleksi, bayangan lembut yang benar | 5–50× lebih lambat; noise butuh denoise |
| **Workbench** | animatic, pratinjau cepat, cek timing | bukan untuk hasil akhir |

Catatan versi: di Blender 5.0 nama engine kembali menjadi `BLENDER_EEVEE`
(sebelumnya `BLENDER_EEVEE_NEXT` di 4.2+). Di Python, id-nya
`scene.render.engine = 'BLENDER_EEVEE'`. Kalau render script-mu error soal nama
engine, itu sebabnya.

Untuk video Roblox, EEVEE hampir selalu jawaban yang benar: gaya visualnya
memang tidak butuh path tracing, dan waktu render adalah segalanya.

## 5.2 Setting EEVEE yang dipakai

`Render Properties`:

| Setelan | Animatic | Final 1080p | Catatan |
|---|---|---|---|
| `Samples` (Render) | 8 | 32–64 | TAA; 64 untuk shot dengan tepi tipis |
| `Samples` (Viewport) | 8 | 16 | jangan 0 (terus render) |
| `Raytracing` | OFF | ON kalau ada lantai memantul/kaca | mahal; matikan kalau tidak perlu |
| `Motion Blur` | OFF | ON, `Shutter` 0.5, `Steps` 1–2 | steps >2 menambah waktu banyak |
| `Shadows → Rays` | 1 | 1–2 | 2 hanya kalau bayangan terlihat kasar |
| `Volumetrics` | OFF | hanya kalau ada kabut/asap | sangat mahal |
| `Film → Transparent` | OFF | OFF (kecuali untuk kompositing) | |

`Output Properties`:

| Setelan | Nilai |
|---|---|
| Resolution | 1920×1080 (16:9) atau 1080×1920 (9:16) |
| Resolution % | 100 untuk final, 50 atau 25 untuk animatic |
| Frame Rate | 24 atau 30 — **sama dengan yang dipakai animasi** |
| File Format | PNG, RGB, 8-bit, compression 15% |
| Color Management | `AgX`, look `AgX - Medium High Contrast` |

Color management: AgX (bawaan sejak Blender 4.0) menjaga highlight tidak
terbakar. Kalau hasilnya terasa kurang "pop" dibanding Studio, naikkan
`Exposure` 0.2–0.5 dan look ke `High Contrast`, jangan menaikkan saturasi
material satu-satu.

## 5.3 Setting Cycles, kalau memang butuh

| Setelan | Nilai |
|---|---|
| `Samples` | 64–128 |
| `Noise Threshold` (adaptive) | 0.01 |
| `Denoise` | ON, `OpenImageDenoise`, `Use GPU` kalau ada |
| `Denoiser Passes` | Albedo + Normal |
| `Use Animated Seed` | ON (noise bervariasi antar frame tidak terlihat sebagai pola) |
| `Max Bounces` | 4–6 (adegan kecil, tidak butuh 12) |

Kalau satu shot Cycles butuh lebih dari ~60 detik per frame, pindahkan shot itu
ke EEVEE atau pindahkan seluruh render ke farm.

## 5.4 Resep "Roblox look"

Tujuan: plastik bersih, warna solid, bukan fotorealistis.

**Material dasar (Principled BSDF):**

| Input | Nilai | Kenapa |
|---|---|---|
| Base Color | warna decal/solid | sumber utama tampilan |
| Metallic | **0** | karakter Roblox bukan logam |
| Roughness | 0.55–0.75 | plastik matte; di bawah 0.4 terlihat basah |
| Specular IOR Level | 0.3–0.5 | kilau kecil di tepi, jangan berkilau |
| Subsurface | 0 | tidak perlu |

**Bevel:** `Bevel` modifier, `Amount` 0.02–0.05, `Segments` 2, `Limit Method`
`Angle` 30°. Ini yang membuat tepi kotak menangkap cahaya dan karakter tidak
terlihat seperti potongan kertas.

**Outline (gaya kartun/toon):**

1. Duplikat objek, beri nama `_outline`, material hitam `Emission` 1.0.
2. `Solidify` modifier: `Thickness` 0.03–0.06, `Offset` 1, `Flip Normals` ON
   (atau `Material Offset` — pilih satu, jangan dua-duanya).
3. Material outline: `Settings → Backface Culling` ON.
4. Link modifier supaya ikut armature: tambahkan `Armature` modifier setelah
   `Solidify`, target sama dengan aslinya.

Outline harus **konsisten ketebalannya** di semua shot; kalau kamera sangat dekat,
outline 0.05 stud terlihat tebal — kecilkan untuk shot close-up, atau terima
sebagai bagian gaya.

**Toon shading (`Shader to RGB`):** hanya bekerja di EEVEE, tidak di Cycles.
Rantai node: `Diffuse BSDF → Shader to RGB → Color Ramp (Constant, 2–3 step) →
Emission → Output`. Ini memberi bayangan bertingkat khas animasi. Jangan
dipadukan dengan `Raytracing` ON, karena hasilnya jadi tidak konsisten.

## 5.5 Lighting

Tiga lampu sudah cukup untuk hampir semua shot:

| Lampu | Jenis | Kekuatan | Posisi |
|---|---|---|---|
| Key | Area atau Sun | Area 100–300 W pada 4 stud, atau Sun 2–4 | 30–45° dari kamera, 30–45° ke atas |
| Fill | Area | 1/3 dari key | sisi berlawanan, lebih rendah |
| Rim / back | Area | 1/2 dari key | di belakang subjek, untuk memisahkan dari latar |

- `Sun` dengan `Angle` 3–8° memberi bayangan agak lembut; `Angle` 0.5° memberi
  bayangan keras yang terasa siang.
- Bayangan kontak di lantai: satu `Sun` dari atas dengan kekuatan rendah, atau
  plane gelap semi-transparan di bawah karakter. EEVEE tidak punya contact
  shadow otomatis seperti Studio — tanpa ini karakter terasa melayang.
- Ambient: `World` dengan warna solid (bukan HDRI) lebih mudah dikontrol dan
  lebih cepat. Kalau mau HDRI, pakai `Light Path → Is Camera` untuk
  memisahkan latar dari pencahayaan (EEVEE mendukung `Is Camera`).
- Lampu harus **konsisten antar shot** di adegan yang sama, kecuali ada alasan
  cerita (malam, lampu mati). Perubahan cahaya yang tidak beralasan adalah
  penyebab nomor satu "kok shot 3 kelihatan dari video lain".

## 5.6 Anggaran waktu render (perkiraan, bukan janji)

Angka untuk 1080p, EEVEE, 32 sampel, tanpa volumetrik:

| Perangkat | Per frame | 300 frame (10 detik) |
|---|---|---|
| Laptop GPU kelas menengah | 2–5 detik | 10–25 menit |
| GPU desktop kelas menengah | 0,5–2 detik | 3–10 menit |
| GPU kelas atas | 0,3–1 detik | 2–5 menit |
| CPU saja (EEVEE, tanpa GPU) | 10–40 detik | 50–200 menit |

Cycles memperbesar semuanya 5–20×. Pakai angka ini untuk memutuskan: kalau
estimasi untuk satu shot melewati satu jam, itu tanda sampel terlalu tinggi,
volumetrik tidak perlu, atau shot-nya terlalu panjang.

## 5.7 Checklist gate 6

- [ ] Engine dipilih dengan alasan; EEVEE untuk mayoritas shot
- [ ] Sampel 32–64 (EEVEE) atau 64–128 + denoise (Cycles)
- [ ] Motion blur ON untuk final, shutter 0.5, steps 1–2
- [ ] Color management AgX, look dipilih dan dipakai di semua shot
- [ ] Metallic 0, roughness 0.55–0.75 di semua material karakter
- [ ] Bevel ada di semua objek kotak yang dekat kamera
- [ ] Ada bayangan kontak di bawah karakter
- [ ] Lampu identik antar shot dalam adegan yang sama
- [ ] Satu frame final dirender dan dilihat sebelum seluruh shot dirender
