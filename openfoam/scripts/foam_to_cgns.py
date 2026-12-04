#!/usr/bin/env python3
"""Convert an OpenFOAM polyMesh (binary, label=32, scalar=64) to a CGNS grid.

    ~/.venvs/meshio/bin/python openfoam/scripts/foam_to_cgns.py simulations/grids/snappyCoarse \
        simulations/grids/snappyToCgnsCoarse/snappyCoarse.cgns

snappyHexMesh cells at refinement jumps are polyhedra, so the whole mesh is written
face-based: one NGON_n section (faces) and one NFACE_n section (cells). Boundary
patches become BCs (FaceCenter, PointRange) with the patch names. Coordinates are
written unchanged, in metres. Uses the CGNS 3.4 library (apt: cgns-convert).
"""
import ctypes as C
import ctypes.util
import os
import re
import sys

import numpy as np

CG_MODE_WRITE = 1
UNSTRUCTURED, REALDOUBLE, NGON, NFACE, POINTRANGE, FACECENTER = 3, 4, 22, 23, 4, 4
BC_TYPE = {"wall": 20, "symmetry": 16, "symmetryPlane": 16}   # BCWall, BCSymmetryPlane
BC_FARFIELD = 7


def read_lists(path, dtypes):
    """Read consecutive binary lists 'N(raw bytes)' that follow the FoamFile header."""
    b = open(path, "rb").read()
    head = b[:b.index(b"}")]
    if b"binary" not in head or b"label=32;scalar=64" not in head:
        sys.exit(f"{path}: expected binary, label=32;scalar=64")
    pos, out = len(head) + 1, []
    for dt in dtypes:
        m = re.compile(rb"(?:^|\n)\s*(\d+)\s*\(").search(b, pos)
        a = np.frombuffer(b, dtype=dt, count=int(m.group(1)), offset=m.end())
        pos = m.end() + a.nbytes
        assert b[pos:pos + 1] == b")", path
        out.append(a)
    return out


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    pm = os.path.join(sys.argv[1], "constant", "polyMesh")
    P = lambda f: os.path.join(pm, f)
    (pts,) = read_lists(P("points"), [np.dtype(("<f8", 3))])
    off, conn = read_lists(P("faces"), ["<i4", "<i4"])
    (own,) = read_lists(P("owner"), ["<i4"])
    (nei,) = read_lists(P("neighbour"), ["<i4"])
    nP, nF, nI, nC = len(pts), len(own), len(nei), int(max(own.max(), nei.max())) + 1
    assert len(off) == nF + 1
    txt = open(P("boundary")).read()
    patches = [(n, re.search(r"\btype\s+(\w+)", d).group(1), int(re.search(r"nFaces\s+(\d+)", d).group(1)),
                int(re.search(r"startFace\s+(\d+)", d).group(1)))
               for n, d in re.findall(r"(\w+)\s*\{([^}]*nFaces[^}]*)\}", txt)]
    assert sum(p[2] for p in patches) == nF - nI, "boundary patches do not cover all boundary faces"

    ngon = conn.astype(np.int64) + 1
    # OpenFOAM face normals point out of the owner: + for owner, - for neighbour
    fid = np.arange(1, nF + 1, dtype=np.int64)
    cell, sface = np.concatenate([own, nei]), np.concatenate([fid, -fid[:nI]])
    order = np.argsort(cell, kind="stable")
    coff = np.concatenate([[0], np.cumsum(np.bincount(cell, minlength=nC))])
    nface = sface[order]
    assert len(coff) == nC + 1 and coff[-1] == len(nface) == nF + nI

    lib = C.CDLL(ctypes.util.find_library("cgns") or "libcgns.so.3.4")
    lib.cg_get_error.restype = C.c_char_p
    out = sys.argv[2]
    if os.path.exists(out):
        sys.exit(f"{out} exists, not overwriting")

    def ck(err):
        if err:
            if os.path.exists(out):
                os.remove(out)                       # created by this run, incomplete
            sys.exit("CGNS: " + lib.cg_get_error().decode())

    fn, B, Z, S, X, BC = (C.c_int() for _ in range(6))
    ck(lib.cg_set_file_type(2))                      # HDF5
    ck(lib.cg_open(out.encode(), CG_MODE_WRITE, C.byref(fn)))
    it, L = np.int32, C.c_int32                      # cgsize_t of the Ubuntu library is 32-bit
    keep = []

    def arr(a):                                      # pointer to a 32-bit copy that stays alive
        keep.append(np.ascontiguousarray(a, it))
        return keep[-1].ctypes.data_as(C.c_void_p)

    ck(lib.cg_base_write(fn, b"Base", 3, 3, C.byref(B)))
    size = np.array([nP, nC, 0], it)
    ck(lib.cg_zone_write(fn, B, b"Zone1", arr(size), UNSTRUCTURED, C.byref(Z)))
    for i, n in enumerate((b"CoordinateX", b"CoordinateY", b"CoordinateZ")):
        x = np.ascontiguousarray(pts[:, i])
        ck(lib.cg_coord_write(fn, B, Z, REALDOUBLE, n, x.ctypes.data_as(C.c_void_p), C.byref(X)))
    ck(lib.cg_poly_section_write(fn, B, Z, b"Faces", NGON, L(1), L(nF), 0, arr(ngon), arr(off), C.byref(S)))
    ck(lib.cg_poly_section_write(fn, B, Z, b"Cells", NFACE, L(nF + 1), L(nF + nC), 0, arr(nface), arr(coff), C.byref(S)))
    for name, typ, n, start in patches:
        r = np.array([start + 1, start + n], it)
        ck(lib.cg_boco_write(fn, B, Z, name.encode(), BC_TYPE.get(typ, BC_FARFIELD), POINTRANGE, L(2), arr(r), C.byref(BC)))
        ck(lib.cg_boco_gridlocation_write(fn, B, Z, BC, FACECENTER))
        print(f"  {name:10} {typ:10} {n:8} faces")
    ck(lib.cg_close(fn))
    print(f"{out}: {nP} points, {nF} faces, {nC} cells")


if __name__ == "__main__":
    main()
