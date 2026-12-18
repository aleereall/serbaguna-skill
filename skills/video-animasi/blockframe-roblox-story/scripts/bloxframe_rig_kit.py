"""
BlockFrame Academy - Reusable Blender 5.3 Roblox-Style 3D Rig, World & Camera Kit

Provides:
- Consistent blocky Roblox-inspired 3D character rigs (reusable across every scene)
  with 7 swappable facial expressions (neutral, happy, sad, scared, shocked, angry, suspicious)
  and clean pivot-based limbs (head, torso, arms, legs) for natural keyframe animation.
- 6 atmospheric 5-layer world presets inspired by BlockFrame Academy's curriculum & loops:
  bright_city, rainy_mystery_street, pill_auditorium, backroom_town, bunker_corridor, aurora_winter_town.
- Cinematic 9:16 vertical camera presets (wide, aerial, medium, closeup, push_in, track)
  with close-up clip_start safety.
- Blender 5.3 EEVEE / Cycles CUDA GPU render helpers + PNG sequence frame-range rendering.

Quick test / preview render:
  & "C:\\Program Files\\Blender Foundation\\Blender 5.3\\blender.exe" -b --factory-startup -P bloxframe_rig_kit.py -- --demo-preview C:\\path\\to\\out
"""

import argparse
import math
import os
import sys

import bpy
from mathutils import Euler, Vector


# ---------------------------------------------------------------------------
# Color & Material Helpers
# ---------------------------------------------------------------------------

def hex_to_rgba(hex_str, alpha=1.0):
    s = hex_str.lstrip("#")
    r = int(s[0:2], 16) / 255.0
    g = int(s[2:4], 16) / 255.0
    b = int(s[4:6], 16) / 255.0
    # Convert sRGB hex to linear for Blender shaders
    def to_lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return (to_lin(r), to_lin(g), to_lin(b), alpha)


def make_mat(name, color_hex, roughness=0.42, metallic=0.0, emission_hex=None, emission_strength=0.0):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name=name)
    if bpy.app.version < (5, 0, 0):
        mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    if bsdf is None:
        bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = hex_to_rgba(color_hex)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    if emission_hex and emission_strength > 0.0:
        if "Emission Color" in bsdf.inputs:
            bsdf.inputs["Emission Color"].default_value = hex_to_rgba(emission_hex)
            bsdf.inputs["Emission Strength"].default_value = emission_strength
    return mat


def add_box(name, size_xyz, location_xyz, mat, parent=None, bevel=0.04, collection=None):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=location_xyz)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = (size_xyz[0], size_xyz[1], size_xyz[2])
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel > 0:
        mod = obj.modifiers.new("Bevel", "BEVEL")
        mod.width = bevel
        mod.segments = 2
    if mat:
        obj.data.materials.append(mat)
    if parent:
        obj.parent = parent
    if collection is not None:
        for col in list(obj.users_collection):
            col.objects.unlink(obj)
        collection.objects.link(obj)
    return obj


def add_cylinder(name, radius, depth, location_xyz, mat, parent=None, vertices=24, collection=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=location_xyz)
    obj = bpy.context.active_object
    obj.name = name
    if mat:
        obj.data.materials.append(mat)
    if parent:
        obj.parent = parent
    if collection is not None:
        for col in list(obj.users_collection):
            col.objects.unlink(obj)
        collection.objects.link(obj)
    return obj


def make_empty(name, location_xyz, parent=None, collection=None):
    emp = bpy.data.objects.new(name, None)
    emp.location = location_xyz
    target_col = collection or bpy.context.scene.collection
    target_col.objects.link(emp)
    if parent:
        emp.parent = parent
    return emp


# ---------------------------------------------------------------------------
# Starter Character Presets (Locked 6-Field Identity Specs)
# ---------------------------------------------------------------------------

