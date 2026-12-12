#!/usr/bin/env python3
"""Longitudinal center of pressure of the SSAM-Gen5 against angle of attack.

    python3 postprocessing/plot_center_of_pressure.py             # OpenFOAM SA + SST, medium grid
    python3 postprocessing/plot_center_of_pressure.py --level fine

The center of pressure is the point on the body axis about which the aerodynamic moment
vanishes. With CM nose-up positive about the CoG and x aft from the nose,

    CN   = CL cos(a) + CD sin(a)                   (normal force, body axes)
    x_cp = x_CoG - CM * c_ref / CN

(the moment of the axial force about the CoG is neglected). x_cp is undefined as CN -> 0, so
angles with CN < --min-cn (default 0.15, i.e. below about 2 deg) are left out, and so is negative
lift.

The neutral point (aerodynamic center of the whole aircraft) is fixed for linear aerodynamics:

    x_np = x_CoG - c_ref * dCM/dCN

fitted by least squares, CM = CM0 + (dCM/dCN) CN, over the linear range a <= --np-max (default
10 deg). Then x_cp = x_np - CM0 c_ref / CN: a positive zero-lift moment CM0 pulls the center of
pressure forward at low lift. x_np ahead of the
CoG (negative static margin) means the aircraft is statically unstable in pitch about the CoG.

Data: experiment (experimentalData.csv; the CM uncertainty is carried into x_cp as
c_ref * CM_err / CN), the authors' Fluent SA and SST (paperCFD_fig10.csv) and the OpenFOAM
sweeps simulations/cases/<model>/openfoam<Level>/a* (mean of the last 500 iterations, cases with
fewer than 1000 iterations skipped, as in compare_exp_cfd.py).
Output: postprocessing/figures/aoaSweep/center_of_pressure_<level>.png
"""
import argparse
import glob
import os

import numpy as np

from compare_exp_cfd import ROOT, aoa_from_name, load_case, load_exp, load_paper
from plot_style import INK, INK2, SEP, SERIES, header, legend, model_folder, setup, style

X_COG, C_REF, L_BODY = 0.4385, 0.2265, 0.75


def cn(a, cl, cd):
    r = np.radians(a)
    return cl * np.cos(r) + cd * np.sin(r)


def xcp(a, cl, cd, cm):
    return X_COG - cm * C_REF / cn(a, cl, cd)


def neutral_point(a, cl, cd, cm, a_max):
    """(x_np, CM0): CM = CM0 + (dCM/dCN) CN fitted for a <= a_max."""
    m = np.asarray(a) <= a_max
    if m.sum() < 2:
        return np.nan, np.nan
    slope, cm0 = np.polyfit(cn(a, cl, cd)[m], np.asarray(cm)[m], 1)
    return X_COG - C_REF * slope, cm0


