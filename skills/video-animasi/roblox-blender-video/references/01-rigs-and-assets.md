# Gate 2 — karakter dan set masuk Blender

Untuk video, aset adalah 40% hasil akhir. Karakter yang terlihat benar dan
teksturnya utuh lebih menentukan daripada sampel render.

## 1.1 Pilih jenis karakter — ini keputusan gaya, bukan teknis

| Jenis | Rupa | Kelebihan | Kekurangan |
|---|---|---|---|
| **R6** (6 part) | paling blocky, paling "Roblox klasik" | paling ringan, paling cepat dianimasikan, tidak ada jari/lekuk yang perlu diurus, pembacaannya jelas dari jauh | tidak bisa duduk/berlutut dengan natural, siku & lutut tidak ada |
| **R15** (15 part) | blocky-tapi-bersendi | siku & lutut ada, bisa berpose lebih ekspresif, semua tutorial animasi memakainya | lebih banyak joint yang harus diurus |
| **Skinned mesh / custom** | mulus, seperti karakter modern | siluet paling halus, cocok untuk close-up | rigging & skinning jadi pekerjaan tersendiri; butuh FBX, bukan jalur plugin |

Aturan praktis:

- **Shorts/TikTok cepat → R6.** Gerak terbatas adalah bagian dari gayanya.
- **Video yang ada dialog dan close-up → R15.** Wajah dan bahu perlu bergerak.
- **Jangan mendesain ulang karakter di tengah proyek.** Pindah R6 → R15 setelah
  6 shot selesai berarti mengulang semua animasi.

## 1.2 Ambil rig dari Studio (jalur paling sering dipakai)

Blender tidak bisa membuka file `.rbxl`. Rig harus diekspor dulu.

**Rig standar (R6/R15), lewat Den_S / RBXMonkey:**

1. Studio → buka tempat kosong → masukkan rig (tab `Avatar` → `Character`, atau
   model karakter yang mau kamu pakai).
2. Klik rig, jalankan plugin Blender exporter → `Export rig` → simpan `.obj`.
3. Blender → `File → Import → Wavefront (.obj)` → `Scale = 1`,
   `Forward = Z`, `Up = Y` (setting resmi Roblox untuk objek Studio → Blender).
4. Panel addon → `Rebuild rig` → armature dengan nama bone = nama part.

Kalau memakai RBXMonkey, langkah 2–4 sama, tapi tambahannya: server di port
`31337`, `Live Sync`, dan `Bone Sync` untuk bone tambahan. Detail pemasangan ada
di skill `roblox-blender-animation`, `references/05-export-import-pipeline.md` —
jangan diduplikasi di sini.

**Karakter skinned (mesh avatarmu sendiri):** jalur FBX. Export dari Studio atau
dari sumber aslinya, `Apply Scalings = FBX Unit Scale`, `Add Leaf Bones = OFF`,
`Forward = Z Forward`, `Up = Y Up`. Rig-nya sudah punya armature; jangan
`Rebuild rig`.

## 1.3 Tekstur — bagian yang paling sering hilang

OBJ membawa UV dan nama material, **tidak** membawa gambar tekstur. Kalau setelah
impor karakternya abu-abu semua, itu bukan bug plugin.

Tiga cara, urut dari paling cepat:

1. **Warna solid (paling sering cukup).** Buat material baru, `Base Color` = warna
   bagian tubuh, `Roughness` 0.6–0.8, `Metallic` 0. Untuk gaya Roblox ini sering
   lebih bersih daripada tekstur hasil ekspor yang resolusinya rendah.
2. **Decal wajah & pakaian sebagai image texture.** Simpan gambar wajah/kaos dari
   Studio (atau dari Marketplace item yang kamu miliki), lalu
   `Image Texture → Base Color`. Resolusi 512–1024 sudah lebih dari cukup untuk
   1080p; 2048 hanya perlu untuk close-up wajah penuh.
3. **Ekspor tekstur penuh dari Studio.** Paling lambat, dan hasil UV-nya sering
   perlu dirapikan. Baru layak kalau karakternya memang punya banyak detail.