CHARACTER_PRESETS = {
    "kai_hero": {
        "skin": "#F2C6A0",
        "hair_color": "#4A3222",
        "hair_style": "messy",
        "top_color": "#2563EB",
        "shirt_color": "#F8FAFC",
        "pants_color": "#1E293B",
        "shoe_color": "#E2E8F0",
        "accent_color": "#F8FAFC",
        "detail": "placket",
        "height_scale": 1.0,
        "default_expression": "neutral",
    },
    "max_rival": {
        "skin": "#F2C6A0",
        "hair_color": "#111827",
        "hair_style": "spiky",
        "top_color": "#DC2626",
        "shirt_color": "#374151",
        "pants_color": "#6B7280",
        "shoe_color": "#111827",
        "accent_color": "#F8FAFC",
        "detail": "sleeve_stripe",
        "height_scale": 1.0,
        "default_expression": "happy",
    },
    "mia_sister": {
        "skin": "#F5CCA8",
        "hair_color": "#5C3A21",
        "hair_style": "bob",
        "top_color": "#EC4899",
        "shirt_color": "#FCE7F3",
        "pants_color": "#1E3A8A",
        "shoe_color": "#F8FAFC",
        "accent_color": "#FDE047",
        "detail": "hoodie_pocket",
        "height_scale": 0.84,
        "default_expression": "shocked",
    },
    "director_gold": {
        "skin": "#F1C29B",
        "hair_color": "#0F172A",
        "hair_style": "slick",
        "top_color": "#F8FAFC",
        "shirt_color": "#F59E0B",
        "pants_color": "#1E293B",
        "shoe_color": "#0F172A",
        "accent_color": "#F59E0B",
        "detail": "epaulets",
        "height_scale": 1.06,
        "default_expression": "suspicious",
    },
    "scout_survivor": {
        "skin": "#E6B892",
        "hair_color": "#3E2723",
        "hair_style": "spiky",
        "top_color": "#65A30D",
        "shirt_color": "#1F2937",
        "pants_color": "#374151",
        "shoe_color": "#57361E",
        "accent_color": "#64748B",
        "detail": "backpack",
        "height_scale": 1.0,
        "default_expression": "scared",
    },
    "winter_traveler": {
        "skin": "#F2C6A0",
        "hair_color": "#4A3222",
        "hair_style": "beanie",
        "top_color": "#0F766E",
        "shirt_color": "#DC2626",
        "pants_color": "#1E3A8A",
        "shoe_color": "#1E293B",
        "accent_color": "#EF4444",
        "detail": "scarf",
        "height_scale": 0.98,
        "default_expression": "happy",
    },
}


# ---------------------------------------------------------------------------
# Reusable Blocky Roblox Character Builder (1 Blender unit ~ 1 stud)
# Character faces -Y (standard Blender front camera view at -Y looking +Y)
# Total adult height ~ 5.0 units (feet at Z=0, top of head ~ Z=5.0)
# ---------------------------------------------------------------------------