def load_sweep(model, level, n_avg=500, min_iters=1000):
    g = os.path.join(ROOT, "simulations", "cases", model_folder(model), f"openfoam{level}")
    rows = []
    for p in glob.glob(os.path.join(g, "a*")):
        a = aoa_from_name(os.path.basename(p))
        r = None if a is None else load_case(p, n_avg)
        if r and r["iters"] >= min_iters:
            rows.append((a, r["CL"], r["CD"], r["CM"]))
    rows.sort()
    return np.array(rows).T if rows else None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--level", default="medium")
    ap.add_argument("--models", nargs="+", default=["SA", "SST"])
    ap.add_argument("--min-cn", type=float, default=0.15)
    ap.add_argument("--np-max", type=float, default=10.0)
    ap.add_argument("--out")
    args = ap.parse_args()
    lv = args.level[0].upper() + args.level[1:]
    out = args.out or os.path.join(ROOT, "postprocessing", "figures", "aoaSweep",
                                   f"center_of_pressure_{args.level.lower()}.png")

    exp, paper = load_exp(), load_paper()
    series = []   # (label, kind, a, cl, cd, cm)
    series.append(("Experiment", "exp", exp["aoa"], exp["CL"], exp["CD"], exp["CM"]))
    for j, m in enumerate(args.models):
        d = load_sweep(m, lv)
        if d is None:
            print(f"no finished OpenFOAM {m} cases on the {args.level} grid; left out")
            continue
        series.append((f"OpenFOAM {m}, {lv} Grid", j, *d))
    for m in ("SA", "SST"):
        if m in paper:
            p = paper[m]
            series.append((f"Fluent {m} (Giannelis et al.)", "fluent", p["aoa"], p["CL"], p["CD"], p["CM"]))

    print(f"x_CoG = {X_COG} m, c_ref = {C_REF} m; neutral point from dCM/dCN for a <= {args.np_max:g} deg")
    print(f"{'series':38s} {'x_np [m]':>9s} {'SM %MAC':>8s} {'CM0':>8s} | x_cp [m] at " +
          " ".join(f"{a:>6g}" for a in (5, 10, 15, 20, 25, 30)))
    for label, kind, a, cl, cd, cm in series:
        xnp, cm0 = neutral_point(a, cl, cd, cm, args.np_max)
        x = xcp(a, cl, cd, cm)
        at = []
        for t in (5, 10, 15, 20, 25, 30):
            if kind in ("exp", "fluent"):
                at.append(f"{np.interp(t, a, x):6.4f}")
            else:
                i = np.nonzero(np.isclose(a, t))[0]
                at.append(f"{x[i[0]]:6.4f}" if len(i) else f"{'-':>6s}")
        print(f"{label:38s} {xnp:9.4f} {100 * (xnp - X_COG) / C_REF:+8.1f} {cm0:+8.4f} | {' '.join(at)}")

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    setup()
    fig, ax = plt.subplots(figsize=(8.6, 4.8))
    ax.axhline(X_COG, color=INK, lw=1.0, ls=(0, (5, 3)), zorder=1)
    ax.text(30.4, X_COG, "CoG", va="center", ha="left", fontsize=9, color=INK)
    ea, ecl, ecd, ecm = exp["aoa"], exp["CL"], exp["CD"], exp["CM"]
    xnp_exp = neutral_point(ea, ecl, ecd, ecm, args.np_max)[0]
    ax.axhline(xnp_exp, color=INK2, lw=0.9, ls=(0, (1, 2)), zorder=1)
    ax.text(30.4, xnp_exp, "Neutral\npoint (exp.)", va="center", ha="left", fontsize=8.5, color=INK2,
            linespacing=0.95)

    fluent_ls = {"SA": "-", "SST": (0, (4, 2))}
    markers = ["o", "s", "D", "^"]
    for label, kind, a, cl, cd, cm in series:
        keep = cn(a, cl, cd) >= args.min_cn
        a, x = a[keep], xcp(a, cl, cd, cm)[keep]
        if kind == "exp":
            err = C_REF * exp["CM_err"][keep] / cn(ea, ecl, ecd)[keep]
            ax.errorbar(a, x, yerr=err, fmt="o", ms=4, mfc="white", mec=INK, mew=1.0, ecolor="#b5b5b5",
                        elinewidth=0.8, capsize=0, zorder=3, label=label)
        elif kind == "fluent":
            ax.plot(a, x, color=INK2, lw=1.4, ls=fluent_ls[label.split()[1]], zorder=2, label=label)
        else:
            ax.plot(a, x, "-", marker=markers[kind % 4], color=SERIES[kind % len(SERIES)], lw=1.6, ms=6.5,
                    mec="white", mew=1.0, zorder=4 + kind, label=label)
    style(ax)
    ax.set_xlim(0, 30)
    ax.set_xticks(range(0, 31, 5))
    ax.set_ylim(0.39, 0.445)
    ax.set_xlabel(r"Angle of Attack, $\alpha$ [deg]", color=INK)
    ax.set_ylabel(r"$x_{cp}$ aft of nose [m]", color=INK, fontsize=11)
    ax.set_title("Center of Pressure", loc="left", fontsize=10.5, color=INK)
    h, l = ax.get_legend_handles_labels()
    order = [l.index("Experiment")] + [i for i, s in enumerate(l) if s.startswith("OpenFOAM")] + \
            [i for i, s in enumerate(l) if s.startswith("Fluent")]
    leg = legend(ax, "Data", handles=[h[i] for i in order], labels=[l[i] for i in order], labelspacing=0.7)
    leg.set_bbox_to_anchor((1.13, 1.0))
    sub = SEP.join(["SSAM-Gen5", r"$x_{cp} = x_{CoG} - C_M\,\bar{c}\,/\,C_N$",
                    f"L = {L_BODY} m, " + r"$\bar{c}$" + f" = {C_REF} m", "Experiment and Fluent: Giannelis et al. (2023)"])
    fig.tight_layout(rect=(0, 0, 1, header(fig, "Center of Pressure Through the AoA Range", sub)))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    fig.savefig(out, dpi=150, bbox_inches="tight", pad_inches=0.15)
    print(f"plot: {out}")


if __name__ == "__main__":
    main()
