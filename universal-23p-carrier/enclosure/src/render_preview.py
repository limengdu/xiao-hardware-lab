# render_preview.py: cad run render_preview.py [draft|final]
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

from cad.blender import load

MODE = sys.argv[1] if len(sys.argv) > 1 else "draft"
HERE = Path(__file__).resolve().parent
GLB_PATH = HERE.parent / "cache" / "assembly.glb"
OUT_DIR = HERE.parent.parent / "assets" / "renders"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def srgb_to_linear(hex_color: str) -> tuple[float, float, float, float]:
    h = hex_color.lstrip("#")
    vals = []
    for i in (0, 2, 4):
        c = int(h[i : i + 2], 16) / 255.0
        vals.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return (vals[0], vals[1], vals[2], 1.0)


def make_matte_material(name: str, hex_color: str, roughness: float = 0.48, metallic: float = 0.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = srgb_to_linear(hex_color)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    return mat


def apply_part_materials(model) -> None:
    mat_bottom = make_matte_material("pla_charcoal", "#2c3038", roughness=0.52)
    mat_divider = make_matte_material("pla_slate", "#525866", roughness=0.55)
    mat_top = make_matte_material("pla_light_gray", "#d8dce2", roughness=0.48)
    mat_screen_shell = make_matte_material("screen_bezel_white", "#f2f3f5", roughness=0.42)
    mat_glass = make_matte_material("screen_glass", "#0c0e12", roughness=0.06, metallic=0.1)
    if "Coat Weight" in mat_glass.node_tree.nodes["Principled BSDF"].inputs:
        mat_glass.node_tree.nodes["Principled BSDF"].inputs["Coat Weight"].default_value = 0.9

    for obj in bpy.data.objects:
        if obj.type != "MESH":
            continue
        lname = obj.name.lower()
        chain = [obj.name.lower()]
        p = obj.parent
        while p is not None:
            chain.append(p.name.lower())
            p = p.parent
        joined = "/".join(chain)
        if "bottom_shell" in joined:
            obj.data.materials.clear()
            obj.data.materials.append(mat_bottom)
        elif "divider_plate" in joined:
            obj.data.materials.clear()
            obj.data.materials.append(mat_divider)
        elif "top_frame" in joined:
            obj.data.materials.clear()
            obj.data.materials.append(mat_top)
        elif "ref_screen_glass" in joined or "glass" in lname:
            obj.data.materials.clear()
            obj.data.materials.append(mat_glass)
        elif "ref_screen_shell" in joined:
            obj.data.materials.clear()
            obj.data.materials.append(mat_screen_shell)


def setup_studio_scene(scene, center: Vector, size_len: float):
    # Clean light-neutral cyclorama background
    world = bpy.data.worlds.new("studio_world")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.93, 0.94, 0.96, 1.0)
    bg.inputs["Strength"].default_value = 0.85

    # Soft studio 3-point area lights anchored around model center
    aim = bpy.data.objects.new("aim", None)
    aim.location = center
    scene.collection.objects.link(aim)

    def add_area(name: str, offset: tuple[float, float, float], energy: float, sz: float, color=(1.0, 1.0, 1.0)):
        data = bpy.data.lights.new(name, "AREA")
        data.energy = energy
        data.size = sz
        data.color = color
        obj = bpy.data.objects.new(name, data)
        obj.location = center + Vector(offset) * size_len
        c = obj.constraints.new("TRACK_TO")
        c.target = aim
        c.track_axis = "TRACK_NEGATIVE_Z"
        c.up_axis = "UP_Y"
        scene.collection.objects.link(obj)
        return obj

    add_area("key", (1.8, -1.6, 2.2), energy=0.95, sz=0.22, color=(1.0, 0.98, 0.95))
    add_area("fill", (-2.1, -1.0, 1.1), energy=0.45, sz=0.28, color=(0.93, 0.96, 1.0))
    add_area("rim", (-0.8, 2.1, 1.4), energy=0.55, sz=0.24, color=(0.98, 0.99, 1.0))
    add_area("bottom_bounce", (1.2, -1.2, -2.0), energy=0.35, sz=0.28, color=(1.0, 0.99, 0.97))

    return aim


def render_view(scene, aim, center: Vector, size_len: float, direction: Vector, out_path: Path, up_hint="Z"):
    cam_data = bpy.data.cameras.new("camera")
    cam_data.lens = 75
    cam = bpy.data.objects.new("camera", cam_data)
    scene.collection.objects.link(cam)

    view = math.tan(cam_data.angle / 2) * min(1.0, scene.render.resolution_y / scene.render.resolution_x)
    dist = size_len / 2 / view * 1.18
    cam.location = center + direction.normalized() * dist
    c = cam.constraints.new("TRACK_TO")
    c.target = aim
    c.track_axis = "TRACK_NEGATIVE_Z"
    c.up_axis = "UP_Y"
    scene.camera = cam

    scene.render.filepath = str(out_path)
    bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(cam, do_unlink=True)
    bpy.data.cameras.remove(cam_data)


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    model = load(GLB_PATH)
    apply_part_materials(model)

    scene.render.resolution_x = 1440 if MODE == "final" else 1280
    scene.render.resolution_y = 1080 if MODE == "final" else 960
    scene.render.image_settings.file_format = "PNG"
    scene.view_settings.view_transform = "AgX"

    if MODE == "final":
        scene.render.engine = "CYCLES"
        prefs = bpy.context.preferences.addons["cycles"].preferences
        prefs.compute_device_type = "METAL"
        prefs.get_devices()
        for d in prefs.devices:
            d.use = True
        scene.cycles.device = "GPU"
        scene.cycles.samples = 48
        scene.cycles.use_denoising = True
    else:
        scene.render.engine = "BLENDER_EEVEE"

    aim = setup_studio_scene(scene, model.center, model.size.length)

    render_view(
        scene,
        aim,
        model.center,
        model.size.length,
        Vector((0.95, -1.25, 0.95)),
        OUT_DIR / (f"enclosure-pcb-side.png" if MODE == "final" else "hero_pcb_side_draft.png"),
    )

    # Flip screen-side up cleanly by pivoting around model.center using a parent empty
    pivot = bpy.data.objects.new("pivot", None)
    pivot.location = model.center
    scene.collection.objects.link(pivot)
    model.root.parent = pivot
    model.root.matrix_parent_inverse = pivot.matrix_world.inverted()
    pivot.rotation_mode = "XYZ"
    pivot.rotation_euler = (math.pi, 0.0, 0.0)
    bpy.context.view_layer.update()
    render_view(
        scene,
        aim,
        model.center,
        model.size.length,
        Vector((0.78, -1.10, 1.25)),
        OUT_DIR / (f"enclosure-screen-side.png" if MODE == "final" else "hero_screen_side_draft.png"),
    )


if __name__ == "__main__":
    main()