def create_character(name, preset="kai_hero", overrides=None, location=(0.0, 0.0, 0.0), rot_z_deg=0.0):
    spec = dict(CHARACTER_PRESETS.get(preset, CHARACTER_PRESETS["kai_hero"]))
    if overrides:
        spec.update(overrides)

    col = bpy.data.collections.new(f"Char_{name}")
    bpy.context.scene.collection.children.link(col)

    root = make_empty(f"{name}_Root", location, collection=col)
    root.rotation_euler = Euler((0.0, 0.0, math.radians(rot_z_deg)), "XYZ")
    s = spec["height_scale"]
    root.scale = (s, s, s)

    m_skin = make_mat(f"{name}_Skin", spec["skin"], roughness=0.48)
    m_hair = make_mat(f"{name}_Hair", spec["hair_color"], roughness=0.55)
    m_top = make_mat(f"{name}_Top", spec["top_color"], roughness=0.52)
    m_shirt = make_mat(f"{name}_Shirt", spec["shirt_color"], roughness=0.50)
    m_pants = make_mat(f"{name}_Pants", spec["pants_color"], roughness=0.58)
    m_shoe = make_mat(f"{name}_Shoe", spec["shoe_color"], roughness=0.45)
    m_accent = make_mat(f"{name}_Accent", spec["accent_color"], roughness=0.35, metallic=0.2 if spec["detail"] == "epaulets" else 0.0)
    m_black = make_mat("BF_FaceInk", "#111827", roughness=0.30)
    m_white = make_mat("BF_EyeWhite", "#FFFFFF", roughness=0.20)
    m_mouth_red = make_mat("BF_MouthInner", "#7F1D1D", roughness=0.40)

    # Torso pivot at pelvis/waist Z=2.0
    torso_piv = make_empty(f"{name}_TorsoPivot", (0.0, 0.0, 2.0), parent=root, collection=col)
    add_box(f"{name}_Torso", (2.0, 1.0, 2.0), (0.0, 0.0, 1.0), m_top, parent=torso_piv, bevel=0.06, collection=col)

    # Outfit details
    detail = spec.get("detail", "placket")
    if detail == "placket":
        add_box(f"{name}_InnerShirt", (0.55, 1.04, 1.98), (0.0, -0.01, 1.0), m_shirt, parent=torso_piv, bevel=0.02, collection=col)
    elif detail == "hoodie_pocket":
        add_box(f"{name}_Pocket", (1.25, 0.16, 0.55), (0.0, -0.52, 0.45), m_shirt, parent=torso_piv, bevel=0.03, collection=col)
    elif detail == "epaulets":
        add_box(f"{name}_Trim", (0.28, 1.04, 1.98), (0.0, -0.01, 1.0), m_accent, parent=torso_piv, bevel=0.02, collection=col)
        add_box(f"{name}_EpL", (0.62, 1.06, 0.14), (-0.75, 0.0, 2.04), m_accent, parent=torso_piv, bevel=0.02, collection=col)
        add_box(f"{name}_EpR", (0.62, 1.06, 0.14), (0.75, 0.0, 2.04), m_accent, parent=torso_piv, bevel=0.02, collection=col)
    elif detail == "backpack":
        add_box(f"{name}_Vest", (2.06, 1.04, 1.85), (0.0, 0.0, 1.02), m_shirt, parent=torso_piv, bevel=0.04, collection=col)
        add_box(f"{name}_Backpack", (1.35, 0.55, 1.45), (0.0, 0.72, 1.05), m_accent, parent=torso_piv, bevel=0.06, collection=col)
    elif detail == "scarf":
        add_box(f"{name}_ScarfRing", (1.45, 1.15, 0.34), (0.0, 0.0, 1.96), m_accent, parent=torso_piv, bevel=0.05, collection=col)
        add_box(f"{name}_ScarfTail", (0.36, 0.18, 0.85), (0.35, -0.56, 1.45), m_accent, parent=torso_piv, bevel=0.03, collection=col)

    # Legs (pivoted at hips Z=2.0)
    leg_l = make_empty(f"{name}_LegL", (-0.52, 0.0, 2.0), parent=root, collection=col)
    leg_r = make_empty(f"{name}_LegR", (0.52, 0.0, 2.0), parent=root, collection=col)
    for side, piv in (("L", leg_l), ("R", leg_r)):
        add_box(f"{name}_LegMesh_{side}", (0.94, 0.96, 1.72), (0.0, 0.0, -0.86), m_pants, parent=piv, bevel=0.05, collection=col)
        add_box(f"{name}_Shoe_{side}", (0.98, 1.08, 0.30), (0.0, -0.04, -1.85), m_shoe, parent=piv, bevel=0.04, collection=col)

    # Arms (pivoted at shoulders, attached to torso)
    arm_l = make_empty(f"{name}_ArmL", (-1.50, 0.0, 1.80), parent=torso_piv, collection=col)
    arm_r = make_empty(f"{name}_ArmR", (1.50, 0.0, 1.80), parent=torso_piv, collection=col)
    for side, piv in (("L", arm_l), ("R", arm_r)):
        add_box(f"{name}_ArmUpper_{side}", (0.92, 0.92, 1.55), (0.0, 0.0, -0.62), m_top, parent=piv, bevel=0.05, collection=col)
        add_box(f"{name}_Hand_{side}", (0.86, 0.86, 0.44), (0.0, 0.0, -1.60), m_skin, parent=piv, bevel=0.05, collection=col)
        if detail == "sleeve_stripe":
            add_box(f"{name}_Stripe_{side}", (0.96, 0.20, 1.35), (0.0, 0.0, -0.62), m_accent, parent=piv, bevel=0.01, collection=col)

    # Head (pivoted at neck Z=2.02 above torso_piv) + subtle neck connector
    head_piv = make_empty(f"{name}_HeadPivot", (0.0, 0.0, 2.02), parent=torso_piv, collection=col)
    add_cylinder(f"{name}_Neck", 0.36, 0.24, (0.0, 0.0, 0.08), m_skin, parent=head_piv, vertices=16, collection=col)
    add_box(f"{name}_Head", (1.18, 1.12, 1.18), (0.0, 0.0, 0.64), m_skin, parent=head_piv, bevel=0.18, collection=col)

    # Hair style
    hs = spec.get("hair_style", "messy")
    if hs == "beanie":
        add_box(f"{name}_Beanie", (1.28, 1.22, 0.55), (0.0, 0.0, 1.18), m_accent, parent=head_piv, bevel=0.14, collection=col)
        add_box(f"{name}_BeaniePom", (0.34, 0.34, 0.28), (0.0, 0.0, 1.50), m_accent, parent=head_piv, bevel=0.10, collection=col)
        add_box(f"{name}_HairBack", (1.22, 0.30, 0.65), (0.0, 0.50, 0.72), m_hair, parent=head_piv, bevel=0.06, collection=col)
    elif hs == "bob":
        add_box(f"{name}_HairTop", (1.28, 1.24, 0.42), (0.0, 0.04, 1.15), m_hair, parent=head_piv, bevel=0.10, collection=col)
        add_box(f"{name}_HairBack", (1.30, 0.38, 1.18), (0.0, 0.48, 0.62), m_hair, parent=head_piv, bevel=0.08, collection=col)
        add_box(f"{name}_HairSideL", (0.24, 0.85, 1.05), (-0.60, 0.14, 0.60), m_hair, parent=head_piv, bevel=0.06, collection=col)
        add_box(f"{name}_HairSideR", (0.24, 0.85, 1.05), (0.60, 0.14, 0.60), m_hair, parent=head_piv, bevel=0.06, collection=col)
    elif hs == "spiky":
        add_box(f"{name}_HairCap", (1.26, 1.22, 0.34), (0.0, 0.02, 1.18), m_hair, parent=head_piv, bevel=0.06, collection=col)
        add_box(f"{name}_HairBack", (1.24, 0.28, 0.72), (0.0, 0.50, 0.78), m_hair, parent=head_piv, bevel=0.05, collection=col)
        for idx, sx in enumerate((-0.38, 0.0, 0.38)):
            spike = add_box(f"{name}_Spike_{idx}", (0.30, 0.34, 0.34), (sx, -0.10, 1.40), m_hair, parent=head_piv, bevel=0.04, collection=col)
            spike.rotation_euler = Euler((math.radians(-18), 0.0, math.radians((idx - 1) * 14)), "XYZ")
    elif hs == "slick":
        add_box(f"{name}_HairSlick", (1.26, 1.24, 0.36), (0.0, 0.06, 1.18), m_hair, parent=head_piv, bevel=0.10, collection=col)
        add_box(f"{name}_HairBack", (1.24, 0.28, 0.78), (0.0, 0.52, 0.76), m_hair, parent=head_piv, bevel=0.05, collection=col)
    else:  # messy
        add_box(f"{name}_HairTop", (1.28, 1.22, 0.36), (0.0, 0.02, 1.22), m_hair, parent=head_piv, bevel=0.07, collection=col)
        add_box(f"{name}_HairBack", (1.24, 0.28, 0.74), (0.0, 0.50, 0.80), m_hair, parent=head_piv, bevel=0.05, collection=col)
        add_box(f"{name}_FringeL", (0.42, 0.16, 0.16), (-0.28, -0.56, 1.12), m_hair, parent=head_piv, bevel=0.03, collection=col)
        add_box(f"{name}_FringeR", (0.36, 0.16, 0.14), (0.26, -0.56, 1.13), m_hair, parent=head_piv, bevel=0.03, collection=col)

    # Expressive face parts on front face (y = -0.57)
    eye_l = add_box(f"{name}_EyeL", (0.14, 0.05, 0.20), (-0.24, -0.57, 0.70), m_black, parent=head_piv, bevel=0.02, collection=col)
    eye_r = add_box(f"{name}_EyeR", (0.14, 0.05, 0.20), (0.24, -0.57, 0.70), m_black, parent=head_piv, bevel=0.02, collection=col)
    # Tiny white eye highlights parented to eyes so they track eye scale cleanly
    add_box(f"{name}_GlintL", (0.05, 0.02, 0.05), (0.03, -0.03, 0.05), m_white, parent=eye_l, bevel=0.0, collection=col)
    add_box(f"{name}_GlintR", (0.05, 0.02, 0.05), (0.03, -0.03, 0.05), m_white, parent=eye_r, bevel=0.0, collection=col)

    brow_l = add_box(f"{name}_BrowL", (0.24, 0.05, 0.06), (-0.24, -0.58, 0.90), m_hair, parent=head_piv, bevel=0.01, collection=col)
    brow_r = add_box(f"{name}_BrowR", (0.24, 0.05, 0.06), (0.24, -0.58, 0.90), m_hair, parent=head_piv, bevel=0.01, collection=col)

    mouth_line = add_box(f"{name}_MouthLine", (0.30, 0.05, 0.06), (0.0, -0.57, 0.36), m_black, parent=head_piv, bevel=0.01, collection=col)
    mouth_open = add_box(f"{name}_MouthOpen", (0.24, 0.06, 0.22), (0.0, -0.57, 0.35), m_mouth_red, parent=head_piv, bevel=0.04, collection=col)

    rig = {
        "name": name,
        "collection": col,
        "root": root,
        "torso": torso_piv,
        "head": head_piv,
        "arm_l": arm_l,
        "arm_r": arm_r,
        "leg_l": leg_l,
        "leg_r": leg_r,
        "eye_l": eye_l,
        "eye_r": eye_r,
        "brow_l": brow_l,
        "brow_r": brow_r,
        "mouth_line": mouth_line,
        "mouth_open": mouth_open,
    }
    set_expression(rig, spec.get("default_expression", "neutral"), frame=None)
    return rig


