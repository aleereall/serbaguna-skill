"""Mux film/video.mp4 with the mixed audio into the deliverables (a Python port of mux.sh, for Windows; no shell needed):
  out/<name>.mp4 (CRF 16 master), out/<name>-phone.mp4 (CRF 21, under 30 MB for phone/web viewers),
  out/<name>-nomusic.mp4 (for adding a trending sound in the app).
No end card by default: a logo sting after the loop line stops the loop (the original author dropped it after galon v3, which
agy also marked down for it); the brand goes on the product in the drawing instead. --outro FILE (or
$ANATOMY_OUTRO) still appends one (1080x1920, 30 fps, with its own sound) after the film's last frame, for a cut
that is not meant to loop; the film's sound is then cut at its last frame with a 0.25 s fade. --no-outro is
accepted and does nothing.

  python -I -X utf8 mux.py PROJECT NAME [--outro FILE | --no-outro]

Needs ffmpeg and ffprobe on PATH (stdlib only, no numpy).
"""
import os
import shutil
import subprocess
import sys

USAGE = "usage: python -I -X utf8 mux.py PROJECT NAME [--outro FILE | --no-outro]"


def fail(message, code):
    print(message, file=sys.stderr)
    sys.exit(code)


def tool(name):
    found = shutil.which(name)
    if not found:
        fail(f"{name} not found on PATH: install ffmpeg (winget install Gyan.FFmpeg) and open a new shell", 1)
    return found


def run(cmd):
    # like `set -e` in mux.sh: stop at the first failing ffmpeg
    done = subprocess.run(cmd)
    if done.returncode:
        sys.exit(done.returncode)


def duration(path):
    done = subprocess.run([FFPROBE, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                          capture_output=True, text=True)
    if done.returncode:
        sys.stderr.write(done.stderr)
        sys.exit(done.returncode)
    return done.stdout.strip()


args = sys.argv[1:]
if len(args) < 2 or not args[0] or not args[1]:
    fail(USAGE, 2)
P, N = args[0], args[1]
rest = args[2:]
OUTRO = os.environ.get("ANATOMY_OUTRO", "")
NO_OUTRO = False
while rest:
    if rest[0] == "--outro":
        if len(rest) < 2:
            fail(USAGE, 2)
        OUTRO = rest[1]
        rest = rest[2:]
    elif rest[0] == "--no-outro":
        NO_OUTRO = True
        rest = rest[1:]
    else:
        fail(f"unknown option: {rest[0]}", 2)
if NO_OUTRO:
    OUTRO = ""

FFMPEG, FFPROBE = tool("ffmpeg"), tool("ffprobe")
video = os.path.join(P, "film", "video.mp4")
audio = os.path.join(P, "film", "audio.wav")
nomusic = os.path.join(P, "film", "audio-nomusic.wav")
out_dir = os.path.join(P, "out")
os.makedirs(out_dir, exist_ok=True)
master = os.path.join(out_dir, f"{N}.mp4")
phone = os.path.join(out_dir, f"{N}-phone.mp4")
nomusic_out = os.path.join(out_dir, f"{N}-nomusic.mp4")

V = duration(video)
A = duration(audio)
if not float(V) >= float(A) - 1.0:
    fail(f"film/video.mp4 ({V} s) is shorter than film/audio.wav ({A} s): a partial render? Run record.mjs without --from/--to.", 1)

if not OUTRO:
    run([FFMPEG, "-v", "error", "-y", "-i", video, "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
         "-b:a", "192k", "-shortest", "-movflags", "+faststart", master])
    run([FFMPEG, "-v", "error", "-y", "-i", video, "-i", nomusic, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
         "-b:a", "192k", "-shortest", "-movflags", "+faststart", nomusic_out])
    run([FFMPEG, "-v", "error", "-y", "-i", video, "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow",
         "-crf", "21", "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags",
         "+faststart", phone])
else:
    if not os.path.isfile(OUTRO):
        fail(f"no outro file: {OUTRO}", 2)
    print(f"outro: {OUTRO}")
    D = duration(video)
    FADE = f"{float(D) - 0.25:.6g}"  # awk's default number format, as in mux.sh

    # The film's frames are full-range JPEG renders; the sting is limited range: both go to limited yuv420p.
    def join(sound, crf, rate, out):
        graph = (f"[0:v]scale=in_range=full:out_range=limited,format=yuv420p,setsar=1,fps=30[v0];"
                 f"[2:v]scale=1080:1920,format=yuv420p,setsar=1,fps=30[v1];[v0][v1]concat=n=2:v=1:a=0[v];"
                 f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,apad,atrim=0:{D},afade=t=out:st={FADE}:d=0.25[a0];"
                 f"[2:a]aformat=sample_rates=48000:channel_layouts=stereo[a1];[a0][a1]concat=n=2:v=0:a=1[a]")
        run([FFMPEG, "-v", "error", "-y", "-i", video, "-i", sound, "-i", OUTRO, "-filter_complex", graph,
             "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "slow", "-crf", str(crf), "-pix_fmt", "yuv420p",
             "-profile:v", "high", "-c:a", "aac", "-b:a", rate, "-movflags", "+faststart", out])

    join(audio, 16, "192k", master)
    join(nomusic, 16, "192k", nomusic_out)
    join(audio, 21, "160k", phone)

for path in (master, phone, nomusic_out):  # mux.sh: ls -la
    print(f"{os.path.getsize(path):>12,}  {path}")
print(duration(master))
