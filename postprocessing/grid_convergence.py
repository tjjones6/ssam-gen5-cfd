#!/usr/bin/env python3
"""Grid Convergence Index (Celik et al. 2008, J. Fluids Eng. 130, 078001) for CL, CD, CM.

    python3 postprocessing/grid_convergence.py      # SA grid study: a05 a15 a25, mean of last 500
    python3 postprocessing/grid_convergence.py simulations/cases/spalartAllmaras/openfoam{Coarse,Medium,Fine} a05 \
        --avg 500 --csv results/grid_convergence_SA.csv --plot results/grid_convergence_SA.png

Give three case groups (coarse, medium, fine, in that order) and one or more AoA folder names;
with none, the SA OpenFOAM grid study is used (openfoamCoarse/Medium/Fine, a05 a15 a25, --avg 500).
Coefficients are the mean of the last --avg iterations (same as compare_exp_cfd.py), and the cell
counts are read from each case's constant/polyMesh/owner header, so h ~ N^(-1/3).

Per coefficient:  p     observed order of accuracy (fixed-point iteration, Celik eq. 4)
                  ext   Richardson-extrapolated value (the "grid-independent" estimate)
                  ea21  relative change medium -> fine
                  GCI   fine-grid uncertainty, 1.25 * ea21 / (r21^p - 1), as % of the fine value
                  conv  monotonic (0 < R < 1), oscillatory (R < 0) or diverging (R > 1),
                        R = (phi1 - phi2) / (phi2 - phi3)
                  noise iterative uncertainty of the mean: max - min of the 100-iteration block
                        means over the last 300 iterations, largest of the three grids.
p, ext and GCI are only given for monotonic convergence (Celik's formula gives meaningless
p for R > 1 or strongly oscillating R) and when both grid changes exceed the noise; otherwise
the grid effect is not resolved by these runs and "spread" = (max - min) / fine of the three
grids is the best available bound. p far from the formal order (2) means the grids are not
in the asymptotic range.
"""
import argparse
import math
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from compare_exp_cfd import ROOT, history_openfoam, history_scflow, load_case  # noqa: E402

COLS = {"CL": 0, "CD": 1, "CM": 2}


def noise(case, k):
    """max - min of 100-iteration block means over the last 300 iterations."""
    h = history_openfoam(case)
    h = history_scflow(case) if h is None else h
    x = h[-300:, COLS[k]]
    return np.ptp([b.mean() for b in np.array_split(x, 3)])


def n_cells(case):
    head = open(os.path.join(case, "constant", "polyMesh", "owner"), "rb").read(2000).decode(errors="replace")
    return int(re.search(r"nCells:\s*(\d+)", head).group(1))