def set_expression(rig, mood="neutral", frame=None):
    """Apply truthful facial expressions (Lesson 7) and optionally keyframe them."""
    presets = {
        # (brow_l_deg, brow_r_deg, brow_z, eye_sz, mouth_line_scale_z, mouth_open_scale_xyz)
        "neutral":    (0, 0, 0.88, 1.0, 1.0, (0.01, 0.01, 0.01)),
        "happy":      (8, -8, 0.91, 1.0, 1.2, (1.15, 1.0, 0.55)),
        "sad":        (-18, 18, 0.86, 0.9, 1.0, (0.01, 0.01, 0.01)),
        "scared":     (-22, 22, 0.93, 1.25, 0.01, (0.95, 1.0, 1.15)),
        "shocked":    (12, -12, 0.96, 1.35, 0.01, (1.10, 1.0, 1.35)),
        "angry":      (22, -22, 0.84, 0.85, 1.2, (0.01, 0.01, 0.01)),
        "suspicious": (14, -4, 0.86, 0.72, 1.0, (0.01, 0.01, 0.01)),
    }
    bl_d, br_d, bz, eye_sz, ml_sz, mo_s = presets.get(mood, presets["neutral"])

    rig["brow_l"].rotation_euler = Euler((0.0, math.radians(bl_d), 0.0), "XYZ")
    rig["brow_r"].rotation_euler = Euler((0.0, math.radians(br_d), 0.0), "XYZ")
    rig["brow_l"].location.z = bz
    rig["brow_r"].location.z = bz
    rig["eye_l"].scale.z = eye_sz
    rig["eye_r"].scale.z = eye_sz
    rig["mouth_line"].scale = (0.001, 0.001, 0.001) if ml_sz <= 0.05 else (1.0, 1.0, ml_sz)
    rig["mouth_open"].scale = mo_s

    if frame is not None:
        for obj in (rig["brow_l"], rig["brow_r"], rig["eye_l"], rig["eye_r"], rig["mouth_line"], rig["mouth_open"]):
            obj.keyframe_insert(data_path="location", frame=frame)
            obj.keyframe_insert(data_path="rotation_euler", frame=frame)
            obj.keyframe_insert(data_path="scale", frame=frame)


