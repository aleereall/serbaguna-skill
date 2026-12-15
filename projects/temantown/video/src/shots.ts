import { noise, BENCH_X, type V3 } from "./anim";

/** Pose kamera satu frame, dalam stud (1 unit = 1 stud, seperti di Blender). */
export type CamPose = { pos: V3; look: V3; roll?: number };

export type Shot = {
  id: string;
  name: string;
  /** Frame global tempat shot dimulai. */
  from: number;
  frames: number;
  /** Lensa dalam mm; ditulis seperti di Blender (lihat lensToVFov). */
  lens: number;
  /** `local` = frame sejak awal shot (0 .. frames-1). */
  cam: (local: number) => CamPose;
};

const progress = (local: number, frames: number): number =>
  frames <= 1 ? 0 : local / (frames - 1);

/**
 * Shot list = templates/shot-list.md di skill roblox-blender-video.
 * Tiga lensa saja (35 / 50 / 85), dua ketinggian kamera utama, satu gerakan
 * per shot. Nama shot sama dengan nama marker yang akan dipakai di Blender.
 */
export const SHOTS: Shot[] = [
  {
    // hook: Teman melambai ke jalan kosong. 50 mm @ 16 stud: karakter 5 stud
    // mengisi ~43% tinggi frame, lengan terangkat masih di dalam bingkai.
    id: "010",
    name: "wide_lambai",
    from: 0,
    frames: 60,
    lens: 50,
    cam: () => ({ pos: [0, 4.5, 16], look: [0, 2.9, 0] }),
  },
  {
    // dolly in pelan: 1.2 stud / 45 frame = 0.027 stud/frame (skill: 0.02-0.05)
    id: "020",
    name: "medium_kosong",
    from: 60,
    frames: 45,
    lens: 50,
    cam: (l) => ({
      pos: [0, 4.2, 9.6 - 1.2 * progress(l, 45)],
      look: [0, 3.2, 0],
    }),
  },
  {
    // close-up wajah sedih, 85 mm, statis
    id: "030",
    name: "close_muka",
    from: 105,
    frames: 45,
    lens: 85,
    cam: () => ({ pos: [0, 4.4, 7], look: [0, 4.35, 0] }),
  },
  {
    // POV pemain: rendah, 35 mm, handheld (0.035 stud, roll 0.3°) + bob langkah
    id: "040",
    name: "pov_pemain",
    from: 150,
    frames: 60,
    lens: 35,
    cam: (l) => {
      const t = progress(l, 60);
      const step = 0.04 * Math.sin((2 * Math.PI * l) / 16);
      return {
        pos: [
          0.5 + 0.035 * noise(l, 1),
          2.8 + step + 0.021 * noise(l, 2),
          14 - 3 * t,
        ],
        look: [0.06 * noise(l, 3), 3.4 + 0.06 * noise(l, 4), 0],
        roll: 0.3 * noise(l, 5),
      };
    },
  },
  {
    // dua tokoh saling melambai. 35 mm @ 14 stud: lebar frame +-4.05 stud, cukup untuk dua badan
    id: "050",
    name: "dua_lambai",
    from: 210,
    frames: 60,
    lens: 35,
    cam: () => ({ pos: [0, 3.4, 14], look: [0, 3.0, 0] }),
  },
  {
    // penutup: kamera tinggi menunduk, keduanya duduk di bangku
    id: "060",
    name: "wide_akhir",
    from: 270,
    frames: 30,
    lens: 50,
    cam: () => ({ pos: [BENCH_X, 12, 21], look: [BENCH_X, 2.2, 0] }),
  },
];

export const TOTAL_FRAMES = SHOTS.reduce((sum, s) => sum + s.frames, 0);

export const shotAt = (frame: number): Shot =>
  SHOTS.find((s) => frame >= s.from && frame < s.from + s.frames) ??
  SHOTS[SHOTS.length - 1];
