#!/usr/bin/env python3
"""OpenFOAM grid family (coarse, medium, fine) against the paper's Fluent result and the experiment.

    python3 postprocessing/compare_grids_paper.py               # SA, against Fluent SA
    python3 postprocessing/compare_grids_paper.py --model SST   # SST, against Fluent SST
    python3 postprocessing/compare_grids_paper.py --avg 500 --paper SA --plot report/figures/grids_vs_paper.png

Top row: CL, CD, CM against AoA. Experiment (open circles, with error bars), the authors' Fluent
result for the same turbulence model (--paper, default: SA for SA, SST for SST) on their fine grid (grey line; experimentalData/paperCFD_fig10.csv), and this project's three
snappyHexMesh grids (one blue ramp, light = coarse to dark = fine, each with its own marker).
The grid points are drawn without connecting lines: there are only a few AoAs per grid and a
line would suggest a curve between them.

Bottom row: offsets from a baseline (--baseline, absolute differences), at a scale where the
top row cannot show the grid trend:
  exp     (default) each grid minus the experiment (linearly interpolated to the grid AoA), the
          Fluent curve minus the experiment, and the experimental uncertainty as a grey band
          around zero, so the grid spread reads against both the reference CFD and the
          measurement uncertainty;
  fluent  each grid minus the Fluent curve, plus the experiment minus Fluent (verification view:
          same turbulence model, so the offset isolates numerics and mesh).

Coefficients are the mean of the last --avg iterations (default 500, the grid-study window), read
with compare_exp_cfd.py's loaders, so continuations (forceCoeffs1/<restart>/) are joined.
Cases with fewer than --min-iters iterations (default 1000; e.g. still running) are skipped.
The table printed to the terminal has the same numbers. The figure goes to
postprocessing/figures/aoaSweep/grids_vs_paper_<model>.png unless --plot gives a path.
"""
import argparse
import glob
import os

import numpy as np

from compare_exp_cfd import ROOT, aoa_from_name, load_case, load_exp, load_paper
from plot_style import MODEL_SHORT, model_folder

GRIDS = ["Coarse", "Medium", "Fine"]
# sequential blue ramp (light -> dark) for coarse -> fine; markers carry identity as well
GRID_COLORS = ["#8fbcf0", "#257de0", "#0d3f7a"]
GRID_MARKERS = ["o", "s", "D"]
DODGE = [-0.5, 0.0, 0.5]   # deg, so the three grids at one AoA do not sit on top of each other