Wajib: `File → External Data → Pack Resources` sebelum file dipindah mesin.
Kalau tekstur menempel ke path `C:\Users\...`, render farm akan menghasilkan frame
abu-abu tanpa satu pun pesan error.

Untuk material gaya Roblox lebih lengkap (bevel, outline, toon), lihat
`05-lighting-and-render.md` §5.4.

## 1.4 Skala dan orientasi

- `Unit System = None`, `Rotation = Degrees`, 1 unit = 1 stud.
- Karakter R15 dewasa ≈ **5 stud** tinggi. R6 ≈ 5 stud juga. Cek dengan
  `N → Item → Dimensions` setelah impor: kalau tingginya 0.05 atau 500, skala
  impornya salah — perbaiki di `Apply Scale` sebelum animasi, bukan setelah.
- Setelah impor FBX, `Object → Apply → All Transforms` pada objek non-armature.
  Armature harus `location 0, rotation 0, scale 1`.
- Semua yang berhubungan dengan kamera dan cahaya ikut skala stud. Lampu 100 W
  pada jarak 3 stud terasa sangat terang; pada jarak 30 stud terasa gelap. Ini
  akan sering menipu kalau kamu terbiasa dengan scene berukuran meter.

## 1.5 Set: bangun sendiri, jangan ekspor tempat penuh

Ekspor tempat Roblox utuh ke Blender biasanya menghasilkan ribuan mesh dengan
material yang perlu dirapikan satu-satu — kerja berjam-jam untuk hasil yang lebih
buruk daripada dibangun ulang.

Yang lebih cepat:

| Kebutuhan | Cara |
|---|---|
| Ruangan / jalan / lapangan | kotak-kotak + `Bevel` modifier 0.02–0.05, material warna solid |
| Detail kecil (pagar, bangku, rambu) | 5–15 primitif, digabung, satu material |
| Latar belakang jauh | plane atau kotak besar dengan warna gradasi, tanpa detail |
| Lantai | plane besar, `Roughness` 0.7–0.9, tanpa tekstur |

Aturan: **hanya yang terlihat di frame yang perlu dibangun.** Kalau kamera tidak
pernah menoleh ke belakang, dinding belakang tidak perlu ada. Ini menghemat jam
render, bukan hanya jam modeling.

Props dari Marketplace boleh dipakai kalau lisensinya mengizinkan (lihat
`08-publish-and-specs.md` §8.6). Catat sumbernya di brief supaya tidak lupa.

## 1.6 Struktur file .blend

Satu file per video, bukan satu file per shot. Alasannya: karakter, material, dan
cahaya harus identik antar shot; kalau file-nya terpisah, cepat atau lambat ada
yang berbeda.

```
Video_Teman_01.blend
├── 00_ASSETS        ← karakter, props yang di-append (jangan dianimasikan di sini)
├── 01_SET           ← set tetap, lantai, dinding
├── 02_SHOTS
│   ├── SHOT_010     ← karakter, props, kamera, cahaya untuk shot ini
│   ├── SHOT_020
│   └── ...
├── 03_CAMERAS       ← semua kamera, satu per shot
└── 90_TRASH         ← eksperimen, di-mute
```

Collection per shot memudahkan: `Right-click → Exclude from View Layer` untuk
mematikan shot yang tidak sedang dikerjakan, dan menghindari 8 karakter yang
saling tumpang tindih di frame yang sama.

Kamera: satu kamera per shot, dinamai `CAM_010_medium`. Jangan satu kamera
dianimasikan sepanjang video — debug-nya jauh lebih sulit dan marker-nya jadi
raksasa.

## 1.7 Checklist gate 2

- [ ] Karakter masuk dengan tinggi ± 5 stud dan `Transform` bersih
- [ ] Nama bone sama dengan nama part (kalau lewat jalur Den_S/RBXMonkey)
- [ ] Tekstur menempel, dan sudah `Pack Resources`
- [ ] Set hanya dibangun untuk area yang masuk frame
- [ ] Satu collection per shot, satu kamera per shot
- [ ] Props yang dipakai berulang ada di `00_ASSETS`, bukan di-copy
- [ ] Lisensi setiap aset pihak ketiga tercatat di brief
