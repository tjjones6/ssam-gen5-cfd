#!/usr/bin/env python3
"""Compare OpenFOAM and scFLOW force coefficients with the SSAM-Gen5 wind-tunnel data.

    python3 postprocessing/compare_exp_cfd.py simulations/cases/spalartAllmaras/openfoamCoarse \\
        simulations/cases/spalartAllmaras/scflowCoarse --plot results/coarse_SA.png

Each case group is a folder of AoA cases (a05, am05 = -5 deg, a12.5 ...). The solver is
detected per case:
  OpenFOAM  postProcessing/forceCoeffs1/0/coefficient.dat
  scFLOW    the *.l log (AeroCoef block, written every cycle)

Coefficients are averaged over the last --avg iterations/cycles (default 200, the same
window as the OpenFOAM convergence check), and the experimental CL, CD, Cm (about the CoG)
are linearly interpolated to the same AoA. "band" is max - min of CL over that window:
a converged steady case has a band near zero.

CM is nose-up positive about the CoG (0.4385, 0, 0) for both codes. scFLOW's AeroCoef CM
has the opposite sign (it equals -SurfMoment / (q A c) about +y), so it is negated here.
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


def history_openfoam(path):
    """(CL, CD, CM) per iteration, or None. Columns: Time Cd Cd(f) Cd(r) Cl Cl(f) Cl(r) CmPitch ..."""
    # one folder per (re)start time: 0/, and e.g. 500/ after continue_cases.sh. Join them in
    # order; where a restart overlaps the previous history, the restart wins.
    files = glob.glob(os.path.join(path, "postProcessing", "forceCoeffs1", "*", "coefficient.dat"))
    parts = []
    for f in sorted(files, key=lambda f: float(os.path.basename(os.path.dirname(f)))):
        d = np.loadtxt(f, comments="#", ndmin=2)
        if len(d) == 0:
            continue
        if parts:
            parts[-1] = parts[-1][parts[-1][:, 0] < d[0, 0]]
        parts.append(d)
    if not parts:
        return None
    return np.vstack(parts)[:, [4, 1, 7]]


def history_scflow(path):
    """(CL, CD, CM) per cycle from the scFLOW log, CM flipped to nose-up positive."""
    logs = glob.glob(os.path.join(path, "*.l"))
    if len(logs) != 1:
        return None
    t = open(logs[0], errors="replace").read()
    get = lambda k: np.array(re.findall(rf"^\s+{k}  :\s+(\S+)", t, re.M), float)
    cl, cd, cm = get("CL"), get("CD"), get("CM")
    n = min(len(cl), len(cd), len(cm))
    return None if n == 0 else np.column_stack([cl[:n], cd[:n], -cm[:n]])


def load_case(path, n_avg):
    h = history_openfoam(path)
    solver = "OpenFOAM"
    if h is None:
        h, solver = history_scflow(path), "scFLOW"
    if h is None or len(h) < 10:
        return None
    w = h[-min(n_avg, len(h)):]
    return {"solver": solver, "iters": len(h), "CL": w[:, 0].mean(), "CD": w[:, 1].mean(),
            "CM": w[:, 2].mean(), "CL_band": np.ptp(w[:, 0])}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("groups", nargs="+", help="folders of AoA cases")
    ap.add_argument("--avg", type=int, default=200, help="average over the last N iterations/cycles")
    ap.add_argument("--labels", nargs="+", help="legend labels, one per group")
    ap.add_argument("--plot", help="save a CL/CD/CM figure here (e.g. results/coarse_SA.png)")
    ap.add_argument("--csv", help="save the averaged coefficients here")
    args = ap.parse_args()
    exp = load_exp()
    interp = lambda k, a: np.interp(a, exp["aoa"], exp[k])

    results = {}
    for i, g in enumerate(args.groups):
        rows = []
        for p in glob.glob(os.path.join(g, "a*")):
            a = aoa_from_name(os.path.basename(p))
            r = None if a is None else load_case(p, args.avg)
            if r is not None:
                rows.append((a, r))
        rows.sort(key=lambda x: x[0])
        if args.labels and i < len(args.labels):
            label = args.labels[i]
        else:
            solvers = {r["solver"] for _, r in rows}
            parts = os.path.normpath(g).split(os.sep)
            label = f"{'/'.join(sorted(solvers)) or '?'} ({'/'.join(parts[-2:])})"
        results[label] = rows

        print(f"\n== {label}   (mean of last {args.avg}; experiment interpolated to the same AoA)")
        print(f"{'AoA':>6} {'iters':>6} | {'CL':>7} {'exp':>7} {'diff':>7} | {'CD':>7} {'exp':>7} {'diff%':>6} |"
              f" {'CM':>7} {'exp':>7} {'diff':>7} | CL band")
        for a, r in rows:
            el, ed, em = interp("CL", a), interp("CD", a), interp("CM", a)
            print(f"{a:6.1f} {r['iters']:6d} | {r['CL']:7.4f} {el:7.4f} {r['CL']-el:+7.4f} |"
                  f" {r['CD']:7.4f} {ed:7.4f} {100*(r['CD']-ed)/ed:+6.1f} |"
                  f" {r['CM']:7.4f} {em:7.4f} {r['CM']-em:+7.4f} | {r['CL_band']:.4f}")

    if args.csv:
        with open(args.csv, "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["label", "solver", "aoa", "iters", "CL", "CD", "CM", "CL_band", "avg_last"])
            for label, rows in results.items():
                for a, r in rows:
                    w.writerow([label, r["solver"], a, r["iters"], f"{r['CL']:.5f}", f"{r['CD']:.5f}",
                                f"{r['CM']:.5f}", f"{r['CL_band']:.5f}", args.avg])
        print(f"\ncsv: {args.csv}")

    if args.plot:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        styles = [dict(marker="s", color="#1f77b4"), dict(marker="^", color="#d62728"),
                  dict(marker="D", color="#2ca02c"), dict(marker="v", color="#9467bd")]
        fig, ax = plt.subplots(1, 3, figsize=(14, 4.3))
        names = {"CL": "$C_L$", "CD": "$C_D$", "CM": "$C_m$ about CoG (nose-up +)"}
        for i, k in enumerate(["CL", "CD", "CM"]):
            ax[i].errorbar(exp["aoa"], exp[k], yerr=exp[k + "_err"], fmt="o", ms=3.5, mfc="none",
                           color="k", capsize=2, lw=0.8, label="Experiment (Giannelis et al. 2023)")
            for j, (label, rows) in enumerate(results.items()):
                ax[i].plot([a for a, _ in rows], [r[k] for _, r in rows], "-", ms=6, lw=1.4,
                           label=label, **styles[j % len(styles)])
            ax[i].set_xlabel(r"$\alpha$ [deg]")
            ax[i].set_ylabel(names[k])
            ax[i].grid(alpha=0.3)
            ax[i].axhline(0, color="0.6", lw=0.6)
        ax[0].legend(fontsize=8, loc="upper left")
        fig.suptitle(f"SSAM-Gen5, Re ≈ 3×10$^5$ (mean of last {args.avg} iterations)", fontsize=10)
        fig.tight_layout()
        fig.savefig(args.plot, dpi=150)
        print(f"plot: {args.plot}")


if __name__ == "__main__":
    main()
