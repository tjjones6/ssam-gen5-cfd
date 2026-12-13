"""Closed refinement surfaces around the vortex system of a RANS solution, for the DDES mesh.

    pvbatch postprocessing/export_vortex_region.py medium 30
    pvbatch postprocessing/export_vortex_region.py medium 30 --qstar 1 --pads 0.010 0.030 --levels 8 7

Q* = Q (c / U_inf)^2 (as in export_q_isosurface.py) is sampled from the RANS solution onto a
uniform grid (--spacing, default 5 mm) inside --box. The vortex region is every grid point with
Q* >= --qstar. It is mirrored about the symmetry plane y = 0, so the surfaces close outside the
domain instead of on the plane, and grown outward by each padding distance with a Euclidean
distance map: the RANS solution fixes where the vortices are only approximately, and in DDES their
breakdown position moves upstream and fluctuates, so the region is refined with margin, not only
the isosurface. Each grown region is written as a closed STL (contour of the distance map,
decimated), for snappyHexMesh refinementRegions in "inside" mode:

    openfoam/snappyMeshTemplate/variants/<variant>/vortexL<level>.stl     (one per --pads/--levels)

Refinement by distance from the Q isosurface itself would not work: the isosurface is a shell around
each vortex tube, and the core of a tube wider than the distance band would stay coarse.

The volume of each region and an estimate of the cells it adds on the --base-cell background
(cell size baseCell / 2^level) are printed and written to <variant>/vortexRegion.json.

Runs with ParaView's pvbatch (Windows pvbatch.exe from WSL), which provides VTK and numpy.
"""
import argparse
import json
import os
import sys

import numpy as np
import vtk
from paraview import servermanager as sm
from paraview.simple import OpenFOAMReader, ResampleToImage
from vtk.util import numpy_support as ns

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C_REF, U_INF = 0.2265, 20.0
MODELS = {"SA": "spalartAllmaras", "SST": "kOmegaSST", "RKE": "realizableKE", "SSTLM": "kOmegaSSTLM"}


def aoa_folder(a):
    v = float(a)
    return ("am" if v < 0 else "a") + f"{int(abs(v)):02d}"


