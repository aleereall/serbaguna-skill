"""
Render per shot — dijalankan DI DALAM Blender, bukan di terminal.

    workspace Scripting -> Open -> pilih file ini -> Run Script

Cara kerja:
    1. Script membaca semua timeline marker yang namanya berawalan SHOT
       (mis. SHOT_010_wide, SHOT_020_medium) dan mengurutkannya menurut frame.
    2. Rentang tiap shot = frame marker itu sampai frame sebelum marker
       berikutnya (marker terakhir sampai scene.frame_end).
    3. Tiap shot dirender ke folder sendiri: //render/<nama_marker>/
    4. Frame yang sudah ada dilewati (Overwrite OFF + Placeholders ON), jadi
       menjalankan ulang setelah crash melanjutkan dari frame terakhir.

Prasyarat:
    - Marker SHOT_* sudah ada di timeline.
    - Tiap marker sudah di-Bind Camera ke kamera shot itu (marker > Bind Camera).
    - blender_video_preflight.py sudah lulus.

Tidak ada yang diubah permanen: setelan scene disimpan dulu dan dikembalikan.
"""

import os
import time

import bpy

# ==== setelan =================================================================
MARKER_PREFIX = "SHOT"
OUTPUT_FOLDER = "//render"
SKIP_EXISTING = True      # True = lanjutkan render yang terputus
RESOLUTION_PERCENT = 0    # 0 = ikut scene; 50 = animatic setengah resolusi
FORCE_PNG = True          # selalu PNG sequence, jangan teruskan setelan video

scene = bpy.context.scene
render = scene.render


def kumpulkan_shot():
    markers = sorted(
        [m for m in scene.timeline_markers
         if m.name.upper().startswith(MARKER_PREFIX)],
        key=lambda m: m.frame,
    )
    shot = []
    for i, m in enumerate(markers):
        akhir = markers[i + 1].frame - 1 if i + 1 < len(markers) else scene.frame_end
        if akhir < m.frame:
            akhir = m.frame
        shot.append((m.name, m.frame, akhir))
    return shot


def main():
    daftar = kumpulkan_shot()
    if not daftar:
        print("[!!] Tidak ada marker '{}*'. Buat marker di timeline dulu."
              .format(MARKER_PREFIX))
        return

    # simpan setelan
    simpan = {
        "frame_start": scene.frame_start,
        "frame_end": scene.frame_end,
        "filepath": render.filepath,
        "format": render.image_settings.file_format,
        "color_mode": render.image_settings.color_mode,
        "compression": render.image_settings.compression,
        "overwrite": render.use_overwrite,
        "placeholder": render.use_placeholder,
        "persen": render.resolution_percentage,
    }

    folder = bpy.path.abspath(OUTPUT_FOLDER)
    if not os.path.isdir(folder):
        os.makedirs(folder, exist_ok=True)

    if FORCE_PNG:
        render.image_settings.file_format = "PNG"
        render.image_settings.color_mode = "RGB"
        render.image_settings.compression = 15
    render.use_overwrite = not SKIP_EXISTING
    render.use_placeholder = SKIP_EXISTING
    if RESOLUTION_PERCENT:
        render.resolution_percentage = RESOLUTION_PERCENT

    print("\n=== RENDER {} SHOT ===".format(len(daftar)))
    total_frame = sum(akhir - awal + 1 for _, awal, akhir in daftar)
    print("Total {} frame, output ke {}".format(total_frame, folder))

    mulai_semua = time.time()
    laporan = []

    for nama, awal, akhir in daftar:
        jumlah = akhir - awal + 1
        tujuan = os.path.join(folder, nama)
        if not os.path.isdir(tujuan):
            os.makedirs(tujuan, exist_ok=True)

        scene.frame_start = awal
        scene.frame_end = akhir
        render.filepath = tujuan + os.sep

        if SKIP_EXISTING:
            sudah = len([f for f in os.listdir(tujuan) if f.lower().endswith(".png")])
            if sudah >= jumlah:
                print("[--] {} dilewati ({} frame sudah ada)".format(nama, sudah))
                laporan.append((nama, jumlah, 0.0, "dilewati"))
                continue

        print("\n--> {} frame {}-{} ({} frame) -> {}".format(
            nama, awal, akhir, jumlah, tujuan))
        mulai = time.time()
        bpy.ops.render.render(animation=True)
        durasi = time.time() - mulai

        selesai = len([f for f in os.listdir(tujuan) if f.lower().endswith(".png")])
        print("[{}] {} selesai: {}/{} frame, {:.1f} menit".format(
            "OK" if selesai >= jumlah else "!!", nama, selesai, jumlah, durasi / 60.0))
        laporan.append((nama, jumlah, durasi, selesai))

    # kembalikan setelan
    scene.frame_start = simpan["frame_start"]
    scene.frame_end = simpan["frame_end"]
    render.filepath = simpan["filepath"]
    render.image_settings.file_format = simpan["format"]
    render.image_settings.color_mode = simpan["color_mode"]
    render.image_settings.compression = simpan["compression"]
    render.use_overwrite = simpan["overwrite"]
    render.use_placeholder = simpan["placeholder"]
    render.resolution_percentage = simpan["persen"]

    print("\n=== RINGKASAN ===")
    for nama, jumlah, durasi, status in laporan:
        if isinstance(status, str):
            print("  {:<24} {}".format(nama, status))
        else:
            print("  {:<24} {:>4}/{:<4} frame  {:>6.1f} menit".format(
                nama, status, jumlah, durasi / 60.0))
    total_menit = (time.time() - mulai_semua) / 60.0
    print("Total waktu: {:.1f} menit".format(total_menit))

    print("\nLangkah berikutnya:")
    print("  1. Hitung frame tiap shot; jumlah PNG harus = frame_end - frame_start + 1")
    print("  2. Lihat frame pertama, tengah, terakhir tiap shot")
    print("  3. Gabung dengan Blender Video Sequencer atau ffmpeg, mis.:")
    print("     ffmpeg -framerate {:.0f} -i <shot>_%04d.png -c:v libx264 \\"
          .format(render.fps / render.fps_base if render.fps_base else render.fps))
    print("            -crf 18 -pix_fmt yuv420p -movflags +faststart out.mp4")


main()
