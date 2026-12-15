# Video Teman_Dilambai — Remotion

Video 9:16, 10 detik, 30 fps: NPC Teman melambai ke jalan kosong, lalu dilambai
balik oleh pemain. Dikerjakan dengan **Remotion + React Three Fiber** — bukan
Blender — karena di sini tidak ada GPU: Remotion merender di Chrome headless,
jadi bisa jalan di GitHub Actions tanpa komputer.

Alur gate-nya tetap mengikuti skill
[`roblox-blender-video`](../.claude/skills/roblox-blender-video/SKILL.md). Yang
berbeda hanya "renderer"-nya:

| Gate skill | Di Blender | Di sini |
|---|---|---|
| Model & rig | rig R15 dari Studio | balok primitif, sendi = group (`Character.tsx`) |
| Kamera | satu kamera per shot + marker | `shots.ts`: posisi/target/lensa per frame |
| Animasi | keyframe pose | kurva angka di `poses.ts` |
| Lighting | EEVEE | `directionalLight` + `ambientLight` (`TemanHalo.tsx`) |
| Render | PNG per shot | `remotion render` → MP4 langsung |

## Jalankan

```bash
cd video
npm install
npm run dev        # Remotion Studio: scrub timeline, ubah angka, lihat langsung
npm run still      # satu frame PNG untuk cek komposisi
npm run render     # MP4 penuh (software GL, jalan di mana saja)
```

`npm run render:gpu` memakai `--gl=angle` untuk mesin dengan GPU. Di GitHub
Actions jangan pakai itu: runner tidak punya GPU dan Remotion 4 gagal (lihat
`.github/workflows/render-video.yml` yang memakai `--gl=swangle`).

## Hasil di GitHub (tanpa komputer)

Actions → **render-video** → **Run workflow**. Setelah selesai, unduh artifact
`teman-halo-mp4` dari halaman run. Isi kolom `frame` untuk merender satu still
(mis. `30`) sebagai ganti video penuh.

## Isi

```
src/Root.tsx        komposisi 1080x1920, 30 fps, 300 frame
src/shots.ts        6 shot: nomor, frame, lensa, posisi kamera  <- mulai dari sini
src/poses.ts        pose Teman & pemain per frame (ekspresi, lambaian, kedip)
src/Character.tsx   karakter blocky 5 stud + wajah decal
src/World.tsx       jalan, empat bangunan, tiang lampu, bangku
src/TemanHalo.tsx   komposisi: canvas, cahaya, karakter, judul penutup
src/CameraRig.tsx   kamera mengikuti shot yang aktif
src/anim.ts         fps, konversi lensa mm -> FOV, kurva keyframe, noise
```

## Angka yang dipakai (dan alasannya)

Semua dari skill `roblox-blender-video`:

| Hal | Nilai | Sumber |
|---|---|---|
| Aspect & fps | 1080×1920, 30 | gate 0 |
| Durasi | 300 frame = 10 detik | shot list (brief menulis 15 detik; animatic memotongnya) |
| Lensa | 50 / 85 / 35 mm, maksimal tiga | `03-camera-language.md` §3.1 |
| Ketinggian kamera | 3 ketinggian, 2 dominan | §2.6 |
| Dolly | 0.027 stud/frame | §3.3 (0.02–0.05) |
| Handheld | 0.035 stud, roll 0.3°, skala noise 28 frame | §3.5 |
| Clip start | 0.05 stud | §3.1 |
| Material | metallic 0, roughness 0.65 | `05-lighting-and-render.md` §5.4 |
| Outline | 0.05 stud, inverted hull | §5.4 |
| Safe area 9:16 | 300 px atas (judul di 300) | `07-sound-and-edit.md` §7.6 |
| Karakter | 5 stud (kaki 1.9 + badan 1.9 + kepala 1.2) | `01-rigs-and-assets.md` §1.4 |

## Belum ada / batasan

- **Audio belum ada.** Tidak ada musik atau SFX di repo ini (lisensinya harus
  jelas — skill `07-sound-and-edit.md` §7.5). Kalau ada `public/music.mp3`,
  tambahkan satu baris `<Audio src={staticFile('music.mp3')} volume={0.3} />`
  di `TemanHalo.tsx`.
- **Belum pernah dijalankan** di sini: tidak ada Node maupun browser. Workflow
  `render-video` yang jadi pemeriksaan pertamanya (typecheck + render).
- Karakter ini primitif, bukan avatar Roblox asli. Untuk hasil seperti game,
  ekspor rig dari Studio lalu muat sebagai GLB lewat `@react-three/drei`
  (`useGLTF`) — tapi itu butuh aset biner yang tidak masuk git.
