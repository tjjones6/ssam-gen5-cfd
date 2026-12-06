#!/usr/bin/env python3
"""Where on the aircraft do the pitching moment and y+ come from, and how do they change between grids?

    python3 postprocessing/surface_breakdown.py simulations/cases/spalartAllmaras/openfoam{Medium,Fine}/a25

For each OpenFOAM case (latest time; needs the p, wallShearStress and yPlus fields written by
the template) the aircraft surface is split into regions, and for each region it prints:
  area      share of the wetted area
  noLayer   share of the region's area without prism layers. The wall distance of the first
            cell centre is y = y+ nu / u_tau with u_tau = sqrt(|wall shear stress|); a face counts
            as "no layer" when y > 0.25 sqrt(face area), i.e. the first cell is a full surface
            cell rather than a thin layer cell
  y+        area-weighted mean y+ and the share of area with y+ > 30
  CM        the region's contribution to the nose-up pitching moment coefficient about the CoG
            (pressure + viscous, the same reference values as system/forceCoeffs)
With two or more cases, each region's CM change from the previous case is also printed, so the
regions that drive a grid dependence of CM stand out.

Regions: component (fuselage: within the fuselage half-width; wing; fin: steep surfaces
outboard of the fuselage; horizontal tail: aft of the wing) x upper/lower side, using the
face normal. They are coarse geometric bins, good enough to locate a change, not exact parts.
Needs a binary mesh and fields (label 32, scalar 64).
"""
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "openfoam", "scripts"))
from foam_to_cgns import read_lists  # noqa: E402

COFR = np.array([0.4385, 0.0, 0.0])
FUSE_HALF_WIDTH = 0.045   # [m] |y| below this counts as fuselage
TAIL_X = 0.62             # [m] surfaces aft of this (outboard of the fuselage) count as tail


def latest_time(case):
    times = [d for d in os.listdir(case) if re.fullmatch(r"\d+(\.\d+)?", d) and d != "0"]
    return max(times, key=float)


def patch_field(path, patch, dtype):
    """Values of a nonuniform boundary field (binary) on one patch."""
    b = open(path, "rb").read()
    i = b.index(patch.encode(), b.index(b"boundaryField"))
    m = re.compile(rb"nonuniform\s+List<\w+>\s+(\d+)\s*\(").search(b, i)
    return np.frombuffer(b, dtype=dtype, count=int(m.group(1)), offset=m.end())


def internal_field(path, dtype):
    b = open(path, "rb").read()
    m = re.compile(rb"internalField\s+nonuniform\s+List<\w+>\s+(\d+)\s*\(").search(b)
    return np.frombuffer(b, dtype=dtype, count=int(m.group(1)), offset=m.end())


def params(case):
    t = open(os.path.join(case, "system", "caseParams")).read()
    get = lambda k: float(re.search(rf"^{k}\s+([\d.eE+-]+);", t, re.M).group(1))
    f = open(os.path.join(case, "system", "forceCoeffs")).read()
    getf = lambda k: float(re.search(rf"^\s*{k}\s+([\d.eE+-]+);", f, re.M).group(1))
    tp = open(os.path.join(case, "constant", "transportProperties")).read()
    nu = float(re.search(r"^nu\b[^;]*?([\d.]+[eE][+-]?\d+|[\d.]+)\s*;", tp, re.M).group(1))
    return get("aoa"), get("Uinf"), nu, getf("lRef"), getf("Aref")


