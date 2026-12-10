#!/usr/bin/env python3
"""Plot the residual convergence of one OpenFOAM case.

    python3 postprocessing/plot_openfoam_convergence.py medium 25
    python3 postprocessing/plot_openfoam_convergence.py fine 15 --forces
    python3 postprocessing/plot_openfoam_convergence.py coarse -5 --plot results/res_coarse_am05.png
    python3 postprocessing/plot_openfoam_convergence.py --case path/to/case
    python3 postprocessing/plot_openfoam_convergence.py --grids 25
    python3 postprocessing/plot_openfoam_convergence.py --grids 25 --model SST
    python3 postprocessing/plot_openfoam_convergence.py medium 5 --forces --model SST

The case is simulations/cases/<model>/openfoam<Level>/<aoa folder>: the AoA is given in
degrees (5 -> a05, -5 -> am05, 12.5 -> a12.5) or as the folder name itself. --model is the
folder name (spalartAllmaras, kOmegaSST, ...) or its make_case.sh short name (SA, SST, RKE, SSTLM).
The residual panel shows whichever turbulence fields the case solved (nuTilda for SA; k and
omega for SST), each in a fixed colour.

Reads postProcessing/residuals/*/solverInfo.dat (the solverInfo function object in the
template controlDict) and plots the initial residual of each solved field (Ux, Uy, Uz, p
and the turbulence fields) against iteration on a log scale. Restarts (continue_cases.sh)
write a new folder named after the restart time; the folders are joined in order, a restart
overriding any overlap, and each restart is marked with a dashed vertical line.

--forces adds CL, CD and CM histories (postProcessing/forceCoeffs1) below the residuals,
with the mean and range over the averaging window.

--grids AOA compares the grid levels (--levels, default coarse medium fine) at one AoA in a 4 x 3
grid: residuals, CL, CD and CM in the rows, one grid per column, each row on a shared y-axis so
the limit-cycle amplitude and the grid offset read directly across. Each coefficient panel shows
the window mean (dashed) and the mean +- half-range over the window. Written to
postprocessing/figures/aeroCoeffConvergence/convergence_grids_<model>_<aoa>.png (report Appendix A).

The figure goes to postprocessing/figures/residualConvergence/residuals_<model>_<grid>_<aoa>.png,
or with --forces to postprocessing/figures/aeroCoeffConvergence/convergence_<model>_<grid>_<aoa>.png
(e.g. residuals_spalartAllmaras_openfoamMedium_a25.png), unless --plot gives a path; --show opens
a window as well.
"""
import argparse
import glob
import os
import re
import sys

import numpy as np
import matplotlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from compare_exp_cfd import ROOT, aoa_from_name, history_openfoam  # noqa: E402
from grid_convergence import n_cells  # noqa: E402
from plot_style import model_folder  # noqa: E402
from plot_style import (COEF_LABELS, INK, INK2, MODEL_NAMES, SEP, SERIES, WINDOW,  # noqa: E402
                        header, legend, setup, style)

# fixed colour per field, so a field keeps its colour whichever fields a case solves
FIELD_COLOURS = dict(zip(["Ux", "Uy", "Uz", "p", "nuTilda", "k", "omega", "epsilon"], SERIES))
COEF_COLOURS = dict(zip(["CL", "CD", "CM"], SERIES))


def field_label(k):
    return {"Ux": "$U_x$", "Uy": "$U_y$", "Uz": "$U_z$", "p": "$p$", "nuTilda": r"$\tilde{\nu}$",
            "k": "$k$", "omega": r"$\omega$", "epsilon": r"$\varepsilon$"}.get(k, k)


def sci(x):
    """1.23e-06 -> mathtext 1.2 x 10^-6"""
    m, e = f"{x:.1e}".split("e")
    return rf"${m}\times10^{{{int(e)}}}$"


def aoa_folder(aoa):
    """'5' -> 'a05', '-5' -> 'am05', '12.5' -> 'a12.5'; a folder name passes through."""
    if re.fullmatch(r"am?\d+(\.\d+)?", aoa):
        return aoa
    v = float(aoa)
    mag = abs(v)
    num = f"{int(mag):02d}" if mag == int(mag) else f"{mag:g}"
    return ("am" if v < 0 else "a") + num


