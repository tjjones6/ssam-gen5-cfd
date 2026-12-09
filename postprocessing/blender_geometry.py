"""Render the SSAM-Gen5 geometry views for the report with Blender (top, front, right, isometric).

Run with Blender's own Python (Blender 4.2 or newer), e.g. on Windows from the repository folder:

    blender --background --python postprocessing/blender_geometry.py -- --style realistic --gpu
    blender --background --python postprocessing/blender_geometry.py -- --style technical --gpu
    blender --python postprocessing/blender_geometry.py -- --style realistic --no-render   # inspect the scene

Styles:
    realistic   clear-coated grey paint lit by a studio HDRI (one of Blender's bundled studio
                lights) plus a soft key light, AgX colour.
    technical   light grey, flat-lit, black silhouette and crease lines (Freestyle): a
                technical-illustration look.
Both styles draw all four views orthographically at one scale (see Layout below).

Options (after "--"):
    --style S         realistic (default) or technical
    --stl PATH        geometry (default geometry/aircraft_render.stl from make_render_stl.py, a
                      fine tessellation; else geometry/aircraft.stl, the snappyHexMesh one)
    --out DIR         output folder (default postprocessing/figures/blenderRenders/)
    --width PX        panel width in pixels (default 2400)
    --samples N       Cycles samples (default 256 realistic, 128 technical; denoised)
    --hdri NAME       studio light for the realistic style: a file in Blender's
                      datafiles/studiolights/world (default studio.exr; e.g. city, courtyard,
                      forest, interior, sunset), or a path to any .exr/.hdr
    --hdri-rotation D rotate the HDRI about z by D degrees (moves the reflections; default 0)
    --paint R G B     paint colour, linear 0-1 (default 0.33 0.34 0.35, a neutral mid grey)
    --perspective-iso realistic style: draw the iso view in perspective (100 mm lens), fitted to
                      its panel; it is then no longer at the common scale
    --shadow          with --perspective-iso: soft drop shadow under the iso view
    --no-texture      realistic style: perfectly uniform paint (by default the gloss varies
                      faintly over the surface, procedurally, so reflections look less CG)
    --normals M       angle (default): smooth, with edges sharper than 30 deg kept sharp;
                      weighted: also face-area weighted normals (helps a coarse tessellation)
    --outline         add the black lines to the realistic style too
    --opaque          white background instead of transparent
    --gpu             render on the GPU (OptiX/CUDA/HIP/Metal/oneAPI, whichever Blender finds)
    --views ...       subset of: top front right iso (default all four)
    --no-render       build the scene for the first requested view and stop

Writes geometry_<style>_{top,front,right,iso}.png into --out.

Both STLs are the half model (y >= 0, symmetry face removed), so it is mirrored across y = 0.
Coordinates: x streamwise (nose at x = 0), y spanwise, z up, metres.

Shading: the CAD tessellation has long thin triangles, which smear plain smooth shading across
flat panels. Edges sharper than 30 deg are kept sharp and the normals are face-area weighted
(Weighted Normal modifier), so flat panels shade flat and curved surfaces smooth.

Layout: third-angle projection, as on an engineering drawing (report Figure 1):
    top    | iso         top view above the front view, nose down (towards the front view),
    -------+------       so the two share the horizontal (spanwise) axis;
    front  | right       right view beside the front view, nose left (towards the front view),
                         so the two share the vertical axis; iso from the front-right-top
                         corner, showing the faces drawn in the three orthographic views.
Scale: all four views are orthographic at the same pixels per metre (the iso view is a true
isometric projection). Every panel has the same pixel width, so in LaTeX equal subfigure widths
keep that common scale; panels in one row have the same height, and each view is centred on the
model, so the top view lines up with the front view and the right view with the front view.
Lights are placed per view, relative to the camera, so every view is lit the same way.
"""
import argparse
import glob
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Matrix, Vector

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
MARGIN = 0.03   # margin around the model, as a fraction of the model length

