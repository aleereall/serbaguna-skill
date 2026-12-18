#!/usr/bin/env python3
"""Render a cinematic "lyrics typed as code" video from a spec JSON.

Usage
  python render.py spec.json --check                 # validate timing, print warnings
  python render.py spec.json --still 7.5 -o t.jpg    # preview ONE frame (fast)
  python render.py spec.json --frames-dir frames     # render frames (resumable, see --budget)
  python render.py spec.json --frames-dir frames --encode out.mp4   # mux frames + audio

A bash call is killed after 300 s, so rendering is resumable: it skips frames that already
exist and stops after --budget seconds (default 240) with exit code 2 ("not finished, run me
again"). Exit code 0 means every frame exists.
"""
import argparse, json, os, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
W, H = 1080, 1920  # design space; output size is controlled by --width


def load_spec(path):
    spec = json.loads(Path(path).read_text(encoding="utf-8"))
    spec.setdefault("fps", 30)
    spec.setdefault("duration", 30)
    return spec


def check(spec):
    warns = []
    lines = spec["lines"]
    prev_done = 0.0
    for i, L in enumerate(lines):
        t0, t1 = L["t0"], L["t1"]
        n = len(L["code"].strip())
        if t1 <= t0:
            warns.append(f"line {i}: t1 <= t0")
        elif n >= 6:
            cps = n / (t1 - t0)
            if cps > 16:
                warns.append(f"line {i}: {cps:.0f} chars/s is too fast to read (refs ~5-11). Give it more time or shorten the code")
            if cps < 2.5:
                warns.append(f"line {i}: {cps:.1f} chars/s is very slow; typing will look stalled")
        if t0 < prev_done - 0.01:
            warns.append(f"line {i}: starts at {t0}s before previous line is done ({prev_done:.2f}s)")
        if L.get("erase"):
            e = L["erase"]
            if e["at"] < t1:
                warns.append(f"line {i}: erase.at must be >= t1")
            prev_done = e["at"] + e["dur"]
        else:
            prev_done = t1
        for key in ("error",):
            if L.get(key) and L[key] not in L["code"]:
                warns.append(f"line {i}: error word '{L[key]}' not found in code")
        if L.get("popup") and L["popup"]["word"] not in L["code"]:
            warns.append(f"line {i}: popup word '{L['popup']['word']}' not found in code")
        if len(L["code"].strip()) > 34:
            warns.append(f"line {i}: {n} chars; >34 scrolls off-screen horizontally (ok for 1-2 lines, not for all)")
    outro = spec.get("outro")
    if outro and outro["t"] < prev_done:
        warns.append(f"outro.t ({outro['t']}) is before the last line finishes ({prev_done:.2f})")
    if outro and outro["t"] + outro.get("dur", 1.4) > spec["duration"]:
        warns.append("outro runs past duration")
    if prev_done > spec["duration"]:
        warns.append("last line finishes after duration")
    return warns


def build_html(spec, tmp):
    html = (ASSETS / "scene.html").read_text(encoding="utf-8")
    faces = []
    for w, f in ((500, "Medium"), (700, "Bold"), (800, "ExtraBold"), (400, "Regular")):
        p = ASSETS / "fonts" / f"JetBrainsMono-{f}.ttf"
        if p.exists():
            faces.append(f"@font-face{{font-family:'JetBrains Mono';font-weight:{w};src:url('{p.resolve().as_uri()}')}}")
    html = html.replace("/*FONTFACE*/", "\n".join(faces))
    html = html.replace("/*SPEC*/null", json.dumps(spec, ensure_ascii=False))
    out = Path(tmp) / "scene_built.html"
    out.write_text(html, encoding="utf-8")
    return out


def open_page(pw, spec, width, tmp):
    scale = width / W
    browser = pw.chromium.launch(args=["--allow-file-access-from-files", "--disable-gpu"])
    ctx = browser.new_context(viewport={"width": W, "height": H}, device_scale_factor=scale)
    page = ctx.new_page()
    page.on("pageerror", lambda e: print("PAGE ERROR:", e, file=sys.stderr))
    page.goto(build_html(spec, tmp).resolve().as_uri())
    page.wait_for_function("window.__ready === true")
    page.evaluate("document.fonts.ready")
    page.evaluate("document.fonts.load('500 40px \"JetBrains Mono\"')")
    return browser, page


def shot(page, t, path, quality):
    page.evaluate(f"window.render({t})")
    page.screenshot(path=str(path), type="jpeg", quality=quality)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--still", type=float)
    ap.add_argument("-o", "--out", default="still.jpg")
    ap.add_argument("--frames-dir", default="frames")
    ap.add_argument("--width", type=int, default=720, help="output width; height = width*16/9 (720 default, 1080 = full HD, slower)")
    ap.add_argument("--quality", type=int, default=90)
    ap.add_argument("--budget", type=float, default=240, help="stop after this many seconds so the bash call survives")
    ap.add_argument("--start", type=float, default=0.0, help="render only from this time (s)")
    ap.add_argument("--end", type=float, default=None, help="render only up to this time (s)")
    ap.add_argument("--encode", metavar="OUT.mp4")
    args = ap.parse_args()

    spec = load_spec(args.spec)
    if args.check:
        w = check(spec)
        print("\n".join(["WARN: " + x for x in w]) or "spec OK")
        return 0

    fps, dur = spec["fps"], spec["duration"]
    total = int(round(dur * fps))
    fdir = Path(args.frames_dir)
    import tempfile
    tmp = Path(os.environ.get("TMPDIR") or tempfile.gettempdir())

    if args.encode and not args.still:
        missing = [i for i in range(total) if not (fdir / f"{i:05d}.jpg").exists()]
        if missing:
            print(f"{len(missing)} frames missing (first: {missing[0]}); render them first", file=sys.stderr)
            return 2
        cmd = ["ffmpeg", "-y", "-v", "error", "-framerate", str(fps), "-i", str(fdir / "%05d.jpg")]
        audio = spec.get("audio")
        if audio:
            cmd += ["-ss", str(spec.get("audio_start", 0)), "-i", audio]
        cmd += ["-t", str(dur), "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p"]
        if audio:
            cmd += ["-c:a", "aac", "-b:a", "192k", "-af", f"afade=t=in:d=0.3,afade=t=out:st={max(0, dur - 0.8)}:d=0.8", "-map", "0:v", "-map", "1:a"]
        cmd += ["-movflags", "+faststart", args.encode]
        subprocess.check_call(cmd)
        print("wrote", args.encode)
        return 0

    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser, page = open_page(pw, spec, args.width, tmp)
        if args.still is not None:
            shot(page, args.still, args.out, args.quality)
            print("wrote", args.out)
            browser.close()
            return 0
        fdir.mkdir(parents=True, exist_ok=True)
        i0 = int(args.start * fps)
        i1 = total if args.end is None else min(total, int(args.end * fps))
        t_start, done_now = time.time(), 0
        for i in range(i0, i1):
            p = fdir / f"{i:05d}.jpg"
            if p.exists():
                continue
            if time.time() - t_start > args.budget:
                left = sum(1 for j in range(i, i1) if not (fdir / f"{j:05d}.jpg").exists())
                print(f"budget hit: rendered {done_now} frames this run, {left} left. RUN AGAIN.")
                browser.close()
                return 2
            shot(page, i / fps, p, args.quality)
            done_now += 1
        browser.close()
    print(f"all frames present ({total}); rendered {done_now} this run in {time.time() - t_start:.0f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