def load(case):
    pm = os.path.join(case, "constant", "polyMesh")
    (pts,) = read_lists(os.path.join(pm, "points"), [np.dtype(("<f8", 3))])
    off, conn = read_lists(os.path.join(pm, "faces"), ["<i4", "<i4"])
    (own,) = read_lists(os.path.join(pm, "owner"), ["<i4"])
    m = re.search(r"aircraft\s*\{[^}]*nFaces\s+(\d+);[^}]*startFace\s+(\d+);",
                  open(os.path.join(pm, "boundary")).read())
    n, start = int(m.group(1)), int(m.group(2))

    # face area vectors (pointing out of the fluid, i.e. into the aircraft) and centres
    Sf, Cf = np.empty((n, 3)), np.empty((n, 3))
    for i in range(n):
        p = pts[conn[off[start + i]:off[start + i + 1]]]
        c = p.mean(0)
        Sf[i] = 0.5 * np.cross(p - c, np.roll(p, -1, 0) - c).sum(0)
        Cf[i] = c
    A = np.linalg.norm(Sf, axis=1)

    t = os.path.join(case, latest_time(case))
    p = internal_field(os.path.join(t, "p"), "<f8")[own[start:start + n]]    # zeroGradient wall
    tau = patch_field(os.path.join(t, "wallShearStress"), "aircraft", np.dtype(("<f8", 3)))
    yp = patch_field(os.path.join(t, "yPlus"), "aircraft", "<f8")
    aoa, U, nu, lref, aref = params(case)

    # force on the body per face (kinematic, rho = 1): pressure along Sf, viscous from the
    # wall shear stress (OpenFOAM's wallShearStress is the stress on the fluid, so minus it)
    F = p[:, None] * Sf - tau * A[:, None]
    M = np.cross(Cf - COFR, F)
    cm = M[:, 1] / (0.5 * U**2 * aref * lref)          # pitch axis +y, nose-up positive
    utau = np.sqrt(np.linalg.norm(tau, axis=1))
    y = yp * nu / np.maximum(utau, 1e-12)
    nolayer = y > 0.25 * np.sqrt(A)

    nz = -Sf[:, 2] / A                                  # outward (into the fluid) normal, z part
    ny = -Sf[:, 1] / A
    span = np.abs(Cf[:, 1])
    comp = np.where(span < FUSE_HALF_WIDTH, "fuselage",
                    np.where(np.abs(ny) > 0.7, "fin",
                             np.where(Cf[:, 0] > TAIL_X, "tail", "wing")))
    side = np.where(nz >= 0, "upper", "lower")
    region = np.char.add(np.char.add(comp.astype(str), " "), side)
    return dict(name=case, region=region, A=A, cm=cm, yp=yp, nolayer=nolayer, t=latest_time(case))


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    data = [load(c) for c in sys.argv[1:]]
    regions = sorted(set(np.concatenate([d["region"] for d in data])))
    prev = None
    for d in data:
        label = "/".join(os.path.normpath(d["name"]).split(os.sep)[-2:])
        print(f"\n== {label}  (time {d['t']}, {len(d['A'])} faces, total CM {d['cm'].sum():+.5f})")
        print(f"{'region':16} {'area%':>6} {'noLayer%':>8} {'y+ mean':>7} {'y+>30%':>7} | {'CM':>9}"
              + (f" {'dCM vs prev':>11}" if prev else ""))
        tot = d["A"].sum()
        for r in regions:
            k = d["region"] == r
            if not k.any():
                continue
            a = d["A"][k]
            line = (f"{r:16} {100*a.sum()/tot:6.1f} {100*a[d['nolayer'][k]].sum()/a.sum():8.1f}"
                    f" {np.average(d['yp'][k], weights=a):7.1f} {100*a[d['yp'][k] > 30].sum()/a.sum():7.1f}"
                    f" | {d['cm'][k].sum():+9.5f}")
            if prev:
                pk = prev["region"] == r
                line += f" {d['cm'][k].sum() - prev['cm'][pk].sum():+11.5f}"
            print(line)
        a = d["A"]
        print(f"{'all':16} {100.0:6.1f} {100*a[d['nolayer']].sum()/tot:8.1f}"
              f" {np.average(d['yp'], weights=a):7.1f} {100*a[d['yp'] > 30].sum()/tot:7.1f} | {d['cm'].sum():+9.5f}"
              + (f" {d['cm'].sum() - prev['cm'].sum():+11.5f}" if prev else ""))
        prev = d


if __name__ == "__main__":
    main()
