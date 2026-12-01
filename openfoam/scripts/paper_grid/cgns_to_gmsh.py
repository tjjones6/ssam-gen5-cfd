#!/usr/bin/env python3
"""Convert an unstructured single-zone CGNS grid (HDF5) to Gmsh v2.2 ASCII.

The output can be read by OpenFOAM's gmshToFoam. Boundary element sections
named like "tri_<patch>" / "quad_<patch>" / "<patch>" are merged into one
physical group per patch; volume elements go into the group "fluid".

Usage:  cgns_to_gmsh.py input.cgns output.msh
"""
import sys
import time

import h5py
import numpy as np

# CGNS element type -> (gmsh type, nodes per element, dimension)
# Node orderings of these linear elements are identical in CGNS and Gmsh.
CGNS_TO_GMSH = {
    5: (2, 3, 2),    # TRI_3
    7: (3, 4, 2),    # QUAD_4
    10: (4, 4, 3),   # TETRA_4
    12: (7, 5, 3),   # PYRA_5
    14: (6, 6, 3),   # PENTA_6
    17: (5, 8, 3),   # HEXA_8
}
CHUNK = 500_000


def label(node):
    lab = node.attrs.get("label", b"")
    return lab.decode() if isinstance(lab, bytes) else str(lab)


def find_zone(f):
    zones = [z for b in f.values() if isinstance(b, h5py.Group) and label(b) == "CGNSBase_t"
             for z in b.values() if isinstance(z, h5py.Group) and label(z) == "Zone_t"]
    if len(zones) != 1:
        sys.exit(f"Expected exactly one zone, found {len(zones)}")
    return zones[0]


def patch_name(section):
    for prefix in ("tri_", "quad_"):
        if section.startswith(prefix):
            return section[len(prefix):]
    return section


def write_block(out, first_id, gtype, phys, conn):
    """Write elements: id type 2 phys phys n1 n2 ..."""
    n = conn.shape[0]
    for s in range(0, n, CHUNK):
        c = conn[s:s + CHUNK]
        ids = np.arange(first_id + s, first_id + s + c.shape[0])[:, None]
        head = np.column_stack([ids, np.full_like(ids, gtype), np.full_like(ids, 2),
                                np.full_like(ids, phys), np.full_like(ids, phys)])
        np.savetxt(out, np.hstack([head, c]), fmt="%d")
    return first_id + n


def main(src, dst):
    t0 = time.time()
    zone = find_zone(h5py.File(src, "r"))
    xyz = np.column_stack([zone[f"GridCoordinates/Coordinate{a}/ data"][()] for a in "XYZ"])

    volume, boundary = [], {}
    for name, sec in zone.items():
        if not (isinstance(sec, h5py.Group) and label(sec) == "Elements_t"):
            continue
        ctype = int(sec[" data"][()][0])
        if ctype not in CGNS_TO_GMSH:
            sys.exit(f"Section {name}: unsupported CGNS element type {ctype} (mixed/high-order?)")
        gtype, nn, dim = CGNS_TO_GMSH[ctype]
        conn = sec["ElementConnectivity/ data"][()].reshape(-1, nn)
        if dim == 3:
            volume.append((gtype, conn))
        else:
            boundary.setdefault(patch_name(name), []).append((gtype, conn))

    patches = sorted(boundary)
    phys = {p: i + 1 for i, p in enumerate(patches)}
    fluid_tag = len(patches) + 1
    n_vol = sum(c.shape[0] for _, c in volume)
    n_bnd = sum(c.shape[0] for blocks in boundary.values() for _, c in blocks)
    print(f"{xyz.shape[0]} points, {n_vol} cells, {n_bnd} boundary faces, {len(patches)} patches")
    for p in patches:
        print(f"  {p:20s} {sum(c.shape[0] for _, c in boundary[p]):>9d} faces")

    with open(dst, "w") as out:
        out.write("$MeshFormat\n2.2 0 8\n$EndMeshFormat\n$PhysicalNames\n")
        out.write(f"{len(patches) + 1}\n")
        for p in patches:
            out.write(f'2 {phys[p]} "{p}"\n')
        out.write(f'3 {fluid_tag} "fluid"\n$EndPhysicalNames\n')

        out.write(f"$Nodes\n{xyz.shape[0]}\n")
        for s in range(0, xyz.shape[0], CHUNK):
            block = np.column_stack([np.arange(s + 1, s + 1 + len(xyz[s:s + CHUNK])), xyz[s:s + CHUNK]])
            np.savetxt(out, block, fmt=["%d", "%.17g", "%.17g", "%.17g"])
        out.write("$EndNodes\n")

        out.write(f"$Elements\n{n_vol + n_bnd}\n")
        eid = 1
        for p in patches:
            for gtype, conn in boundary[p]:
                eid = write_block(out, eid, gtype, phys[p], conn)
        for gtype, conn in volume:
            eid = write_block(out, eid, gtype, fluid_tag, conn)
        out.write("$EndElements\n")
    print(f"Wrote {dst} in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
