#!/usr/bin/env python3
"""Compare OpenFOAM force coefficients with the SSAM-Gen5 wind-tunnel data.

    python3 postprocessing/compare_exp.py simulations/cases/spalartAllmaras/openfoamCoarse [more ...]
    python3 postprocessing/compare_exp.py simulations/cases/spalartAllmaras/openfoamCoarse \
        --avg 500 --plot results/openfoamCoarse_SA.png

Each case group holds OpenFOAM AoA folders (a04, am05, a12.5 ...). For every case the
coefficients are averaged over the last --avg iterations, and the experimental
CL, CD, Cm (about the CoG) are linearly interpolated to the same AoA.
Also prints how much CL moved over the averaging window as a convergence check.
"""
import argparse
import csv
import glob
import os
import re

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def load_exp():
    rows = list(csv.DictReader(open(os.path.join(ROOT, "experimentalData", "experimentalData.csv"))))
    col = lambda k: np.array([float(r[k]) for r in rows])
    a = col("AoA calibrated")
    order = np.argsort(a)
    return {k: col(c)[order] for k, c in
            [("aoa", "AoA calibrated"), ("CL", "CL"), ("CD", "CD"), ("CM", "Cmy_cog"),
             ("CL_err", "CL_err"), ("CD_err", "CD_err"), ("CM_err", "Cmy_cog_err")]}


def aoa_from_name(name):
    m = re.fullmatch(r"a(m?)(\d+(?:\.\d+)?)", name)
    return None if not m else (-1 if m.group(1) else 1) * float(m.group(2))


def load_case(path, n_avg):
    f = os.path.join(path, "postProcessing", "forceCoeffs1", "0", "coefficient.dat")
    if not os.path.exists(f):
        return None
    d = np.loadtxt(f, comments="#")
    if d.ndim == 1 or len(d) < 10:
        return None
    w = d[-min(n_avg, len(d)):]
    cl = w[:, 4]
    return {"iters": int(d[-1, 0]), "CL": cl.mean(), "CD": w[:, 1].mean(), "CM": w[:, 7].mean(),
            "CL_band": cl.max() - cl.min(), "hist": d}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("groups", nargs="+")
    ap.add_argument("--avg", type=int, default=500)
    ap.add_argument("--plot")
    args = ap.parse_args()
    exp = load_exp()
    interp = lambda k, a: np.interp(a, exp["aoa"], exp[k])

    results = {}
    for g in args.groups:
        label = os.path.relpath(g, os.path.join(ROOT, "simulations", "cases")) if os.path.isabs(g) else g
        print(f"\n== {label}   (mean of last {args.avg} iterations; experiment interpolated to the same AoA)")
        print(f"{'AoA':>6} {'iters':>6} | {'CL':>7} {'exp':>7} {'diff':>7} | {'CD':>7} {'exp':>7} {'diff%':>6} |"
              f" {'CM':>7} {'exp':>7} {'diff':>7} | CL band")
        rows = []
        for p in sorted(glob.glob(os.path.join(g, "a*"))):
            a = aoa_from_name(os.path.basename(p))
            r = None if a is None else load_case(p, args.avg)
            if r is None:
                continue
            rows.append((a, r))
        for a, r in sorted(rows, key=lambda x: x[0]):
            el, ed, em = interp("CL", a), interp("CD", a), interp("CM", a)
            print(f"{a:6.1f} {r['iters']:6d} | {r['CL']:7.4f} {el:7.4f} {r['CL']-el:+7.4f} |"
                  f" {r['CD']:7.4f} {ed:7.4f} {100*(r['CD']-ed)/ed:+6.1f} |"
                  f" {r['CM']:7.4f} {em:7.4f} {r['CM']-em:+7.4f} | {r['CL_band']:.4f}")
        results[label] = sorted(rows, key=lambda x: x[0])

    if args.plot:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots(1, 3, figsize=(13, 4))
        for i, k in enumerate(["CL", "CD", "CM"]):
            ax[i].errorbar(exp["aoa"], exp[k], yerr=exp[k + "_err"], fmt="o", ms=3, color="k",
                           capsize=2, label="Experiment")
            for label, rows in results.items():
                ax[i].plot([a for a, _ in rows], [r[k] for _, r in rows], "s-", label=label)
            ax[i].set_xlabel("AoA [deg]")
            ax[i].set_ylabel(k + (" (about CoG)" if k == "CM" else ""))
            ax[i].grid(alpha=0.3)
        ax[0].legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(args.plot, dpi=130)
        print(f"\nplot: {args.plot}")


if __name__ == "__main__":
    main()
