bl_info = {
    "name": "Almighty 3D Asset Prep (GLB/FBX Pipeline)",
    "author": "Almighty 3D (https://almighty.you)",
    "version": (1, 0, 0),
    "blender": (4, 0, 0),
    "location": "View3D > Sidebar > Almighty 3D",
    "description": "Import Almighty 3D GLB/FBX assets, normalize scale and floor pivot, pack PBR textures, and export cleanly to Godot 4, Unity, Unreal Engine 5, or Three.js.",
    "category": "Import-Export",
}

import os
import bpy
from mathutils import Vector


def normalize_selected_to_floor(target_height: float = 1.8):
    meshes = [obj for obj in bpy.context.selected_objects if obj.type == "MESH"]
    if not meshes:
        return False

    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    min_x = min_y = min_z = float("inf")
    max_x = max_y = max_z = float("-inf")

    for obj in meshes:
        for corner in obj.bound_box:
            world_pt = obj.matrix_world @ Vector(corner)
            min_x = min(min_x, world_pt.x)
            min_y = min(min_y, world_pt.y)
            min_z = min(min_z, world_pt.z)
            max_x = max(max_x, world_pt.x)
            max_y = max(max_y, world_pt.y)
            max_z = max(max_z, world_pt.z)

    current_height = max(max_z - min_z, 1e-4)
    scale_factor = target_height / current_height if target_height > 0 else 1.0
    center_x = (min_x + max_x) * 0.5
    center_y = (min_y + max_y) * 0.5

    for obj in meshes:
        obj.location.x -= center_x
        obj.location.y -= center_y
        obj.location.z -= min_z
        obj.scale *= scale_factor

    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    return True


class ALMIGHTY_OT_normalize_asset(bpy.types.Operator):
    bl_idname = "almighty.normalize_asset"
    bl_label = "Normalize Scale & Floor Pivot"
    bl_options = {"REGISTER", "UNDO"}

    target_height: bpy.props.FloatProperty(
        name="Target Height (m)",
        default=1.8,
        min=0.05,
        max=50.0,
    )

    def execute(self, context):
        if not normalize_selected_to_floor(self.target_height):
            self.report({"WARNING"}, "Select at least one mesh object first.")
            return {"CANCELLED"}
        bpy.ops.file.pack_all()
        self.report({"INFO"}, f"Normalized mesh to {self.target_height:.2f}m and packed textures.")
        return {"FINISHED"}


class ALMIGHTY_OT_export_engine(bpy.types.Operator):
    bl_idname = "almighty.export_engine"
    bl_label = "Export Engine-Ready Asset"
    bl_options = {"REGISTER"}

    engine: bpy.props.EnumProperty(
        name="Engine",
        items=[
            ("GODOT", "Godot 4 / Three.js (GLB)", "Binary glTF 2.0 with embedded PBR textures"),
            ("UNITY", "Unity (FBX 7.4)", "Binary FBX with embedded textures and Y-up"),
            ("UNREAL", "Unreal Engine 5 (FBX 7.4)", "Binary FBX with smoothing groups and embedded textures"),
        ],
        default="GODOT",
    )

    def execute(self, context):
        out_dir = bpy.path.abspath("//almighty_exports")
        os.makedirs(out_dir, exist_ok=True)
        name = context.active_object.name if context.active_object else "almighty_asset"

        if self.engine == "GODOT":
            out_path = os.path.join(out_dir, f"{name}.glb")
            bpy.ops.export_scene.gltf(
                filepath=out_path,
                export_format="GLB",
                use_selection=True,
                export_apply=True,
                export_yup=True,
            )
        else:
            out_path = os.path.join(out_dir, f"{name}_{self.engine.lower()}.fbx")
            bpy.ops.export_scene.fbx(
                filepath=out_path,
                use_selection=True,
                path_mode="COPY",
                embed_textures=True,
                apply_scale_options="FBX_SCALE_ALL",
                mesh_smooth_type="FACE" if self.engine == "UNREAL" else "OFF",
            )

        self.report({"INFO"}, f"Exported {out_path}")
        return {"FINISHED"}


class ALMIGHTY_PT_panel(bpy.types.Panel):
    bl_label = "Almighty 3D Pipeline"
    bl_idname = "ALMIGHTY_PT_panel"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Almighty 3D"

    def draw(self, context):
        layout = self.layout
        layout.operator("almighty.normalize_asset", icon="OBJECT_ORIGIN")
        layout.separator()
        op_g = layout.operator("almighty.export_engine", text="Export Godot / Three.js (.glb)", icon="EXPORT")
        op_g.engine = "GODOT"
        op_u = layout.operator("almighty.export_engine", text="Export Unity (.fbx)", icon="EXPORT")
        op_u.engine = "UNITY"
        op_ue = layout.operator("almighty.export_engine", text="Export Unreal 5 (.fbx)", icon="EXPORT")
        op_ue.engine = "UNREAL"


classes = (ALMIGHTY_OT_normalize_asset, ALMIGHTY_OT_export_engine, ALMIGHTY_PT_panel)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
