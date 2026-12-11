"""Shared colour bars for the 3x3 surface-contour figures in the report.

The ParaView screenshots in figures/contours/ each carry their own colour bar; the report crops
those off and puts one of these under each 3x3 grid instead. The maps and ranges must match the
ParaView settings used for the screenshots:

    Cp     Cool to Warm (ParaView preset = matplotlib coolwarm), -3 to 1 (the paper's range), white
           point moved to Cp = 0 (RGBPoints -3 / 0 / 1)
    y+     Viridis (matplotlib), 0 to 30, red (1, 0, 0) above the range

Usage:
    python3 postprocessing/plot_contour_colorbars.py
    -> figures/contours/colorbar_Cp.pdf, colorbar_yplus.pdf
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap, Normalize

from plot_style import INK, setup

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "figures", "contours")

BARS = {
    # name: (label, colormap, vmin, vcenter, vmax, ticks, extend, out-of-range colour)
    # extend "neither": no out-of-range block; extend "min": values below vmin clamp to the end colour (marked "< vmin");
    # extend "max": values above vmax take the given colour (marked "> vmax")
    "Cp":    (r"$C_p$", "coolwarm", -3.0, 0.0, 1.0, [-3, -2.5, -2, -1.5, -1, -0.5, 0, 0.5, 1],
              "neither", None),
    "yplus": (r"$y^+$ (first cell center)", "viridis", 0.0, None, 30.0, [0, 5, 10, 15, 20, 25, 30],
              "max", "#ff0000"),
}


def main():
    setup()
    os.makedirs(OUT, exist_ok=True)
    for name, (label, cmap_name, vmin, vcenter, vmax, ticks, extend, out) in BARS.items():
        cmap = plt.get_cmap(cmap_name).copy()
        if vcenter is not None:
            # linear axis like ParaView's, with the map's midpoint (white) moved to vcenter:
            # each half of the map is stretched over its own side of vcenter
            x = np.linspace(vmin, vmax, 1024)
            f = np.where(x < vcenter, 0.5 * (x - vmin) / (vcenter - vmin),
                         0.5 + 0.5 * (x - vcenter) / (vmax - vcenter))
            cmap = ListedColormap(cmap(f))
        if extend == "max" and out:
            cmap.set_over(out)
        norm = Normalize(vmin, vmax)
        fig = plt.figure(figsize=(3.5, 0.55))
        ax = fig.add_axes([0.12 if extend == "min" else 0.04, 0.55, 0.92 if extend == "neither" else 0.84, 0.22])
        cb = fig.colorbar(plt.cm.ScalarMappable(norm, cmap), cax=ax,
                          orientation="horizontal", extend=extend, extendfrac=0.05,
                          extendrect=True, ticks=ticks)
        cb.ax.set_xticklabels([f"{t:g}" for t in ticks])
        cb.ax.tick_params(labelsize=8, length=2.5, width=0.6, colors=INK, pad=1.5)
        cb.outline.set_linewidth(0.6)
        cb.ax.set_title(label, fontsize=9, color=INK, pad=5, fontweight="normal")
        if extend == "max":  # label the out-of-range block
            cb.ax.text(1.065, 0.5, f"> {vmax:g}", transform=cb.ax.transAxes, ha="left", va="center",
                       fontsize=8, color=INK)
        elif extend == "min":
            cb.ax.text(-0.065, 0.5, f"< {vmin:g}", transform=cb.ax.transAxes, ha="right", va="center",
                       fontsize=8, color=INK)
        path = os.path.join(OUT, f"colorbar_{name}.pdf")
        fig.savefig(path, bbox_inches="tight", pad_inches=0.02)
        plt.close(fig)
        print("wrote", os.path.relpath(path, os.path.dirname(HERE)))


if __name__ == "__main__":
    main()