# view: (direction the camera looks, image up for the camera), third-angle projection.
# The front view looks at the nose (+x) and its image-right is -y. The top view shares that
# image-right with the nose pointing down (image up = +x, the tail); the right view looks from
# the front view's right (-y side) with the nose to the left; the iso view looks from the
# front-right-top corner (true isometric: equal angles to x, y and z).
VIEWS = {
    "top":   ((0, 0, -1), (1, 0, 0)),
    "front": ((1, 0, 0), (0, 0, 1)),
    "right": ((0, 1, 0), (0, 0, 1)),
    "iso":   ((1, 1, -1), (0, 0, 1)),
}


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser(prog="blender --python blender_geometry.py --")
    ap.add_argument("--style", choices=["realistic", "technical"], default="realistic")
    render_stl = os.path.join(ROOT, "geometry", "aircraft_render.stl")
    ap.add_argument("--stl", default=render_stl if os.path.isfile(render_stl)
                    else os.path.join(ROOT, "geometry", "aircraft.stl"))
    ap.add_argument("--out", default=os.path.join(ROOT, "postprocessing", "figures", "blenderRenders"))
    ap.add_argument("--width", type=int, default=2400)
    ap.add_argument("--samples", type=int)
    ap.add_argument("--hdri", default="studio.exr")
    ap.add_argument("--hdri-rotation", type=float, default=0.0)
    ap.add_argument("--paint", type=float, nargs=3, default=[0.33, 0.34, 0.35])
    ap.add_argument("--perspective-iso", action="store_true")
    ap.add_argument("--shadow", action="store_true")
    ap.add_argument("--no-texture", dest="texture", action="store_false")
    ap.add_argument("--normals", choices=["angle", "weighted"], default="angle")
    ap.add_argument("--outline", action="store_true")
    ap.add_argument("--opaque", action="store_true")
    ap.add_argument("--gpu", action="store_true")
    ap.add_argument("--views", nargs="+", default=list(VIEWS), choices=list(VIEWS))
    ap.add_argument("--no-render", action="store_true")
    a = ap.parse_args(argv)
    a.realistic = a.style == "realistic"
    a.outline = a.outline or not a.realistic
    a.samples = a.samples or (256 if a.realistic else 128)
    return a


def set_input(node, names, value):
    """Set the first input of `node` that exists among `names` (socket names vary by version)."""
    for n in names if isinstance(names, (list, tuple)) else [names]:
        if n in node.inputs:
            node.inputs[n].default_value = value
            return


# ---- model ---------------------------------------------------------------------------------
def clear_scene():
    """Remove the default cube, camera and light (and anything else) from the start-up scene."""
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)


def import_model(path, args):
    if hasattr(bpy.ops.wm, "stl_import"):
        bpy.ops.wm.stl_import(filepath=path)        # Blender 4.2+
    else:
        bpy.ops.import_mesh.stl(filepath=path)      # older add-on importer
    obj = bpy.context.selected_objects[0]
    bpy.context.view_layer.objects.active = obj
    # weld the tessellation, then mirror the half model across y = 0 (origin = world origin)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.remove_doubles(threshold=1e-6)
    bpy.ops.object.mode_set(mode="OBJECT")
    mod = obj.modifiers.new("symmetry", "MIRROR")
    mod.use_axis = (False, True, False)
    mod.use_mirror_merge = True
    mod.merge_threshold = 1e-5
    bpy.ops.object.modifier_apply(modifier=mod.name)
    # sharp edges above 30 deg, smooth elsewhere, face-area weighted normals (see docstring)
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(30))
    if args.normals == "weighted":
        wn = obj.modifiers.new("weighted normals", "WEIGHTED_NORMAL")
        wn.mode = "FACE_AREA"
        wn.keep_sharp = True
        wn.weight = 100
        bpy.ops.object.modifier_apply(modifier=wn.name)
    obj.data.materials.append(paint_material(args) if args.realistic else technical_material())
    return obj


def technical_material():
    mat = bpy.data.materials.new("technical")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    set_input(bsdf, "Base Color", (0.62, 0.63, 0.65, 1.0))
    set_input(bsdf, "Roughness", 0.6)
    return mat


def paint_material(args):
    """Satin grey paint with a thin clear coat: soft broad highlights plus crisp reflections."""
    mat = bpy.data.materials.new("paint")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    set_input(bsdf, "Base Color", (*args.paint, 1.0))
    set_input(bsdf, "Metallic", 0.0)
    set_input(bsdf, "Roughness", 0.38)
    set_input(bsdf, ["Coat Weight", "Clearcoat"], 0.35)
    set_input(bsdf, ["Coat Roughness", "Clearcoat Roughness"], 0.06)
    if args.texture:
        add_roughness_variation(mat.node_tree, bsdf)
    return mat


