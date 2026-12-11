#!/usr/bin/env python3
"""Extract the authors' Fluent spanwise Cp distributions from Figure 12 of the paper (vector graphics).

    python3 postprocessing/extract_paper_fig12.py    # -> experimentalData/paperCFD_fig12.csv

Giannelis, Bykerk & Vio (2023), Aerospace 10(9) 746, Figure 12: Cp against normalized span at
X/L = 0.067, 0.167, ..., 0.667 for SST, SA and RKE with and without curvature correction (-CC),
fine grid. The figure caption gives no AoA; the text places it with Figure 11, the 30 deg case.
As for Figure 10 (extract_paper_cfd.py), the plots are vector graphics, so each plotted marker is
recovered exactly. Markers, from the legends:
    SST  filled blue square      SST-CC  open blue square
    SA   filled red dot (+ ring) SA-CC   red ring only
    RKE  filled green triangle   RKE-CC  open green triangle
Each panel's axes come from its solid frame: x 0 to 1.1 (11 dashed grid intervals of 0.1, tick
labels 0.0..1.0), y -4 to 1. Accuracy is the plotting precision, about 0.005 in eta and 0.01 in Cp.
Upper and lower surface points are not told apart in the figure; both are written.
"""
import csv
import os

import pymupdf

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PDF = os.path.join(ROOT, "docs", "aerospace-10-00746.pdf")
OUT = os.path.join(ROOT, "experimentalData", "paperCFD_fig12.csv")
STATIONS = [0.067, 0.167, 0.267, 0.367, 0.467, 0.567, 0.667]          # panels (a)..(g)
X_MAX, Y_MIN, Y_MAX = 1.1, -4.0, 1.0
NAMES = ["SST", "SST-CC", "SA", "SA-CC", "RKE", "RKE-CC"]
BLUE, RED, GREEN = (0.0, 0.45, 0.74), (0.85, 0.12, 0.19), (0.0, 0.5, 0.0)


def rgb(c):
    return tuple(round(v, 2) for v in c) if c else None


def find_page(doc, caption="Figure 12."):
    for pg in doc:
        if caption in pg.get_text():
            return pg
    raise SystemExit(f"'{caption}' not found in {PDF}")


def main():
    pg = find_page(pymupdf.open(PDF))
    drawings = pg.get_drawings()

    # panel frames: solid (undashed) dark vertical lines spanning the axes, left and right borders
    verts = []
    for d in drawings:
        r = d["rect"]
        if rgb(d.get("color")) == (0.15, 0.15, 0.15) and len(d["items"]) == 1 and r.width < 0.5 \
                and r.height > 80 and d.get("dashes") in (None, "[] 0"):
            verts.append((round(r.x0, 1), round(r.y0, 1), round(r.y1, 1)))
    verts = sorted(set(verts))
    frames, used = [], set()
    for v in verts:                                                   # sorted by x: left borders first
        x0, y0, y1 = v
        if v in used:                                                 # already a panel's right border
            continue
        right = [u for u in verts if u[0] > x0 + 50 and abs(u[1] - y0) < 0.5 and abs(u[2] - y1) < 0.5]
        if right:
            r = min(right)
            used.add(r)
            frames.append((x0, y0, r[0], y1))
    frames.sort(key=lambda f: (round(f[1]), f[0]))                    # reading order (a)..(g)
    if len(frames) != len(STATIONS):
        raise SystemExit(f"found {len(frames)} panel frames, expected {len(STATIONS)}")

    # legend samples sit just left of their label; drop them
    labels = [w for w in pg.get_text("words") if w[4] in NAMES]

    def in_legend(cx, cy):
        return any(0 < w[0] - cx < 12 and abs(0.5 * (w[1] + w[3]) - cy) < 2 for w in labels)

    marks = {n: [] for n in NAMES}
    rings = []
    for d in drawings:
        fill, stroke, kinds = rgb(d.get("fill")), rgb(d.get("color")), "".join(i[0] for i in d["items"])
        r = d["rect"]
        c = (0.5 * (r.x0 + r.x1), 0.5 * (r.y0 + r.y1))
        if fill == BLUE and kinds == "llll":
            marks["SST"].append(c)
        elif fill is None and stroke == BLUE and kinds == "llll":
            marks["SST-CC"].append(c)
        elif fill == RED and kinds == "cccc":
            marks["SA"].append(c)
        elif fill == RED and kinds == "c" * 8:
            rings.append(c)
        elif fill == GREEN and kinds == "lll":
            marks["RKE"].append(c)
        elif fill is None and stroke == GREEN and kinds == "lll":
            marks["RKE-CC"].append(c)
    # each SA dot carries one ring of its own (same center); the remaining rings are SA-CC. Match
    # one-to-one, so an SA-CC point lying exactly on an SA point is kept.
    pending = {}
    for c in marks["SA"]:
        k = (round(c[0], 2), round(c[1], 2))
        pending[k] = pending.get(k, 0) + 1
    for c in rings:
        k = (round(c[0], 2), round(c[1], 2))
        if pending.get(k, 0):
            pending[k] -= 1
        else:
            marks["SA-CC"].append(c)

    rows = []
    for name in NAMES:
        for cx, cy in marks[name]:
            if in_legend(cx, cy):
                continue
            for xl, (x0, y0, x1, y1) in zip(STATIONS, frames):
                if x0 - 1 <= cx <= x1 + 1 and y0 - 1 <= cy <= y1 + 1:
                    eta = X_MAX * (cx - x0) / (x1 - x0)
                    cp = Y_MIN + (Y_MAX - Y_MIN) * (y1 - cy) / (y1 - y0)
                    rows.append((xl, name, eta, cp))
                    break
    rows.sort(key=lambda r: (r[0], NAMES.index(r[1]), r[2]))

    with open(OUT, "w", newline="") as f:
        f.write("# Giannelis, Bykerk & Vio (2023) Aerospace 10(9) 746, Figure 12: Fluent 2022R1, fine grid, AoA not\n"
                "# stated (30 deg from context). Spanwise Cp at X/L stations; eta = normalized (local) span; upper and\n"
                "# lower surface mixed. Extracted from the PDF vector graphics by postprocessing/extract_paper_fig12.py.\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["XL", "model", "eta", "Cp"])
        for xl, name, eta, cp in rows:
            w.writerow([f"{xl:.3f}", name, f"{eta:.4f}", f"{cp:.4f}"])
    counts = {n: sum(r[1] == n for r in rows) for n in NAMES}
    print(f"{len(rows)} points in {len(frames)} panels: {counts}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
