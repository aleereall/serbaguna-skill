#!/usr/bin/env python
"""Level-locked mix:  python mix.py voice.mp3 music.wav sfx.wav [--out mix_raw.wav]

Rules (from SKILL.md):
- the voice is untouched (no EQ, no compression, no re-timing);
- the music bed sits at exactly 50 % of the voice's gated RMS (-6.0 dB);
- SFX sit at 50 % of the voice's gated RMS or less, with their peaks capped at 0.7x the voice peak;
- no ducking. If the sum would clip, the whole mix gets ONE linear gain (ratios are kept).
  finish.py later applies one linear loudness gain + a peak limiter.
Needs: numpy, ffmpeg on PATH.
"""
import subprocess, sys, wave
import numpy as np

SR = 48000


def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def gated_rms(x, block=0.4, rel_gate_db=-20.0, abs_gate_db=-60.0):
    """RMS over 400 ms blocks, ignoring silent blocks (absolute gate) and blocks far below the mean (relative gate)."""
    n = int(block * SR)
    if len(x) < n:
        return float(np.sqrt(np.mean(x ** 2) + 1e-20))
    m = len(x) // n
    b = np.sqrt(np.mean(x[: m * n].reshape(m, n) ** 2, axis=1) + 1e-20)
    b = b[20 * np.log10(b) > abs_gate_db]
    if len(b) == 0:
        return 1e-10
    ref = np.sqrt(np.mean(b ** 2))
    b = b[20 * np.log10(b / ref) > rel_gate_db]
    return float(np.sqrt(np.mean(b ** 2))) if len(b) else float(ref)


def db(x):
    return 20 * np.log10(max(x, 1e-12))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    out = "mix_raw.wav"
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
        args = [a for a in args if a != out]
    if len(args) < 3:
        sys.exit(__doc__)
    voice, music, sfx = (load(p) for p in args[:3])
    n = len(voice)
    pad = lambda x: np.pad(x, (0, max(0, n - len(x))))[:n]
    music, sfx = pad(music), pad(sfx)

    v_rms, v_peak = gated_rms(voice), float(np.max(np.abs(voice)) + 1e-12)
    target = 0.5 * v_rms  # -6.0 dB vs voice

    m_rms = gated_rms(music)
    music *= target / m_rms if m_rms > 1e-9 else 0.0

    s_rms = gated_rms(sfx)
    if s_rms > 1e-9:
        sfx *= target / s_rms
        s_peak = float(np.max(np.abs(sfx)))
        if s_peak > 0.7 * v_peak:
            sfx *= 0.7 * v_peak / s_peak

    mix = voice + music + sfx
    peak = float(np.max(np.abs(mix)))
    g = 0.98 / peak if peak > 0.98 else 1.0  # one linear gain only, keeps every ratio
    mix *= g
    fade = int(0.04 * SR)
    mix[-fade:] *= np.linspace(1, 0, fade)

    pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
    with wave.open(out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

    print(f"voice gated RMS {db(v_rms):6.1f} dBFS  peak {db(v_peak):6.1f} dBFS")
    print(f"music vs voice  {db(gated_rms(music) / v_rms) if m_rms > 1e-9 else float('-inf'):6.1f} dB   (target -6.0)")
    print(f"sfx   vs voice  {db(gated_rms(sfx) / v_rms) if s_rms > 1e-9 else float('-inf'):6.1f} dB   (target <= -6.0)"
          f"  sfx peak/voice peak {float(np.max(np.abs(sfx))) / v_peak:.2f} (<= 0.70)")
    print(f"mix gain {db(g):+.1f} dB -> {out}  ({n / SR:.2f} s)")


if __name__ == "__main__":
    main()