def load_group(path, n_avg, min_iters):
    rows = []
    for p in glob.glob(os.path.join(path, "a*")):
        a = aoa_from_name(os.path.basename(p))
        r = None if a is None else load_case(p, n_avg)
        if r is None:
            continue
        if r["iters"] < min_iters:
            print(f"skipped (only {r['iters']} iterations, < --min-iters {min_iters}): {p}")
            continue
        rows.append((a, r))
    return sorted(rows, key=lambda x: x[0])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", default="spalartAllmaras",
                    help="folder under simulations/cases, or SA | SST | RKE | SSTLM (default spalartAllmaras)")
    ap.add_argument("--paper", help="Fluent model from paperCFD_fig10.csv to compare against "
                                    "(default: the same model, SA or SST)")
    ap.add_argument("--baseline", choices=["exp", "fluent"], default="exp",
                    help="bottom-row reference: experiment (default) or the Fluent curve")
    ap.add_argument("--avg", type=int, default=500, help="average over the last N iterations (default 500)")
    ap.add_argument("--min-iters", type=int, default=1000,
                    help="skip cases with fewer iterations, e.g. ones still running (default 1000)")
    ap.add_argument("--plot", help="figure path (default postprocessing/figures/aoaSweep/grids_vs_paper_<model>.png)")
    args = ap.parse_args()
    args.model = model_folder(args.model)
    if not args.paper:
        args.paper = MODEL_SHORT.get(args.model, "SA")

    exp = load_exp()
    paper = load_paper()
    if args.paper not in paper:
        raise SystemExit(f"Fluent model {args.paper!r} not in paperCFD_fig10.csv (run extract_paper_cfd.py?)")
    flu = paper[args.paper]
    f_at = lambda k, a: np.interp(a, flu["aoa"], flu[k])
    o = np.argsort(exp["aoa"])
    exp = {k: v[o] for k, v in exp.items()}
    e_at = lambda k, a: np.interp(a, exp["aoa"], exp[k])

    base = os.path.join(ROOT, "simulations", "cases", args.model)
    results = {}
    for g in GRIDS:
        rows = load_group(os.path.join(base, f"openfoam{g}"), args.avg, args.min_iters)
        if rows:
            results[g] = rows
    if not results:
        raise SystemExit(f"no OpenFOAM grid cases found under {base}")

    # ---- table -------------------------------------------------------------------------------
    print(f"mean of last {args.avg} iterations; Fluent {args.paper} and experiment interpolated to the AoA; "
          f"bottom-row baseline: {args.baseline}")
    print(f"{'grid':>7} {'AoA':>5} {'iters':>6} | {'CL':>7} {'Fluent':>7} {'exp':>7} | "
          f"{'CD':>7} {'Fluent':>7} {'exp':>7} | {'CM':>7} {'Fluent':>7} {'exp':>7}")
    for g, rows in results.items():
        for a, r in rows:
            print(f"{g:>7} {a:5.1f} {r['iters']:6d} | " + " | ".join(
                f"{r[k]:7.4f} {f_at(k, a):7.4f} {e_at(k, a):7.4f}" for k in ("CL", "CD", "CM")))

    # ---- figure ------------------------------------------------------------------------------
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from plot_style import INK, INK2, MODEL_NAMES, SEP, header, legend, setup, style
    setup()
    if not args.plot:
        args.plot = os.path.join(ROOT, "postprocessing", "figures", "aoaSweep", f"grids_vs_paper_{args.model}.png")
    os.makedirs(os.path.dirname(os.path.abspath(args.plot)), exist_ok=True)

    keys = ["CL", "CD", "CM"]
    titles = {"CL": "Lift Coefficient", "CD": "Drag Coefficient", "CM": "Pitching Moment (about CoG)"}
    ylab = {"CL": "$C_L$", "CD": "$C_D$", "CM": "$C_M$"}
    sym = {"CL": "L", "CD": "D", "CM": "M"}
    if args.baseline == "exp":
        dlab = {k: rf"$C_{sym[k]} - C_{{{sym[k]},\mathrm{{exp}}}}$" for k in sym}
        diff = lambda k, v, a: v - e_at(k, a)
        btitle = "Offset from Experiment"
    else:
        dlab = {k: rf"$C_{sym[k]} - C_{{{sym[k]},\mathrm{{Fluent}}}}$" for k in sym}
        diff = lambda k, v, a: v - f_at(k, a)
        btitle = f"Offset from Fluent {args.paper}"

    aoas = sorted({a for rows in results.values() for a, _ in rows})
    xlo, xhi = min(-5, aoas[0] - 2), max(30, aoas[-1] + 2)
    fig, ax = plt.subplots(2, 3, figsize=(14, 7.6), gridspec_kw={"height_ratios": [1.5, 1]}, sharex=True)
    exp_kw = dict(fmt="o", ms=4, mfc="white", mec=INK, mew=1.0, ecolor="#b5b5b5", elinewidth=0.8, capsize=0)

    for i, k in enumerate(keys):
        top, bot = ax[0, i], ax[1, i]
        # top: absolute values
        top.axhline(0, color=INK2, lw=0.8, zorder=1)
        top.plot(flu["aoa"], flu[k], color=INK2, lw=1.5, zorder=2, label=f"Fluent {args.paper} (Giannelis et al.)")
        top.errorbar(exp["aoa"], exp[k], yerr=exp[k + "_err"], zorder=3, label="Experiment", **exp_kw)
        # bottom: offsets from the baseline
        m = (exp["aoa"] >= xlo) & (exp["aoa"] <= xhi)
        ea = exp["aoa"][m]
        if args.baseline == "exp":
            # experiment = zero line with its uncertainty band; Fluent minus experiment at the
            # experiment's AoAs (inside the Fluent range, no extrapolation)
            bot.fill_between(ea, -exp[k + "_err"][m], exp[k + "_err"][m], color="#e3e3e3", lw=0, zorder=1,
                             )
            bot.axhline(0, color=INK, lw=1.0, zorder=2)
            mf = (ea >= flu["aoa"].min()) & (ea <= flu["aoa"].max())
            bot.plot(ea[mf], f_at(k, ea[mf]) - exp[k][m][mf], color=INK2, lw=1.5, zorder=3)
        else:
            bot.axhline(0, color=INK2, lw=1.5, zorder=2)
            bot.errorbar(ea, diff(k, exp[k][m], ea), yerr=exp[k + "_err"][m], zorder=3, **exp_kw)

        for j, g in enumerate(GRIDS):
            if g not in results:
                continue
            a = np.array([x for x, _ in results[g]])
            v = np.array([r[k] for _, r in results[g]])
            kw = dict(ls="none", marker=GRID_MARKERS[j], ms=7, color=GRID_COLORS[j], mec="white", mew=1.0, zorder=5 + j)
            top.plot(a + DODGE[j], v, label=f"OpenFOAM, {g} Grid", **kw)
            bot.plot(a + DODGE[j], diff(k, v, a), **kw)

        for axi in (top, bot):
            style(axi)
            axi.set_xlim(xlo, xhi)
            axi.set_xticks(range(-5, 31, 5))
        top.set_ylabel(ylab[k], color=INK, fontsize=11)
        top.set_title(titles[k], loc="left", fontsize=10.5, color=INK)
        bot.set_ylabel(dlab[k], color=INK, fontsize=9.5)
        bot.set_xlabel(r"Angle of Attack, $\alpha$ [deg]", color=INK)
        bot.set_title(btitle, loc="left", fontsize=9.5, color=INK2, fontweight="normal")

    h, l = ax[0, -1].get_legend_handles_labels()
    order = [l.index("Experiment")] + [i for i, x in enumerate(l) if x.startswith("OpenFOAM")] + \
            [i for i, x in enumerate(l) if x.startswith("Fluent")]
    handles, labels = [h[i] for i in order], [l[i] for i in order]
    if args.baseline == "exp":
        from matplotlib.patches import Patch
        handles.insert(1, Patch(color="#e3e3e3", lw=0))
        labels.insert(1, "Experimental Uncertainty (bottom row)")
    legend(ax[0, -1], "Data", handles=handles, labels=labels, labelspacing=0.7)
    sub = SEP.join(["SSAM-Gen5", MODEL_NAMES.get(args.model, args.model), r"Re $\approx$ 3$\times$10$^5$",
                    f"Mean of last {args.avg} iterations", "Experiment and Fluent: Giannelis et al. (2023)"])
    fig.tight_layout(rect=(0, 0, 1, header(fig, "Grid Family Against Reference CFD and Experiment", sub)))
    fig.savefig(args.plot, dpi=150)
    print(f"plot: {args.plot}")


if __name__ == "__main__":
    main()