def add_roughness_variation(nt, bsdf):
    """Faint procedural variation of the paint's gloss (no UVs needed): noise in object space
    (metres; features of a few centimetres on the 0.75 m model) maps to base roughness 0.30-0.46
    and clear-coat roughness 0.04-0.10, so reflections break up slightly as on real paint.
    Colour and geometry are unchanged."""
    coord = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    set_input(noise, "Scale", 14.0)
    set_input(noise, "Detail", 6.0)
    set_input(noise, "Roughness", 0.55)
    nt.links.new(coord.outputs["Object"], noise.inputs["Vector"])
    for target, lo, hi in ((["Roughness"], 0.30, 0.46), (["Coat Roughness", "Clearcoat Roughness"], 0.04, 0.10)):
        name = next((n for n in target if n in bsdf.inputs), None)
        if name is None:
            continue
        rng = nt.nodes.new("ShaderNodeMapRange")
        set_input(rng, "From Min", 0.3)          # noise Fac clusters around 0.5
        set_input(rng, "From Max", 0.7)
        set_input(rng, "To Min", lo)
        set_input(rng, "To Max", hi)
        rng.clamp = True
        nt.links.new(noise.outputs["Fac"], rng.inputs["Value"])
        nt.links.new(rng.outputs["Result"], bsdf.inputs[name])


def vertices(obj):
    n = len(obj.data.vertices)
    co = np.empty(3 * n)
    obj.data.vertices.foreach_get("co", co)
    return co.reshape(n, 3)


def basis(view):
    """Camera right, up, forward unit vectors for a view."""
    f, u = (np.array(x, float) for x in VIEWS[view])
    f /= np.linalg.norm(f)
    r = np.cross(f, u)
    r /= np.linalg.norm(r)
    return r, np.cross(r, f), f


# ---- world, lights, render settings ----------------------------------------------------------
def find_hdri(name):
    if os.path.isfile(name):
        return name
    folder = bpy.utils.system_resource("DATAFILES", path=os.path.join("studiolights", "world"))
    found = sorted(glob.glob(os.path.join(folder, "*.exr")) + glob.glob(os.path.join(folder, "*.hdr")))
    for f in found:
        if os.path.splitext(os.path.basename(f))[0].lower() == os.path.splitext(name)[0].lower():
            return f
    names = ", ".join(os.path.basename(f) for f in found) or "none"
    if not found:
        raise SystemExit(f"no HDRI {name!r}; Blender's studio lights folder {folder} has: {names}")
    print(f"HDRI {name!r} not found, using {os.path.basename(found[0])} (available: {names})")
    return found[0]


