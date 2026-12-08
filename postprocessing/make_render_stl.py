#!/usr/bin/env python3
"""Fine tessellation of the SSAM-Gen5 STEP geometry for rendering (not for meshing).

    python3 postprocessing/make_render_stl.py [--curvature 120] [--size-max 1.5] [output.stl]

Writes geometry/aircraft_render.stl (binary) unless an output path is given. Same geometry,
symmetry-face removal and scaling as openfoam/scripts/make_stl.py (half model, y >= 0, metres,
0.75 m model), but meshed much finer so smooth shading has no faceting or wavy highlights:
  --curvature  elements per 2*pi of surface curvature (make_stl.py uses 40)
  --size-max   largest element in STEP units, mm of the 1 m aircraft (make_stl.py uses 4)
blender_geometry.py picks this file up automatically when it exists.
"""
import argparse
import os
import shutil
import subprocess
import sys
import tempfile

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def read_ascii_stl(path):
    tris = []
    for line in open(path):
        s = line.split()
        if s and s[0] == "vertex":
            tris.append([float(x) for x in s[1:4]])
    return np.array(tris).reshape(-1, 3, 3)


def write_binary_stl(path, V):
    n = np.cross(V[:, 1] - V[:, 0], V[:, 2] - V[:, 0])
    n /= np.linalg.norm(n, axis=1)[:, None] + 1e-30
    rec = np.zeros(len(V), dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("attr", "<u2")])
    rec["n"], rec["v"] = n, V
    with open(path, "wb") as f:
        f.write(b"SSAM-Gen5 render tessellation, half model, metres".ljust(80, b" "))
        f.write(np.uint32(len(V)).tobytes())
        f.write(rec.tobytes())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("output", nargs="?", default=os.path.join(ROOT, "geometry", "aircraft_render.stl"))
    ap.add_argument("--curvature", type=float, default=120)
    ap.add_argument("--size-max", type=float, default=1.5)
    args = ap.parse_args()
    out = os.path.abspath(args.output)

    work = tempfile.mkdtemp(prefix="render_stl_")
    os.symlink(os.path.join(ROOT, "geometry", "gen5_half.step"), os.path.join(work, "gen5_half.step"))
    with open(os.path.join(work, "render.geo"), "w") as f:
        f.write(f"""Merge "gen5_half.step";
Mesh.MeshSizeFromCurvature = {args.curvature};
Mesh.MeshSizeMax = {args.size_max};
Mesh.MeshSizeMin = 0.02;
Mesh.Algorithm = 6;
Mesh.Binary = 0;
Mesh.SaveAll = 1;
Mesh 2;
Save "raw.stl";
""")
    print(f"gmsh: curvature {args.curvature}, size-max {args.size_max} (log in {work})")
    r = subprocess.run(["gmsh", "render.geo", "-0", "-nt", "4"], cwd=work,
                       stdout=open(os.path.join(work, "log.gmsh"), "w"), stderr=subprocess.STDOUT)
    if r.returncode:
        sys.exit(f"gmsh failed, see {work}/log.gmsh")

    V = read_ascii_stl(os.path.join(work, "raw.stl"))
    V = V[~np.all(np.abs(V[:, :, 1]) < 1e-6, axis=1)] * 0.00075     # drop the symmetry face, mm -> m
    V[:, :, 1] = np.where(np.abs(V[:, :, 1]) < 1e-12, 0.0, V[:, :, 1])
    write_binary_stl(out, V)
    shutil.rmtree(work)
    P = V.reshape(-1, 3)
    print(f"{out}: {len(V)} triangles, {os.path.getsize(out) / 1e6:.1f} MB, "
          f"x {P[:, 0].min():.3f}..{P[:, 0].max():.3f} m, y {P[:, 1].min():.3f}..{P[:, 1].max():.3f} m")


if __name__ == "__main__":
    main()
