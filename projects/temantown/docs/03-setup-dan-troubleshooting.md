# Setup di Studio & troubleshooting

> Ini troubleshooting **script & pemasangan**. Untuk masalah animasi di Blender
> (rig, export, loop, priority), pakai
> [../.claude/skills/roblox-blender-animation/references/08-troubleshooting.md](../.claude/skills/roblox-blender-animation/references/08-troubleshooting.md).

## Susunan akhir di Studio

```
Workspace
├── TemanNPCs              (Folder)
│   └── Teman              (Model R15)
│       ├── Humanoid       ← WalkSpeed diatur script (8)
│       ├── HumanoidRootPart
│       └── (15 part tubuh)
└── TemanWaypoints         (Folder, opsional)
    ├── 1  (Part, Anchored, Transparency 1, CanCollide off)
    ├── 2
    └── ...

ServerScriptService
└── TemanTownServer        (Script)   ← atau standalone/TemanNPC
```

NPC dibaca dari folder, bukan dari nama modelnya. Jadi kamu bisa punya `Teman`, `Teman2`, `PakRT` di folder yang sama — semuanya jalan dengan script yang sama.

## Dua cara memasang

### A. Rojo (kalau kerja di komputer)

1. Install Rojo: https://rojo.space
2. Di folder project: `rojo serve`
3. Studio → plugin Rojo → **Connect**

`src/` langsung muncul di tree Explorer. Ubah file, Studio ikut.

### B. Tanpa Rojo (tempel manual)

1. Studio → **ServerScriptService** → klik kanan → Insert Object → **Script**.
2. Hapus isinya, tempel seluruh isi `standalone/TemanNPC.server.luau`.
3. Isi `ANIMATIONS` di bagian atas dengan asset ID-mu (boleh dikosongkan dulu — ada fallback).
4. Buat Folder `TemanNPCs` di Workspace, masukkan rig R15 ke dalamnya.

Versi standalone bisa juga ditempel **di dalam model NPC** — kalau begitu, script hanya mengurus NPC itu dan tidak perlu folder.

## Rig R15 dalam 30 detik

Tab **Avatar** (atau Home) → **Character** → pilih **R15** → klik salah satu style. Model `Rig` muncul. Rename jadi `Teman`, pindahkan ke `TemanNPCs`.

Jangan pakai R6 kalau mau animasi buatanmu — sendinya terlalu sedikit dan nama part-nya pakai spasi.

## Troubleshooting

| Gejala | Sebab | Solusi |
|---|---|---|
| NPC diam total, tidak ada animasi | Script belum jalan / tidak ada di ServerScriptService | Cek Output (View → Output), harus ada `[TemanTown] ... berjalan.` |
| `Folder 'TemanNPCs' tidak ditemukan` | Folder belum dibuat, atau namanya beda | Nama harus persis, case-sensitive |
| `dilewati: tidak punya Humanoid` | Model bukan character rig | Pakai hasil Rig Generator, bukan part biasa |
| NPC idle tapi tidak jalan | `TemanWaypoints` kosong/tidak ada | Ini perilaku yang benar; tambahkan waypoint |
| Jalan tapi tersangkut | Pathfinding tidak bisa menghitung jalur | Pastikan ada lantai di antara waypoint, tidak ada dinding menutup |
| Animasi tidak muncul, cuma T-pose | Asset ID kosong / salah, atau priority salah | Cek `Config.Animations`; walk harus `Movement`, wave `Action` |
| Animasi jalan tapi kakinya selip | Animasi walk punya root motion | Hapus keyframe translasi `HumanoidRootPart` |
| Lambaian kepotong | `WaveSeconds` lebih pendek dari durasi asli | Samakan dengan durasi animasi (60 frame = 2 detik → 2.4 aman) |
| NPC melambai terus-terusan | Cooldown terlalu pendek | Naikkan `Config.GreetCooldown` |
| NPC menghadap arah aneh setelah melambai | `AutoRotate` Humanoid | Biarkan `true`; kalau masih aneh, set `humanoid.AutoRotate = true` setelah greet |
| FPS drop dengan banyak NPC | Terlalu banyak NPC jalan bersamaan | Kurangi jumlah, atau tambah jeda acak di `IdleSeconds` |
| Error `MoveToFinished:Wait() timeout` | Waypoint tidak terjangkau | Normalkan: script sudah `break` setelah 6 detik, tapi cek posisi waypoint |

## Cara mengetes tanpa animasi sendiri

Biarkan `Config.Animations` kosong. Script otomatis pakai `FallbackAnimations` — animasi katalog Roblox (Ninja idle/walk/jump). Kalau dengan itu NPC sudah jalan normal, berarti script, rig, dan waypoint-mu benar; sisa masalahnya cuma di animasimu.

Begitu animasimu selesai dan di-publish, isi `Config.Animations` dan fallback tidak dipakai lagi.

## Menambah NPC kedua

Duplikat model `Teman` di dalam `TemanNPCs`, rename jadi `Teman2`. Selesai — script mendeteksi `ChildAdded` dan menjalankannya. Keduanya akan berbagi daftar waypoint yang sama; kalau mau jalur berbeda, buat `Patrol` sendiri (lihat catatan di README).