def pose_character(rig, frame, arm_l_x=0, arm_r_x=0, leg_l_x=0, leg_r_x=0, head_xyz=(0, 0, 0), torso_x=0, root_loc=None, root_rot_z=None):
    """Keyframe clean pivot poses in degrees."""
    rig["arm_l"].rotation_euler = Euler((math.radians(arm_l_x), 0.0, 0.0), "XYZ")
    rig["arm_r"].rotation_euler = Euler((math.radians(arm_r_x), 0.0, 0.0), "XYZ")
    rig["leg_l"].rotation_euler = Euler((math.radians(leg_l_x), 0.0, 0.0), "XYZ")
    rig["leg_r"].rotation_euler = Euler((math.radians(leg_r_x), 0.0, 0.0), "XYZ")
    rig["torso"].rotation_euler = Euler((math.radians(torso_x), 0.0, 0.0), "XYZ")
    rig["head"].rotation_euler = Euler(tuple(math.radians(a) for a in head_xyz), "XYZ")

    for k in ("arm_l", "arm_r", "leg_l", "leg_r", "torso", "head"):
        rig[k].keyframe_insert(data_path="rotation_euler", frame=frame)
    if root_loc is not None:
        rig["root"].location = root_loc
        rig["root"].keyframe_insert(data_path="location", frame=frame)
    if root_rot_z is not None:
        rig["root"].rotation_euler = Euler((0.0, 0.0, math.radians(root_rot_z)), "XYZ")
        rig["root"].keyframe_insert(data_path="rotation_euler", frame=frame)


# ---------------------------------------------------------------------------
# Atmospheric 5-Layer World Presets (Lesson 6 + Example Loop Aesthetics)
# ---------------------------------------------------------------------------

def set_world_sky(color_hex, strength=0.6):
    world = bpy.context.scene.world
    if world is None:
        world = bpy.data.worlds.new("World")
        bpy.context.scene.world = world
    if bpy.app.version < (5, 0, 0):
        world.use_nodes = True
    nt = world.node_tree
    nt.nodes.clear()
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Color"].default_value = hex_to_rgba(color_hex)
    bg.inputs["Strength"].default_value = strength
    out = nt.nodes.new("ShaderNodeOutputWorld")
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])


def add_light(name, ltype, energy, color_hex, loc, rot_deg=(0, 0, 0), size=2.0, collection=None):
    ldata = bpy.data.lights.new(name=name, type=ltype)
    ldata.energy = energy
    ldata.color = hex_to_rgba(color_hex)[:3]
    if ltype == "AREA":
        ldata.size = size
    elif ltype == "POINT":
        ldata.shadow_soft_size = size
    obj = bpy.data.objects.new(name, ldata)
    obj.location = loc
    obj.rotation_euler = Euler(tuple(math.radians(a) for a in rot_deg), "XYZ")
    col = collection or bpy.context.scene.collection
    col.objects.link(obj)
    return obj


