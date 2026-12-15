# Riset: apa yang terverifikasi dan apa yang tidak

Ditulis supaya kamu tahu kapan harus berhenti mempercayai dokumen ini.

## 1. Terverifikasi dari dokumentasi resmi Blender

| Klaim | Halaman |
|---|---|
| EEVEE memakai TAA; `Samples` di panel `Render → Sampling`, ada juga `Time Limit` | `render/eevee/render_settings/sampling` |
| EEVEE: `Shadows → Rays`, `Steps`, resolution; volumetrik mahal | sama |
| Motion blur EEVEE: `Position`, `Shutter` (dalam frame), `Max Blur`, `Steps`; accumulation blur — makin banyak steps makin bersih | `render/eevee/render_settings/motion_blur` |
| EEVEE bukan path tracer; Cycles lebih akurat secara fisik | `render/eevee/index` |
| `Shader to RGB` **hanya** ada di EEVEE, tidak di Cycles | `render/eevee/limitations/nodes_support` |
| EEVEE tidak mendukung `Toon BSDF`, `Hair BSDF`, `Bevel` node, `Anisotropic BSDF` | sama |
| Cycles: `Samples`, `Noise Threshold` (adaptive), `Denoise` (OpenImageDenoise / OptiX / DLSS untuk viewport), `Use Animated Seed`, `Sample Subset` | `render/cycles/render_settings/sampling` |
| Output: `Media Type = Image / Multi-Layer EXR / Video`; encoding punya `Container`, `Video Codec`, `CRF`, `Audio Codec`, `Sample Rate` | `render/output/properties/output` |
| Manual menyarankan **tidak** render langsung ke format video; render PNG/EXR lalu encode | sama (bagian "Tips") |
| Blender 5.0 keluar 18 November 2025 | `developer.blender.org/docs/release_notes/5.0/` |
| Blender 5.0: id engine EEVEE berubah dari `BLENDER_EEVEE_NEXT` menjadi `BLENDER_EEVEE` | `release_notes/5.0/eevee/` |
| Blender 5.0: `gtao_distance` pindah ke view layer, jadi `ambient_occlusion_distance` | sama |
| Manual yang beredar saat dokumen ini ditulis: Blender 5.3 | judul halaman manual |
| Minimum GPU Blender 5.0 naik; dukungan Intel Mac dihapus; Cycles minimum NVIDIA `sm_50` | `release_notes/5.0/` (Compatibility) |

## 2. Terverifikasi dari dokumentasi resmi Roblox

| Klaim | Halaman |
|---|---|
| Studio → Blender: `Scale = 1`, `Forward Axis = Z`, `Up Axis = Y` (objek) | `art/blender` |
| Blender → Studio: `Apply Scalings = FBX Unit Scale`, `Forward = Z Forward`, `Up = Y Up`, `Scale Unit = Stud`, `World Forward = Front`, `World Up = Top` | sama |
| Blender: `Unit System = None`, `Rotation = Degrees` untuk kerja dengan satuan stud | sama |
| GLTF tidak butuh setting skala tambahan (FBX butuh) | sama |
| 17 pose FACS wajib untuk dynamic head (nama persis: `JawDrop`, `Pucker`, `LeftEyeClosed`, `ChinRaiser`, …) | `avatar/dynamic-heads/specifications` |
| Animation capture wajah: webcam, maksimal 60 detik, butuh beta `Face Capture` | `animation/capture` |
| Animation capture badan: unggah video `.mp4`/`.mov`, satu orang, satu shot, kurang dari 15 detik, butuh beta `Live Animation Creator`, R15 | sama |

## 3. Terverifikasi dari dokumentasi/spesifikasi platform

| Klaim | Sumber |
|---|---|
| YouTube: MP4, H.264 High profile, 2 B-frame, closed GOP setengah fps, chroma 4:2:0, AAC-LC stereo 48 kHz, BT.709 untuk SDR | `support.google.com/youtube/answer/1722171` |
| YouTube bitrate 1080p 24–30 fps: 8 Mbps; 48–60 fps: 12 Mbps; 720p: 5 / 7,5 Mbps | sama |
| YouTube menyarankan fast start / moov atom di depan | sama |

## 4. Terverifikasi dari repo/situs tool

