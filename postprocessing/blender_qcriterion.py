"""Render a Q* isosurface (from export_q_isosurface.py) over the aircraft in Blender (4.2+).

    blender -b --python postprocessing/blender_qcriterion.py -- --ply postprocessing/figures/blenderRenders/qiso_SA_medium_a25_q50.ply --gpu

The isosurface and the half-model STL are both mirrored across y = 0. The vortices are coloured by
|U|/U_inf, read from the PLY's vertex colour (grey 0..1 over the exporter's --urange, written in its
.json) through a diverging ColorRamp centred on the freestream: blue = slower than U_inf (towards a
burst vortex core), white = U_inf, red = faster (an intact, jet-like core). The aircraft keeps the
paint and studio lighting of blender_geometry.py. Views: iso (front-port-top, orthographic, as
Figure 1) and top (nose down); one scale for both. Output next to the PLY:
<ply stem>_<view>.png.
"""
import argparse
import json
import math
import os
import sys

import bpy
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blender_geometry as bg   # noqa: E402  (scene helpers: paint, studio world, camera, GPU)

VIEWS = {"iso": ((1, 1, -1), (0, 0, 1)), "top": ((0, 0, -1), (1, 0, 0))}
# diverging ramp on |U|/U_inf: (value, RGB); white at the freestream
RAMP = [(0.0, (0.02, 0.10, 0.45)), (0.25, (0.20, 0.45, 0.85)), (0.5, (0.95, 0.95, 0.95)),
        (0.75, (0.90, 0.40, 0.25)), (1.0, (0.55, 0.02, 0.05))]


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser(prog="blender -b --python blender_qcriterion.py --")
    ap.add_argument("--ply", required=True)
    ap.add_argument("--stl", default=os.path.join(bg.ROOT, "geometry", "aircraft_render.stl"))
    ap.add_argument("--views", nargs="+", default=list(VIEWS), choices=list(VIEWS))
    ap.add_argument("--width", type=int, default=2400)
    ap.add_argument("--samples", type=int, default=192)
    ap.add_argument("--gpu", action="store_true")
    ap.add_argument("--opaque", action="store_true")
    ap.add_argument("--hdri", default="studio.exr")
    a = ap.parse_args(argv)
    # the attributes blender_geometry's helpers read
    a.realistic, a.outline, a.texture, a.normals = True, False, True, "angle"
    a.paint, a.hdri_rotation = [0.33, 0.34, 0.35], 0.0
    return a


def mirror(obj, merge=1e-5):
    bpy.context.view_layer.objects.active = obj
    mod = obj.modifiers.new("symmetry", "MIRROR")
    mod.use_axis = (False, True, False)
    mod.use_mirror_merge = True
    mod.merge_threshold = merge
    bpy.ops.object.modifier_apply(modifier=mod.name)


def import_isosurface(path):
    bpy.ops.wm.ply_import(filepath=path, import_colors="LINEAR")   # grey = data value, no sRGB decode
    obj = bpy.context.selected_objects[0]
    obj.name = "Qstar"
    mirror(obj, 1e-4)
    bpy.ops.object.shade_smooth()
    obj.data.materials.append(vortex_material(obj))
    return obj


def vortex_material(obj):
    """Vertex grey (|U|/U_inf mapped to 0..1) -> diverging ColorRamp -> satin plastic."""
    mat = bpy.data.materials.new("vortex")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    attr = nt.nodes.new("ShaderNodeVertexColor")
    if obj.data.color_attributes:
        attr.layer_name = obj.data.color_attributes[0].name
    bw = nt.nodes.new("ShaderNodeRGBToBW")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    els = ramp.color_ramp.elements
    while len(els) > 2:
        els.remove(els[-1])
    els[0].position, els[0].color = RAMP[0][0], (*RAMP[0][1], 1)
    els[1].position, els[1].color = RAMP[-1][0], (*RAMP[-1][1], 1)
    for pos, rgb in RAMP[1:-1]:
        e = els.new(pos)
        e.color = (*rgb, 1)
    nt.links.new(attr.outputs["Color"], bw.inputs["Color"])
    nt.links.new(bw.outputs["Val"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    bg.set_input(bsdf, "Roughness", 0.35)
    bg.set_input(bsdf, ["Coat Weight", "Clearcoat"], 0.2)
    return mat


def main():
    a = parse_args()
    meta = json.load(open(os.path.splitext(a.ply)[0] + ".json"))
    bg.clear_scene()
    plane = bg.import_model(a.stl, a)
    iso = import_isosurface(a.ply)
    v = np.vstack([bg.vertices(plane), bg.vertices(iso)])
    centre = (v.min(0) + v.max(0)) / 2
    length = np.ptp(bg.vertices(plane)[:, 0])
    m = bg.MARGIN * length
    bg.setup_world(a)
    bg.setup_render(a)
    bpy.context.scene.cycles.samples = a.samples
    lights = bg.add_lights(True)
    cam = bg.add_camera()

    ext = {}
    for view in a.views:
        f, u = (np.array(x, float) for x in VIEWS[view])
        f /= np.linalg.norm(f)
        r = np.cross(f, u)
        r /= np.linalg.norm(r)
        u = np.cross(r, f)
        p = v - centre
        ext[view] = (r, u, f, np.ptp(p @ r), np.ptp(p @ u), (p @ r).min() + np.ptp(p @ r) / 2,
                     (p @ u).min() + np.ptp(p @ u) / 2)
    frame = max(max(e[3], e[4]) for e in ext.values()) + 2 * m    # one scale for every view
    stem = os.path.splitext(a.ply)[0]
    for view, (r, u, f, w, h, cr, cu) in ext.items():
        target = centre + cr * r + cu * u
        cam.data.type = "ORTHO"
        cam.data.ortho_scale = frame
        bg.place_camera(cam, target, r, u, f, 4 * length)
        cam.data.clip_end = 50 * length
        sc = bpy.context.scene
        sc.render.resolution_x = a.width
        sc.render.resolution_y = round(a.width * (h + 2 * m) / frame) if h < w else a.width
        cam.data.sensor_fit = "HORIZONTAL" if h < w else "VERTICAL"
        bg.aim_lights(lights, r, u, f)
        sc.render.filepath = f"{stem}_{view}.png"
        bpy.ops.render.render(write_still=True)
        print(f"{sc.render.filepath}  {sc.render.resolution_x}x{sc.render.resolution_y}  "
              f"Q* = {meta['qstar']:g}, colour |U|/U_inf {meta['urange'][0]:g}..{meta['urange'][1]:g}")


main()
