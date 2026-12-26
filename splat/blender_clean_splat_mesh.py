# Blender 4.2+ Python script: clean and decimate a mesh converted from a 3D Gaussian Splat (.glb / .obj)
# Welds duplicate vertices, recalculates outward normals, and reduces triangles for WebGL/game engines.
import bpy
import bmesh

TARGET_RATIO = 0.25

obj = bpy.context.active_object
if obj and obj.type == "MESH":
    bpy.ops.object.mode_set(mode="EDIT")
    bm = bmesh.from_edit_mesh(obj.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.001)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bmesh.update_edit_mesh(obj.data)
    bpy.ops.object.mode_set(mode="OBJECT")

    dec = obj.modifiers.new(name="SplatDecimate", type="DECIMATE")
    dec.decimate_type = "COLLAPSE"
    dec.ratio = TARGET_RATIO
    bpy.ops.object.modifier_apply(modifier=dec.name)
    print(f"Cleaned {obj.name}: {len(obj.data.polygons)} faces ready for GLB/FBX export")
else:
    print("Select a mesh object before running this script.")
