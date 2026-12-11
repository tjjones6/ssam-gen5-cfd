"""Export the aircraft and a Q* isosurface as one compressed .glb for a web 3D viewer (Blender 4.2+).

    blender -b --python postprocessing/export_web_glb.py -- --ply postprocessing/figures/blenderRenders/qiso_SA_medium_a25_q10.ply

For the project webpage (website/viewer.html, a <model-viewer> embed). Same inputs and colours as
blender_qcriterion.py, but glTF cannot carry Blender's ColorRamp node, so the |U|/U_inf ramp is
baked into the isosurface's vertex colours. Both meshes are mirrored across y = 0 and decimated
to web size, and the file is Draco-compressed (model-viewer decodes it). Output:
website/<ply stem>.glb.
"""
import argparse
import os
import sys

import bpy
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
# diverging ramp on |U|/U_inf, as in blender_qcriterion.py: (value, linear RGB); white = U_inf
RAMP = [(0.0, (0.02, 0.10, 0.45)), (0.25, (0.20, 0.45, 0.85)), (0.5, (0.95, 0.95, 0.95)),
        (0.75, (0.90, 0.40, 0.25)), (1.0, (0.55, 0.02, 0.05))]
PAINT = (0.33, 0.34, 0.35)


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser(prog="blender -b --python export_web_glb.py --")
    ap.add_argument("--ply", required=True)
    ap.add_argument("--stl", default=os.path.join(ROOT, "geometry", "aircraft_render.stl"))
    ap.add_argument("--iso-tris", type=int, default=150000, help="isosurface triangles after decimation (full model)")
    ap.add_argument("--plane-tris", type=int, default=90000, help="aircraft triangles after decimation (full model)")
    ap.add_argument("--out", help="default website/<ply stem>.glb")
    return ap.parse_args(argv)


def select_only(obj):
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj


def mirror_and_decimate(obj, target_tris, merge):
    select_only(obj)
    m = obj.modifiers.new("symmetry", "MIRROR")
    m.use_axis = (False, True, False)
    m.use_mirror_merge, m.merge_threshold = True, merge
    bpy.ops.object.modifier_apply(modifier=m.name)
    tris = sum(len(p.vertices) - 2 for p in obj.data.polygons)
    if tris > target_tris:
        d = obj.modifiers.new("decimate", "DECIMATE")
        d.ratio = target_tris / tris
        bpy.ops.object.modifier_apply(modifier=d.name)
    bpy.ops.object.shade_smooth()
    return sum(len(p.vertices) - 2 for p in obj.data.polygons)


def material(name, rgb=None, vertex_colour=None, roughness=0.45):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = roughness
    if vertex_colour:
        attr = nt.nodes.new("ShaderNodeVertexColor")
        attr.layer_name = vertex_colour
        nt.links.new(attr.outputs["Color"], bsdf.inputs["Base Color"])
    else:
        bsdf.inputs["Base Color"].default_value = (*rgb, 1)
    return mat


def bake_ramp(obj):
    """Grey vertex colour (|U|/U_inf on 0..1) -> RAMP colour, as a point-domain float attribute."""
    src = obj.data.color_attributes[0]
    n = len(src.data)
    grey = np.empty(n * 4, np.float32)
    src.data.foreach_get("color", grey)
    g = grey.reshape(-1, 4)[:, :3].mean(axis=1)
    pos = np.array([p for p, _ in RAMP])
    rgb = np.stack([np.interp(g, pos, [c[i] for _, c in RAMP]) for i in range(3)], axis=1)
    src_name = src.name
    out = obj.data.color_attributes.new("ramp", "FLOAT_COLOR", src.domain)
    out.data.foreach_set("color", np.hstack([rgb, np.ones((n, 1))]).astype(np.float32).ravel())
    obj.data.color_attributes.remove(obj.data.color_attributes[src_name])
    attrs = obj.data.color_attributes
    attrs.active_color = attrs["ramp"]
    attrs.render_color_index = attrs.active_color_index
    return "ramp"


def main():
    a = parse_args()
    out = a.out or os.path.join(ROOT, "website", os.path.splitext(os.path.basename(a.ply))[0] + ".glb")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)

    bpy.ops.wm.stl_import(filepath=a.stl)
    plane = bpy.context.selected_objects[0]
    plane.name = "aircraft"
    n_plane = mirror_and_decimate(plane, a.plane_tris, 1e-5)
    plane.data.materials.append(material("paint", rgb=PAINT, roughness=0.4))

    bpy.ops.wm.ply_import(filepath=a.ply, import_colors="LINEAR")   # grey = data value, no sRGB decode
    iso = bpy.context.selected_objects[0]
    iso.name = "vortices"
    layer = bake_ramp(iso)
    n_iso = mirror_and_decimate(iso, a.iso_tris, 1e-4)
    iso.data.materials.append(material("vortex", vertex_colour=layer, roughness=0.35))

    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.export_scene.gltf(filepath=out, export_format="GLB", use_selection=True, export_apply=True,
                              export_yup=True, export_normals=True,
                              export_draco_mesh_compression_enable=True,
                              export_draco_mesh_compression_level=6)
    print(f"wrote {out}: aircraft {n_plane} tris, vortices {n_iso} tris, "
          f"{os.path.getsize(out) / 1e6:.1f} MB")


main()
