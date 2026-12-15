# TemanTown

![Roblox Luau](https://img.shields.io/badge/Roblox-Luau-00A2FF?style=flat-square&logo=roblox&logoColor=white)
![Blender](https://img.shields.io/badge/Blender-3.x-F5792A?style=flat-square&logo=blender&logoColor=white)
![Rojo](https://img.shields.io/badge/Sync-Rojo-E13835?style=flat-square)
![Remotion](https://img.shields.io/badge/Video-Remotion-0B84F3?style=flat-square)
![License: MIT](https://img.shields.io/badge/license-MIT-green?style=flat-square)

NPC "Teman" untuk game town Roblox: idle, jalan mengelilingi waypoint, dan melambai kalau pemain mendekat. Animasi karakternya dibuat di Blender 3.x, masuk Studio lewat plugin `.rbxanim`, lalu dipanggil dari script di sini.

Project ini berisi **kode + resep angkanya**. File `.blend` dan `.rbxanim` tidak ikut (biner, masuk `.gitignore`) — taruh sendiri di `assets/`.

## Mulai cepat (10 menit, tanpa animasi sendiri)

NPC-nya langsung hidup pakai animasi katalog Roblox, jadi kamu bisa lihat hasilnya dulu sebelum masuk Blender.

1. Buka project di Roblox Studio.
2. **View → Command Bar**, tempel isi [`tools/studio-setup.luau`](tools/studio-setup.luau), Enter. Ini membuat folder `TemanNPCs` dan `TemanWaypoints` + 6 titik melingkar.
3. Tab **Avatar** (atau Home) → **Character** → pilih **R15** → klik style. Muncul model `Rig`.
4. Rename jadi `Teman`, pindahkan ke folder `TemanNPCs`.
5. Masukkan [`standalone/TemanNPC.server.luau`](standalone/TemanNPC.server.luau) sebagai **Script** di `ServerScriptService`.
6. **Play**. Teman harusnya idle, jalan dari waypoint ke waypoint, dan melambai kalau kamu dekati dalam 12 stud.

Kalau langkah 6 gagal, lihat [docs/03-setup-dan-troubleshooting.md](docs/03-setup-dan-troubleshooting.md).

## Struktur

```
default.project.json      konfigurasi Rojo
src/
  ReplicatedStorage/TemanTown/Config.luau        semua angka & asset ID
  ServerScriptService/TemanTownServer.server.luau  titik masuk, cari NPC
  ServerScriptService/TemanTown/NpcController.luau satu NPC: idle/jalan/lambai
  ServerScriptService/TemanTown/Patrol.luau        urutan waypoint (gampang diganti)
standalone/TemanNPC.server.luau   versi satu file, tanpa Rojo
tools/studio-setup.luau           setup folder & waypoint dari Command Bar
assets/                            rig, animasi, .rbxanim, daftar asset ID
docs/                              riset skill, resep keyframe, troubleshooting
video/                             project Remotion: video Teman_Dilambai 9:16 (tanpa Blender/GPU)
```

Skill terkait sudah disatukan di folder utama repo:
- [`skills/video-animasi/roblox-blender-animation/`](../../skills/video-animasi/roblox-blender-animation/) — story → model → rig → anim → export → runtime
- [`skills/video-animasi/roblox-blender-video/`](../../skills/video-animasi/roblox-blender-video/) — konsep → shot → render → MP4 → upload
- [`skills/video-animasi/short-video-content/`](../../skills/video-animasi/short-video-content/) — ide → hook → produksi → unggah → ukur retensi
- [`.github/workflows/`](../../.github/workflows/) — CI smoke test Blender & render video Remotion

Beda `src/` dan `standalone/`: isinya logika yang sama. `standalone/` untuk yang cuma mau tempel satu script di Studio; `src/` untuk kerja beneran — konfigurasi terpisah, logika kebagi per modul, dan bisa dipakai Rojo.

## Pakai Rojo (kalau kerja di komputer)

```bash
rojo serve
```

Lalu di Studio: plugin Rojo → **Connect**. Perubahan file langsung masuk tanpa copy-paste.

Kalau belum ada Rojo: [rojo.space](https://rojo.space).

## Bikin animasinya

Tiga dokumen:

- [`skills/video-animasi/roblox-blender-animation/SKILL.md`](../../skills/video-animasi/roblox-blender-animation/SKILL.md) — **skill produksi end to end**: cerita → modeling → rig → animasi → export → runtime, dengan 8 gate, 3 script pemeriksa Blender, dan template. Mulai dari sini.
- [docs/01-riset-skill-blender-untuk-roblox.md](docs/01-riset-skill-blender-untuk-roblox.md) — riset mentah: peta skill dari nol sampai kerja, setting Blender↔Studio, 20 jebakan umum.
- [docs/02-resep-animasi-teman.md](docs/02-resep-animasi-teman.md) — angka per frame untuk Idle, Walk, dan Wave.

Setelah ketiga animasi di-publish, isi `Config.Animations` (atau bagian atas `standalone/`) dengan asset ID-nya. Catat di [`assets/asset-ids.md`](assets/asset-ids.md).

Skill produksi lengkapnya ada di [`skills/video-animasi/`](../../skills/video-animasi/) bersama koleksi **Serbaguna Skill**.

## Bikin video animasinya (render ke MP4)

Kalau yang dimau bukan animasi yang dipanggil game, tapi **video** — cinematic, Shorts, atau film pendek animasi — pakai skill yang satu lagi:

- [`skills/video-animasi/roblox-blender-video/SKILL.md`](../../skills/video-animasi/roblox-blender-video/SKILL.md) — 8 gate: konsep & hook → storyboard → aset + tekstur → staging → kamera → animasi & lip sync → lighting & render EEVEE/Cycles → render per shot → rakit & upload. Ada 3 script pemeriksa/produksi Blender dan 3 template (brief, shot list, render sheet).

Beda mendasarnya: di skill animasi, root motion dilarang dan constraint harus di-bake karena datanya masuk Studio. Di skill video, semuanya boleh — yang keluar cuma piksel.

Satu catatan praktis: EEVEE butuh GPU, jadi render tidak bisa dikerjakan di HP. Jalur yang tersedia: komputer sendiri, cloud desktop, render farm (SheepIt gratis), atau jalur tanpa Blender sama sekali — animasi di Studio dengan Moon Animator lalu rekam layar.

Versi yang benar-benar tanpa GPU sudah ada di folder [`video/`](video/): project **Remotion** untuk video Teman_Dilambai (9:16, 10 detik, 30 fps). Isinya balok primitif, bukan .blend; angka lensa, timing, dan paletnya diambil dari skill yang sama, dan render-nya jalan di Chrome headless. Untuk hasil bergaya game (avatar Roblox asli), pakai skill Blender-nya.

## Konten video pendek (keputusan konten, bukan teknik render)

- [`skills/video-animasi/short-video-content/SKILL.md`](../../skills/video-animasi/short-video-content/SKILL.md) — 7 gate: ide & audiens → hook → struktur → jalur produksi (video AI, Blender, Remotion, screen capture) → edit & audio → spesifikasi & unggah → ukur dan ulangi. Spesifikasi YouTube di dalamnya diverifikasi dari halaman bantuan resmi.

Catatan jujur: riset post X yang ramai **tidak bisa dikerjakan** karena pencarian X wajib login dan mirror-nya (Nitter, XCancel) sudah ditutup. Tidak ada post X yang dikutip di skill ini. Cara mengisinya ada di [`references/00-riset-status.md`](../../skills/video-animasi/short-video-content/references/00-riset-status.md) dan [`templates/x-post-log.md`](../../skills/video-animasi/short-video-content/templates/x-post-log.md).

## Kalau mau dikembangkan

`Patrol.luau` sengaja dipisah dengan antarmuka cuma `nextPosition()` dan `isEmpty()`. Mau NPC-nya mengikuti pemain, jualan, atau duduk di bangku? Buat modul baru dengan dua method itu, tidak perlu menyentuh `NpcController`.

## Lisensi

Dirilis di bawah lisensi [MIT](../../LICENSE).

[← Kembali ke daftar project](../README.md) · [Halaman utama Serbaguna Skill](../../README.md)
