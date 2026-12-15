"""
Getaran kamera handheld — dijalankan DI DALAM Blender, bukan di terminal.

    workspace Scripting -> Open -> pilih file ini -> Run Script

Script ini MENULIS keyframe, jadi:
    - simpan file dulu (Ctrl+S / Cmd+S);
    - action asli kamera tidak dihapus, tetap ada di bpy.data.actions;
    - untuk membatalkan getaran: buka Dope Sheet > Action Editor, pilih action
      aslinya lagi. Atau hapus action bernama "<kamera>_Shake".

Cara kerja: posisi & rotasi kamera disampel per frame (termasuk dari action yang
sudah ada), lalu ditambah noise halus, lalu dibakar menjadi action baru. Hasilnya
deterministik: frame yang sama selalu menghasilkan getaran yang sama, berbeda
dengan F-Curve Noise modifier yang bergantung pada evaluasi.

Angka awal yang bagus untuk kamera "dipegang orang": 0.02–0.05 stud, roll maks
0,3°. Semua parameter ada di blok SETELAN di bawah.
"""

import math

import bpy
from mathutils import Euler, Vector, noise

# ==== setelan =================================================================
TARGET_CAMERA = ""        # nama objek kamera; kosong = scene.camera
STRENGTH_LOC = 0.035      # stud, amplitudo posisi
STRENGTH_ROT_DEG = 0.30   # derajat, amplitudo rotasi
NOISE_SCALE = 28.0        # frame; makin besar makin lambat & halus
SEED = 7.0                # ganti angka = variasi getaran lain
USE_SHOT_MARKERS = False  # True = hanya di dalam rentang marker SHOT_*
MARKER_PREFIX = "SHOT"

scene = bpy.context.scene


def kamera_target():
    if TARGET_CAMERA:
        obj = bpy.data.objects.get(TARGET_CAMERA)
        if obj is None:
            print("[!!] Objek '{}' tidak ada.".format(TARGET_CAMERA))
        return obj
    if scene.camera is None:
        print("[!!] scene.camera kosong. Set kamera aktif atau isi TARGET_CAMERA.")
    return scene.camera


def frame_yang_dipakai():
    """Daftar frame yang akan diberi getaran."""
    semua = set(range(scene.frame_start, scene.frame_end + 1))
    if not USE_SHOT_MARKERS:
        return sorted(semua)

    markers = sorted(
        [m for m in scene.timeline_markers
         if m.name.upper().startswith(MARKER_PREFIX)],
        key=lambda m: m.frame,
    )
    if not markers:
        print("[~] Tidak ada marker {}*, memakai seluruh frame range."
              .format(MARKER_PREFIX))
        return sorted(semua)

    dipakai = set()
    for i, m in enumerate(markers):
        akhir = markers[i + 1].frame - 1 if i + 1 < len(markers) else scene.frame_end
        dipakai.update(range(m.frame, akhir + 1))
    return sorted(dipakai & semua)


def nilai_noise(frame, kanal):
    """Noise halus di [-1, 1] untuk satu kanal (0..5)."""
    posisi = Vector((frame / NOISE_SCALE, SEED, kanal * 13.7))
    return noise.noise(posisi)


def kurva(action):
    """F-Curve sebuah action, aman untuk action legacy maupun slotted (4.4+)."""
    try:
        if len(getattr(action, "fcurves", [])):
            return list(action.fcurves)
    except (AttributeError, TypeError):
        pass
    hasil = []
    for layer in getattr(action, "layers", []):
        for strip in getattr(layer, "strips", []):
            bags = getattr(strip, "channelbags", None)
            if bags is None:
                bags = []
                try:
                    bags = [strip.channelbag(strip.slots[0])]
                except (AttributeError, IndexError):
                    pass
            for bag in bags:
                hasil.extend(getattr(bag, "fcurves", []))
    return hasil


def main():
    obj = kamera_target()
    if obj is None:
        return

    if obj.rotation_mode != "XYZ":
        print("[~] rotation_mode = {}. Rotasi tidak digetarkan, hanya posisi. "
              "Set ke 'XYZ' kalau ingin rotasi ikut."
              .format(obj.rotation_mode))
        pakai_rotasi = False
    else:
        pakai_rotasi = True

    if obj.animation_data is None:
        obj.animation_data_create()

    frames = frame_yang_dipakai()
    if not frames:
        print("[!!] Tidak ada frame untuk digetarkan.")
        return

    # ---- pass 1: sampel pose asli -------------------------------------------
    pose = {}
    for f in frames:
        scene.frame_set(f)
        pose[f] = (obj.location.copy(), obj.rotation_euler.copy())

    # ---- pass 2: action baru + noise ----------------------------------------
    # Action lama dilepas (tetap ada di bpy.data.actions), lalu keyframe baru
    # ditulis. Blender membuat action + slot sendiri saat keyframe pertama,
    # jadi cara ini aman di 4.2 maupun 5.x (slotted action).
    action_asli = obj.animation_data.action
    obj.animation_data.action = None

    sudut = math.radians(STRENGTH_ROT_DEG)
    for f in frames:
        lokasi, rotasi = pose[f]

        dx = nilai_noise(f, 0) * STRENGTH_LOC
        dy = nilai_noise(f, 1) * STRENGTH_LOC
        dz = nilai_noise(f, 2) * STRENGTH_LOC * 0.6   # vertikal lebih kecil

        obj.location = Vector((lokasi.x + dx, lokasi.y + dy, lokasi.z + dz))
        obj.keyframe_insert(data_path="location", frame=f)

        if pakai_rotasi:
            rx = nilai_noise(f, 3) * sudut
            ry = nilai_noise(f, 4) * sudut
            rz = nilai_noise(f, 5) * sudut * 0.7      # roll paling kecil
            obj.rotation_euler = Euler(
                (rotasi.x + rx, rotasi.y + ry, rotasi.z + rz), "XYZ")
            obj.keyframe_insert(data_path="rotation_euler", frame=f)

    action_baru = obj.animation_data.action
    if action_baru is not None:
        action_baru.name = "{}_Shake".format(obj.name)
        for fc in kurva(action_baru):
            for kp in fc.keyframe_points:
                kp.interpolation = "BEZIER"
                kp.handle_left_type = "AUTO_CLAMPED"
                kp.handle_right_type = "AUTO_CLAMPED"

    print("[OK] Getaran kamera '{}' dibakar ke action '{}'".format(
        obj.name, action_baru.name if action_baru else "(baru)"))
    if action_asli is not None:
        print("     Action asli '{}' tetap ada di bpy.data.actions."
              .format(action_asli.name))
    print("     {} frame, posisi {:.3f} stud, rotasi {:.2f}°, skala noise {:g}"
          .format(len(frames), STRENGTH_LOC, STRENGTH_ROT_DEG, NOISE_SCALE))
    print("     Batalkan: Action Editor -> pilih action asli.")
    print("     Render satu frame dekat untuk memastikan getarannya tidak "
          "berlebihan di framing.")


main()