def bad_edges(poly):
    """Number of boundary plus non-manifold edges: 0 for a closed manifold surface."""
    f = vtk.vtkFeatureEdges()
    f.SetInputData(poly)
    f.BoundaryEdgesOn()
    f.NonManifoldEdgesOn()
    f.FeatureEdgesOff()
    f.ManifoldEdgesOff()
    f.Update()
    return f.GetOutput().GetNumberOfCells()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("level", help="grid of the RANS solution: coarse | medium | fine")
    ap.add_argument("aoa", help="angle of attack in degrees")
    ap.add_argument("--model", default="SA", help="SA | SST | ... (default SA)")
    ap.add_argument("--time", type=float, help="time to read (default: latest)")
    ap.add_argument("--qstar", type=float, default=1.0, help="vortex region: Q* >= this (default 1)")
    ap.add_argument("--pads", type=float, nargs="+", default=[0.010, 0.030],
                    help="growth distances [m], one surface each (default 0.010 0.030)")
    ap.add_argument("--levels", type=int, nargs="+", default=[8, 7],
                    help="snappyHexMesh level for each pad, only for names and the estimate (default 8 7)")
    ap.add_argument("--spacing", type=float, default=0.005, help="sampling grid spacing [m] (default 0.005)")
    ap.add_argument("--box", type=float, nargs=6, default=[-0.10, 1.60, 0.0, 0.50, -0.20, 0.80],
                    metavar=("X0", "X1", "Y0", "Y1", "Z0", "Z1"), help="sampling box [m]; Y0 must be 0")
    ap.add_argument("--base-cell", type=float, default=0.5625, help="background cell [m] for the estimate (medium)")
    ap.add_argument("--keep", type=float, default=0.15, help="fraction of triangles kept by decimation (default 0.15)")
    ap.add_argument("--variant", default="des30", help="output folder under openfoam/snappyMeshTemplate/variants")
    a = ap.parse_args(sys.argv[1:])
    if len(a.pads) != len(a.levels):
        sys.exit("--pads and --levels need the same number of values")

    folder = MODELS.get(a.model.upper(), a.model)
    case = os.path.join(ROOT, "simulations", "cases", folder, f"openfoam{a.level.capitalize()}", aoa_folder(a.aoa))
    foam = os.path.join(case, "case.foam")
    if not os.path.exists(foam):
        open(foam, "w").close()
    r = OpenFOAMReader(FileName=foam)
    r.MeshRegions = ["internalMesh"]
    r.CellArrays = ["Q"]
    r.UpdatePipelineInformation()
    t = a.time if a.time is not None else max(r.TimestepValues)

    # sample Q on a uniform grid (points outside the fluid get vtkValidPointMask = 0)
    h = a.spacing
    x0, x1, y0, y1, z0, z1 = a.box
    n = [int(round((x1 - x0) / h)) + 1, int(round((y1 - y0) / h)) + 1, int(round((z1 - z0) / h)) + 1]
    x1, y1, z1 = x0 + (n[0] - 1) * h, y0 + (n[1] - 1) * h, z0 + (n[2] - 1) * h
    rs = ResampleToImage(Input=r, UseInputBounds=0, SamplingBounds=[x0, x1, y0, y1, z0, z1], SamplingDimensions=n)
    rs.UpdatePipeline(t)
    img = sm.Fetch(rs)
    q = ns.vtk_to_numpy(img.GetPointData().GetArray("Q")).reshape(n[2], n[1], n[0])   # [z, y, x]
    valid = ns.vtk_to_numpy(img.GetPointData().GetArray("vtkValidPointMask")).reshape(n[2], n[1], n[0])
    qstar = np.where(valid > 0, q, 0.0) * (C_REF / U_INF) ** 2
    region = qstar >= a.qstar
    print(f"case {case}  time {t:g}  grid {n[0]} x {n[1]} x {n[2]} at {h * 1000:g} mm;"
          f"  Q* >= {a.qstar:g}: {region.sum()} points, {region.sum() * h ** 3 * 1000:.2f} L (half model)")

    # mirror about y = 0 (row y = 0 is shared), so the grown surfaces close outside the domain
    full = np.concatenate([region[:, :0:-1, :], region], axis=1)
    ny = full.shape[1]
    # pad the image so no grown region touches its edge (closed contours)
    m = int(np.ceil(max(a.pads) / h)) + 2
    full = np.pad(full, m)
    nz2, ny2, nx2 = full.shape
    org = (x0 - m * h, -(ny // 2) * h - m * h, z0 - m * h)

    # Euclidean distance to the region: vtkImageEuclideanDistance gives the squared distance (in
    # voxels) to the nearest zero voxel, so the region is written as 0 and everything else as 1
    src = vtk.vtkImageData()
    src.SetDimensions(nx2, ny2, nz2)
    src.SetSpacing(h, h, h)
    src.SetOrigin(*org)
    src.GetPointData().SetScalars(ns.numpy_to_vtk((~full).astype(np.float32).ravel(), deep=True))
    ed = vtk.vtkImageEuclideanDistance()
    ed.SetInputData(src)
    ed.SetAlgorithmToSaito()
    ed.InitializeOn()
    ed.ConsiderAnisotropyOff()
    ed.Update()
    dist = np.sqrt(ns.vtk_to_numpy(ed.GetOutput().GetPointData().GetScalars())) * h
    dimg = vtk.vtkImageData()
    dimg.DeepCopy(src)
    dimg.GetPointData().SetScalars(ns.numpy_to_vtk(dist.astype(np.float32), deep=True))

    outdir = os.path.join(ROOT, "openfoam", "snappyMeshTemplate", "variants", a.variant)
    os.makedirs(outdir, exist_ok=True)
    meta = dict(case=case, time=t, qstar=a.qstar, spacing=h, box=a.box, base_cell=a.base_cell, regions=[])
    half = dist.reshape(nz2, ny2, nx2)[:, ny2 // 2:, :]          # y >= 0 only, for the volumes
    prev_vol, total = 0.0, 0.0
    for pad, lev in sorted(zip(a.pads, a.levels)):
        vol = float((half <= pad).sum() * h ** 3)
        cell = a.base_cell / 2 ** lev
        # cells added: the band between this pad and the previous one is at this level
        est = (vol - prev_vol) / cell ** 3
        total += est
        prev_vol = vol
        fe = vtk.vtkFlyingEdges3D()
        fe.SetInputData(dimg)
        # distances on the grid are sqrt(integer) * h, so a pad that is a whole number of
        # spacings puts grid points exactly on the contour and gives zero-area triangles
        # (OpenFOAM's surfaceCheck rejects them); shift the value off the lattice
        fe.SetValue(0, pad + 0.013 * h)
        fe.ComputeNormalsOff()
        fe.ComputeGradientsOff()
        fe.Update()
        # decimate without changing the topology, so the surface stays closed and manifold
        # (snappyHexMesh's "inside" test needs a watertight surface)
        dec = vtk.vtkDecimatePro()
        dec.SetInputConnection(fe.GetOutputPort())
        dec.SetTargetReduction(1 - a.keep)
        dec.PreserveTopologyOn()
        dec.SplittingOff()
        dec.BoundaryVertexDeletionOff()
        dec.Update()
        poly = dec.GetOutput()
        n_raw, open_raw = fe.GetOutput().GetNumberOfCells(), bad_edges(fe.GetOutput())
        open_edges = bad_edges(poly)
        if open_edges > open_raw:      # decimation broke the surface: keep the full contour
            print(f"  decimation opened {open_edges} edges; writing the undecimated contour")
            poly, open_edges = fe.GetOutput(), open_raw
        print(f"  contour {pad * 1000:g} mm: {n_raw} triangles, open/non-manifold edges {open_raw};"
              f" after decimation {open_edges}")
        name = f"vortexL{lev}.stl"
        w = vtk.vtkSTLWriter()
        w.SetInputData(poly)
        w.SetFileName(os.path.join(outdir, name))
        w.SetFileTypeToBinary()
        w.Write()
        print(f"{name}: grown {pad * 1000:g} mm, {poly.GetNumberOfCells()} triangles, open/non-manifold edges {open_edges};"
              f"  volume {vol * 1000:.1f} L (half model), level {lev} = {cell * 1000:.2f} mm,"
              f" ~{est / 1e6:.2f}M cells in its band")
        meta["regions"].append(dict(stl=name, pad=pad, level=lev, cell=cell, volume_half=vol,
                                    triangles=poly.GetNumberOfCells(), open_edges=open_edges, cells_est=est))
    meta["cells_added_est"] = total
    print(f"estimated cells in the refined bands: ~{total / 1e6:.1f}M (upper bound for the added cells: the "
          f"bands already hold some medium-grid cells, and cells inside the aircraft are removed)")
    json.dump(meta, open(os.path.join(outdir, "vortexRegion.json"), "w"), indent=2)
    print(f"wrote {outdir}")


if __name__ == "__main__":
    main()
