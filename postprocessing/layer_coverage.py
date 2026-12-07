#!/usr/bin/env python3
"""Prism-layer coverage of a snappyHexMesh grid, from the mesh alone (no solution needed).

    python3 postprocessing/layer_coverage.py medium mediumLayers     # simulations/grids/snappy<Name>
    python3 postprocessing/layer_coverage.py medium --plot            # also map the holes

A wall face counts as "no layer" when the centre of its wall cell lies further from the face
than 0.25 sqrt(face area): a layer cell is thin (first layer ~0.2 mm against ~1.1 mm faces on
medium), a cell without layers is roughly cubic. The holes are split into two kinds, which have
different causes in snappyHexMesh:
  edge   within two faces of a sharp edge (surface turns > 50 deg: leading/trailing edges, tips).
         Layers stop there because of addLayersControls/featureAngle.
  blob   everywhere else: patches on smooth surfaces where layer addition was rolled back because
         the extruded cells failed meshQualityControls.
Coverage is also printed from log.snappyHexMesh ("Added ... cells": layer cells added against
the target). --plot writes postprocessing/figures/miscellaneous/layer_holes_<grid>.png (plan
views of the upper and lower surfaces). Needs a binary mesh (label 32, scalar 64).
"""
import argparse
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "openfoam", "scripts"))
from foam_to_cgns import read_lists  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
EDGE_ANGLE = 50.0   # [deg] normal turning that counts as a sharp edge (180 - featureAngle 130)


def grid_dir(name):
    if os.path.isdir(name):
        return os.path.abspath(name)
    return os.path.join(ROOT, "simulations", "grids", "snappy" + name[0].upper() + name[1:])


def analyse(gdir):
    pm = os.path.join(gdir, "constant", "polyMesh")
    (pts,) = read_lists(os.path.join(pm, "points"), [np.dtype(("<f8", 3))])
    off, conn = read_lists(os.path.join(pm, "faces"), ["<i4", "<i4"])
    (own,) = read_lists(os.path.join(pm, "owner"), ["<i4"])
    (nei,) = read_lists(os.path.join(pm, "neighbour"), ["<i4"])
    m = re.search(r"aircraft\s*\{[^}]*nFaces\s+(\d+);[^}]*startFace\s+(\d+);",
                  open(os.path.join(pm, "boundary")).read())
    n, start = int(m.group(1)), int(m.group(2))

    nf = len(off) - 1
    cnt = np.diff(off)
    fid = np.repeat(np.arange(nf), cnt)
    Cf = np.zeros((nf, 3))
    np.add.at(Cf, fid, pts[conn])
    Cf /= cnt[:, None]

    # wall faces: area vectors by fan triangulation about the face centre
    W = np.arange(start, start + n)
    sl = slice(off[start], off[start + n])
    wid = fid[sl] - start
    p0 = pts[conn[sl]]
    nxt = np.arange(off[start], off[start + n]) + 1
    last = np.r_[off[start + 1:start + n + 1]] - 1           # last vertex of each face wraps to first
    nxt[last - off[start]] = off[start:start + n]
    p1 = pts[conn[nxt]]
    c = Cf[W][wid]
    Sf = np.zeros((n, 3))
    np.add.at(Sf, wid, 0.5 * np.cross(p0 - c, p1 - c))
    A = np.linalg.norm(Sf, axis=1)
    N = -Sf / A[:, None]                                     # into the fluid

    # wall-cell centre ~ mean of its face centres
    ncell = max(own.max(), nei.max()) + 1
    cc = np.zeros((ncell, 3))
    cn = np.zeros(ncell)
    np.add.at(cc, own, Cf)
    np.add.at(cn, own, 1)
    np.add.at(cc, nei, Cf[:len(nei)])
    np.add.at(cn, nei, 1)
    cc /= cn[:, None]
    h = np.einsum("ij,ij->i", cc[own[W]] - Cf[W], N)
    hole = h > 0.25 * np.sqrt(A)

    # sharp edges: largest normal turning to any face sharing a point, grown by two face rings
    wpts = conn[sl]
    order = np.argsort(wpts, kind="stable")
    sp, sf = wpts[order], wid[order]
    bounds = np.flatnonzero(np.r_[True, sp[1:] != sp[:-1], True])
    turn = np.zeros(n)
    groups = [sf[a:b] for a, b in zip(bounds[:-1], bounds[1:])]
    for g in groups:
        if len(g) > 1:
            d = np.clip(N[g] @ N[g].T, -1, 1).min(1)
            turn[g] = np.maximum(turn[g], np.degrees(np.arccos(d)))
    edge = turn > EDGE_ANGLE
    for _ in range(2):
        grown = edge.copy()
        for g in groups:
            if edge[g].any():
                grown[g] = True
        edge = grown
    return dict(Cf=Cf[W], N=N, A=A, hole=hole, edge=edge)