| Klaim | Sumber |
|---|---|
| RBXMonkey: `Cautioned/Blender-Animations-Plugin`, GPL-3.0, plugin Creator Store `16708835782`, server port `31337`, punya `Live Sync`, `Bone Sync`, `Easing Transfer`, `Camera Controls` | README repo |
| RBXMonkey tersedia juga lewat Blender Extensions | README repo |
| Plugin resmi `Roblox/roblox-blender-plugin` untuk **upload mesh** (Open Cloud), butuh Blender 3.2+, bukan untuk animasi | README repo |
| Moon Animator 2 ada di Creator Store, asset `4725618216`; ada juga versi "Classic" `11878314863` dan versi gratis pihak ketiga | hasil pencarian Creator Store |
| Rhubarb Lipsync NG: addon Blender (`Premik/blender_rhubarb_lipsync_ng`), otomatis dari audio ke shape key, bone, atau action | README + halaman produk |
| SheepIt: farm komunitas gratis sejak lama; situsnya menyatakan mendukung Cycles, EEVEE, dan Workbench | sheepit-renderfarm.com |
| SheepIt berhenti mendukung GPU AMD sejak Januari 2023 | FAQ SheepIt |

## 5. Inferensi skill ini (bukan kutipan)

Bagian ini penilaian, dan wajar kalau berbeda dengan pengalamanmu:

- Pembagian gate dan urutannya.
- Semua angka di §3 kamera (lensa, jarak, clip start), §4 timing (anticipation
  4–8 frame, jeda 6–12 frame), §5 sampel 32–64 dan watt lampu 100–300 W,
  §2 headroom & proporsi set.
- Estimasi waktu render per frame di `05-lighting-and-render.md` §5.6. Ini
  perkiraan kasar, sangat bergantung GPU dan adegan.
- Klaim bahwa 12–25 detik adalah durasi aman untuk Shorts. Ini pola umum, bukan
  hasil analisis data.
- Rekomendasi "satu kamera per shot + marker bind" sebagai cara paling mudah
  diurus. Ini pilihan alur kerja, bukan aturan Blender.
- Resep outline (`Solidify` + flip + backface culling) dan toon (`Shader to RGB
  → Color Ramp → Emission`). Tekniknya standar di komunitas; angkanya titik awal.
- Angka durasi & UI TikTok/Reels (220 px atas, 420 px bawah) adalah perkiraan
  dari tata letak yang umum; platform mengubahnya.

## 6. Titik yang paling mungkin salah

1. **Versi Blender.** Dokumen ini ditulis saat manual 5.3 beredar. Kalau kamu
   memakai 4.2–4.5, id engine EEVEE adalah `BLENDER_EEVEE_NEXT`, dan beberapa
   nama panel berbeda. Kalau memakai versi yang lebih baru dari 5.3, percayai
   UI-nya.
2. **Dukungan EEVEE di render farm.** Situs SheepIt menyatakan mendukung EEVEE,
   tapi pengalaman pengguna bervariasi (antrean lebih panjang, hasil bisa beda).
   Uji satu shot sebelum mengunggah seluruh proyek.
3. **Nama menu Studio.** `Rig Type: Custom` vs `Custom Humanoid`, `Scale Unit:
   Stud` vs `Studs` — nama bergeser antar versi.
4. **Script di `scripts/`.** Ditulis untuk Blender 4.2+ dengan API `bpy` yang
   stabil, tapi **belum pernah dijalankan**. Kalau ada `AttributeError`, itu nama
   properti yang bergeser, bukan ide yang salah.
5. **Klaim "Shader to RGB hanya di EEVEE".** Ini benar menurut manual, tapi
   artinya: kalau kamu merancang tampilan toon lalu berpindah ke Cycles untuk
   satu shot, tampilannya akan berubah total. Rencanakan satu engine per video.

## 7. Yang sengaja tidak dicakup

- **Rigging dan skinning dari nol.** Itu isi `roblox-blender-animation`
  `references/02-rigging-and-skinning.md`.
- **Ekspor animasi ke Studio** (`.rbxanim`, asset ID, `AnimationTrack`). Sama,
  ada di skill saudaranya. Skill ini berhenti di piksel.
- **Motion capture penuh.** `Animation Capture` Roblox bisa jadi titik masuk,
  tapi tidak dibahas detail.
- **Compositing tingkat lanjut** (multi-pass, AOV, grading di Resolve). Untuk
  video Roblox, satu view transform yang konsisten sudah cukup.
- **Blender untuk video live-action / VFX.** Di luar cakupan.
