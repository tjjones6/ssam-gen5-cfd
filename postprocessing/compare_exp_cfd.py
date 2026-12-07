#!/usr/bin/env python3
"""Compare OpenFOAM and scFLOW force coefficients with the SSAM-Gen5 wind-tunnel data.

    python3 postprocessing/compare_exp_cfd.py      # OpenFOAM SA medium + scFLOW SA coarse
    python3 postprocessing/compare_exp_cfd.py simulations/cases/spalartAllmaras/openfoam{Coarse,Medium} \\
        --paper SA SST --csv results/coarse_medium_SA.csv

With no case groups, OpenFOAM SA on the medium grid and scFLOW SA on the coarse grid are used.

Each case group is a folder of AoA cases (a05, am05 = -5 deg, a12.5 ...). The solver is
detected per case:
  OpenFOAM  postProcessing/forceCoeffs1/0/coefficient.dat
  scFLOW    the *.l log (AeroCoef block, written every cycle)

Coefficients are averaged over the last --avg iterations/cycles (default 200, the same
window as the OpenFOAM convergence check), and the experimental CL, CD, Cm (about the CoG)
are linearly interpolated to the same AoA. "band" is max - min of CL over that window:
a converged steady case has a band near zero.

The figure (CL, CD, CM against AoA) also shows the authors' Fluent results (paper Figure 10,
fine grid; experimentalData/paperCFD_fig10.csv from extract_paper_cfd.py) for the models given
with --paper (default SA; any of SA SA-CC SST SST-CC RKE RKE-CC, or none). They are drawn as grey
lines so the experiment and this project's results stay in front. The figure goes to
postprocessing/figures/aoaSweep/aoa_sweep_<model>.png unless --plot gives a path; --no-plot skips it.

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


def load_paper():
    """Authors' Fluent CFD (paper Figure 10): {model: {"aoa", "CL", "CD", "CM"}} or {} if missing."""
    path = os.path.join(ROOT, "experimentalData", "paperCFD_fig10.csv")
    if not os.path.isfile(path):
        return {}
    rows = list(csv.DictReader(r for r in open(path) if not r.startswith("#")))
    out = {}
    for m in dict.fromkeys(r["model"] for r in rows):
        rr = sorted((r for r in rows if r["model"] == m), key=lambda r: float(r["aoa"]))
        out[m] = {k: np.array([float(r[k]) for r in rr]) for k in ("aoa", "CL", "CD", "CM")}
    return out


