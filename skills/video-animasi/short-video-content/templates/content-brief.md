# Brief konten video pendek

Isi sebelum produksi. Brief yang ditulis setelah render terdengar seperti
pembenaran.

## Formulir kosong

```
Judul kerja      :
Platform utama   :            Rasio :        Durasi target : ___ detik
Audiens          :
Janji (1 kalimat): Penonton akan melihat ___
Perubahan        : dari ___ menjadi ___
Hook (3 kandidat):
  1.
  2.
  3.
Hook terpilih    :            Alasan :
Jalur produksi   : A video AI / B Blender / C Remotion / D capture / E campuran
Alasan jalur     :
Audio            : suara / musik / SFX     Sumber & lisensi :
Caption          : ya / tidak              Bahasa :
Hipotesis        : Kalau ___, maka ___ (di metrik ___)
```

### Shot list

| No | Durasi (dtk) | Ukuran | Aksi (satu baris) | Teks di layar | Audio |
|---|---|---|---|---|---|
| 010 | | | | | |
| 020 | | | | | |
| 030 | | | | | |

Total durasi shot list harus dalam ±10% dari target.

### Checklist sebelum produksi

- [ ] Janji satu kalimat
- [ ] Frame pertama menampilkan subjek/aksi
- [ ] Tidak ada shot yang tidak mengubah apa pun
- [ ] Terbaca tanpa suara
- [ ] Sumber audio dan aset aman

---

## Contoh terisi: Teman_Dilambai

```
Judul kerja      : Teman akhirnya dilambai balik
Platform utama   : YouTube Shorts   Rasio : 9:16   Durasi target : 15 detik
Audiens          : penonton Roblox yang suka cerita pendek lucu
Janji            : Penonton akan melihat NPC kecil yang sendirian akhirnya
                   dilambai balik oleh pemain.
Perubahan        : dari sendirian menjadi disapa
Hook (3 kandidat):
  1. Close-up Teman melambai ke arah kamera, tidak ada yang membalas
  2. Teman berjalan sendirian di kota yang ramai
  3. Teks "Dia sudah melambai 100 kali" di atas Teman yang melambai
Hook terpilih    : 1   Alasan : wajah + gerak di frame pertama, kontras muncul di shot 2
Jalur produksi   : C Remotion (folder video/), uji dulu sebelum Blender
Alasan jalur     : tanpa GPU, timing ada di shots.ts, iterasi cepat
Audio            : musik ringan + SFX lambaian   Sumber : buatan sendiri / library berlisensi jelas
Caption          : ya, Indonesia
Hipotesis        : Kalau hook diganti dari establishing shot ke close-up lambaian,
                   penurunan di detik 1–2 berkurang.
```

| No | Durasi | Ukuran | Aksi | Teks | Audio |
|---|---|---|---|---|---|
| 010 | 2,0 | close-up | Teman melambai, tak ada balasan | "Halo?" | SFX lambai |
| 020 | 3,0 | medium | Teman sendirian, orang lewat tanpa menoleh | | musik masuk |
| 030 | 3,0 | medium | Pemain mendekat | | |
| 040 | 3,0 | over-shoulder | Pemain melambai balik | | naik |
| 050 | 4,0 | close-up | Teman terkejut, lalu tersenyum | "Akhirnya." | SFX kecil |

Total 15,0 detik. (Contoh ini rancangan, bukan hasil produksi yang sudah
ditonton atau diukur.)
