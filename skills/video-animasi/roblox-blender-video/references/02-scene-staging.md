# Gate 3 — staging: komposisi, kedalaman, siluet

Staging adalah pekerjaan memutuskan apa yang ada di dalam bingkai. Bisa
dikerjakan dengan kotak-kotak abu-abu, dan memang seharusnya begitu.

## 2.1 Greybox dulu, satu hari maksimal

Sebelum satu material pun dibuat:

1. Semua tokoh jadi kotak setinggi badannya, diberi nama.
2. Set jadi balok: lantai, dinding, meja, pintu.
3. Kamera per shot dipasang, framing dikunci.
4. Render **satu frame per shot** dengan Workbench, tempel di satu lembar.

Kalau dari lembar itu ceritanya belum kebaca, material bagus tidak akan
menolong. Ini gerbang termurah yang ada.

## 2.2 Aturan framing

| Aturan | Angka untuk karakter 5 stud |
|---|---|
| Mata kamera setinggi mata tokoh | ~4,5 stud dari lantai |
| Subjek mengisi bingkai | 1/3 sampai 2/3 tinggi frame |
| Headroom (ruang di atas kepala) | 0,3–0,8 stud; jangan lebih dari 1 stud |
| Jarak kamera untuk medium shot | 8–14 stud |
| Jarak kamera untuk close-up wajah | 2–4 stud |
| Rule of thirds | subjek di garis 1/3, bukan selalu tengah |

**Untuk 9:16, aturannya berubah:**

- Subjek **di tengah horizontal**, karena UI platform memotong tepi kiri-kanan
  dengan tombol dan teks.
- Sisakan **± 220 px di atas** dan **± 420 px di bawah** (dari 1920) untuk UI
  TikTok/Shorts. Artinya subjek harus berada di pita tengah.
- Close-up lebih sering dipakai: layar vertikal memaksa subjek besar.
- Establishing shot horizontal hampir selalu jelek di 9:16 — ganti dengan
  gerakan kamera vertikal atau shot detail.

## 2.3 Kedalaman: tiga lapis

Frame yang terasa "3D" bukan yang poligonnya banyak, tapi yang punya tiga lapis:

1. **Depan** — sesuatu yang memotong tepi frame (daun, tiang, bahu tokoh lain),
   biasanya gelap atau blur.
2. **Subjek** — fokus, kontras paling tinggi.
3. **Belakang** — sederhana, lebih terang atau lebih gelap dari subjek, tanpa
   detail yang menarik mata.

Lapisan depan adalah yang paling sering dilupakan, dan yang paling besar
efeknya. Satu balok gelap di pojok frame mengubah gambar datar jadi punya ruang.

## 2.4 Kontras dan warna

- Karakter harus **berbeda nilai (terang/gelap)** dari latar, bukan hanya berbeda
  warna. Cek dengan mematikan warna: kalau siluetnya hilang, ganti latar.
- Warna latar yang "aman" untuk karakter Roblox berwarna cerah: biru gelap,
  hijau tua, atau abu-abu netral. Hindari latar dengan saturasi sama dengan
  karakter.
- Satu warna aksen per video, dipakai di 2–3 tempat (benda, pakaian, lampu).
  Ini yang membuat video terasa punya desain, bukan acak.

## 2.5 Siluet

Uji siluet: render subjek dengan material hitam penuh di latar putih, dan
kecilkan jadi 200 px.

- Pose yang bagus masih terbaca: condong badan, tangan terangkat, kepala menoleh.
- Pose yang buruk jadi gumpalan: lengan menempel badan, kaki rapat, kepala lurus.

Ini juga alasan arah kamera penting: pose bagus dari depan bisa jadi gumpalan
dari samping. Pilih sudut yang membuat aksinya terbaca, bukan sudut yang
"kelihatan keren".

## 2.6 Ketinggian kamera sebagai bahasa

| Kamera | Efek | Kapan dipakai |
|---|---|---|
| Setinggi mata | netral, penonton jadi saksi | dialog, shot umum |
| Rendah (0,5–1,5 stud), menengadah | tokoh terasa besar/berkuasa/mengancam | reveals, villain, momen heroik |
| Tinggi (7–15 stud), menunduk | tokoh terasa kecil/terpojok | saat kalah, kesepian, dilihat dari atas |
| Sangat rendah, hampir di lantai | dunia terasa besar | shot skala, kehancuran |

Satu video cukup memakai 2 ketinggian kamera. Kalau tiap shot beda ketinggian,
hasilnya terasa gelisah tanpa alasan.

## 2.7 Skala dan kredibilitas set

Kesalahan yang paling cepat terlihat mata: proporsinya salah.

- Pintu minimal **7 stud** tinggi, **3 stud** lebar, untuk karakter 5 stud.
- Meja **2 stud** tinggi, kursi dudukan **1,5 stud**.
- Anak tangga 0,5 stud naik, 0,8 stud dalam.
- Jangan membuat set besar dan kosong. Dua benda di ruangan kecil lebih meyakinkan
  daripada aula kosong.

Cara cepat memeriksa: masukkan rig karakter, berdirikan di sebelah pintu, lihat
dari viewport. Kalau pintunya terasa seperti pintu kurcaci, skala set-mu salah.

## 2.8 Checklist gate 3

- [ ] Greybox semua shot, satu frame per shot, dilihat sebagai satu lembar
- [ ] Kamera setinggi mata (atau sengaja tidak), dengan alasan
- [ ] Subjek mengisi 1/3–2/3 tinggi frame
- [ ] Headroom wajar; untuk 9:16, subjek di pita tengah
- [ ] Ada lapisan depan, subjek, lapisan belakang
- [ ] Siluet pose terbaca saat frame dikecilkan jadi 200 px
- [ ] Proporsi set masuk akal terhadap karakter 5 stud
- [ ] Maksimal 2 ketinggian kamera dipakai di seluruh video
