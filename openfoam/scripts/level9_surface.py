#!/usr/bin/env python3
"""Write the part of the aircraft surface that is at level 9 on one mesh as an STL.

    python3 openfoam/scripts/level9_surface.py <level>     e.g. coarse
    (make_mesh.sh calls it: medium uses the coarse mesh, fine uses the medium mesh)

Output: geometry/aircraftL9_<level>.stl. make_mesh.sh uses it on the next finer level as a
refinement region at level 9, so every part of the surface that is at level 9 on one level is
also at level 9 on the next. The region is chained level to level (not always taken from
coarse) because each level's buffer zones add some level-9 area of their own. Without it,
snappyHexMesh's automatic surface refinement left ~10% of the medium surface (mostly the aft
wing) at level 8, i.e. coarser than on coarse, which breaks the grid study
(docs/decisions.md, 2026-12-03).

Faces count as level 9 when sqrt(area) < sqrt(h9 * h8), as in surface_levels.py.
Polygonal faces are fan-triangulated; they already lie on the snapped surface.
"""
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from foam_to_cgns import read_lists  # noqa: E402

if len(sys.argv) != 2:
    sys.exit(__doc__)
level = sys.argv[1]
root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
case = os.path.join(root, "simulations", "grids", "snappy" + level[:1].upper() + level[1:])
out = os.path.join(root, "geometry", f"aircraftL9_{level}.stl")

pm = os.path.join(case, "constant", "polyMesh")
if not os.path.isdir(pm):
    sys.exit(f"missing {pm}: build that mesh first (make_mesh.sh {level})")
b = float(re.search(r"^baseCell\s+([\d.eE+-]+);",
                    open(os.path.join(case, "system", "meshParams")).read(), re.M).group(1))
(pts,) = read_lists(os.path.join(pm, "points"), [np.dtype(("<f8", 3))])
off, conn = read_lists(os.path.join(pm, "faces"), ["<i4", "<i4"])
m = re.search(r"aircraft\s*\{[^}]*nFaces\s+(\d+);[^}]*startFace\s+(\d+);",
              open(os.path.join(pm, "boundary")).read())
n, start = int(m.group(1)), int(m.group(2))
cut = np.sqrt(b / 2**9 * b / 2**8)

tris, area_l9, area_all = [], 0.0, 0.0
for i in range(n):
    p = pts[conn[off[start + i]:off[start + i + 1]]]
    c = p.mean(0)
    a = 0.5 * np.linalg.norm(np.cross(p - c, np.roll(p, -1, 0) - c).sum(0))
    area_all += a
    if np.sqrt(a) < cut:
        area_l9 += a
        tris += [(p[0], p[k], p[k + 1]) for k in range(1, len(p) - 1)]

with open(out, "w") as f:
    f.write("solid aircraftL9\n")
    for t in tris:
        nn = np.cross(t[1] - t[0], t[2] - t[0])
        nn /= np.linalg.norm(nn) + 1e-30
        f.write(f" facet normal {nn[0]:.6e} {nn[1]:.6e} {nn[2]:.6e}\n  outer loop\n")
        for q in t:
            f.write(f"   vertex {q[0]:.9e} {q[1]:.9e} {q[2]:.9e}\n")
        f.write("  endloop\n endfacet\n")
    f.write("endsolid aircraftL9\n")
print(f"{out}: {len(tris)} triangles, {area_l9 / area_all * 100:.1f}% of the {level} aircraft area")
