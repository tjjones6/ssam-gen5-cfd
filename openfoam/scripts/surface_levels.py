#!/usr/bin/env python3
"""How much of the aircraft surface sits at each snappyHexMesh refinement level.

    python3 openfoam/scripts/surface_levels.py simulations/grids/snappyCoarse simulations/grids/snappyMedium

For each mesh: number of aircraft faces, wetted area, and the share of faces and of area at
level 9 (surfMax) versus coarser. Face size h = sqrt(face area) is compared with the level-9
and level-8 cell sizes (baseCell / 2^level, baseCell read from system/meshParams); faces
smaller than their geometric mean count as level 9. Across a grid family the level-9 area
share should stay about the same (coarse: 72%). Needs a binary polyMesh (label 32, scalar 64).

With two or more meshes, each one is also compared with the one before it: the share of its
surface area at level 8 where the previous (coarser) mesh had level 9, i.e. locally coarser.
That should be ~0% for a proper grid family.
"""
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from foam_to_cgns import read_lists  # noqa: E402


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    prev = None
    for case in sys.argv[1:]:
        pm = os.path.join(case, "constant", "polyMesh")
        b = float(re.search(r"^baseCell\s+([\d.eE+-]+);",
                            open(os.path.join(case, "system", "meshParams")).read(), re.M).group(1))
        (pts,) = read_lists(os.path.join(pm, "points"), [np.dtype(("<f8", 3))])
        off, conn = read_lists(os.path.join(pm, "faces"), ["<i4", "<i4"])
        m = re.search(r"aircraft\s*\{[^}]*nFaces\s+(\d+);[^}]*startFace\s+(\d+);",
                      open(os.path.join(pm, "boundary")).read())
        n, start = int(m.group(1)), int(m.group(2))
        area = np.empty(n)
        for i in range(n):
            p = pts[conn[off[start + i]:off[start + i + 1]]]
            c = p.mean(0)
            area[i] = 0.5 * np.linalg.norm(np.cross(p - c, np.roll(p, -1, 0) - c).sum(0))
        h9, h8 = b / 2**9, b / 2**8
        l9 = np.sqrt(area) < np.sqrt(h9 * h8)
        centres = np.array([pts[conn[off[start + i]:off[start + i + 1]]].mean(0) for i in range(n)])
        print(f"{os.path.basename(os.path.normpath(case))}: {n} aircraft faces, area {area.sum():.5f} m2, "
              f"level 9 ({h9*1e3:.2f} mm): {l9.mean()*100:.1f}% of faces, {area[l9].sum()/area.sum()*100:.1f}% of area")
        if prev is not None:
            from scipy.spatial import cKDTree
            _, j = cKDTree(prev[0]).query(centres)
            worse = ~l9 & prev[1][j]
            print(f"    locally coarser than the previous mesh: {area[worse].sum()/area.sum()*100:.1f}% of area")
        prev = (centres, l9)


if __name__ == "__main__":
    main()
