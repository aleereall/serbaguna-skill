#!/usr/bin/env python3
"""QA helper: turn a video into labelled contact sheets (default 2 fps, 6 cols x 5 rows).
  python contact_sheet.py out.mp4 [--fps 2] [--outdir qa]
Then `view` each sheet and run the checklist in SKILL.md.
"""
import argparse, glob, os, subprocess, tempfile
from PIL import Image, ImageDraw
ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("--fps", type=float, default=2); ap.add_argument("--outdir", default="qa")
ap.add_argument("--cell", type=int, default=270)
a = ap.parse_args()
os.makedirs(a.outdir, exist_ok=True)
with tempfile.TemporaryDirectory() as d:
    subprocess.check_call(["ffmpeg", "-v", "error", "-i", a.video, "-vf", f"fps={a.fps},scale={a.cell}:-1", f"{d}/f_%04d.jpg"])
    fs = sorted(glob.glob(f"{d}/f_*.jpg")); per, cols = 30, 6
    for s in range(0, len(fs), per):
        ims = [Image.open(f) for f in fs[s:s + per]]; w, h = ims[0].size
        sh = Image.new("RGB", (cols * w, ((len(ims) + cols - 1) // cols) * h))
        for i, im in enumerate(ims):
            sh.paste(im, ((i % cols) * w, (i // cols) * h))
            ImageDraw.Draw(sh).text(((i % cols) * w + 4, (i // cols) * h + 4), f"{(s + i) / a.fps:.1f}s", fill=(255, 255, 0))
        p = f"{a.outdir}/sheet{s // per}.jpg"; sh.save(p, quality=82); print(p)