def gci(phi, n):
    """phi, n: coarse, medium, fine. Returns dict (Celik notation: 1 = fine, 3 = coarse)."""
    f3, f2, f1 = phi
    r21 = (n[2] / n[1]) ** (1 / 3)
    r32 = (n[1] / n[0]) ** (1 / 3)
    e21, e32 = f2 - f1, f3 - f2
    out = {"r21": r21, "r32": r32, "ea21": abs(e21 / f1) if f1 else float("nan")}
    if e21 == 0 or e32 == 0:
        return {**out, "R": float("nan"), "p": float("nan"), "ext": f1, "gci": 0.0}
    R = e21 / e32
    s = math.copysign(1, e32 / e21)
    p = 2.0
    for _ in range(200):
        try:
            q = math.log((r21**p - s) / (r32**p - s))
        except ValueError:
            p = float("nan")
            break
        p_new = abs(math.log(abs(e32 / e21)) + q) / math.log(r21)
        if abs(p_new - p) < 1e-8:
            p = p_new
            break
        p = p_new
    if not 0 < R < 1 or not math.isfinite(p) or p <= 0:
        return {**out, "R": R, "p": float("nan"), "ext": float("nan"), "gci": float("nan")}
    ext = (r21**p * f1 - f2) / (r21**p - 1)
    return {**out, "R": R, "p": p, "ext": ext, "gci": 1.25 * out["ea21"] / (r21**p - 1)}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cases", nargs="*", help="coarse, medium and fine case groups, then AoA folder names "
                                             "(default: the SA grid study, a05 a15 a25)")
    ap.add_argument("--avg", type=int, default=500, help="average over the last N iterations (default 500)")
    ap.add_argument("--csv", help="save the table here (e.g. results/grid_convergence_SA.csv)")
    ap.add_argument("--plot", help="save a figure here: each coefficient / its fine-grid value against "
                                   "h / h_fine, one line per AoA (e.g. results/grid_convergence_SA.png)")
    args = ap.parse_args()
    if not args.cases:
        sa = os.path.join(ROOT, "simulations", "cases", "spalartAllmaras")
        args.cases = [os.path.join(sa, f"openfoam{lv}") for lv in ("Coarse", "Medium", "Fine")] + ["a05", "a15", "a25"]
    if len(args.cases) < 4:
        ap.error("give three case groups (coarse, medium, fine) and at least one AoA folder name")
    args.groups, args.aoa = args.cases[:3], args.cases[3:]
    rows, curves = [], []

    for a in args.aoa:
        cases = [os.path.join(g, a) for g in args.groups]
        res = [load_case(c, args.avg) for c in cases]
        if any(r is None for r in res):
            print(f"{a}: missing results in " + ", ".join(c for c, r in zip(cases, res) if r is None))
            continue
        n = [n_cells(c) for c in cases]
        print(f"\n== {a}   cells {n[0]:,} / {n[1]:,} / {n[2]:,}   "
              f"r32 {(n[1]/n[0])**(1/3):.3f}  r21 {(n[2]/n[1])**(1/3):.3f}   (mean of last {args.avg})")
        print(f"     iterations {res[0]['iters']} / {res[1]['iters']} / {res[2]['iters']}")
        short = [lv for lv, r in zip(["coarse", "medium", "fine"], res) if r["iters"] < args.avg + 300]
        if short:
            print(f"     WARNING: {', '.join(short)} has fewer than {args.avg + 300} iterations, so the "
                  f"last {args.avg} include the start-up transient (first ~300); results not usable")
        print(f"{'':4} {'coarse':>8} {'medium':>8} {'fine':>8} | {'R':>6} {'conv':>11} {'p':>5} |"
              f" {'ext':>8} {'ea21%':>6} {'GCI%':>6} | {'noise':>7} {'spread%':>7}")
        for k in ["CL", "CD", "CM"]:
            phi = [r[k] for r in res]
            g = gci(phi, n)
            R = g["R"]
            conv = ("oscillatory" if R < 0 else "monotonic" if R < 1 else "diverging") if math.isfinite(R) else "-"
            nz = max(noise(c, k) for c in cases)
            if min(abs(phi[1] - phi[2]), abs(phi[0] - phi[1])) < nz:
                conv += "*"
                g["p"] = g["ext"] = g["gci"] = float("nan")
            spread = 100 * np.ptp(phi) / abs(phi[2])
            print(f"{k:4} {phi[0]:8.5f} {phi[1]:8.5f} {phi[2]:8.5f} | {R:6.2f} {conv:>11} {g['p']:5.2f} |"
                  f" {g['ext']:8.5f} {100*g['ea21']:6.2f} {100*g['gci']:6.2f} | {nz:7.5f} {spread:7.2f}")
            rows.append([a, k, *n, *(r["iters"] for r in res), *(f"{v:.6f}" for v in phi), f"{R:.4f}",
                         conv, f"{g['p']:.3f}", f"{g['ext']:.6f}", f"{100*g['ea21']:.3f}",
                         f"{100*g['gci']:.3f}", f"{nz:.6f}", f"{spread:.3f}", args.avg])
            curves.append((a, k, n, phi, g["ext"] if g["p"] >= 1 else float("nan")))
        print("* a grid change is smaller than the iterative noise: p/GCI not resolved, use spread")

    if args.csv:
        import csv
        with open(args.csv, "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["aoa", "coef", "cells_coarse", "cells_medium", "cells_fine", "iters_coarse",
                        "iters_medium", "iters_fine", "coarse", "medium", "fine", "R", "convergence", "p",
                        "extrapolated", "ea21_pct", "gci_fine_pct", "noise", "spread_pct", "avg_last"])
            w.writerows(rows)
        print(f"\ncsv: {args.csv}")

    if args.plot and curves:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, 3, figsize=(13, 4))
        names = {"CL": "$C_L$", "CD": "$C_D$", "CM": "$C_m$"}
        aoas = list(dict.fromkeys(c[0] for c in curves))
        colors = dict(zip(aoas, plt.rcParams["axes.prop_cycle"].by_key()["color"]))
        for i, k in enumerate(["CL", "CD", "CM"]):
            for a, kk, n, phi, ext in curves:
                if kk != k:
                    continue
                h = [(n[2] / m) ** (1 / 3) for m in n]           # h / h_fine
                y = [v / phi[2] for v in phi]
                ax[i].plot(h, y, "o-", color=colors[a], label=a)
                if math.isfinite(ext):
                    ax[i].plot([0, 1], [ext / phi[2], 1], ":", color=colors[a])
                    ax[i].plot(0, ext / phi[2], "*", ms=10, color=colors[a])
            ax[i].set_xlim(left=-0.05)
            ax[i].set_xlabel("$h / h_{fine}$  ($h \\propto N^{-1/3}$)")
            ax[i].set_ylabel(f"{names[k]} / fine-grid value")
            ax[i].set_title(names[k])
            ax[i].grid(alpha=0.3)
            ax[i].axhline(1, color="0.6", lw=0.6)
        ax[0].legend(fontsize=8, title="AoA")
        fig.suptitle(f"Grid convergence (coarse, medium, fine; mean of last {args.avg} iterations; "
                     f"* = Richardson extrapolation where convergence is monotonic with p >= 1)", fontsize=9)
        fig.tight_layout()
        fig.savefig(args.plot, dpi=150)
        print(f"plot: {args.plot}")


if __name__ == "__main__":
    main()