def read_solver_info(case):
    """Joined residual history: (iteration array, {field: initial residual array}, restart times)."""
    files = glob.glob(os.path.join(case, "postProcessing", "residuals", "*", "solverInfo.dat"))
    if not files:
        sys.exit(f"no postProcessing/residuals/*/solverInfo.dat in {case}")
    files.sort(key=lambda f: float(os.path.basename(os.path.dirname(f))))
    parts, restarts = [], []
    for f in files:
        header = None
        rows = []
        for line in open(f):
            if line.startswith("#"):
                if "Time" in line:
                    header = line.lstrip("#").split()
                continue
            if line.strip():
                rows.append(line.split())
        if header is None or not rows:
            continue
        cols = {name: i for i, name in enumerate(header)}
        t = np.array([float(r[0]) for r in rows])
        fields = {}
        for name, i in cols.items():
            if name.endswith("_initial"):
                fields[name[:-len("_initial")]] = np.array([float(r[i]) for r in rows])
        if parts:
            keep = parts[-1][0] < t[0]
            parts[-1] = (parts[-1][0][keep], {k: v[keep] for k, v in parts[-1][1].items()})
            restarts.append(t[0] - 1)
        parts.append((t, fields))
    if not parts:
        sys.exit(f"residual files in {case} are empty")
    t = np.concatenate([p[0] for p in parts])
    names = list(dict.fromkeys(k for p in parts for k in p[1]))
    res = {}
    for k in names:   # a field missing from one part (should not happen) is NaN there
        res[k] = np.concatenate([p[1].get(k, np.full(len(p[0]), np.nan)) for p in parts])
    return t, res, restarts


