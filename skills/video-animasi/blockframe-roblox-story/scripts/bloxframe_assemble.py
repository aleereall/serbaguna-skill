"""
BlockFrame Academy - FFmpeg Video, Audio (-14 LUFS) & Yellow-Outline Caption Assembler

Pure standard-library Python (runs with Blender's bundled python.exe or system python).
Combines:
  - PNG sequence (out/frames/frame_0001.png ...)
  - Narration MP3 (timing anchor)
  - Optional background music (--bgm, automatically ducked -20 dB below voice)
  - Optional word/phrase captions JSON (--captions-json) rendered in BlockFrame style:
    bold yellow (#FFE838) with thick black outline centered safely for 9:16 mobile feeds.
Also outputs:
  - Final 1080x1920 30fps H.264 yuv420p MP4
  - 4x3 QA contact sheet (qa_sheet.jpg) for mandatory visual inspection
  - 3 hero thumbnail candidate frames (thumb_01..03.png)

JSON caption format:
  [
    {"start": 0.0, "end": 0.65, "text": "Every night"},
    {"start": 0.65, "end": 1.40, "text": "at 9 PM"}
  ]
"""

import argparse
import json
import os
import subprocess
import sys


def fmt_ass_time(sec):
    sec = max(0.0, float(sec))
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = int(sec % 60)
    cs = int(round((sec - int(sec)) * 100))
    if cs >= 100:
        cs = 99
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def build_blockframe_ass(captions_json_path, ass_out_path, width=1080, height=1920, font="Arial Black", font_size=82):
    with open(captions_json_path, "r", encoding="utf-8") as f:
        cues = json.load(f)

    # MarginV ~ 30% up from bottom so TikTok/Shorts/Reels bottom overlays never cover captions
    margin_v = int(height * 0.28)
    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {width}
PlayResY: {height}
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: BlockFrame,{font},{font_size},&H0038E8FF,&H0038E8FF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,6,2,2,60,60,{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = [header]
    for cue in cues:
        start = fmt_ass_time(cue["start"])
        end = fmt_ass_time(cue["end"])
        text = str(cue["text"]).replace("\n", "\\N").strip()
        if not text:
            continue
        # Subtle punch pop-in (108% -> 100% in 70ms)
        lines.append(f"Dialogue: 0,{start},{end},BlockFrame,,0,0,0,,{{\\fscx108\\fscy108\\t(0,70,\\fscx100\\fscy100)}}{text}\n")

    with open(ass_out_path, "w", encoding="utf-8") as f:
        f.writelines(lines)
    return ass_out_path


def escape_ffmpeg_path(p):
    # Escape Windows drive colon and backslashes for ffmpeg ass filter
    p = os.path.abspath(p).replace("\\", "/")
    p = p.replace(":", "\\:")
    return p


def probe_duration(media_path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", media_path],
        text=True,
    ).strip()
    return float(out)


def run_cmd(cmd):
    print("RUN:", " ".join(cmd))
    subprocess.check_call(cmd)


def main():
    p = argparse.ArgumentParser(description="BlockFrame FFmpeg Assembler & QA Sheet Builder")
    p.add_argument("--frames", required=True, help="Frame printf pattern, e.g. out/frames/frame_%%04d.png")
    p.add_argument("--fps", type=int, default=30)
    p.add_argument("--audio", required=True, help="Narration MP3/WAV file")
    p.add_argument("--bgm", default=None, help="Optional background music audio file (ducked -20dB)")
    p.add_argument("--captions-json", default=None, help="Optional JSON word/phrase caption timestamps")
    p.add_argument("--out", required=True, help="Output MP4 file path")
    p.add_argument("--crf", type=int, default=18)
    args = p.parse_args()

    out_dir = os.path.dirname(os.path.abspath(args.out))
    os.makedirs(out_dir, exist_ok=True)

    cmd = ["ffmpeg", "-y", "-framerate", str(args.fps), "-i", args.frames, "-i", args.audio]
    filter_parts = []
    video_map = "0:v"

    if args.captions_json:
        ass_path = os.path.join(out_dir, "captions_blockframe.ass")
        build_blockframe_ass(args.captions_json, ass_path)
        ass_esc = escape_ffmpeg_path(ass_path)
        filter_parts.append(f"[0:v]ass='{ass_esc}'[vout]")
        video_map = "[vout]"

    if args.bgm:
        cmd.extend(["-stream_loop", "-1", "-i", args.bgm])
        filter_parts.append(
            "[1:a]loudnorm=I=-14:TP=-1.5:LRA=11[vo];"
            "[2:a]volume=-20dB[bg];"
            "[vo][bg]amix=inputs=2:duration=first:dropout_transition=2,loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
        )
        audio_map = "[aout]"
    else:
        filter_parts.append("[1:a]loudnorm=I=-14:TP=-1.5:LRA=11[aout]")
        audio_map = "[aout]"

    if filter_parts:
        cmd.extend(["-filter_complex", ";".join(filter_parts)])

    cmd.extend([
        "-map", video_map,
        "-map", audio_map,
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", str(args.crf),
        "-pix_fmt", "yuv420p",
        "-r", str(args.fps),
        "-c:a", "aac",
        "-b:a", "192k",
        "-movflags", "+faststart",
        "-shortest",
        args.out,
    ])
    run_cmd(cmd)

    # Generate mandatory 4x3 QA contact sheet + 3 hero thumbnail frames
    dur = probe_duration(args.out)
    qa_path = os.path.join(out_dir, "qa_sheet.jpg")
    fps_sheet = 12.0 / max(dur, 4.0)
    run_cmd([
        "ffmpeg", "-y", "-v", "error", "-i", args.out,
        "-vf", f"fps={fps_sheet:.4f},scale=270:480,tile=4x3",
        "-frames:v", "1", "-q:v", "2", qa_path,
    ])

    for idx, frac in enumerate((0.12, 0.50, 0.78), start=1):
        t = max(0.2, dur * frac)
        thumb_path = os.path.join(out_dir, f"thumb_{idx:02d}.png")
        run_cmd([
            "ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", args.out,
            "-frames:v", "1", thumb_path,
        ])

    print(f"ASSEMBLE_DONE: mp4={args.out} duration={dur:.2f}s qa_sheet={qa_path}")


if __name__ == "__main__":
    main()
