import { Easing, interpolate } from "remotion";

export type V3 = [number, number, number];

/** Satu fps untuk seluruh video (skill: aturan 1). */
export const FPS = 30;

/** Bangku di sisi kanan jalan; shot 060 menghadap ke sini. */
export const BENCH_X = 7;
/** Tinggi permukaan duduk bangku, dalam stud. */
export const SEAT_TOP = 1.2;

export const deg = (d: number): number => (d * Math.PI) / 180;

/**
 * Lensa Blender (mm) -> FOV vertikal (derajat) untuk frame potret 9:16.
 * Blender memakai sensor 36 mm pada sisi terpanjang (Sensor Fit = Auto), jadi
 * di 9:16 sisi vertikal-lah yang 36 mm. 50 mm -> 39.6°, 85 mm -> 23.9°,
 * 35 mm -> 54.4°. Angka lensa di shots.ts bisa dibaca sama seperti di Blender.
 */
export const lensToVFov = (mm: number): number =>
  (2 * Math.atan(18 / mm) * 180) / Math.PI;

export type Key = readonly [number, number];

/**
 * Kurva keyframe: [[frame, nilai], ...]. Frame harus naik ketat. Di luar
 * rentang nilai ditahan (clamp); antar key ease in-out. Dua key dengan nilai
 * sama membuat jeda (plateau), seperti hold di Graph Editor.
 */
export const track = (frame: number, keys: readonly Key[]): number =>
  interpolate(
    frame,
    keys.map((k) => k[0]),
    keys.map((k) => k[1]),
    {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
      easing: Easing.inOut(Easing.cubic),
    },
  );

/** Gelombang sinus berperiode `period` frame; nilai -1..1. */
export const wave = (frame: number, period = 16): number =>
  Math.sin((2 * Math.PI * frame) / period);

/**
 * Noise halus deterministik untuk getaran kamera handheld: frame yang sama
 * selalu menghasilkan nilai yang sama, jadi render ulang identik. Puncak
 * utama tiap 28 frame (skill 03 §3.5: skala noise 15-40 frame).
 */
export const noise = (frame: number, seed: number): number => {
  const t = (2 * Math.PI * frame) / 28;
  return (
    0.6 * Math.sin(t + seed) +
    0.3 * Math.sin(t * 2.3 + seed * 1.7) +
    0.1 * Math.sin(t * 4.1 + seed * 0.6)
  );
};
