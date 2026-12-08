#!/usr/bin/env python3
"""Geometry views for the report: crop, clean and rescale the ParaView renders to one scale.

    python3 postprocessing/make_geometry_figure.py

Reads postprocessing/figures/miscellaneous/geometry_{top,front,right,iso}.png and writes
geometry_panel_{top,front,right,iso}.png next to them, for the 2x2 figure in
report/sections/02_test_case.tex (top | iso over front | right, as on an engineering drawing).

The renders were each zoomed to fit the window, so their scales differ. The three orthographic
views are brought to one scale using the top view, which shows both the length and the span:
  right view: its length is matched to the top view's length;
  front view: its span is matched to the top view's span.
(Check: the front and right views then have the same height, which the script prints.)
Every panel has the same pixel width, so in LaTeX equal subfigure widths keep that common
scale; the two panels in a row also have the same height. The isometric view is not to scale
and is fitted into its cell.

ParaView's orientation triad (bottom-left corner) is painted out, the near-white background is
made pure white, and each view is cropped to the model with a small margin.
"""
import os

import numpy as np
from PIL import Image

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures", "miscellaneous")
OUT_W = 1800          # panel width in pixels (about 290 dpi at 0.48 \textwidth)
MARGIN = 0.03         # margin around the model, as a fraction of the panel width
DARK = 200            # a pixel belongs to the model if its darkest channel is below this


def load(name):
    a = np.asarray(Image.open(os.path.join(HERE, f"geometry_{name}.png")).convert("RGB")).copy()
    h, w, _ = a.shape
    a[int(0.70 * h):, :int(0.15 * w)] = 255          # orientation triad
    a[a.min(axis=2) >= 245] = 255                     # background -> pure white
    ys, xs = np.where(a.min(axis=2) < DARK)
    return Image.fromarray(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1])


def place(img, scale, cell_w, cell_h):
    """img scaled by `scale`, centred on a white cell_w x cell_h canvas."""
    w, h = round(img.width * scale), round(img.height * scale)
    canvas = Image.new("RGB", (cell_w, cell_h), "white")
    canvas.paste(img.resize((w, h), Image.LANCZOS), ((cell_w - w) // 2, (cell_h - h) // 2))
    return canvas


def main():
    top, front, right, iso = (load(n) for n in ("top", "front", "right", "iso"))
    # scales relative to the top view (top: length = width, span = height)
    s_right = top.width / right.width
    s_front = top.height / front.width
    print(f"height check: front {front.height * s_front:.0f} px, right {right.height * s_right:.0f} px "
          f"(top-view pixels; should agree)")

    # common output scale: the longest orthographic extent (top length) fills the panel minus margins
    margin = round(MARGIN * OUT_W)
    k = (OUT_W - 2 * margin) / top.width
    row1_h = round(top.height * k) + 2 * margin
    row2_h = round(max(front.height * s_front, right.height * s_right) * k) + 2 * margin

    panels = {
        "top": place(top, k, OUT_W, row1_h),
        "front": place(front, k * s_front, OUT_W, row2_h),
        "right": place(right, k * s_right, OUT_W, row2_h),
        "iso": place(iso, min((OUT_W - 2 * margin) / iso.width, (row1_h - 2 * margin) / iso.height), OUT_W, row1_h),
    }
    for name, p in panels.items():
        path = os.path.join(HERE, f"geometry_panel_{name}.png")
        p.save(path, optimize=True)
        print(f"{path}  {p.width}x{p.height}")


if __name__ == "__main__":
    main()
