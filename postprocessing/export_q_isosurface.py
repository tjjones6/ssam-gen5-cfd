"""Export a normalised Q-criterion isosurface of one OpenFOAM case as a PLY for Blender.

    pvbatch postprocessing/export_q_isosurface.py medium 25
    pvbatch postprocessing/export_q_isosurface.py fine 25 --qstar 20 --time 3000
    pvbatch postprocessing/export_q_isosurface.py medium 25 --qstar 50 --model SST

Q* = Q (c / U_inf)^2, with c the mean aerodynamic chord (0.2265 m) and U_inf = 20 m/s, so the
threshold means the same thing on every grid and angle. The isosurface is cut to a box around the
aircraft and its wake (the far field holds only noise), small fragments are dropped, and |U|/U_inf
on the surface is written into the vertex colour (grey level, 0..1 over --urange) so Blender can
colour it with a ColorRamp: low axial velocity in a vortex core marks breakdown.

Runs with ParaView's pvbatch (Windows pvbatch.exe from WSL: the Linux 5.11 build has no Python).
Output: postprocessing/figures/blenderRenders/qiso_<model>_<level>_<aoa>_q<Q*>.ply (model SA, SST,
...) plus a .json with the settings and the colour range.
"""
import argparse
import json
import os
import struct
import sys

import numpy as np
from paraview.simple import (CellDatatoPointData, Clip, Connectivity, Contour, ExtractSurface, MergeBlocks, OpenFOAMReader,
                             ProgrammableFilter, Triangulate)
from paraview import servermanager as sm
from vtk.numpy_interface import dataset_adapter as dsa

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C_REF, U_INF = 0.2265, 20.0
# make_case.sh short names -> case folders (plot_style.py is not imported: pvbatch runs Windows Python)
MODELS = {"SA": "spalartAllmaras", "SST": "kOmegaSST", "RKE": "realizableKE", "SSTLM": "kOmegaSSTLM"}


