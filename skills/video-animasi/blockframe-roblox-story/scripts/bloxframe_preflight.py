"""
BlockFrame Academy - Local Hardware & Toolchain Preflight (Blender 5.x + FFmpeg)

Run with Blender headless:
  & "C:\\Program Files\\Blender Foundation\\Blender 5.3\\blender.exe" -b --factory-startup -P bloxframe_preflight.py
"""

import json
import os
import shutil
import subprocess
import sys

try:
    import bpy
except ImportError:
    bpy = None


def check_cmd(name):
    path = shutil.which(name)
    if not path:
        return {"found": False, "path": None, "version": None}
    try:
        out = subprocess.check_output([path, "-version"], stderr=subprocess.STDOUT, text=True, timeout=5)
        first_line = out.splitlines()[0].strip() if out else ""
    except Exception as exc:
        first_line = str(exc)
    return {"found": True, "path": path, "version": first_line}


def check_blender_gpu():
    info = {
        "version": bpy.app.version_string,
        "engines": [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items],
        "recommended_fast_engine": "BLENDER_EEVEE",
        "cycles_backends": [],
        "recommended_cycles_backend": "CPU",
        "devices": [],
    }
    if "BLENDER_EEVEE" not in info["engines"] and "BLENDER_EEVEE_NEXT" in info["engines"]:
        info["recommended_fast_engine"] = "BLENDER_EEVEE_NEXT"

    if "cycles" in bpy.context.preferences.addons:
        prefs = bpy.context.preferences.addons["cycles"].preferences
        available_backends = []
        for backend in ("CUDA", "OPTIX", "HIP", "ONEAPI", "METAL"):
            try:
                prefs.compute_device_type = backend
                prefs.get_devices()
                gpu_devs = [d for d in prefs.devices if d.type == backend]
                if gpu_devs:
                    available_backends.append(backend)
                    for d in gpu_devs:
                        info["devices"].append({"name": d.name, "type": d.type, "use": bool(d.use)})
            except Exception:
                pass
        # Also record CPU
        try:
            prefs.get_devices()
            for d in prefs.devices:
                if d.type == "CPU":
                    info["devices"].append({"name": d.name, "type": d.type, "use": bool(d.use)})
        except Exception:
            pass
        info["cycles_backends"] = available_backends
        # Prefer CUDA over OPTIX on Windows unless verified driver supports OptiX cleanly
        for preferred in ("CUDA", "METAL", "HIP", "ONEAPI", "OPTIX"):
            if preferred in available_backends:
                info["recommended_cycles_backend"] = preferred
                break
    return info


def main():
    report = {
        "os": os.name,
        "python": sys.version.split()[0],
        "ffmpeg": check_cmd("ffmpeg"),
        "ffprobe": check_cmd("ffprobe"),
        "blender": check_blender_gpu() if bpy is not None else {"found": False, "note": "Run inside blender -b -P"},
    }
    disk = shutil.disk_usage(os.getcwd())
    report["disk_free_gb"] = round(disk.free / (1024 ** 3), 2)
    print("=== BLOCKFRAME PREFLIGHT REPORT ===")
    print(json.dumps(report, indent=2))

    ok_blender = bpy is not None
    ok_ffmpeg = report["ffmpeg"]["found"] and report["ffprobe"]["found"]
    if ok_blender and ok_ffmpeg:
        print("STATUS: READY")
    else:
        print("STATUS: MISSING_REQUIREMENTS")
        sys.exit(1)


if __name__ == "__main__":
    main()
