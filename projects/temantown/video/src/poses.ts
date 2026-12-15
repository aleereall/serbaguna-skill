import { BENCH_X, track, wave } from "./anim";

export type Face = "neutral" | "happy" | "sad" | "surprised";

/** Semua sudut dalam derajat; jarak dalam stud. Character.tsx yang mengubahnya ke radian. */
export type Pose = {
  visible: boolean;
  x: number;
  z: number;
  rotY: number;
  sit: boolean;
  face: Face;
  blink: boolean;
  /** Menoleh kiri-kanan (+ = ke arah +x dunia kalau badan menghadap kamera). */
  headYaw: number;
  /** + = menunduk. */
  headPitch: number;
  /** Badan condong ke depan (+). */
  lean: number;
  /** Lengan di sisi +x: sudut ke luar dari posisi menggantung (150 = terangkat). */
  raiseR: number;
  /** Lengan di sisi -x, sama. */
  raiseL: number;
  /** Skala Y torso: napas. */
  breath: number;
};

const TEMAN_BLINKS = new Set([40, 41, 126, 127, 255, 256, 288, 289]);
const PEMAIN_BLINKS = new Set([232, 233, 281, 282]);

const temanFace = (f: number): Face =>
  f < 66
    ? "happy"
    : f < 78
      ? "neutral"
      : f < 170
        ? "sad"
        : f < 224
          ? "surprised"
          : f < 230
            ? "neutral"
            : "happy";

/**
 * Teman, per frame global. Alur emosinya (dari brief): melambai penuh harap
 * -> tangan turun, murung -> kaget melihat pemain -> ragu 8 frame -> melambai balik.
 * Kepala bergerak lebih dulu dari badan (overlap), ada anticipation sebelum lengan naik.
 */
export const temanPose = (f: number): Pose => {
  const twoShot = f >= 210 && f < 270;
  const bench = f >= 270;

  // sudut lengan tanpa gelombang + amplitudo lambaian
  const raise = track(f, [
    [0, 150],
    [60, 150],
    [80, 4],
    [226, 4],
    [240, 165],
    [269, 165],
    [270, 3],
    [299, 3],
  ]);
  const amp = track(f, [
    [0, 22],
    [60, 22],
    [70, 0],
    [236, 0],
    [244, 18],
    [269, 18],
    [270, 0],
    [299, 0],
  ]);

  return {
    visible: true,
    x: bench ? BENCH_X - 2 : twoShot ? -2 : 0,
    z: 0,
    rotY: twoShot ? 28 : 0,
    sit: bench,
    face: temanFace(f),
    blink: TEMAN_BLINKS.has(f),
    headYaw: track(f, [
      [0, 28],
      [60, 28],
      [80, -18],
      [166, -18],
      [176, 0],
      [270, 0],
      [299, 14],
    ]),
    headPitch: track(f, [
      [0, -3],
      [66, -3],
      [92, 14],
      [166, 14],
      [176, -4],
      [270, -4],
      [299, 0],
    ]),
    lean: track(f, [
      [0, 0],
      [60, 0],
      [85, 5],
      [166, 5],
      [176, -1],
      [299, 0],
    ]),
    raiseR: raise + amp * wave(f),
    raiseL: 3 + 1.5 * wave(f, 120),
    breath: 0.012 * wave(f, 120),
  };
};

/** Pemain: baru ada dari shot 050; di shot 040 ia adalah kamera. */
export const pemainPose = (f: number): Pose => {
  const bench = f >= 270;

  const raise = track(f, [
    [0, 3],
    [213, 3],
    [226, 165],
    [269, 165],
    [270, 3],
    [299, 3],
  ]);
  const amp = track(f, [
    [0, 0],
    [222, 0],
    [230, 18],
    [269, 18],
    [270, 0],
    [299, 0],
  ]);

  return {
    visible: f >= 210,
    x: bench ? BENCH_X + 2 : 2,
    z: 0,
    rotY: bench ? 0 : -28,
    sit: bench,
    face: "happy",
    blink: PEMAIN_BLINKS.has(f),
    headYaw: bench ? -14 : 0,
    headPitch: 0,
    lean: 0,
    raiseR: 3,
    // fase dibalik setengah periode supaya dua tangan tidak bertemu bersamaan
    raiseL: raise + amp * wave(f + 8),
    breath: 0.012 * wave(f + 30, 120),
  };
};
