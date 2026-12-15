---
name: short-video-content
description: >
  Skill membuat konten video pendek yang ditonton orang, dari ide sampai
  evaluasi: riset ide & audiens, hook 2 detik pertama, struktur dan naskah,
  memilih jalur produksi (video AI, Blender, Remotion, screen capture),
  edit + audio + caption, spesifikasi dan metrik YouTube Shorts/TikTok/Reels,
  sampai loop iterasi berbasis retensi. Pakai skill ini kalau tugasnya
  membuat konten video, Shorts, Reels, TikTok, video animasi AI, thread
  "cara bikin video", atau mau meriset apa yang sedang ramai di X soal skill
  konten. Untuk detail teknis Blender/Roblox pakai `roblox-blender-video`.
  Use for any short-form video content workflow, platform-agnostic.
---

# Konten video pendek — skill produksi lintas platform

Skill ini mengurus **keputusan konten** (apa yang dibuat, kenapa orang menonton,
bagaimana diukur). Skill `roblox-blender-video` mengurus **teknik render**
(kamera, cahaya, EEVEE). Pakai keduanya berurutan: skill ini dulu untuk
menentukan videonya, lalu skill teknis untuk membuatnya.

## Baca ini dulu: status riset

Permintaan awal skill ini adalah meriset post X yang ramai soal skill video
animasi dan skill membuat konten. **Riset itu tidak bisa dikerjakan penuh.**
X mewajibkan login untuk pencarian, dan mirror (Nitter, XCancel) sudah ditutup
per akhir 2026. Tidak ada satu pun post X yang dibaca, jadi **tidak ada klaim
"post viral X" di skill ini**.

Yang dipakai sebagai gantinya:

| Lapisan | Sumber | Status |
|---|---|---|
| Spesifikasi & aturan platform | halaman bantuan resmi YouTube (dibaca Des 2026) | **terverifikasi** |
| Metrik & cara membaca retensi | halaman bantuan resmi YouTube Analytics | **terverifikasi** |
| Praktik hook, struktur, ritme | pengetahuan umum produksi video pendek + isi skill video yang sudah ada | **praktik umum, belum diuji di sini** |
| Alur video AI | pengetahuan umum, tanpa angka khusus per tool | **inferensi** |
| Apa yang sedang ramai di X | tidak diakses | **kosong, lihat `references/00-riset-status.md`** |

Instagram dan TikTok: halaman resmi yang dicoba tidak memuat isi (kosong atau
404), jadi tidak ada angka dari keduanya yang berstatus terverifikasi.

Cara mengisi bagian kosong: pengguna yang login membuka X, menjalankan
pencarian di `references/00-riset-status.md`, lalu menempelkan teks atau
screenshot post ke chat atau ke `templates/x-post-log.md`. Setelah itu skill
ini diperbarui dari data nyata, bukan dari tebakan.

## Cara pakai

1. Tentukan gate. Jangan lompat; konten gagal karena gate 0–2, bukan karena
   tool.
2. Buka **satu** file `references/` yang sesuai gate.
3. Isi template gate itu sebelum membuat apa pun.
4. Jangan bilang "siap unggah" sebelum gate 5 lulus.

| Gate | Pertanyaan | Referensi | Template |
|---|---|---|---|
| 0. Ide & audiens | Untuk siapa, di platform mana, janji apa? | `01-hook-dan-struktur.md` | `content-brief.md` |
| 1. Hook | 2 detik pertama membuat orang berhenti scroll? | `01-hook-dan-struktur.md` | `content-brief.md` |
| 2. Struktur | Ada perubahan dari awal ke akhir? Tiap shot ada alasan? | `01-hook-dan-struktur.md` | `content-brief.md` |
| 3. Produksi | Jalur mana yang cocok dengan alat dan waktu yang ada? | `02-jalur-produksi.md` | — |
| 4. Edit, audio, caption | Terbaca tanpa suara? Audio bersih? | `02-jalur-produksi.md` | — |
| 5. Unggah | Spesifikasi, judul, hak pakai beres? | `03-spesifikasi-dan-metrik.md` | — |
| 6. Ukur & ulangi | Di detik berapa penonton pergi, apa yang diubah? | `04-loop-iterasi.md` | `experiment-log.md` |

## Aturan yang tidak bisa ditawar

1. **Satu video, satu janji.** Satu kalimat: "penonton akan melihat ___".
   Kalau butuh dua kalimat, pecah jadi dua video.
2. **Hook ditentukan sebelum produksi, bukan sesudah.** Frame pertama harus
   menampilkan subjek atau aksi, bukan logo atau pemandangan kosong.
3. **Render atau rekam dalam rasio tujuan.** Vertikal 9:16 untuk Shorts, Reels,
   TikTok. Jangan crop dari 16:9. YouTube juga menyarankan tidak menambah
   padding atau kotak hitam sendiri.