def log_coverage(gdir):
    log = os.path.join(gdir, "log.snappyHexMesh")
    try:
        added = [l for l in open(log) if l.startswith("Added ")]
    except OSError:
        return None
    m = re.search(r"\(([\d.]+)%\)", added[-1]) if added else None
    return float(m.group(1)) if m else None


def plot(r, name, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from plot_style import INK, INK2, SEP, SERIES, header, setup, style
    setup()
    fig, axes = plt.subplots(1, 2, figsize=(14, 4.0))
    x, y = r["Cf"][:, 0], r["Cf"][:, 1]
    for ax, upper in zip(axes, (True, False)):
        s = (r["N"][:, 2] >= 0) == upper
        ok, he, hb = s & ~r["hole"], s & r["hole"] & r["edge"], s & r["hole"] & ~r["edge"]
        ax.scatter(x[ok], y[ok], s=0.15, color="#d6d6d6", rasterized=True, label="Layers")
        ax.scatter(x[he], y[he], s=1.2, color=SERIES[0], rasterized=True, label="No layers: sharp edge")
        ax.scatter(x[hb], y[hb], s=1.2, color=SERIES[1], rasterized=True, label="No layers: elsewhere")
        ax.set_aspect("equal")
        ax.set_title("Upper Surface" if upper else "Lower Surface", loc="left", color=INK)
        ax.set_xlabel("x [m]", color=INK)
        style(ax)
    axes[0].set_ylabel("y [m]", color=INK)
    leg = axes[1].legend(loc="upper left", bbox_to_anchor=(1.01, 1), frameon=False, markerscale=8)
    for t in leg.get_texts():
        t.set_color(INK)
    a, h = r["A"], r["hole"]
    sub = SEP.join([name, f"no layers on {100 * a[h].sum() / a.sum():.1f}% of wall area",
                    f"edges {100 * a[h & r['edge']].sum() / a.sum():.1f}%",
                    f"elsewhere {100 * a[h & ~r['edge']].sum() / a.sum():.1f}%"])
    fig.tight_layout(rect=(0, 0, 1, header(fig, "Prism-Layer Coverage", sub)))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    fig.savefig(out, dpi=150)
    print(f"wrote {out}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("grids", nargs="+", help="grid names (medium, mediumLayers, ...) or grid folders")
    ap.add_argument("--plot", action="store_true", help="map the holes of each grid")
    a = ap.parse_args()
    print(f"{'grid':16s} {'layer cells':>11s} {'no-layer area':>13s} {'at edges':>9s} {'elsewhere':>9s}")
    for g in a.grids:
        gdir = grid_dir(g)
        r = analyse(gdir)
        A, h, e = r["A"], r["hole"], r["edge"]
        cov = log_coverage(gdir)
        tot = A.sum()
        print(f"{g:16s} {(f'{cov:.1f}%' if cov is not None else '-'):>11s} {100 * A[h].sum() / tot:12.1f}% "
              f"{100 * A[h & e].sum() / tot:8.1f}% {100 * A[h & ~e].sum() / tot:8.1f}%")
        if a.plot:
            name = os.path.basename(gdir)
            plot(r, name, os.path.join(ROOT, "postprocessing", "figures", "miscellaneous", f"layer_holes_{name}.png"))


if __name__ == "__main__":
    main()
