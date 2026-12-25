# render_cap.py: cad run render_cap.py
import math
from pathlib import Path

import bpy
from mathutils import Vector

from cad.blender import load

HERE = Path(__file__).resolve().parent
GLB_PATH = HERE.parent / "cache" / "assembly_with_cap.glb"
OUT_PATH = HERE.parent.parent / "assets" / "renders" / "enclosure-with-sensor-cap.png"
OUT_PATH.parent.mkdir(parents=True, exist_ok=True)


def srgb_to_linear(hex_color: str) -> tuple[float, float, float, float]:
    h = hex_color.lstrip("#")
    vals = []
    for i in (0, 2, 4):
        c = int(h[i : i + 2], 16) / 255.0
        vals.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return (vals[0], vals[1], vals[2], 1.0)


def make_matte(name: str, hex_color: str, roughness: float = 0.50):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = srgb_to_linear(hex_color)
    bsdf.inputs["Roughness"].default_value = roughness
    return mat


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    model = load(GLB_PATH)

    mat_charcoal = make_matte("pla_charcoal", "#2c3038", 0.52)
    mat_top = make_matte("pla_light_gray", "#d8dce2", 0.46)
    mat_slate = make_matte("pla_slate", "#525866", 0.55)
    for obj in bpy.data.objects:
        if obj.type != "MESH":
            continue
        chain = [obj.name.lower()]
        p = obj.parent
        while p is not None:
            chain.append(p.name.lower())
            p = p.parent
        joined = "/".join(chain)
        if "bottom_shell" in joined or "sensor_cap" in joined:
            obj.data.materials.clear()
            obj.data.materials.append(mat_charcoal)
        elif "top_frame" in joined:
            obj.data.materials.clear()
            obj.data.materials.append(mat_top)
        elif "divider_plate" in joined:
            obj.data.materials.clear()
            obj.data.materials.append(mat_slate)

    scene.render.resolution_x, scene.render.resolution_y = 1440, 1080
    scene.render.image_settings.file_format = "PNG"
    scene.view_settings.view_transform = "AgX"
    scene.render.engine = "CYCLES"
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "METAL"
    prefs.get_devices()
    for d in prefs.devices:
        d.use = True
    scene.cycles.device = "GPU"
    scene.cycles.samples = 48
    scene.cycles.use_denoising = True

    world = bpy.data.worlds.new("studio_world")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.93, 0.94, 0.96, 1.0)
    bg.inputs["Strength"].default_value = 0.85

    aim = bpy.data.objects.new("aim", None)
    aim.location = model.center
    scene.collection.objects.link(aim)

    def add_area(name, offset, energy, sz, color=(1.0, 1.0, 1.0)):
        data = bpy.data.lights.new(name, "AREA")
        data.energy = energy
        data.size = sz
        data.color = color
        obj = bpy.data.objects.new(name, data)
        obj.location = model.center + Vector(offset) * model.size.length
        c = obj.constraints.new("TRACK_TO")
        c.target = aim
        c.track_axis = "TRACK_NEGATIVE_Z"
        c.up_axis = "UP_Y"
        scene.collection.objects.link(obj)

    add_area("key", (1.8, -1.6, 2.2), 1.05, 0.24, (1.0, 0.98, 0.95))
    add_area("fill", (-2.1, -1.0, 1.1), 0.50, 0.30, (0.93, 0.96, 1.0))
    add_area("rim", (-0.8, 2.1, 1.4), 0.60, 0.24, (0.98, 0.99, 1.0))

    cam_data = bpy.data.cameras.new("camera")
    cam_data.lens = 75
    cam = bpy.data.objects.new("camera", cam_data)
    scene.collection.objects.link(cam)
    view = math.tan(cam_data.angle / 2) * min(1.0, scene.render.resolution_y / scene.render.resolution_x)
    dist = model.size.length / 2 / view * 1.18
    cam.location = model.center + Vector((0.95, -1.25, 0.95)).normalized() * dist
    c = cam.constraints.new("TRACK_TO")
    c.target = aim
    c.track_axis = "TRACK_NEGATIVE_Z"
    c.up_axis = "UP_Y"
    scene.camera = cam

    scene.render.filepath = str(OUT_PATH)
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()
