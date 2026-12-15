"""
Preflight video — dijalankan DI DALAM Blender, bukan di terminal.

    workspace Scripting -> Open -> pilih file ini -> Run Script
    output: Window > Toggle System Console (Windows/Linux), atau terminal (macOS)

Script ini HANYA memeriksa dan melaporkan; tidak mengubah scene.

Tanda:
    [!!] memblokir render
    [~]  informasi / perlu dilihat
    [--] dilewati

Yang diperiksa: fps, resolusi & aspect, engine & sampel, motion blur, color
management, format output (jangan MP4), marker shot + kamera ter-bind, clip start
kamera, tekstur ter-pack, armature bersih, lampu, dan rentang frame action.
"""

import os

import bpy

# ==== setelan pemeriksaan =====================================================
FPS_DIIZINKAN = (23.976, 24, 24.0, 25, 30)
RESOLUSI_MINIMAL = 1280          # sisi terpanjang
SAMPEL_EEVEE_MIN = 16
SAMPEL_CYCLES_MIN = 32
CLIP_START_MAKS = 0.05           # stud
TOLERANSI_SCALE = 0.01
MARKER_PREFIX = "SHOT"

blokir = 0
info = 0


def hasil(tanda, judul, pesan=""):
    global blokir, info
    if tanda == "!!":
        blokir += 1
    elif tanda == "~":
        info += 1
    baris = "[{}] {}".format(tanda, judul)
    if pesan:
        baris += " — " + pesan
    print(baris)


