#!/usr/bin/env python3
"""Explanatory figure for the center-of-pressure relation of report section 6.3 (eq. xcp).

    python3 postprocessing/plot_cop_mechanics.py              # alpha = 20 deg, OpenFOAM SA medium
    python3 postprocessing/plot_cop_mechanics.py --aoa 25 --model SST

(a) Free-body diagram on the true side silhouette of the model (geometry/aircraft.stl, x-z
    projection), pitched to --aoa: normal and axial force at the experimental center of pressure,
    lift and drag, the nose-up moment about the CoG. Below it the body axis around the CoG is
    magnified (the distances are a few mm on a 750 mm body): the experimental x_cp at 5-30 deg,
    the neutral point, the moment arm x_CoG - x_cp and the static margin.
(b) The same relation on the C_M-C_N plane: the chord from the origin to a point has slope
    C_M/C_N = (x_CoG - x_cp)/l_ref, the linear fit (alpha <= 10 deg) has slope
    dC_M/dC_N = (x_CoG - x_np)/l_ref and intercept C_M0. Experiment and one OpenFOAM sweep.

Output: postprocessing/figures/aoaSweep/cop_mechanics.png
"""
import argparse
import os

import numpy as np

from compare_exp_cfd import ROOT, load_exp
from plot_center_of_pressure import C_REF, L_BODY, X_COG, cn, load_sweep, neutral_point, xcp
from plot_style import INK, INK2, SEP, SERIES, header, legend, setup, style

SILHOUETTE = "#d5dbe3"


