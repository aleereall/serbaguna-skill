# Gejala → sebab → solusi

Diurutkan dari yang paling sering terjadi.

## Render

| Gejala | Sebab tersering | Solusi |
|---|---|---|
| Frame hitam semua | kamera tidak ter-bind ke marker / kamera salah di `Scene → Camera` | cek marker `Bind Camera`, cek `scene.camera` |
| Hasil render beda dengan viewport | viewport memakai sampel & motion blur yang berbeda | selalu cek dengan `F12` (satu frame), bukan viewport |
| Render berhenti di tengah malam | komputer sleep | matikan sleep; `caffeinate -i blender` di macOS |
| Frame hilang (nomor bolong) | render dihentikan paksa | jalankan ulang dengan `Overwrite` OFF, `Placeholders` ON |
| Render sangat lambat padahal adegan kecil | volumetrik ON, atau `Raytracing` ON tanpa perlu, atau `Motion Blur Steps` 8 | matikan volumetrik, steps 1–2 |
| EEVEE crash / GPU error | VRAM penuh (tekstur 4K banyak), driver lama | kecilkan tekstur ke 1K, tutup aplikasi lain, update driver |
| Bayangan bergerigi/berkedip | `Shadows → Rays` 1, atau objek tipis | rays 2, atau pertebal objek |
| Noise berpola di Cycles | sampel rendah, tidak ada denoise, seed tidak beranimasi | sampel 64–128 + denoise OpenImageDenoise, `Use Animated Seed` ON |

## Aset & material

| Gejala | Sebab | Solusi |
|---|---|---|
| Karakter abu-abu semua | tekstur tidak ter-pack / path absolut | `File → External Data → Pack Resources` |
| Karakter raksasa atau sebesar korek | skala impor FBX/OBJ salah | ulangi impor dengan `Scale 1`; FBX: `Apply Scalings = FBX Unit Scale` |
| Sebagian tubuh tidak bergerak | nama bone ≠ nama part (jalur Den_S/RBXMonkey) | bandingkan nama bone dengan nama part, huruf per huruf |
| Karakter miring 90° | sumbu impor salah | impor ulang dengan `Forward = Z`, `Up = Y` (setting resmi Roblox) |
| Material terlihat "basah"/plastik mengkilap | `Roughness` di bawah 0.4 | naikkan ke 0.55–0.75, `Metallic` 0 |
| Outline menutupi seluruh objek | `Solidify` dua kali, atau `Backface Culling` mati | satu `Solidify`, culling ON di material outline |
| Teks decal buram | resolusi gambar rendah | minimal 512 px untuk 1080p |

## Kamera

| Gejala | Sebab | Solusi |
|---|---|---|
| Wajah terpotong di close-up | `Clip Start` 0.1 | set 0.02–0.05 |
| Latar hilang/putih | `Clip End` terlalu kecil | 500–1000 |
| Tidak ada yang fokus | `Focus Object` kosong, `Aperture` terlalu besar | isi `Focus Object` ke empty di mata, f/2.8–5.6 |
| Gerakan kamera terlalu cepat | jarak tempuh per frame terlalu besar | target 0,02–0,05 stud/frame untuk dolly |
| Getaran kamera terasa seperti gempa | amplitudo 0.2+ stud | 0,02–0,05 stud, roll maks 0,3° |
| Semua shot terasa sama | satu kamera dipakai untuk semua shot | satu kamera per shot, ubah ukuran shot & sudut |

## Animasi

| Gejala | Sebab | Solusi |
|---|---|---|
| Kaki selip saat berjalan | kecepatan armature tidak cocok dengan panjang langkah | ukur: langkah 1 siklus = X stud; atur kecepatan armature = X per siklus |
| Gerakan terasa robotik | tidak ada anticipation, tidak ada jeda | tambah 4–8 frame anticipation, 6–12 frame jeda sebelum reaksi |
| Gerakan "melayang" | tidak ada settle/overshoot | tambah overshoot 2–3 frame lalu settle 3–6 frame |
| Karakter terasa ringan | pinggul tidak turun saat menerima beban | bounce 0,1–0,2 stud |
| Gerakan sama di dua shot | action dipakai apa adanya | duplikat action, offset timing 7–15 frame |
| Animasi hilang setelah membuka file | action tidak ter-assign/slot 4.4+ | buka `Dope Sheet → Action Editor`, pilih action di dropdown |

## Audio & ekspor

| Gejala | Sebab | Solusi |
|---|---|---|
| Audio bergeser setelah encode | fps video ≠ fps audio/materi | samakan fps di semua tahap; jangan ubah fps di VSE |
| Suara pecah | level terlalu tinggi, clipping | turunkan 3–6 dB, pakai limiter |
| Video terasa pucat setelah unggah | color management/view transform | render AgX, encode `-pix_fmt yuv420p`, tambah tag bt709 |
| Video tidak bisa diputar di HP | `yuv444p` atau codec eksotis | `-pix_fmt yuv420p -c:v libx264 -profile:v high` |
| Ukuran file raksasa | CRF terlalu rendah (mis. 8) | CRF 18–20 untuk animasi |
| Video terasa lambat/berat saat diputar | bitrate jauh di atas kebutuhan | 1080p30 → 8–12 Mbps |
| Upload ditolak soal "edit list" | MP4 dari editor tertentu | encode ulang dengan `-movflags +faststart` |

## Proses

| Gejala | Sebab | Solusi |
|---|---|---|
| Video selesai tapi membosankan | gate 0–1 dilewati | kembali ke storyboard; potong 20–30% shot |
| Render 8 jam untuk video 15 detik | sampel/volumetrik/panjang shot | animatic 480p dulu; final hanya untuk shot yang dipakai |
| Tiap shot terasa dari video berbeda | cahaya & material tidak konsisten | kunci satu set lampu, satu look color management |
| Tidak sempat menyelesaikan | cakupan terlalu besar | perkecil: 3 shot, 12 detik, satu lokasi. Selesaikan, baru perpanjang |
