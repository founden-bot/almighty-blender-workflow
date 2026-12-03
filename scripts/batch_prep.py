"""Headless Blender 4.x batch converter for Almighty 3D GLB/FBX assets.

Usage:
  blender --background --python scripts/batch_prep.py -- ./input_glb ./output_fbx --engine unity --height 1.8
"""

import argparse
import os
import sys
import bpy
from mathutils import Vector


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    p = argparse.ArgumentParser(description="Batch-normalize Almighty 3D GLB/FBX files for game engines.")
    p.add_argument("input_dir", help="Folder of .glb/.gltf/.fbx files")
    p.add_argument("output_dir", help="Output folder")
    p.add_argument("--engine", choices=["godot", "threejs", "unity", "unreal"], default="unity")
    p.add_argument("--height", type=float, default=1.8, help="Target character/prop height in meters")
    return p.parse_args(argv)


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def normalize_scene(target_height: float):
    meshes = [o for o in bpy.data.objects if o.type == "MESH"]
    if not meshes:
        return
    min_x = min_y = min_z = float("inf")
    max_x = max_y = max_z = float("-inf")
    for obj in meshes:
        for c in obj.bound_box:
            pt = obj.matrix_world @ Vector(c)
            min_x, max_x = min(min_x, pt.x), max(max_x, pt.x)
            min_y, max_y = min(min_y, pt.y), max(max_y, pt.y)
            min_z, max_z = min(min_z, pt.z), max(max_z, pt.z)
    scale = target_height / max(max_z - min_z, 1e-4)
    cx, cy = (min_x + max_x) * 0.5, (min_y + max_y) * 0.5
    for obj in meshes:
        obj.location.x -= cx
        obj.location.y -= cy
        obj.location.z -= min_z
        obj.scale *= scale


def main():
    args = parse_args()
    os.makedirs(args.output_dir, exist_ok=True)
    for fname in sorted(os.listdir(args.input_dir)):
        low = fname.lower()
        if not (low.endswith(".glb") or low.endswith(".gltf") or low.endswith(".fbx")):
            continue
        clear_scene()
        in_path = os.path.join(args.input_dir, fname)
        if low.endswith(".fbx"):
            bpy.ops.import_scene.fbx(filepath=in_path)
        else:
            bpy.ops.import_scene.gltf(filepath=in_path)
        normalize_scene(args.height)
        stem = os.path.splitext(fname)[0]
        if args.engine in ("godot", "threejs"):
            out_path = os.path.join(args.output_dir, f"{stem}.glb")
            bpy.ops.export_scene.gltf(filepath=out_path, export_format="GLB", export_apply=True)
        else:
            out_path = os.path.join(args.output_dir, f"{stem}.fbx")
            bpy.ops.export_scene.fbx(
                filepath=out_path,
                path_mode="COPY",
                embed_textures=True,
                apply_scale_options="FBX_SCALE_ALL",
                mesh_smooth_type="FACE" if args.engine == "unreal" else "OFF",
            )
        print(f"[almighty-blender] {fname} -> {out_path}")


if __name__ == "__main__":
    main()