def build_world_preset(preset="rainy_mystery_street"):
    """Build a detailed, depth-rich blocky 3D environment (never an empty void)."""
    col = bpy.data.collections.new(f"World_{preset}")
    bpy.context.scene.collection.children.link(col)

    if preset == "bright_city":
        set_world_sky("#60A5FA", 1.1)
        m_road = make_mat("W_Road", "#1E293B", roughness=0.65)
        m_walk = make_mat("W_Sidewalk", "#CBD5E1", roughness=0.75)
        m_line = make_mat("W_YellowLine", "#FACC15", roughness=0.45)
        m_glass = make_mat("W_SkyGlass", "#7DD3FC", roughness=0.18, emission_hex="#BAE6FD", emission_strength=0.4)
        add_box("Road", (14.0, 90.0, 0.2), (0, 20, -0.1), m_road, bevel=0.0, collection=col)
        add_box("WalkL", (6.0, 90.0, 0.35), (-10.0, 20, 0.05), m_walk, bevel=0.02, collection=col)
        add_box("WalkR", (6.0, 90.0, 0.35), (10.0, 20, 0.05), m_walk, bevel=0.02, collection=col)
        for y in range(-10, 60, 6):
            add_box(f"Dash_{y}", (0.35, 2.8, 0.05), (0, y, 0.01), m_line, bevel=0.0, collection=col)
        palette = ("#DBEAFE", "#FCE7F3", "#FEF3C7", "#DCFCE7", "#E0E7FF")
        for idx, y in enumerate(range(-6, 56, 10)):
            for side_i, sx in enumerate((-17.0, 17.0)):
                h = 12.0 + ((idx * 3 + side_i * 5) % 9)
                mb = make_mat(f"W_Bldg_{idx}_{side_i}", palette[(idx + side_i) % len(palette)], roughness=0.6)
                add_box(f"Bldg_{idx}_{side_i}", (8.5, 9.0, h), (sx, y, h / 2), mb, bevel=0.06, collection=col)
                for wz in (3.5, 7.0, 10.5):
                    if wz < h - 1.5:
                        wx = sx + (4.35 if sx < 0 else -4.35)
                        for wy_off in (-2.4, 0.0, 2.4):
                            add_box(f"Win_{idx}_{side_i}_{wz}_{wy_off}", (0.12, 1.5, 1.8), (wx, y + wy_off, wz), m_glass, bevel=0.0, collection=col)
        # Distant skyline towers
        for ti, tx in enumerate((-14, -5, 4, 13)):
            add_box(f"Tower_{ti}", (6.5, 6.5, 34 + ti * 5), (tx, 68, 17 + ti * 2.5), m_glass, bevel=0.05, collection=col)
        add_light("SunKey", "SUN", 3.2, "#FFFBEB", (12, -10, 25), (45, 15, -35), collection=col)

    elif preset == "bunker_corridor":
        set_world_sky("#090D16", 0.15)
        m_floor = make_mat("W_BunkerFloor", "#1E293B", roughness=0.22, metallic=0.25)
        m_wall = make_mat("W_BunkerWall", "#334155", roughness=0.55, metallic=0.15)
        m_rib = make_mat("W_BunkerRib", "#475569", roughness=0.45, metallic=0.35)
        m_haz = make_mat("W_Hazard", "#EAB308", roughness=0.4)
        m_vault = make_mat("W_VaultMetal", "#475569", roughness=0.30, metallic=0.70)
        m_glow = make_mat("W_CyanGlow", "#67E8F9", emission_hex="#67E8F9", emission_strength=4.5)
        m_lamp = make_mat("W_Lamp", "#FFFFFF", emission_hex="#FEF3C7", emission_strength=6.0)
        add_box("Floor", (10.0, 48.0, 0.2), (0, 14, -0.1), m_floor, bevel=0.0, collection=col)
        add_box("Ceiling", (10.0, 48.0, 0.3), (0, 14, 9.2), m_wall, bevel=0.0, collection=col)
        add_box("WallL", (0.6, 48.0, 9.5), (-5.2, 14, 4.6), m_wall, bevel=0.0, collection=col)
        add_box("WallR", (0.6, 48.0, 9.5), (5.2, 14, 4.6), m_wall, bevel=0.0, collection=col)
        add_box("BackWall", (11.0, 0.8, 9.5), (0, 34, 4.6), m_wall, bevel=0.0, collection=col)
        for y in range(-2, 34, 5):
            add_box(f"RibL_{y}", (0.7, 0.7, 9.2), (-4.7, y, 4.6), m_rib, bevel=0.03, collection=col)
            add_box(f"RibR_{y}", (0.7, 0.7, 9.2), (4.7, y, 4.6), m_rib, bevel=0.03, collection=col)
            add_box(f"Beam_{y}", (9.8, 0.6, 0.5), (0, y, 8.9), m_rib, bevel=0.02, collection=col)
            add_box(f"Lamp_{y}", (1.4, 0.8, 0.15), (0, y + 2.5, 8.95), m_lamp, bevel=0.02, collection=col)
            add_light(f"Pt_{y}", "POINT", 240, "#E0F2FE", (0, y + 2.5, 8.2), size=0.8, collection=col)
        # Circular vault door at back
        vdoor = add_cylinder("VaultDoor", 3.6, 0.8, (0, 33.4, 3.8), m_vault, collection=col)
        vdoor.rotation_euler = Euler((math.radians(90), 0, 0), "XYZ")
        vring = add_cylinder("VaultGlow", 3.85, 0.3, (0, 33.6, 3.8), m_glow, collection=col)
        vring.rotation_euler = Euler((math.radians(90), 0, 0), "XYZ")
        add_box("VaultWheel1", (2.6, 0.25, 0.32), (0, 32.9, 3.8), m_haz, bevel=0.03, collection=col)
        add_box("VaultWheel2", (0.32, 0.25, 2.6), (0, 32.9, 3.8), m_haz, bevel=0.03, collection=col)
        add_light("HeroFill", "AREA", 180, "#38BDF8", (0, -3, 6.2), (55, 0, 0), size=3.0, collection=col)

    else:  # Default: rainy_mystery_street (also works great for pill_auditorium / midnight mystery)
        set_world_sky("#0B1120", 0.22)
        m_asphalt = make_mat("W_WetAsphalt", "#0F172A", roughness=0.16, metallic=0.12)
        m_walk = make_mat("W_DarkWalk", "#1E293B", roughness=0.45)
        m_bldg = make_mat("W_DarkBldg", "#1E293B", roughness=0.65)
        m_bldg2 = make_mat("W_SlateBldg", "#273449", roughness=0.62)
        m_win_warm = make_mat("W_WinWarm", "#FBBF24", emission_hex="#F59E0B", emission_strength=3.8)
        m_win_cool = make_mat("W_WinCool", "#38BDF8", emission_hex="#0EA5E9", emission_strength=2.8)
        m_pole = make_mat("W_Pole", "#334155", roughness=0.4, metallic=0.5)
        m_lamp_glow = make_mat("W_StreetGlow", "#BAE6FD", emission_hex="#38BDF8", emission_strength=7.5)
        m_neon_open = make_mat("W_NeonOpen", "#FDE047", emission_hex="#F59E0B", emission_strength=6.5)

        add_box("Street", (11.0, 80.0, 0.2), (0, 20, -0.1), m_asphalt, bevel=0.0, collection=col)
        add_box("SidewalkL", (4.5, 80.0, 0.35), (-7.7, 20, 0.05), m_walk, bevel=0.02, collection=col)
        add_box("SidewalkR", (4.5, 80.0, 0.35), (7.7, 20, 0.05), m_walk, bevel=0.02, collection=col)

        for idx, y in enumerate(range(-4, 52, 8)):
            for si, sx in enumerate((-13.5, 13.5)):
                h = 15.0 + ((idx * 4 + si * 3) % 10)
                bm = m_bldg if (idx + si) % 2 == 0 else m_bldg2
                add_box(f"Apt_{idx}_{si}", (7.6, 7.4, h), (sx, y, h / 2), bm, bevel=0.05, collection=col)
                wx = sx + (3.85 if sx < 0 else -3.85)
                for wz in (3.2, 6.2, 9.2, 12.2):
                    if wz < h - 1.5:
                        for wy_off in (-2.0, 0.0, 2.0):
                            if (idx + int(wz) + int(wy_off) + si) % 3 != 0:
                                wm = m_win_warm if (idx + int(wz)) % 2 == 0 else m_win_cool
                                add_box(f"W_{idx}_{si}_{wz}_{wy_off}", (0.10, 1.1, 1.45), (wx, y + wy_off, wz), wm, bevel=0.0, collection=col)
            # Streetlamps every 12 units
            if idx % 2 == 0:
                for si, lx in enumerate((-5.8, 5.8)):
                    add_box(f"Pole_{idx}_{si}", (0.22, 0.22, 7.6), (lx, y, 3.8), m_pole, bevel=0.02, collection=col)
                    arm_x = lx + (0.9 if lx < 0 else -0.9)
                    add_box(f"LampArm_{idx}_{si}", (1.8, 0.20, 0.20), (arm_x, y, 7.5), m_pole, bevel=0.02, collection=col)
                    bulb_x = lx + (1.6 if lx < 0 else -1.6)
                    add_box(f"Bulb_{idx}_{si}", (0.65, 0.40, 0.16), (bulb_x, y, 7.35), m_lamp_glow, bevel=0.02, collection=col)
                    add_light(f"SLight_{idx}_{si}", "POINT", 320, "#7DD3FC", (bulb_x, y, 6.8), size=0.6, collection=col)

        # Warm glowing shop sign accent on right building for rich warm/cool contrast
        add_box("ShopSign", (0.25, 2.8, 1.0), (9.5, 10.0, 4.6), m_neon_open, bevel=0.04, collection=col)
        add_light("SignGlow", "POINT", 240, "#FBBF24", (8.2, 10.0, 4.6), size=0.8, collection=col)

        # Background skyline towers closing horizon
        for ti, tx in enumerate((-9.0, -3.0, 3.5, 9.5)):
            th = 26 + (ti % 3) * 7
            add_box(f"FarTower_{ti}", (5.2, 5.2, th), (tx, 58, th / 2), m_bldg, bevel=0.04, collection=col)

        # Clean cinematic 3-point hero lighting (cool moonlight rim + warm key)
        add_light("HeroKeyWarm", "AREA", 260, "#FFE4B5", (-4.5, -6.0, 6.5), (52, 0, -32), size=3.2, collection=col)
        add_light("HeroRimCool", "AREA", 380, "#38BDF8", (4.0, 6.0, 7.0), (-55, 0, 150), size=3.5, collection=col)
        add_light("MoonFill", "SUN", 0.35, "#93C5FD", (0, 0, 20), (35, 10, 25), collection=col)

    return col


