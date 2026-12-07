#!/usr/bin/env python3
"""Extract the authors' Fluent CFD results from Figure 10 of the paper (vector graphics).

    python3 postprocessing/extract_paper_cfd.py      # -> experimentalData/paperCFD_fig10.csv

Giannelis, Bykerk & Vio (2023), Aerospace 10(9) 746, Figure 10: CL, CD, CM about the CoG and
L/D against AoA for SST, SA and RKE, each with and without Spalart-Shur curvature correction
(-CC), on their fine grid (wall-resolved, mean y+ < 1). The paper gives these only as plots,
not tables, and the Zenodo archive holds no CFD results. The plots are vector graphics, so the
plotted points are recovered exactly: each curve is a polyline whose vertices are the computed
AoAs (-6 to 30 deg in 2 deg steps), mapped to data coordinates with the tick labels of its panel.
Accuracy is the plotting precision, about 0.002 in CD (check: L/D read from panel (d) matches
CL/CD from panels (a) and (b) to within 1%, up to 3% at small CD near zero lift).

Paper models (section 4.2): SA with the Dacles-Mariani strain/vorticity production term (not
the standard SA in OpenFOAM), SST, realizable k-epsilon with enhanced wall treatment; Fluent
2022R1, pressure-based coupled, second order. The paper is open access (CC BY 4.0).
"""
import csv
import os
import re

import numpy as np
import pymupdf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PDF = os.path.join(ROOT, "docs", "aerospace-10-00746.pdf")
OUT = os.path.join(ROOT, "experimentalData", "paperCFD_fig10.csv")
PANELS = {"(a)": "CL", "(b)": "CD", "(c)": "CM", "(d)": "LD"}
NUM = re.compile(r"^-?\d+(\.\d+)?$")


def find_page(doc, caption="Figure 10."):
    for i, pg in enumerate(doc):
        if caption in pg.get_text():
            return pg
    raise SystemExit(f"'{caption}' not found in {PDF}")


def main():
    doc = pymupdf.open(PDF)
    pg = find_page(doc)
    words = pg.get_text("words")
    cap_y = min(w[1] for w in words if w[4] == "Figure")              # figure area ends at the caption
    words = [w for w in words if w[3] < cap_y]
    labels = {w[4]: w for w in words if w[4] in PANELS}

    def panel(x, y):
        """Panel whose label is closest above-left of (x, y)."""
        cands = [(x - w[0] + y - w[1], k) for k, w in labels.items() if x > w[0] - 25 and y > w[1] - 15]
        return min(cands)[1] if cands else None

    # axis maps from tick labels: x ticks are the bottom row of numbers, y ticks the left column
    maps = {}
    for k in labels:
        nums = [w for w in words if NUM.match(w[4]) and panel(w[0] + 1, w[1] + 1) == k]
        bottom = max(w[1] for w in nums)
        xt = [w for w in nums if abs(w[1] - bottom) < 1]
        left = min(w[0] for w in nums if w not in xt)
        yt = [w for w in nums if w not in xt and w[0] < left + 16]
        ax = np.polyfit([0.5 * (w[0] + w[2]) for w in xt], [float(w[4]) for w in xt], 1)
        ay = np.polyfit([0.5 * (w[1] + w[3]) for w in yt], [float(w[4]) for w in yt], 1)
        maps[k] = (ax, ay)

    # legend: colour/dash -> model name (short line sample with its label just to the right)
    names = [w for w in words if re.fullmatch(r"[A-Z][A-Za-z]*(-CC)?", w[4])]
    legend, curves = {}, []
    for d in pg.get_drawings():
        c = d.get("color")
        if not c or max(c) - min(c) < 0.2:                            # skip black/grey (axes, experiment)
            continue
        pts = [p for it in d["items"] if it[0] == "l" for p in it[1:3]]
        if not pts:
            continue
        key = (tuple(round(v, 2) for v in c), d.get("dashes") not in (None, "[] 0"))
        if len(d["items"]) == 1:
            x2, y = max(p.x for p in pts), pts[0].y
            lab = [w[4] for w in names if 0 < w[0] - x2 < 12 and abs(0.5 * (w[1] + w[3]) - y) < 4]
            if lab:
                legend[key] = lab[0]
        elif len(d["items"]) >= 5:
            verts = [pts[0]] + pts[1::2]
            k = panel(np.mean([p.x for p in verts]), np.mean([p.y for p in verts]))
            curves.append((k, key, verts))

    data = {}
    for k, key, verts in curves:
        ax, ay = maps[k]
        for p in verts:
            a = round(float(np.polyval(ax, p.x)))                        # computed AoAs are whole degrees
            data.setdefault((legend[key], a), {})[PANELS[k]] = float(np.polyval(ay, p.y))

    order = ["SA", "SA-CC", "SST", "SST-CC", "RKE", "RKE-CC"]
    with open(OUT, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        f.write("# Giannelis, Bykerk & Vio (2023) Aerospace 10(9) 746, Figure 10: Fluent 2022R1, fine grid,\n"
                "# extracted from the PDF vector graphics by postprocessing/extract_paper_cfd.py. CM about the CoG.\n")
        w.writerow(["model", "aoa", "CL", "CD", "CM", "LD"])
        for (m, a) in sorted(data, key=lambda t: (order.index(t[0]), t[1])):
            v = data[(m, a)]
            w.writerow([m, a] + [f"{v[c]:.5f}" for c in ("CL", "CD", "CM", "LD")])
    ld_err = max(abs(v["LD"] - v["CL"] / v["CD"]) / abs(v["LD"]) for v in data.values() if abs(v["LD"]) > 1)
    print(f"{len(data)} points, models {sorted({m for m, _ in data}, key=order.index)}; "
          f"L/D vs CL/CD consistency {100 * ld_err:.1f}% (max, |L/D| > 1)")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