def aoa_folder(a):
    v = float(a)
    return ("am" if v < 0 else "a") + f"{int(abs(v)):02d}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("level", help="coarse | medium | fine")
    ap.add_argument("aoa", help="angle of attack in degrees")
    ap.add_argument("--model", default="SA", help="SA | SST | RKE | SSTLM, or the folder under simulations/cases")
    ap.add_argument("--qstar", type=float, nargs="+", default=[10.0],
                    help="Q* threshold(s); one PLY per value from a single read (default 10)")
    ap.add_argument("--time", type=float, help="time step to read (default: latest)")
    ap.add_argument("--urange", type=float, nargs=2, default=[0.0, 2.0],
                    help="|U|/U_inf mapped to grey 0..1 (default 0 2)")
    ap.add_argument("--box", type=float, nargs=6, default=[-0.05, 1.60, 0.0, 0.50, -0.20, 0.80],
                    metavar=("X0", "X1", "Y0", "Y1", "Z0", "Z1"), help="keep the isosurface inside this box [m]")
    ap.add_argument("--wall-gap", type=float, default=0.004,
                    help="cut the isosurface closer than this to the aircraft wall [m]; removes the near-wall "
                         "sheet where the boundary layer meets an edge (default 0.004, 0 to keep)")
    ap.add_argument("--min-cells", type=int, default=200, help="drop fragments with fewer triangles")
    ap.add_argument("--out", help="output .ply")
    a = ap.parse_args(sys.argv[1:])
    folder = MODELS.get(a.model.upper(), a.model)
    short = {v: k for k, v in MODELS.items()}.get(folder, folder)

    case = os.path.join(ROOT, "simulations", "cases", folder, f"openfoam{a.level.capitalize()}", aoa_folder(a.aoa))
    foam = os.path.join(case, "case.foam")
    if not os.path.exists(foam):
        open(foam, "w").close()        # empty marker file the reader needs

    r = OpenFOAMReader(FileName=foam)
    r.MeshRegions = ["internalMesh"]
    r.CellArrays = ["Q", "U"]
    r.UpdatePipelineInformation()
    t = a.time if a.time is not None else max(r.TimestepValues)
    c2p = CellDatatoPointData(Input=r)  # point Q and U, so U is interpolated onto the isosurface
    wall = OpenFOAMReader(FileName=foam)
    wall.MeshRegions = ["patch/aircraft"]
    wall.CellArrays = []
    wall = ExtractSurface(Input=MergeBlocks(Input=wall))
    for qs in a.qstar:
        q_dim = qs * (U_INF / C_REF) ** 2
        print(f"case {case}  time {t:g}  Q* {qs:g} -> Q {q_dim:.4g} 1/s^2")

        iso = Contour(Input=c2p, ContourBy=["POINTS", "Q"], Isosurfaces=[q_dim], ComputeScalars=0)
        iso = MergeBlocks(Input=iso)       # the reader gives a multiblock; work on one dataset
        if a.wall_gap > 0:
            # unsigned distance from each isosurface point to the aircraft wall, then keep what lies
            # farther out than wall_gap
            wd = ProgrammableFilter(Input=[iso, wall], CopyArrays=1, Script="""
import vtk
from vtk.numpy_interface import dataset_adapter as dsa
surf = vtk.vtkPolyData(); surf.ShallowCopy(inputs[1].VTKObject)
f = vtk.vtkImplicitPolyDataDistance(); f.SetInput(surf)
pts = inputs[0].Points
d = vtk.vtkDoubleArray(); d.SetName('wdist'); d.SetNumberOfTuples(len(pts))
for i, p in enumerate(pts):
    d.SetValue(i, abs(f.EvaluateFunction(p)))
output.VTKObject.ShallowCopy(inputs[0].VTKObject)
output.VTKObject.GetPointData().AddArray(d)
""")
            iso = Clip(Input=wd, ClipType="Scalar", Scalars=["POINTS", "wdist"], Value=a.wall_gap, Invert=0)
        x0, x1, y0, y1, z0, z1 = a.box
        clip = Clip(Input=iso, ClipType="Box", Invert=1, Crinkleclip=0)
        clip.ClipType.Position = [x0, y0, z0]
        clip.ClipType.Length = [x1 - x0, y1 - y0, z1 - z0]
        # triangles only, then label connected regions; small fragments (near-wall specks, numerical
        # noise) are dropped below in numpy
        con = Connectivity(Input=Triangulate(Input=ExtractSurface(Input=clip)), ExtractionMode="Extract All Regions", ColorRegions=1)
        con = MergeBlocks(Input=con)
        con.UpdatePipeline(t)
        raw = sm.Fetch(con)
        d = dsa.WrapDataObject(raw)
        pts = np.asarray(d.Points, dtype=np.float32)
        region = np.asarray(d.CellData["RegionId"]).astype(int)
        cells = d.Polygons if hasattr(d, "Polygons") else d.Cells
        conn = np.asarray(cells).reshape(-1, 4)[:, 1:]         # [3, i, j, k] per triangle
        sizes = np.bincount(region)
        keep = np.flatnonzero(sizes >= a.min_cells)
        print(f"{len(sizes)} regions, keeping {len(keep)} with >= {a.min_cells} triangles")
        mask = np.isin(region, keep)
        faces = conn[mask]
        used = np.unique(faces)
        remap = -np.ones(len(pts), dtype=np.int64)
        remap[used] = np.arange(len(used))
        faces = remap[faces].astype(np.int32)
        pts = pts[used]
        umag = np.linalg.norm(np.asarray(d.PointData["U"])[used], axis=1) / U_INF
        lo, hi = a.urange
        grey = (np.clip((umag - lo) / (hi - lo), 0, 1) * 255).round().astype(np.uint8)
        print(f"{len(pts)} vertices, {len(faces)} triangles;  |U|/U_inf on surface {umag.min():.2f}..{umag.max():.2f}")

        out = a.out or os.path.join(ROOT, "postprocessing", "figures", "blenderRenders",
                                    f"qiso_{short}_{a.level}_{aoa_folder(a.aoa)}_q{qs:g}.ply")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "wb") as f:
            f.write((f"ply\nformat binary_little_endian 1.0\ncomment Q*={qs:g} {case} t={t:g}\n"
                     f"element vertex {len(pts)}\nproperty float x\nproperty float y\nproperty float z\n"
                     "property uchar red\nproperty uchar green\nproperty uchar blue\n"
                     f"element face {len(faces)}\nproperty list uchar int vertex_indices\nend_header\n").encode())
            v = np.zeros(len(pts), dtype=[("p", "<f4", 3), ("c", "u1", 3)])
            v["p"], v["c"] = pts, np.repeat(grey[:, None], 3, axis=1)
            f.write(v.tobytes())
            fa = np.zeros(len(faces), dtype=[("n", "u1"), ("i", "<i4", 3)])
            fa["n"], fa["i"] = 3, faces
            f.write(fa.tobytes())
        meta = dict(case=case, time=t, qstar=qs, q=q_dim, c_ref=C_REF, u_inf=U_INF, colour="|U|/U_inf",
                    urange=[lo, hi], box=a.box, wall_gap=a.wall_gap, vertices=int(len(pts)), triangles=int(len(faces)),
                    umag_min=float(umag.min()), umag_max=float(umag.max()))
        json.dump(meta, open(os.path.splitext(out)[0] + ".json", "w"), indent=2)
        print(f"wrote {out}")


if __name__ == "__main__":
    main()