def group_label(g, solvers):
    """openfoamMedium -> 'OpenFOAM, Medium Grid'; anything else -> solver (parent/folder)."""
    name = os.path.basename(os.path.normpath(g))
    m = re.fullmatch(r"(openfoam|scflow)([A-Z]\w*)", name)
    if m:
        level = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", m.group(2))
        return f"{'OpenFOAM' if m.group(1) == 'openfoam' else 'scFLOW'}, {level} Grid"
    return f"{'/'.join(sorted(solvers)) or '?'} ({'/'.join(os.path.normpath(g).split(os.sep)[-2:])})"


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
    ap.add_argument("groups", nargs="*", help="folders of AoA cases (default: OpenFOAM SA medium, scFLOW SA coarse)")
    ap.add_argument("--avg", type=int, default=200, help="average over the last N iterations/cycles")
    ap.add_argument("--labels", nargs="+", help="legend labels, one per group")
    ap.add_argument("--plot", help="figure path (default postprocessing/figures/aoaSweep/aoa_sweep_<model>.png)")
    ap.add_argument("--no-plot", action="store_true", help="do not save the figure")
    ap.add_argument("--paper", nargs="+", default=["SA"],
                    help="authors' Fluent models to show (SA SA-CC SST SST-CC RKE RKE-CC, or none; default SA)")
    ap.add_argument("--csv", help="save the averaged coefficients here")
    args = ap.parse_args()
    if not args.groups:
        sa = os.path.join(ROOT, "simulations", "cases", "spalartAllmaras")
        args.groups = [os.path.join(sa, "openfoamMedium"), os.path.join(sa, "scflowCoarse")]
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
            label = group_label(g, {r["solver"] for _, r in rows})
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

    if results and not args.no_plot:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from plot_style import INK, INK2, MODEL_NAMES, SEP, SERIES, header, legend, setup, style
        setup()
        model = os.path.basename(os.path.dirname(os.path.normpath(args.groups[0])))
        if not args.plot:
            args.plot = os.path.join(ROOT, "postprocessing", "figures", "aoaSweep", f"aoa_sweep_{model}.png")
        os.makedirs(os.path.dirname(os.path.abspath(args.plot)), exist_ok=True)

        paper = load_paper()
        want = [] if [m.lower() for m in args.paper] == ["none"] else args.paper
        missing = [m for m in want if m not in paper]
        if missing:
            print(f"paper models not found (run extract_paper_cfd.py?): {', '.join(missing)}")
        paper_ls = {"SA": "-", "SA-CC": (0, (5, 2)), "SST": (0, (1.5, 1.5)), "SST-CC": (0, (6, 2, 1.5, 2)),
                    "RKE": (0, (3, 1.5)), "RKE-CC": (0, (1, 3))}
        markers = ["o", "s", "D", "^"]
        names = {"CL": "Lift Coefficient", "CD": "Drag Coefficient", "CM": "Pitching Moment Coefficient (about CoG)"}
        ylab = {"CL": "$C_L$", "CD": "$C_D$", "CM": "$C_M$"}

        fig, ax = plt.subplots(1, 3, figsize=(14, 4.9))
        for i, k in enumerate(["CL", "CD", "CM"]):
            axi = ax[i]
            axi.axhline(0, color=INK2, lw=0.8, zorder=1)
            for m in want:
                if m in paper:
                    axi.plot(paper[m]["aoa"], paper[m][k], color=INK2, lw=1.4, ls=paper_ls.get(m, "-"),
                             zorder=2, label=f"Fluent {m} (Giannelis et al.)")
            axi.errorbar(exp["aoa"], exp[k], yerr=exp[k + "_err"], fmt="o", ms=4, mfc="white", mec=INK,
                         mew=1.0, ecolor="#b5b5b5", elinewidth=0.8, capsize=0, zorder=3, label="Experiment")
            for j, (label, rows) in enumerate(results.items()):
                axi.plot([a for a, _ in rows], [r[k] for _, r in rows], "-", marker=markers[j % len(markers)],
                         color=SERIES[j % len(SERIES)], lw=1.6, ms=6.5, mec="white", mew=1.0, zorder=4 + j,
                         label=label)
            style(axi)
            axi.set_xlabel(r"Angle of Attack, $\alpha$ [deg]", color=INK)
            axi.set_ylabel(ylab[k], color=INK, fontsize=11)
            axi.set_title(names[k], loc="left", fontsize=10.5, color=INK)
            axi.set_xticks(range(-5, 31, 5))
        h, l = ax[-1].get_legend_handles_labels()
        order = [l.index("Experiment")] + [l.index(x) for x in results] + \
                [i for i, x in enumerate(l) if x.startswith("Fluent")]
        legend(ax[-1], "Data", handles=[h[i] for i in order], labels=[l[i] for i in order], labelspacing=0.7)
        sub = SEP.join(["SSAM-Gen5", MODEL_NAMES.get(model, model), r"Re $\approx$ 3$\times$10$^5$",
                        f"Mean of last {args.avg} iterations", "Experiment and Fluent: Giannelis et al. (2023)"])
        fig.tight_layout(rect=(0, 0, 1, header(fig, "Aerodynamic Coefficients Through the AoA Range", sub)))
        fig.savefig(args.plot, dpi=150)
        print(f"plot: {args.plot}")


if __name__ == "__main__":
    main()
