# Aset animasi & rig

Folder ini tempat menyimpan file mentah sebelum masuk Studio. Isinya **tidak**
di-commit ke git (lihat `.gitignore`) karena file biner besar.

```
assets/
├── rigs/         rig R15 hasil export dari Studio, dalam .blend
├── animations/   file kerja animasi per-NPC
├── exports/      hasil export .rbxanim — ini yang diimport ke Studio
└── references/   video/gambar acuan gerakan
```

## Alur file

| Tahap | File | Masuk ke |
|---|---|---|
| Rig dari Studio | `rigs/teman_r15.blend` | Blender |
| Animasi dikerjakan | `animations/teman_idle.blend` | Blender |
| Export plugin | `exports/teman_idle_01.rbxanim` | Studio (plugin Import) |
| Publish | asset ID | `Config.Animations` di `src/ReplicatedStorage/TemanTown/Config.luau` |

## Konvensi penamaan

`{npc}_{animasi}_{nomor}.rbxanim` — contoh: `teman_walk_01.rbxanim`.

Nomor versi itu penting. Kalau kamu bikin walk versi dua, namai `teman_walk_02`
dan jangan timpa yang lama; asset ID lama tetap dipakai game yang sudah live.
