"""Shared colour bars for the 3x3 surface-contour figures in the report.

The ParaView screenshots in figures/contours/ each carry their own colour bar; the report crops
those off and puts one of these under each 3x3 grid instead. The maps and ranges must match the
ParaView settings used for the screenshots:

    Cp     Viridis (matplotlib), -3 to 1 (values outside the range clamp to the end colours)
    y+     Viridis (matplotlib), 0 to 30, red (1, 0, 0) above the range

Usage:
    python3 postprocessing/plot_contour_colorbars.py
    -> figures/contours/colorbar_Cp.pdf, colorbar_yplus.pdf
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize

from plot_style import INK, setup

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "figures", "contours")

BARS = {
    # name: (label, vmin, vmax, ticks, extend, over colour)
    "Cp":    (r"$C_p$", -3.0, 1.0, [-3, -2.5, -2, -1.5, -1, -0.5, 0, 0.5, 1], "neither", None),
    "yplus": (r"$y^+$ (first cell center)", 0.0, 30.0, [0, 5, 10, 15, 20, 25, 30], "max", "#ff0000"),
}


def main():
    setup()
    os.makedirs(OUT, exist_ok=True)
    for name, (label, vmin, vmax, ticks, extend, over) in BARS.items():
        cmap = plt.get_cmap("viridis").copy()
        if over:
            cmap.set_over(over)
        fig = plt.figure(figsize=(3.5, 0.55))
        ax = fig.add_axes([0.04, 0.55, 0.92 if extend == "neither" else 0.88, 0.22])
        cb = fig.colorbar(plt.cm.ScalarMappable(Normalize(vmin, vmax), cmap), cax=ax,
                          orientation="horizontal", extend=extend, extendfrac=0.05,
                          extendrect=True, ticks=ticks)
        cb.ax.set_xticklabels([f"{t:g}" for t in ticks])
        cb.ax.tick_params(labelsize=8, length=2.5, width=0.6, colors=INK, pad=1.5)
        cb.outline.set_linewidth(0.6)
        cb.ax.set_title(label, fontsize=9, color=INK, pad=3, fontweight="normal")
        if over:  # label the above-range block
            cb.ax.text(1.065, 0.5, f"> {vmax:g}", transform=cb.ax.transAxes, ha="left", va="center",
                       fontsize=8, color=INK)
        path = os.path.join(OUT, f"colorbar_{name}.pdf")
        fig.savefig(path, bbox_inches="tight", pad_inches=0.02)
        plt.close(fig)
        print("wrote", os.path.relpath(path, os.path.dirname(HERE)))


if __name__ == "__main__":
    main()
