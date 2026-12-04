#!/usr/bin/env python3
"""Make geometry/aircraft.stl for snappyHexMesh from geometry/gen5_half.step.

    python3 openfoam/scripts/make_stl.py [output.stl]     (default geometry/aircraft.stl)

1. gmsh meshes the STEP surfaces (openfoam/scripts/step2stl.geo), in mm, 1.0 m aircraft.
2. The symmetry cut face (triangles on y = 0) is removed: the domain's symmetry patch replaces it.
3. Scaled mm -> m and by 0.75 to the 0.75 m wind-tunnel model (Table 1 reference values).
gmsh runs in a temporary folder, so only the final STL is written.
"""
import os, re, shutil, subprocess, sys, tempfile
import numpy as np

root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
out = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(root, "geometry", "aircraft.stl"))
work = tempfile.mkdtemp(prefix="make_stl_")
os.chdir(work)
os.symlink(os.path.join(root, "geometry", "gen5_half.step"), "gen5_half.step")
# gmsh resolves Merge paths relative to the .geo file, so run a copy from here
shutil.copy(os.path.join(root, "openfoam", "scripts", "step2stl.geo"), "step2stl.geo")
r = subprocess.run(["gmsh", "step2stl.geo", "-0"], stdout=open("log.gmsh", "w"), stderr=subprocess.STDOUT)
if r.returncode:
    sys.exit(f"gmsh failed, see {work}/log.gmsh")

t = open("gen5_half_raw.stl").read()
V = np.concatenate([np.array(re.findall(r"vertex\s+(\S+)\s+(\S+)\s+(\S+)", b), float).reshape(-1, 3, 3)
                    for _, b in re.findall(r"solid (\S*)(.*?)endsolid", t, re.S)])
V = V[~np.all(np.abs(V[:, :, 1]) < 1e-6, axis=1)] * 0.00075
V[:, :, 1] = np.where(np.abs(V[:, :, 1]) < 1e-12, 0.0, V[:, :, 1])
n = np.cross(V[:, 1] - V[:, 0], V[:, 2] - V[:, 0])
n /= np.linalg.norm(n, axis=1)[:, None] + 1e-30
with open(out, "w") as f:
    f.write("solid aircraft\n")
    for nn, tri in zip(n, V):
        f.write(f" facet normal {nn[0]:.6e} {nn[1]:.6e} {nn[2]:.6e}\n  outer loop\n")
        for p in tri:
            f.write(f"   vertex {p[0]:.9e} {p[1]:.9e} {p[2]:.9e}\n")
        f.write("  endloop\n endfacet\n")
    f.write("endsolid aircraft\n")
P = V.reshape(-1, 3)
shutil.rmtree(work)
print(f"{out}: {len(V)} triangles, bbox {P.min(0).round(4)} {P.max(0).round(4)}")
