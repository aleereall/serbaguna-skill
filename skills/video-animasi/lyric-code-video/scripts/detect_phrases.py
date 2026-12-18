#!/usr/bin/env python3
"""Find phrase onsets (where a sung/spoken phrase starts after a pause) in an audio/video file.

Used to sync typed lines to vocals when the user gives lyrics but no timestamps.
Energy-based, so it is a *starting point*: listen/verify against the lyrics and adjust.

  python detect_phrases.py song.mp3 [--start 12.5] [--dur 30] [--gap 0.28]
Prints phrase start/end times (seconds, relative to --start) and a JSON list.
"""
import argparse, json, subprocess, sys
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("src")
ap.add_argument("--start", type=float, default=0.0)
ap.add_argument("--dur", type=float, default=30.0)
ap.add_argument("--gap", type=float, default=0.28, help="silence (s) that separates phrases")
ap.add_argument("--min", type=float, default=0.35, help="minimum phrase length (s)")
ap.add_argument("--onsets", action="store_true", help="also print note/syllable onsets (spectral-flux peaks); works when music never goes silent")
ap.add_argument("--spacing", type=float, default=0.30, help="min seconds between onsets")
a = ap.parse_args()

sr = 16000
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a.start), "-t", str(a.dur), "-i", a.src,
                      "-vn", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
x = np.frombuffer(raw, dtype=np.float32)
if x.size == 0:
    sys.exit("could not decode audio")
# emphasise the voice band (200-3500 Hz) so bass/drums count less
X = np.fft.rfft(x.reshape(-1)[: len(x) // 512 * 512].reshape(-1, 512), axis=1)
f = np.fft.rfftfreq(512, 1 / sr)
band = (f > 200) & (f < 3500)
env = np.abs(X[:, band]).sum(axis=1)          # 32 ms hop
env = np.convolve(env, np.ones(3) / 3, mode="same")
lo, hi = np.percentile(env, 20), np.percentile(env, 90)
thr = lo + 0.28 * (hi - lo)
on = env > thr
hop = 512 / sr
phrases, i, n = [], 0, len(on)
while i < n:
    if on[i]:
        j = i
        gap = 0
        while j < n and gap * hop < a.gap:
            gap = 0 if on[j] else gap + 1
            j += 1
        end = j - gap
        if (end - i) * hop >= a.min:
            phrases.append([round(i * hop, 2), round(end * hop, 2)])
        i = j
    else:
        i += 1
if a.onsets:
    mag = np.log1p(np.abs(X[:, band]))
    flux = np.maximum(0, np.diff(mag, axis=0)).sum(axis=1)
    flux = np.convolve(flux, np.ones(3) / 3, mode="same")
    w = int(1.0 / hop)
    med = np.array([np.median(flux[max(0, i - w):i + w]) for i in range(len(flux))])
    mad = np.median(np.abs(flux - np.median(flux))) + 1e-9
    cand = [i for i in range(1, len(flux) - 1) if flux[i] > flux[i - 1] and flux[i] >= flux[i + 1] and flux[i] > med[i] + 4 * mad]
    picked = []
    for i in sorted(cand, key=lambda i: -flux[i]):
        if all(abs(i - j) * hop >= a.spacing for j in picked):
            picked.append(i)
    onsets = sorted(round((i + 1) * hop, 2) for i in picked)
    print("onsets:", onsets)
for k, (s, e) in enumerate(phrases):
    print(f"{k:2d}  {s:6.2f} -> {e:6.2f}  ({e - s:.2f}s)")
print(json.dumps(phrases))
