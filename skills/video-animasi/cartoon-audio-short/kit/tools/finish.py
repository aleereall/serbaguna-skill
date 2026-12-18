#!/usr/bin/env python
"""Finish:  python finish.py "Title Of Short"   (run inside the project folder)

1. mix_raw.wav -> one linear gain to about -14 LUFS + a -1 dBFS peak limiter -> mix.wav
2. frames/f%04d.jpg + mix.wav -> out/<Title>.mp4 (H.264 CRF 17 + AAC 192k, 30 fps)
3. QA: frozen spans >= 0.4 s, black frames, integrated loudness, out/qa_sheet.jpg
Needs ffmpeg/ffprobe on PATH. Replaces the old bash finish.sh.
"""
import os, re, subprocess, sys

FPS = 30
TARGET_LUFS = -14.0


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)


def integrated_lufs(path):
    err = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128", "-f", "null", "-"]).stderr
    vals = re.findall(r"^\s+I:\s+(-?[\d.]+) LUFS", err, re.M)
    return float(vals[-1]) if vals else None


def main():
    title = sys.argv[1] if len(sys.argv) > 1 else "short"
    os.makedirs("out", exist_ok=True)
    mp4 = os.path.join("out", re.sub(r"\s+", "-", title.strip()) + ".mp4")

    i = integrated_lufs("mix_raw.wav")
    if i is None:
        sys.exit("could not measure loudness of mix_raw.wav (run audio.py + mix.py first)")
    gain = TARGET_LUFS - i
    print(f"mix_raw {i:.1f} LUFS -> linear gain {gain:+.1f} dB, limiter -1 dBFS")
    r = run(["ffmpeg", "-v", "error", "-y", "-i", "mix_raw.wav", "-af",
             f"volume={gain:.2f}dB,alimiter=limit=0.891:level=disabled", "-ar", "48000", "-ac", "2", "mix.wav"])
    if r.returncode:
        sys.exit(r.stderr)

    r = run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join("frames", "f%04d.jpg"),
             "-i", "mix.wav", "-map", "0:v:0", "-map", "1:a:0", "-c:v", "libx264", "-preset", "slow", "-crf", "17",
             "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4])
    if r.returncode:
        sys.exit(r.stderr)

    print(run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-show_entries", "stream=width,height,r_frame_rate", "-of", "compact", mp4]).stdout.strip())
    qa = run(["ffmpeg", "-hide_banner", "-i", mp4, "-vf", "freezedetect=n=0.0005:d=0.4,blackdetect=d=0.05",
              "-an", "-f", "null", "-"]).stderr
    issues = [l.strip() for l in qa.splitlines() if "freeze_start" in l or "black_start" in l]
    print("--- QA frozen/black spans:", "none" if not issues else "")
    for l in issues:
        print("   ", l)
    print(f"--- integrated loudness: {integrated_lufs(mp4)} LUFS (target {TARGET_LUFS})")
    run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-vf", "fps=2,scale=180:-1,tile=10x4", "-frames:v", "1",
         os.path.join("out", "qa_sheet.jpg")])
    print("sheet: out/qa_sheet.jpg")
    print(os.path.abspath(mp4))


if __name__ == "__main__":
    main()