def load_silhouette(path):
    """Triangles of the STL projected on the x-z plane: array (n, 3, 2)."""
    v = np.array([l.split()[1:] for l in open(path) if l.lstrip().startswith("vertex")], float)
    return v.reshape(-1, 3, 3)[:, :, [0, 2]]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--aoa", type=float, default=20.0, help="angle drawn in (a) and marked in (b)")
    ap.add_argument("--model", default="SA", help="OpenFOAM sweep shown in (b)")
    ap.add_argument("--level", default="medium")
    ap.add_argument("--np-max", type=float, default=10.0)
    ap.add_argument("--out", default=os.path.join(ROOT, "postprocessing", "figures", "aoaSweep",
                                                  "cop_mechanics.png"))
    args = ap.parse_args()

    exp = load_exp()
    a_e, cl_e, cd_e, cm_e = exp["aoa"], exp["CL"], exp["CD"], exp["CM"]
    cn_e = cn(a_e, cl_e, cd_e)
    xnp_e, cm0_e = neutral_point(a_e, cl_e, cd_e, cm_e, args.np_max)
    a0 = args.aoa
    CL0, CD0, CM0 = (np.interp(a0, a_e, c) for c in (cl_e, cd_e, cm_e))
    r0 = np.radians(a0)
    CN0, CA0 = CL0 * np.cos(r0) + CD0 * np.sin(r0), CD0 * np.cos(r0) - CL0 * np.sin(r0)
    XCP0 = X_COG - CM0 * C_REF / CN0
    lv = args.level[0].upper() + args.level[1:]
    cfd = load_sweep(args.model, lv)

    print(f"experiment at {a0:g} deg: CL {CL0:.4f} CD {CD0:.4f} CM {CM0:.4f} CN {CN0:.4f} CA {CA0:+.4f} "
          f"x_cp {XCP0:.4f} m (arm {1e3 * (X_COG - XCP0):.1f} mm)")
    print(f"experiment: x_np {xnp_e:.4f} m, CM0 {cm0_e:+.4f}, static margin "
          f"{100 * (xnp_e - X_COG) / C_REF:+.1f} %MAC")

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.collections import PolyCollection
    from matplotlib.patches import Arc, Circle, FancyArrowPatch, Wedge
    setup()

    fig = plt.figure(figsize=(13.0, 6.4))
    gs = fig.add_gridspec(2, 2, width_ratios=[1.45, 1.0], height_ratios=[2.25, 1.0],
                          hspace=0.28, wspace=0.18)
    ax = fig.add_subplot(gs[0, 0])
    axs = fig.add_subplot(gs[1, 0])
    axb = fig.add_subplot(gs[:, 1])

    # ------------------------------------------------------------------ (a) free-body diagram
    zr = 0.0                                             # body axis / moment reference height
    ca, sa = np.cos(r0), np.sin(r0)

    def P(x, z):
        """Body (x aft, z up) -> drawing coordinates, pitched nose-up by alpha about the CoG."""
        x, z = np.asarray(x, float) - X_COG, np.asarray(z, float) - zr
        return np.stack([x * ca + z * sa, -x * sa + z * ca], axis=-1)

    t = (np.array([[ca, sa], [-sa, ca]]) @ (load_silhouette(os.path.join(ROOT, "geometry", "aircraft.stl"))
                                            - [X_COG, zr]).transpose(0, 2, 1)).transpose(0, 2, 1)
    ax.add_collection(PolyCollection(t, facecolor=SILHOUETTE, edgecolor=SILHOUETTE, lw=0.25, zorder=1))
    xb, nb = np.array([ca, -sa]), np.array([sa, ca])     # body x (aft) and body normal (up) unit vectors

    def arrow(p0, d, color, lw=2.0, ls="-", z=5, ms=14):
        ax.add_patch(FancyArrowPatch(p0, p0 + d, arrowstyle="-|>", mutation_scale=ms, color=color,
                                     lw=lw, ls=ls, shrinkA=0, shrinkB=0, zorder=z))

    # body axis and the horizontal (freestream) reference through the CoG
    b0, b1 = P(-0.06, zr), P(L_BODY + 0.10, zr)
    ax.add_patch(FancyArrowPatch(b0, b1, arrowstyle="-|>", mutation_scale=11, color=INK2, lw=0.9,
                                 ls=(0, (8, 3, 1.5, 3)), shrinkA=0, shrinkB=0, zorder=2))
    ax.text(*(b1 + 0.018 * nb), "$x$ (body axis)", color=INK2, fontsize=9.5, ha="left", va="bottom")
    ax.plot([0, 0.42], [0, 0], color=INK2, lw=0.8, ls=":", zorder=2)
    ax.add_patch(Arc((0, 0), 0.62, 0.62, theta1=-a0, theta2=0, color=INK, lw=1.0, zorder=3))
    ax.text(0.33 * np.cos(np.radians(a0 / 2)), -0.33 * np.sin(np.radians(a0 / 2)), r"$\alpha$",
            fontsize=12, color=INK, ha="left", va="center")

    # freestream
    for zz in (-0.17, -0.05, 0.07, 0.19):
        arrow(np.array([-0.66, zz + 0.05]), np.array([0.12, 0.0]), INK2, lw=1.1, ms=10)
    ax.text(-0.60, 0.30, r"$V_\infty$", fontsize=12, color=INK, ha="center")

    # forces at the center of pressure (lengths in coefficient units x k)
    k = 0.26
    pcp = P(XCP0, zr)
    arrow(pcp, k * CN0 * nb, SERIES[0], lw=2.4)
    ax.text(*(pcp + k * CN0 * nb + 0.015 * nb - 0.02 * xb), "$C_N$", color=INK, fontsize=12,
            ha="right", va="bottom")
    arrow(pcp, np.array([0, k * CL0]), INK2, lw=1.2, ls=(0, (4, 2)), z=4, ms=11)
    ax.text(pcp[0] - 0.012, pcp[1] + k * CL0, "$C_L$", color=INK2, fontsize=11, ha="right", va="top")
    arrow(pcp, np.array([k * CD0, 0]), INK2, lw=1.2, ls=(0, (4, 2)), z=4, ms=11)
    ax.text(pcp[0] + k * CD0, pcp[1] + 0.012, "$C_D$", color=INK2, fontsize=11, ha="center", va="bottom")
    ax.plot(*pcp, "o", ms=6.5, mfc="white", mec=SERIES[0], mew=2.0, zorder=6)

    # CoG symbol and the nose-up moment about it
    R = 0.011
    ax.add_patch(Circle((0, 0), R, facecolor="white", edgecolor=INK, lw=1.2, zorder=7))
    for th in (0, 180):
        ax.add_patch(Wedge((0, 0), R, th - a0, th + 90 - a0, facecolor=INK, edgecolor=INK, lw=0, zorder=8))
    ax.annotate("CoG (moment reference)", (0.0, -R), xytext=(0.06, -0.22), fontsize=9.5, color=INK,
                ha="left", va="top", arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
    # nose-up = clockwise in this view (nose on the left): arc on the nose side, moving up
    rm, th = 0.10, np.radians(np.linspace(220, 130, 40))
    ax.plot(rm * np.cos(th[:-3]), rm * np.sin(th[:-3]), color=SERIES[1], lw=1.8, zorder=6)
    ax.add_patch(FancyArrowPatch((rm * np.cos(th[-4]), rm * np.sin(th[-4])), (rm * np.cos(th[-1]), rm * np.sin(th[-1])),
                                 arrowstyle="-|>", mutation_scale=13, color=SERIES[1], lw=1.8, shrinkA=0,
                                 shrinkB=0, zorder=6))
    ax.text(-0.125, -0.07, "$C_M > 0$\n(nose-up)", color=INK, fontsize=10, ha="right", va="center")
    ax.annotate(r"center of pressure $x_{cp}$", pcp, xytext=(pcp[0] - 0.22, pcp[1] - 0.22),
                fontsize=9.5, color=INK, ha="center", va="top",
                arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8, shrinkB=5))

    ax.set_aspect("equal")
    ax.set_xlim(-0.68, 0.56)
    ax.set_ylim(-0.27, 0.40)
    ax.axis("off")
    ax.set_title(rf"(a) Loads on the model at $\alpha = {a0:g}\degree$ (experiment)", loc="left",
                 fontsize=11, color=INK)

    # ------------------------------------------------------------------ magnified body axis
    lo, hi = 0.397, 0.444
    axs.set_xlim(lo * 1e3, hi * 1e3)
    axs.set_ylim(-1.15, 1.55)
    for s in ("left", "right", "top"):
        axs.spines[s].set_visible(False)
    axs.spines["bottom"].set_color(INK2)
    axs.tick_params(axis="y", left=False, labelleft=False)
    axs.tick_params(axis="x", colors=INK2, labelsize=9)
    axs.set_xlabel("$x$ aft of nose along the body axis [mm]  (magnified)", fontsize=9.5, color=INK2)
    axs.axhline(0, color=INK2, lw=0.9, zorder=1)
    aa = np.arange(5, 31, 5)
    xs = np.interp(aa, a_e, xcp(a_e, cl_e, cd_e, cm_e)) * 1e3
    axs.plot(xs, np.zeros_like(xs), color=SERIES[0], lw=2.0, zorder=2)
    axs.plot(xs, np.zeros_like(xs), "o", ms=6.5, mfc="white", mec=SERIES[0], mew=1.8, zorder=3)
    for a_, x_ in zip(aa, xs):
        up = a_ in (5, 15, 25)
        dx = {20: -0.35, 25: 0.35}.get(a_, 0.0)
        axs.text(x_ + dx, 0.2 if up else -0.2, f"{a_:g}°", fontsize=8.5, color=INK,
                 ha={20: "right", 25: "left"}.get(a_, "center"), va="bottom" if up else "top")
    axs.text(lo * 1e3 + 0.3, 0.2, r"$x_{cp}$, experiment" "\n" r"($\alpha$ = 5–30°)", fontsize=9.5,
             color=INK, ha="left", va="bottom")
    # CoG and neutral point
    axs.plot([X_COG * 1e3] * 2, [-0.9, 0.95], color=INK, lw=1.2)
    axs.text(X_COG * 1e3, 1.0, "CoG", fontsize=9.5, color=INK, ha="center", va="bottom")
    axs.plot([xnp_e * 1e3] * 2, [-0.9, 0.95], color=INK, lw=1.0, ls=(0, (2, 2)))
    axs.text(xnp_e * 1e3, 1.0, "$x_{np}$", fontsize=10, color=INK, ha="center", va="bottom")

    def dim(ax_, x0, x1, y, text, va):
        ax_.annotate("", (x0, y), (x1, y), arrowprops=dict(arrowstyle="<|-|>", color=INK, lw=0.9,
                                                            mutation_scale=9, shrinkA=0, shrinkB=0))
        ax_.text(0.5 * (x0 + x1), y + (0.07 if va == "bottom" else -0.07), text, fontsize=9, color=INK,
                 ha="center", va=va)

    dim(axs, xnp_e * 1e3, X_COG * 1e3, 0.55,
        f"static margin {100 * (xnp_e - X_COG) / C_REF:.1f}% MAC".replace("-", "−")
, "bottom")
    dim(axs, XCP0 * 1e3, X_COG * 1e3, -0.62,
        rf"arm at ${a0:g}\degree$: $C_M\,l_\mathrm{{ref}}/C_N$ = {1e3 * (X_COG - XCP0):.1f} mm", "top")
    axs.set_title("Body axis around the CoG, magnified", loc="left", fontsize=10, color=INK2, pad=2)

    # zoom connectors from the body axis in (a) to the strip

    # ------------------------------------------------------------------ (b) C_M against C_N
    style(axb)
    axb.axhline(0, color=INK2, lw=0.8)
    axb.axvline(0, color=INK2, lw=0.8)
    axb.errorbar(cn_e, cm_e, yerr=exp["CM_err"], fmt="none", ecolor="#bdbdbd", lw=0.8, zorder=2)
    axb.plot(cn_e, cm_e, "o", ms=5, mfc="white", mec=INK, mew=1.1, zorder=3, label="Experiment")
    c = np.linspace(-0.45, 1.75, 2)
    axb.plot(c, cm0_e + (xnp_e - X_COG) / -C_REF * c, color=INK, lw=1.1, ls=(0, (5, 3)), zorder=2,
             label=rf"fit, $\alpha \leq {args.np_max:g}\degree$")
    if cfd is not None:
        a_c, cl_c, cd_c, cm_c = cfd
        xnp_c, cm0_c = neutral_point(a_c, cl_c, cd_c, cm_c, args.np_max)
        axb.plot(cn(a_c, cl_c, cd_c), cm_c, "s", ms=6, color=SERIES[1], mec="white", mew=0.8, zorder=4,
                 label=f"OpenFOAM {args.model}, {lv} grid")
        axb.plot(c, cm0_c + (xnp_c - X_COG) / -C_REF * c, color=SERIES[1], lw=1.1, ls=(0, (5, 3)), zorder=2,
                 label=rf"fit, $\alpha \leq {args.np_max:g}\degree$")
    # chord to the marked point
    axb.plot([0, CN0], [0, CM0], color=SERIES[0], lw=2.0, zorder=5)
    axb.plot(CN0, CM0, "o", ms=8, mfc="white", mec=SERIES[0], mew=2.0, zorder=6)
    axb.annotate(rf"$\alpha = {a0:g}\degree$" "\n" r"chord slope $\dfrac{C_M}{C_N} = \dfrac{x_\mathrm{CoG}-x_{cp}}{l_\mathrm{ref}}$",
                 (0.55 * CN0, 0.55 * CM0), xytext=(0.62, 0.012), fontsize=10, color=INK, ha="left", va="top",
                 arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
    axb.annotate(r"fit slope $\dfrac{\mathrm{d}C_M}{\mathrm{d}C_N} = \dfrac{x_\mathrm{CoG}-x_{np}}{l_\mathrm{ref}}$",
                 (0.35, cm0_e - 0.35 * (xnp_e - X_COG) / C_REF), xytext=(-0.42, 0.150), fontsize=10,
                 color=INK, ha="left", va="top", arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
    axb.plot(0, cm0_e, "D", ms=6, color=INK, zorder=6)
    axb.annotate(rf"$C_{{M0}} = {cm0_e:+.3f}$" "\n(zero-lift moment)", (0, cm0_e), xytext=(-0.42, 0.062),
                 fontsize=9.5, color=INK, ha="left", va="bottom",
                 arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8, shrinkB=4))
    axb.set_xlim(-0.45, 1.75)
    axb.set_ylim(-0.06, 0.16)
    axb.set_xlabel(r"Normal-force coefficient, $C_N = C_L\cos\alpha + C_D\sin\alpha$")
    axb.set_ylabel("$C_M$ about the CoG")
    axb.set_title(r"(b) The same relation on the $C_M$–$C_N$ plane", loc="left", fontsize=11, color=INK)
    legend(axb, None, loc="lower right", bbox_to_anchor=(1.0, 0.0))

    top = header(fig, "Mechanics of the Center of Pressure",
                 rf"$x_{{cp}} = x_\mathrm{{CoG}} - C_M\,l_\mathrm{{ref}}/C_N$" + SEP +
                 rf"$x_\mathrm{{CoG}}$ = {X_COG} m, $l_\mathrm{{ref}} = \bar c$ = {C_REF} m" + SEP +
                 "Experiment: Giannelis et al. (2023)")
    fig.subplots_adjust(left=0.02, right=0.985, bottom=0.09, top=top - 0.03)
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    fig.savefig(args.out, dpi=200)
    print(f"plot: {args.out}")


if __name__ == "__main__":
    main()