4. **Terbaca tanpa suara.** Caption atau teks di layar wajib ada; asumsikan
   sebagian penonton mematikan suara.
5. **Buang shot yang tidak mengubah apa pun.** Ini penyebab terbesar video
   terasa lambat.
6. **Ukur sebelum menyimpulkan.** Satu video bagus atau jelek tidak membuktikan
   apa-apa. Bandingkan beberapa video dengan satu variabel yang berbeda.
7. **Jangan klaim angka platform dari ingatan.** Durasi maksimum, syarat
   monetisasi, dan cara hitung tayangan berubah. Cek halaman resmi, tulis
   tanggal cek.
8. **Jangan pakai aset yang tidak boleh dipakai.** Musik populer, avatar atau
   karya orang lain tanpa izin bisa kena klaim Content ID atau takedown.

## Alur kerja

```
riset ide + audiens ──► brief (1 halaman) ──► hook + shot list
        │                                          │
        └── (opsional) log post X ◄── kosong       ▼
                                          pilih jalur produksi
                                                   │
                       ┌───────────┬───────────────┼──────────────┐
                       ▼           ▼               ▼              ▼
                  video AI    Blender (skill    Remotion       screen
                              roblox-blender-   (folder        capture
                              video)            video/)
                       └───────────┴───────┬───────┴──────────────┘
                                           ▼
                              edit + audio + caption
                                           ▼
                          tonton di HP, sekali, tanpa berhenti
                                           ▼
                                 unggah ► ukur retensi ► catat ► ulangi
```

## Struktur paket

```
.claude/skills/short-video-content/
├── SKILL.md
├── references/
│   ├── 00-riset-status.md          apa yang terverifikasi; cara meriset X; batasnya
│   ├── 01-hook-dan-struktur.md     hook, struktur per durasi, shot, naskah, caption
│   ├── 02-jalur-produksi.md        video AI, Blender, Remotion, screen capture; edit & audio
│   ├── 03-spesifikasi-dan-metrik.md  aturan & metrik YouTube (terverifikasi), encode
│   └── 04-loop-iterasi.md          cara membaca retensi dan menguji satu variabel
└── templates/
    ├── content-brief.md            formulir ide + hook + shot list (ada contoh)
    ├── experiment-log.md           satu baris per video: variabel, hasil, keputusan
    └── x-post-log.md               tabel untuk mencatat post X yang ditemukan pengguna
```

## Hubungan dengan project ini (TemanTown)

- Teknik render Roblox: `.claude/skills/roblox-blender-video/`.
- Animasi untuk dipanggil game, bukan video: `.claude/skills/roblox-blender-animation/`.
- Jalur tanpa GPU: folder `video/` (Remotion, video Teman_Dilambai 9:16).
- Skill ini tidak menggantikan ketiganya. Ia menentukan *apa yang layak dibuat*
  dan *bagaimana mengukurnya*.

## Batas kejujuran skill ini

- Tidak ada post X yang dibaca. Semua yang menyangkut "yang sedang viral di X"
  masih kosong.
- Angka hook, durasi shot, dan ritme di `01-hook-dan-struktur.md` adalah titik
  awal yang wajar, bukan hasil uji. Uji dengan `experiment-log.md`.
- Alur video AI bersifat umum. Nama model, batas durasi klip, dan harga
  berubah cepat; cek halaman tool-nya sebelum merencanakan.
- Halaman bantuan YouTube dibaca versi terjemahan Indonesia, dan halamannya
  sendiri menyebut terjemahan AI bisa mengandung kesalahan. Angka kunci
  (batas 3 menit, ambang YPP) sebaiknya dicek ulang di versi Inggris sebelum
  dijadikan keputusan bisnis.

## Sumber

Dibaca langsung, Desember 2026:

- Mulai membuat YouTube Short — https://support.google.com/youtube/answer/10059070
- Mengupload video Shorts (komputer) — https://support.google.com/youtube/answer/12779649
- Tips mengupload Shorts — https://support.google.com/youtube/answer/12921536
- Momen penting untuk retensi audiens — https://support.google.com/youtube/answer/9314415
- Persyaratan Program Partner YouTube — https://support.google.com/youtube/answer/72851
- Resolusi & rasio aspek — https://support.google.com/youtube/answer/6375112
- Setelan encoding upload — https://support.google.com/youtube/answer/1722171

Dicoba tetapi tidak memuat isi:

- Instagram Creators, Best Practices — https://creators.instagram.com/best-practices (hanya navigasi)
- TikTok Business, creative best practices (artikel tidak ditemukan)
- X search, Nitter, XCancel (login wajib / layanan ditutup)