def setup_world(args):
    """The model is lit by the world (an HDRI, or dim white for the technical style); the camera
    always sees pure white, so an opaque background is white and the HDRI never shows."""
    world = bpy.data.worlds.new("world")
    bpy.context.scene.world = world
    world.use_nodes = True
    nt = world.node_tree
    out = nt.nodes["World Output"]
    for n in list(nt.nodes):
        if n != out:
            nt.nodes.remove(n)
    light, seen = nt.nodes.new("ShaderNodeBackground"), nt.nodes.new("ShaderNodeBackground")
    seen.inputs["Color"].default_value = (1, 1, 1, 1)
    seen.inputs["Strength"].default_value = 1.0
    if args.realistic:
        env = nt.nodes.new("ShaderNodeTexEnvironment")
        env.image = bpy.data.images.load(find_hdri(args.hdri))
        mapping, coord = nt.nodes.new("ShaderNodeMapping"), nt.nodes.new("ShaderNodeTexCoord")
        mapping.inputs["Rotation"].default_value = (0, 0, math.radians(args.hdri_rotation))
        nt.links.new(coord.outputs["Generated"], mapping.inputs["Vector"])
        nt.links.new(mapping.outputs["Vector"], env.inputs["Vector"])
        nt.links.new(env.outputs["Color"], light.inputs["Color"])
        light.inputs["Strength"].default_value = 1.0
    else:
        light.inputs["Color"].default_value = (1, 1, 1, 1)
        light.inputs["Strength"].default_value = 0.5
    path, mix = nt.nodes.new("ShaderNodeLightPath"), nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(path.outputs["Is Camera Ray"], mix.inputs["Fac"])
    nt.links.new(light.outputs["Background"], mix.inputs[1])
    nt.links.new(seen.outputs["Background"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    bpy.context.scene.render.film_transparent = not args.opaque


def set_view_transform(sc, realistic):
    vs = sc.view_settings
    if realistic:
        vs.view_transform = "AgX"
        for look in ("AgX - Medium High Contrast", "Medium High Contrast", "None"):
            try:
                vs.look = look
                break
            except TypeError:
                continue
        vs.exposure = 0.0
    else:
        vs.view_transform = "Standard"              # true greys for the flat technical look
        vs.look = "None"
        vs.exposure = -0.4                          # keep the light grey off pure white


def use_gpu(sc):
    prefs = bpy.context.preferences.addons["cycles"].preferences
    for kind in ("OPTIX", "CUDA", "HIP", "METAL", "ONEAPI"):
        try:
            prefs.compute_device_type = kind
        except TypeError:
            continue
        prefs.get_devices()
        if any(d.type == kind for d in prefs.devices):
            for d in prefs.devices:
                d.use = d.type in (kind, "CPU")
            sc.cycles.device = "GPU"
            print(f"rendering on GPU ({kind})")
            return
    print("no GPU found, rendering on the CPU")


def setup_render(args):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.samples = args.samples
    sc.cycles.use_denoising = True
    if args.gpu:
        use_gpu(sc)
    set_view_transform(sc, args.realistic)
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGB" if args.opaque else "RGBA"
    sc.render.image_settings.color_depth = "8"
    sc.render.resolution_percentage = 100
    if args.outline:
        sc.render.use_freestyle = True
        sc.render.line_thickness_mode = "ABSOLUTE"
        sc.render.line_thickness = max(1.0, args.width / 1200)
        fs = bpy.context.view_layer.freestyle_settings
        fs.crease_angle = math.radians(130)
        ls = fs.linesets[0] if fs.linesets else fs.linesets.new("lines")
        ls.select_by_visibility = True
        ls.visibility = "VISIBLE"
        ls.select_by_edge_types = True
        ls.select_silhouette = ls.select_border = ls.select_crease = True
        ls.linestyle.color = (0.08, 0.08, 0.08)


def add_lights(realistic):
    """Key, fill and rim suns, aimed per view by aim_lights(). With the HDRI doing most of the
    lighting in the realistic style, the suns only add shape and a soft shadow."""
    energy = {"key": 2.0, "fill": 0.0, "rim": 0.8} if realistic else {"key": 2.2, "fill": 0.8, "rim": 1.0}
    lights = {}
    for name, e in energy.items():
        if e <= 0:
            continue
        data = bpy.data.lights.new(name, "SUN")
        data.energy = e
        data.angle = math.radians(30 if name == "key" else 30)   # soft shadows
        obj = bpy.data.objects.new(name, data)
        bpy.context.collection.objects.link(obj)
        lights[name] = obj
    return lights


def aim(obj, direction):
    """Point a sun (which shines along its local -Z) along `direction`."""
    obj.rotation_euler = Vector(direction).normalized().to_track_quat("-Z", "Y").to_euler()


def aim_lights(lights, r, u, f):
    # directions the light travels, in camera terms: key from the upper left, in front of the
    # model; fill from the lower right; rim from behind
    dirs = {"key": 0.55 * r - 0.65 * u + 0.5 * f, "fill": -0.6 * r + 0.3 * u + 0.6 * f,
            "rim": 0.2 * r - 0.4 * u - 0.9 * f}
    for name, obj in lights.items():
        aim(obj, dirs[name])


def add_ground(zmin, size):
    """Invisible shadow catcher below the model (realistic iso view only); the model floats a
    little above it, so the shadow reads as a soft drop shadow rather than a parked aircraft."""
    bpy.ops.mesh.primitive_plane_add(size=size, location=(0, 0, zmin))
    g = bpy.context.active_object
    g.name = "ground"
    g.is_shadow_catcher = True
    return g


def add_camera():
    data = bpy.data.cameras.new("camera")
    data.sensor_fit = "AUTO"                         # ortho_scale / sensor span the longer side
    cam = bpy.data.objects.new("camera", data)
    bpy.context.collection.objects.link(cam)
    bpy.context.scene.camera = cam
    return cam


def fit_perspective(p, r, u, f, frame_w, frame_h, margin, cam):
    """Camera distance and lens shift so the perspective view of the points p (relative to the
    target) fills the frame with the margin kept. Bisection on the distance: the projected size
    shrinks monotonically as the camera backs away. Returns (distance, shift_x, shift_y)."""
    aspect = frame_w / frame_h
    half = cam.sensor_width / (2 * cam.lens)          # tan(half field of view), long side
    hx, hy = (half, half / aspect) if aspect >= 1 else (half * aspect, half)
    fill = 1 - 2 * margin / frame_w                    # fraction of the frame the model may use
    pr, pu, pf = p @ r, p @ u, p @ f

    def extents(d):
        depth = d + pf
        x, y = pr / depth, pu / depth
        return x.min(), x.max(), y.min(), y.max()

    lo, hi = 0.5 * np.ptp(pf) + 1e-3, 100 * np.ptp(pr)
    for _ in range(60):
        d = 0.5 * (lo + hi)
        x0, x1, y0, y1 = extents(d)
        fits = (x1 - x0) <= 2 * hx * fill and (y1 - y0) <= 2 * hy * fill
        lo, hi = (lo, d) if fits else (d, hi)
    x0, x1, y0, y1 = extents(hi)
    # Blender's shift is in units of the long side of the frame
    return hi, 0.5 * (x0 + x1) / (2 * half), 0.5 * (y0 + y1) / (2 * half)


def place_camera(cam, target, r, u, f, distance):
    loc = Vector(target - distance * f)
    cam.matrix_world = Matrix.Translation(loc) @ Matrix(
        [[r[0], u[0], -f[0], 0], [r[1], u[1], -f[1], 0], [r[2], u[2], -f[2], 0], [0, 0, 0, 1]])


# ---- main ----------------------------------------------------------------------------------
def main():
    args = parse_args()
    clear_scene()
    obj = import_model(args.stl, args)
    v = vertices(obj)
    centre = (v.min(0) + v.max(0)) / 2
    length = np.ptp(v[:, 0])
    m = MARGIN * length
    setup_world(args)
    setup_render(args)
    lights = add_lights(args.realistic)
    cam = add_camera()
    perspective_iso = args.realistic and args.perspective_iso
    ground = add_ground(v[:, 2].min() - 0.25 * length, 20 * length) if perspective_iso and args.shadow else None

    # projected extents of the model in each view, and the shared panel sizes (metres)
    ext = {}
    for view in VIEWS:
        r, u, f = basis(view)
        p = v - centre
        pr, pu = p @ r, p @ u
        ext[view] = (np.ptp(pr), np.ptp(pu), pr.min() + np.ptp(pr) / 2, pu.min() + np.ptp(pu) / 2)
    frame_w = max(e[0] for e in ext.values()) + 2 * m          # every panel
    row1_h = max(ext["top"][1], ext["iso"][1]) + 2 * m          # top and iso panels
    row2_h = max(ext["front"][1], ext["right"][1]) + 2 * m      # front and right panels
    px_per_m = args.width / frame_w
    os.makedirs(args.out, exist_ok=True)

    for view in args.views:
        r, u, f = basis(view)
        w, h, cr, cu = ext[view]
        frame_h = row1_h if view in ("top", "iso") else row2_h
        target = centre + cr * r + cu * u
        if view == "iso" and perspective_iso:
            cam.data.type = "PERSP"
            cam.data.lens, cam.data.sensor_width = 100, 36
            dist, sx, sy = fit_perspective(v - target, r, u, f, frame_w, frame_h, m, cam.data)
            place_camera(cam, target, r, u, f, dist)
            cam.data.shift_x, cam.data.shift_y = sx, sy
        else:
            cam.data.type = "ORTHO"
            cam.data.shift_x = cam.data.shift_y = 0.0
            cam.data.ortho_scale = max(frame_w, frame_h)
            place_camera(cam, target, r, u, f, 4 * length)
        cam.data.clip_end = 50 * length
        if ground is not None:
            ground.hide_render = view != "iso"
        sc = bpy.context.scene
        sc.render.resolution_x = args.width
        sc.render.resolution_y = round(args.width * frame_h / frame_w)
        aim_lights(lights, r, u, f)
        if args.no_render:
            print(f"scene set up for the {view} view (--no-render)")
            break
        sc.render.filepath = os.path.join(args.out, f"geometry_{args.style}_{view}.png")
        bpy.ops.render.render(write_still=True)
        scale_note = "" if view == "iso" and perspective_iso else f"  ({px_per_m:.0f} px/m)"
        print(f"{sc.render.filepath}  {sc.render.resolution_x}x{sc.render.resolution_y}{scale_note}")


if __name__ == "__main__":     # Blender --python runs it as __main__; importable for the helpers
    main()