def main():
    scene = bpy.context.scene
    render = scene.render

    print("\n=== PREFLIGHT VIDEO ===")

    # ---- fps -----------------------------------------------------------------
    fps = render.fps / render.fps_base if render.fps_base else render.fps
    if round(fps, 3) in tuple(round(f, 3) for f in FPS_DIIZINKAN):
        hasil("--", "fps", "{:g} — pakai angka ini di seluruh video".format(fps))
    else:
        hasil("~", "fps tidak lazim",
              "{:g} — 24 atau 30 lebih mudah dipotong & di-encode".format(fps))

    # ---- resolusi & aspect ---------------------------------------------------
    persen = render.resolution_percentage / 100.0
    lebar = int(render.resolution_x * persen)
    tinggi = int(render.resolution_y * persen)
    panjang = max(lebar, tinggi)
    if panjang < RESOLUSI_MINIMAL:
        hasil("~", "resolusi kecil",
              "{}x{} — final sebaiknya 1920x1080 atau 1080x1920".format(lebar, tinggi))
    else:
        hasil("--", "resolusi", "{}x{} ({}%)".format(lebar, tinggi,
                                                     render.resolution_percentage))
    if render.resolution_percentage < 100:
        hasil("~", "resolution percentage < 100",
              "aman untuk animatic; untuk final set 100")

    rasio = lebar / tinggi if tinggi else 0
    cocok = None
    for nama, nilai in (("16:9", 16 / 9), ("9:16", 9 / 16), ("1:1", 1.0),
                        ("4:5", 0.8)):
        if abs(rasio - nilai) < 0.01:
            cocok = nama
            break
    if cocok:
        hasil("--", "aspect", "{:.3f} ({})".format(rasio, cocok))
    else:
        hasil("~", "aspect tidak standar",
              "{:.3f} — platform bisa menambah bar hitam".format(rasio))

    # ---- rentang frame -------------------------------------------------------
    jumlah = scene.frame_end - scene.frame_start + 1
    if jumlah <= 1:
        hasil("!!", "frame range kosong",
              "frame_start {} frame_end {}".format(scene.frame_start,
                                                   scene.frame_end))
    else:
        hasil("--", "frame range",
              "{}–{} ({} frame = {:.2f} detik)".format(
                  scene.frame_start, scene.frame_end, jumlah, jumlah / fps))

    # ---- engine & sampel -----------------------------------------------------
    engine = render.engine
    if engine in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
        sampel = getattr(scene.eevee, "taa_render_samples", 0)
        if sampel < SAMPEL_EEVEE_MIN:
            hasil("~", "sampel EEVEE rendah",
                  "{} — final 32–64".format(sampel))
        else:
            hasil("--", "sampel EEVEE", "{}".format(sampel))
        raytrace = getattr(scene.eevee, "use_raytracing", None)
        if raytrace is not None:
            hasil("--", "raytracing EEVEE",
                  "ON" if raytrace else "OFF (lebih cepat)")
    elif engine == "CYCLES":
        sampel = getattr(scene.cycles, "samples", 0)
        denoise = getattr(scene.cycles, "use_denoising", False)
        if sampel < SAMPEL_CYCLES_MIN:
            hasil("~", "sampel Cycles rendah", "{} — 64–128 + denoise".format(sampel))
        else:
            hasil("--", "sampel Cycles", "{} (denoise {})".format(
                sampel, "ON" if denoise else "OFF"))
        if not denoise and sampel < 128:
            hasil("~", "denoise mati", "nyalakan OpenImageDenoise atau naikkan sampel")
    elif engine == "BLENDER_WORKBENCH":
        hasil("~", "engine Workbench",
              "bagus untuk animatic, bukan untuk final")
    else:
        hasil("~", "engine tidak dikenal", engine)

    # ---- motion blur ---------------------------------------------------------
    blur = getattr(render, "use_motion_blur", False)
    shutter = getattr(render, "motion_blur_shutter", None)
    steps = getattr(scene.eevee, "motion_blur_steps", None) if hasattr(scene, "eevee") else None
    if blur:
        pesan = "shutter {:g}".format(shutter) if shutter is not None else ""
        if steps is not None and steps > 4:
            pesan += ", steps {} (mahal, 1–2 cukup)".format(steps)
        hasil("--", "motion blur", pesan)
    else:
        hasil("~", "motion blur mati", "final biasanya lebih enak dengan blur ON")

    # ---- color management ----------------------------------------------------
    view = scene.view_settings.view_transform
    look = scene.view_settings.look
    hasil("--", "color management", "{} / {}".format(view, look))
    if view.lower() == "standard":
        hasil("~", "view transform Standard",
              "highlight mudah terbakar; AgX lebih aman untuk video")

    # ---- format output -------------------------------------------------------
    fmt = render.image_settings.file_format
    if fmt in ("FFMPEG", "AVI_JPEG", "AVI_RAW"):
        hasil("!!", "output langsung ke video ({})".format(fmt),
              "pakai PNG sequence; video di-encode setelah render selesai")
    else:
        hasil("--", "format output", "{}, {}".format(
            fmt, render.image_settings.color_mode))
    if render.filepath and os.path.isabs(render.filepath):
        hasil("~", "path output absolut", "pakai //render/... agar bisa dipindah mesin")
    elif not render.filepath:
        hasil("~", "path output kosong", "set di Output Properties")

    # ---- kamera --------------------------------------------------------------
    kamera = [o for o in scene.objects if o.type == "CAMERA"]
    if not kamera:
        hasil("!!", "tidak ada kamera di scene")
    else:
        hasil("--", "jumlah kamera", "{}".format(len(kamera)))
        if scene.camera is None:
            hasil("!!", "scene.camera kosong", "pilih kamera aktif")
        for cam in kamera:
            data = cam.data
            if getattr(data, "clip_start", 1.0) > CLIP_START_MAKS:
                hasil("~", "clip start besar pada {}".format(cam.name),
                      "{:g} — close-up wajah bisa terpotong; set 0.02–0.05".format(
                          data.clip_start))
            if cam.scale.to_tuple() != (1.0, 1.0, 1.0):
                hasil("~", "skala kamera bukan 1 pada {}".format(cam.name),
                      "skala kamera mengubah framing; pakai jarak, bukan skala")
            if getattr(data, "dof", None) is not None and data.dof.use_dof:
                if data.dof.focus_object is None:
                    hasil("~", "DOF tanpa focus object di {}".format(cam.name),
                          "isi Focus Object agar mata yang tajam")

    # ---- marker shot ---------------------------------------------------------
    markers = sorted([m for m in scene.timeline_markers
                      if m.name.upper().startswith(MARKER_PREFIX)],
                     key=lambda m: m.frame)
    if not markers:
        hasil("~", "tidak ada marker shot",
              "blender_render_shots.py butuh marker bernama SHOT_###_...")
    else:
        hasil("--", "marker shot", "{}: {}".format(
            len(markers), ", ".join(m.name for m in markers[:6])
            + (" …" if len(markers) > 6 else "")))
        tanpa_kamera = [m.name for m in markers if m.camera is None]
        if tanpa_kamera:
            hasil("!!", "marker tanpa Bind Camera",
                  ", ".join(tanpa_kamera) + " — marker tak akan mengganti kamera")
        frame_marker = [m.frame for m in markers]
        if len(set(frame_marker)) != len(frame_marker):
            hasil("!!", "dua marker di frame sama",
                  "rentang shot jadi tumpang tindih")

    # ---- lampu ---------------------------------------------------------------
    lampu = [o for o in scene.objects if o.type == "LIGHT" and not o.hide_render]
    if not lampu:
        hasil("!!", "tidak ada lampu yang dirender",
              "scene akan hitam, atau hanya ambient dunia")
    else:
        hasil("--", "lampu", "{}".format(len(lampu)))
    if scene.world is None:
        hasil("~", "world kosong", "ambient hilang; bayangan jadi hitam pekat")

    # ---- tekstur -------------------------------------------------------------
    hilang = []
    terpack = 0
    belum = []
    for img in bpy.data.images:
        if img.source in {"GENERATED", "VIEWER", "COMPOSITING"}:
            continue
        if img.packed_file is not None:
            terpack += 1
            continue
        if not img.filepath:
            belum.append(img.name)
            continue
        if not os.path.exists(bpy.path.abspath(img.filepath)):
            hilang.append(img.name)
        else:
            belum.append(img.name)
    if hilang:
        hasil("!!", "gambar tidak ditemukan",
              ", ".join(hilang[:5]) + (" …" if len(hilang) > 5 else ""))
    if belum:
        hasil("~", "tekstur belum di-pack",
              "{} gambar — File > External Data > Pack Resources".format(len(belum)))
    if terpack:
        hasil("--", "tekstur ter-pack", "{}".format(terpack))

    # ---- armature & transform ------------------------------------------------
    for obj in scene.objects:
        if obj.type == "ARMATURE":
            if obj.scale.to_tuple() != (1.0, 1.0, 1.0):
                hasil("!!", "skala armature bukan 1 pada {}".format(obj.name),
                      "{} — animasi & kamera akan meleset".format(
                          tuple(round(v, 3) for v in obj.scale)))
            data = obj.animation_data
            if data is None or data.action is None:
                hasil("~", "armature tanpa action", obj.name)
            else:
                try:
                    awal, akhir = data.action.frame_range
                except AttributeError:
                    continue
                if akhir < scene.frame_end or awal > scene.frame_start:
                    hasil("~", "rentang action tidak menutup frame range",
                          "{}: {:.0f}–{:.0f} vs scene {}–{}".format(
                              obj.name, awal, akhir,
                              scene.frame_start, scene.frame_end))

    # ---- ukuran karakter (heuristik) ----------------------------------------
    tinggi = []
    for obj in scene.objects:
        if obj.type == "MESH" and obj.parent and obj.parent.type == "ARMATURE":
            tinggi.append(obj.dimensions.z)
    if tinggi:
        rata = sum(tinggi) / len(tinggi)
        if rata < 0.5 or rata > 50:
            hasil("~", "mesh anak armature berukuran tidak wajar",
                  "rata-rata {:.3f} — cek skala impor (karakter R15 ≈ 5 stud)".format(rata))

    # ---- ringkasan -----------------------------------------------------------
    print("=== SELESAI: {} blokir, {} info ===".format(blokir, info))
    if blokir:
        print("Perbaiki semua [!!] sebelum Render Animation.")
    else:
        print("Tidak ada yang memblokir. Render satu frame (F12) dan lihat "
              "hasilnya sebelum merender seluruh shot.")


main()