def plot_grids(a, plt):
    """--grids: residuals + CL, CD, CM (rows) for each grid level (columns) at one AoA."""
    folder = aoa_folder(a.grids)
    levels = [lv[0].upper() + lv[1:] for lv in a.levels]
    cases = [os.path.join(ROOT, "simulations", "cases", a.model, f"openfoam{lv}", folder) for lv in levels]
    # grids without results yet (not run, or just started) are left out with a note, so the
    # figure can be checked while a grid study is still in the queue
    data, kept, skipped = [], [], []
    for c, lv in zip(cases, levels):
        hist = history_openfoam(c) if os.path.isdir(c) else None
        if hist is None or len(hist) < 10 or \
                not glob.glob(os.path.join(c, "postProcessing", "residuals", "*", "solverInfo.dat")):
            skipped.append(lv)
            continue
        t, res, restarts = read_solver_info(c)
        data.append((t, res, restarts, hist))
        kept.append((c, lv))
    if not data:
        sys.exit(f"no results yet for {folder} on any of: {', '.join(levels)} ({a.model})")
    if skipped:
        print(f"no results yet on {', '.join(skipped)}; plotting {', '.join(lv for _, lv in kept)} only")
    cases, levels = [c for c, _ in kept], [lv for _, lv in kept]

    ncol = len(cases)
    fig, axes = plt.subplots(4, ncol, figsize=(max(3.4 * ncol + 0.4, 10.6), 10.5), sharex="col", sharey="row",
                             gridspec_kw=dict(height_ratios=[1.6, 1, 1, 1]), squeeze=False)
    names = ("CL", "CD", "CM")
    # shared coefficient limits per row: the settled part (last 3/4) of every grid
    lims = []
    for j in range(3):
        tails = np.concatenate([h[len(h) // 4:, j] for *_, h in data])
        pad = 0.12 * max(np.ptp(tails), 1e-6)
        lims.append((tails.min() - pad, tails.max() + pad))

    for i, (case, lv, (t, res, restarts, hist)) in enumerate(zip(cases, levels, data)):
        n_iter = len(hist)
        m = min(a.avg, n_iter)
        col = axes[:, i]
        for axx in col:
            axx.axvspan(n_iter - m, n_iter, color=WINDOW, lw=0, zorder=0)
        for k, v in res.items():
            col[0].semilogy(t, v, lw=1.1, color=FIELD_COLOURS.get(k), label=field_label(k))
        it = np.arange(1, n_iter + 1)
        for axc, j, name in zip(col[1:], range(3), names):
            y = hist[:, j]
            mean, half = y[-m:].mean(), np.ptp(y[-m:]) / 2
            axc.plot(it, y, lw=1.0, color=COEF_COLOURS[name])
            axc.plot([it[-m], it[-1]], [mean, mean], color=INK, lw=1.0, ls=(0, (4, 2)))
            axc.set_ylim(*lims[j])
            # label on the side of the panel away from the settled curve (rows share y-limits,
            # so the curve sits low on one grid and high on another); x past the start-up transient
            lo, hi = lims[j]
            upper = (mean - lo) / (hi - lo) < 0.5
            axc.text(0.40, 0.92 if upper else 0.08, f"{mean:.4f} $\\pm$ {sci(half)}", transform=axc.transAxes,
                     ha="left", va="top" if upper else "bottom", fontsize=9, color=INK,
                     bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="none", alpha=0.85))
        try:
            cells = f"{n_cells(case) / 1e6:.2f}M cells"
        except (OSError, AttributeError):
            cells = ""
        col[0].set_title(f"{lv} Grid", loc="left", fontsize=11, color=INK, pad=16)
        col[0].text(0, 1.02, f"{cells}   |   {n_iter} iterations", transform=col[0].transAxes,
                    ha="left", va="bottom", fontsize=9, color=INK2)
        col[-1].set_xlabel("Iteration", color=INK)
        col[-1].set_xlim(0, n_iter)
        col[-1].set_xticks(np.arange(0, n_iter + 1, 1000))
        for axx in col:
            style(axx)

    axes[0, 0].set_ylabel("Initial Residual", color=INK)
    for axc, name in zip(axes[1:, 0], names):
        axc.set_ylabel(COEF_LABELS[name], color=INK, fontsize=12)
    h, l = axes[0, 0].get_legend_handles_labels()
    leg = axes[0, -1].legend(h, l, loc="upper right", ncol=3, frameon=True, framealpha=0.9, edgecolor="none",
                             fontsize=9, handlelength=1.4, columnspacing=1.0, title="Initial residual",
                             title_fontsize=9)
    leg.get_title().set_fontweight("bold")

    aoa = aoa_from_name(folder)
    sub = SEP.join(["SSAM-Gen5", MODEL_NAMES.get(a.model, a.model), "OpenFOAM simpleFoam",
                    f"Shaded: last {a.avg} iterations   Dashed: window mean   Label: mean \u00b1 half-range"])
    which = ("the Three Grids" if ncol == 3 else
             f"the {' and '.join(levels)} Grid{'s' if ncol > 1 else ''}")
    fig.tight_layout(rect=(0, 0, 1, header(fig, f"Convergence on {which}, \u03b1 = {aoa:g}\u00b0", sub)))
    out = a.plot or os.path.join(ROOT, "postprocessing", "figures", "aeroCoeffConvergence",
                                 f"convergence_grids_{a.model}_{folder}.png")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    fig.savefig(out, dpi=200)
    print(f"wrote {out}")
    if a.show:
        plt.show()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("level", nargs="?", help="grid level: coarse, medium, fine, or a variant such as mediumWake")
    ap.add_argument("aoa", nargs="?", help="angle of attack in degrees (5, -5, 12.5) or folder name (a05)")
    ap.add_argument("--model", default="spalartAllmaras",
                    help="folder under simulations/cases, or SA | SST | RKE | SSTLM (default %(default)s)")
    ap.add_argument("--case", help="case folder; overrides level, aoa and --model")
    ap.add_argument("--forces", action="store_true", help="also plot CL, CD, CM histories")
    ap.add_argument("--avg", type=int, default=500, help="averaging window, shaded (default %(default)s)")
    ap.add_argument("--plot", help="output image (default postprocessing/figures/residualConvergence/ or aeroCoeffConvergence/)")
    ap.add_argument("--show", action="store_true", help="open an interactive window as well")
    ap.add_argument("--grids", metavar="AOA", help="compare grid levels at this AoA (4 x 3 figure, Appendix A)")
    ap.add_argument("--levels", nargs="+", default=["coarse", "medium", "fine"],
                    help="grid levels for --grids (default coarse medium fine)")
    a = ap.parse_args()
    a.model = model_folder(a.model)

    if a.grids:
        if not a.show:
            matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        setup()
        plot_grids(a, plt)
        return

    if a.case:
        case = os.path.abspath(a.case)
    else:
        if not (a.level and a.aoa):
            ap.error("give a grid level and an AoA, or --case")
        level = re.sub(r"^openfoam", "", a.level, flags=re.I)     # openfoamMediumLayers -> MediumLayers
        case = os.path.join(ROOT, "simulations", "cases", a.model,
                            f"openfoam{level[0].upper() + level[1:]}", aoa_folder(a.aoa))
    if not os.path.isdir(case):
        sys.exit(f"no case folder {case}")

    if not a.show:
        matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    setup()

    t, res, _ = read_solver_info(case)
    hist = history_openfoam(case) if a.forces else None
    if a.forces and hist is None:
        print("no forceCoeffs1 history; plotting residuals only")

    if hist is not None:
        fig, axes = plt.subplots(4, 1, figsize=(10, 10.5), sharex=True,
                                 gridspec_kw=dict(height_ratios=[2.2, 1, 1, 1]))
    else:
        fig, ax0 = plt.subplots(figsize=(10, 5))
        axes = [ax0]

    # averaging window, shaded on every panel
    n_iter = int(t[-1])
    n = min(a.avg, n_iter)
    w0 = n_iter - n
    for axx in axes:
        axx.axvspan(w0, n_iter, color=WINDOW, lw=0, zorder=0)

    ax = axes[0]
    for k, v in res.items():
        ax.semilogy(t, v, lw=1.4, color=FIELD_COLOURS.get(k), label=f"{field_label(k)}   {sci(v[-1])}")
    ax.set_ylabel("Initial Residual", color=INK)
    legend(ax, "Final Residual")
    ax.text(w0 + n / 2, 1.0, f"Averaging window\n(last {n} iterations)", transform=ax.get_xaxis_transform(),
            ha="center", va="bottom", fontsize=8.5, color=INK2)

    if hist is not None:
        it = np.arange(1, len(hist) + 1)
        m = min(a.avg, len(hist))
        for axc, j, name in zip(axes[1:], range(3), ("CL", "CD", "CM")):
            y = hist[:, j]
            mean, rng = y[-m:].mean(), np.ptp(y[-m:])
            axc.plot(it, y, lw=1.4, color=COEF_COLOURS[name], label="History")
            axc.plot([it[-m], it[-1]], [mean, mean], color=INK, lw=1.0, ls=(0, (4, 2)), label="Window mean")
            axc.set_ylabel(COEF_LABELS[name], color=INK, fontsize=12)
            stats = f"Mean   {mean:.4f}\nRange  {rng:.1e}"
            axc.text(1.02, 0.5, stats, transform=axc.transAxes, va="center", ha="left",
                     fontsize=9.5, color=INK, family="DejaVu Sans Mono")
            # zoom on the settled part so the start-up transient does not flatten the history
            tail = y[len(y) // 4:]
            pad = 0.15 * max(np.ptp(tail), 1e-6)
            axc.set_ylim(tail.min() - pad, tail.max() + pad)

    for axx in axes:
        style(axx)
    axes[-1].set_xlabel("Iteration", color=INK)
    axes[-1].set_xlim(0, n_iter)

    parts = os.path.normpath(case).split(os.sep)
    model = MODEL_NAMES.get(parts[-3], parts[-3])
    grid = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", re.sub(r"^openfoam", "", parts[-2]))   # MediumWake -> Medium Wake
    aoa = aoa_from_name(parts[-1])
    try:
        cells = f" ({n_cells(case) / 1e6:.2f}M cells)"
    except (OSError, AttributeError):
        cells = ""
    what = "Residual and Force Coefficient Convergence" if hist is not None else "Residual Convergence"
    sub = SEP.join(["SSAM-Gen5", model, f"{grid} Grid{cells}",
                    f"\u03b1 = {aoa:g}\u00b0" if aoa is not None else parts[-1], "OpenFOAM simpleFoam"])
    fig.tight_layout(rect=(0, 0, 1, header(fig, what, sub)))

    stem = "_".join(os.path.normpath(case).split(os.sep)[-3:])   # <model>_<grid>_<aoa>
    sub_dir, prefix = ("aeroCoeffConvergence", "convergence") if hist is not None else ("residualConvergence", "residuals")
    out = a.plot or os.path.join(ROOT, "postprocessing", "figures", sub_dir, f"{prefix}_{stem}.png")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    fig.savefig(out, dpi=150)
    print(f"wrote {out}")
    if a.show:
        plt.show()


if __name__ == "__main__":
    main()