# ---------------------------------------------------------------------------
# Cinematic 9:16 Camera & Blender 5.3 Render Configuration
# ---------------------------------------------------------------------------

def setup_camera_shot(name, location, target_xyz, lens_mm=38.0, clip_start=0.03):
    cam_data = bpy.data.cameras.new(name)
    cam_data.lens = lens_mm
    cam_data.clip_start = clip_start
    cam_data.clip_end = 400.0
    cam_obj = bpy.data.objects.new(name, cam_data)
    bpy.context.scene.collection.objects.link(cam_obj)
    cam_obj.location = Vector(location)
    direction = Vector(target_xyz) - cam_obj.location
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.camera = cam_obj
    return cam_obj


def configure_render(width=1080, height=1920, fps=30, engine="BLENDER_EEVEE", samples=32, cycles_backend="CUDA", output_prefix="//out/frames/frame_"):
    scene = bpy.context.scene
    avail = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]
    if engine == "BLENDER_EEVEE" and "BLENDER_EEVEE" not in avail and "BLENDER_EEVEE_NEXT" in avail:
        engine = "BLENDER_EEVEE_NEXT"
    scene.render.engine = engine
    scene.render.resolution_x = width
    scene.render.resolution_y = height
    scene.render.resolution_percentage = 100
    scene.render.fps = fps
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = output_prefix
    scene.render.use_overwrite = False

    # Color management for punchy stylized look
    scene.view_settings.view_transform = "AgX" if "AgX" in [i.identifier for i in scene.view_settings.bl_rna.properties["view_transform"].enum_items] else "Filmic"
    try:
        scene.view_settings.look = "AgX - Punchy"
    except Exception:
        pass

    if "EEVEE" in engine:
        if hasattr(scene.eevee, "taa_render_samples"):
            scene.eevee.taa_render_samples = samples
    elif engine == "CYCLES":
        scene.cycles.samples = samples
        scene.cycles.use_denoising = True
        scene.cycles.use_adaptive_sampling = True
        scene.cycles.adaptive_threshold = 0.03
        scene.cycles.max_bounces = 4
        scene.cycles.diffuse_bounces = 2
        scene.cycles.glossy_bounces = 2
        try:
            prefs = bpy.context.preferences.addons["cycles"].preferences
            prefs.compute_device_type = cycles_backend
            prefs.get_devices()
            for d in prefs.devices:
                d.use = (d.type == cycles_backend)
            scene.cycles.device = "GPU"
        except Exception:
            scene.cycles.device = "CPU"


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def render_demo_preview(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    clear_scene()
    build_world_preset("rainy_mystery_street")
    kai = create_character("Kai", preset="kai_hero", location=(-1.1, 1.5, 0.0), rot_z_deg=-14)
    set_expression(kai, "scared")
    pose_character(kai, frame=1, arm_l_x=18, arm_r_x=-25, head_xyz=(4, 0, 12))

    max_c = create_character("Max", preset="max_rival", location=(1.3, 3.0, 0.0), rot_z_deg=18)
    set_expression(max_c, "suspicious")
    pose_character(max_c, frame=1, arm_l_x=-10, arm_r_x=32, head_xyz=(0, 0, -15))

    configure_render(width=540, height=960, fps=30, engine="BLENDER_EEVEE", samples=24)

    # Preview 1: Medium dramatic street shot
    setup_camera_shot("Cam_Street", (0.2, -7.2, 3.3), (0.0, 2.2, 3.2), lens_mm=34.0)
    p1 = os.path.join(out_dir, "preview_street_medium.png")
    bpy.context.scene.render.filepath = p1
    bpy.context.scene.render.use_overwrite = True
    bpy.ops.render.render(write_still=True)

    # Preview 2: Emotional close-up expression test
    setup_camera_shot("Cam_CloseUp", (-0.8, -2.4, 4.35), (-1.1, 1.5, 4.45), lens_mm=58.0, clip_start=0.03)
    p2 = os.path.join(out_dir, "preview_hero_closeup.png")
    bpy.context.scene.render.filepath = p2
    bpy.ops.render.render(write_still=True)

    print("DEMO_PREVIEWS_SAVED:", p1, p2)


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser(description="BlockFrame Blender 5.3 Rig & World Kit")
    parser.add_argument("--demo-preview", help="Render 2 test preview stills into this output directory")
    args = parser.parse_args(argv)
    if args.demo_preview:
        render_demo_preview(args.demo_preview)
    else:
        print("bloxframe_rig_kit ready. Import in your build_movie.py or pass -- --demo-preview <dir>")


if __name__ == "__main__":
    main()
