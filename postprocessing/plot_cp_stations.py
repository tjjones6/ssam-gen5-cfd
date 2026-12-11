"""Spanwise surface-pressure distributions at AoA = 30 deg against Giannelis et al. (2023) Fig. 12:
Cp against normalized span at X/L = 0.067, 0.167, ..., 0.667, OpenFOAM SA/SST vs the paper's Fluent.

Reads the aircraft-patch surface that every case already writes (system/postFields ->
postProcessing/surfaces/<time>/aircraft.vtp), so no foamToVTK or ParaView is needed. Each station
is an exact cut of the surface mesh by the plane x = X/L * L:
  * Cp is moved from faces to points (average of the faces sharing each point) and interpolated
    linearly along the cut edges, so each curve is continuous;
  * a cut segment is "upper" if its face normal points up (+z), otherwise "lower";
  * normalized span = y / (half-width of that cut), so it runs 0..1 at every station, as in the
    paper (whose axis reaches 1 even at X/L = 0.067 on the nose).
The geometry is not pitched (the angle of attack is in the freestream), so x-planes are body
stations. The surface is the instantaneous field at the chosen write time, not a time average.

The paper's Fluent results come from experimentalData/paperCFD_fig12.csv (extract_paper_fig12.py).
The paper does not state the AoA of Fig. 12; from the text it is the 30 deg case of its Fig. 11,
which the match with OpenFOAM SA confirms.

Usage:
    python3 postprocessing/plot_cp_stations.py                  # medium grid, SA + SST cases at a30
    python3 postprocessing/plot_cp_stations.py --grid fine      # once the fine 30 deg cases exist
    -> postprocessing/figures/cpStreamwiseStations/cp_stations_<grid>_a30.png
A model whose a30 case has no surface output yet is left out (the paper's points are still drawn).
"""
import argparse
import base64
import csv
import os
import re
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.lines import Line2D

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from compare_exp_cfd import ROOT  # noqa: E402
from plot_style import INK, INK2, MODEL_NAMES, MODEL_SHORT, SEP, SERIES, header, model_folder, setup, style  # noqa: E402

L_BODY = 0.75                                     # m, nose (x = 0) to tail; grid x axis points aft
STATIONS = [0.067, 0.167, 0.267, 0.367, 0.467, 0.567, 0.667]
MODEL_COLOURS = {"spalartAllmaras": SERIES[0], "kOmegaSST": SERIES[1]}
OUTDIR = os.path.join(ROOT, "postprocessing", "figures", "cpStreamwiseStations")
PAPER_CSV = os.path.join(ROOT, "experimentalData", "paperCFD_fig12.csv")
AOA_TAG = "a30"          # Fig. 12 gives no AoA; from the text it is the 30 deg case of Fig. 11


# ---------------------------------------------------------------- reading

def read_vtp(path):
    """Points, faces (offsets, connectivity) and cell-data Cp from an OpenFOAM surfaceWriter .vtp
    (XML, inline base64, uncompressed, UInt64 headers)."""
    text = open(path, "rb").read().decode("latin1")
    dtypes = {"Float32": "<f4", "Float64": "<f8", "Int32": "<i4", "Int64": "<i8"}
    arrays = {}
    for m in re.finditer(r"<DataArray type='(\w+)' Name='(\w+)'[^>]*format='binary'>\s*([A-Za-z0-9+/=\s]*?)\s*</DataArray>", text):
        typ, name, b64 = m.groups()
        if name in ("Points", "connectivity", "offsets", "Cp"):
            raw = base64.b64decode("".join(b64.split()))
            arrays[name] = np.frombuffer(raw[8:], dtype=dtypes[typ])
    missing = {"Points", "connectivity", "offsets", "Cp"} - set(arrays)
    if missing:
        sys.exit(f"{path}: no {', '.join(sorted(missing))} array (is Cp in the surfaces fields list?)")
    return arrays["Points"].reshape(-1, 3).astype(float), arrays["offsets"], arrays["connectivity"], \
        arrays["Cp"].astype(float)


def latest_surface(case):
    d = os.path.join(case, "postProcessing", "surfaces")
    times = [t for t in os.listdir(d) if os.path.isfile(os.path.join(d, t, "aircraft.vtp"))] if os.path.isdir(d) else []
    if not times:
        return None, None
    t = max(times, key=float)
    return os.path.join(d, t, "aircraft.vtp"), t


# ---------------------------------------------------------------- geometry

class Surface:
    def __init__(self, path):
        P, off, conn, cp_face = read_vtp(path)
        self.P = P
        start = np.r_[0, off[:-1]]
        nv = off - start
        # fan-triangulate every face: (v0, vk, vk+1), k = 1 .. n-2, remembering the parent face
        tris, owner = [], []
        for n in np.unique(nv):
            f = np.nonzero(nv == n)[0]
            idx = conn[start[f, None] + np.arange(n)]
            for k in range(1, n - 1):
                tris.append(idx[:, [0, k, k + 1]])
                owner.append(f)
        self.tri = np.vstack(tris)
        owner = np.concatenate(owner)
        # face normals (sum of fan-triangle normals = Newell normal), z component only needed
        a, b, c = P[self.tri[:, 0]], P[self.tri[:, 1]], P[self.tri[:, 2]]
        nz_tri = np.cross(b - a, c - a)[:, 2]
        nz_face = np.bincount(owner, weights=nz_tri, minlength=len(nv))
        # orient so the topmost face counts as upper (patch normals point out of the fluid,
        # i.e. into the body, but do not rely on it)
        top = owner[np.argmax(P[self.tri].mean(axis=1)[:, 2])]
        self.upper_tri = (nz_face * np.sign(nz_face[top]) > 0)[owner]
        # face -> point Cp (unweighted mean of the faces sharing the point)
        pt_face = np.repeat(np.arange(len(nv)), nv)
        s = np.bincount(conn, weights=cp_face[pt_face], minlength=len(P))
        cnt = np.bincount(conn, minlength=len(P))
        self.cp = np.divide(s, cnt, out=np.zeros(len(P)), where=cnt > 0)

    def cut(self, x0):
        """Segments of the plane x = x0: arrays (n, 2) of y and Cp at the two ends, and upper mask."""
        d = self.P[:, 0] - x0
        d = np.where(d == 0, 1e-12, d)
        dt = d[self.tri]
        hit = (dt.min(axis=1) < 0) & (dt.max(axis=1) > 0)
        tri, dt, up = self.tri[hit], dt[hit], self.upper_tri[hit]
        ends_y, ends_cp = [], []
        for i, j in ((0, 1), (1, 2), (2, 0)):
            cross = (dt[:, i] < 0) != (dt[:, j] < 0)
            t = dt[:, i] / np.where(cross, dt[:, i] - dt[:, j], 1.0)
            pi, pj = tri[:, i], tri[:, j]
            y = self.P[pi, 1] + t * (self.P[pj, 1] - self.P[pi, 1])
            cp = self.cp[pi] + t * (self.cp[pj] - self.cp[pi])
            ends_y.append(np.where(cross, y, np.nan))
            ends_cp.append(np.where(cross, cp, np.nan))
        Y, C = np.array(ends_y).T, np.array(ends_cp).T            # (n, 3), exactly two finite per row
        keep = ~np.isnan(Y)
        Y = Y[keep].reshape(-1, 2)
        C = C[keep].reshape(-1, 2)
        return Y, C, up

    def planform(self, nbins=300):
        """Half-width y_max(x) of the body, for the station key."""
        x, y = self.P[:, 0], self.P[:, 1]
        edges = np.linspace(0, x.max(), nbins + 1)
        k = np.clip(np.digitize(x, edges) - 1, 0, nbins - 1)
        ymax = np.zeros(nbins)
        np.maximum.at(ymax, k, y)
        return 0.5 * (edges[:-1] + edges[1:]), ymax


# ---------------------------------------------------------------- paper data

def load_paper():
    if not os.path.isfile(PAPER_CSV):
        return {}
    out = {}
    with open(PAPER_CSV) as f:
        for r in csv.DictReader(line for line in f if not line.startswith("#")):
            key = (round(float(r["XL"]), 3), model_folder(r["model"].strip()))
            out.setdefault(key, []).append((float(r["eta"]), float(r["Cp"])))
    return {k: np.array(v) for k, v in out.items()}


# ---------------------------------------------------------------- plotting

def plot(grid, models, paper, out):
    level = grid[0].upper() + grid[1:].lower()
    surfaces = []
    for m in models:
        case = os.path.join(ROOT, "simulations", "cases", m, f"openfoam{level}", AOA_TAG)
        path, t = latest_surface(case)
        if path is None:
            print(f"  {MODEL_SHORT.get(m, m)} {grid}: no surface output yet, skipped")
            continue
        print(f"  {MODEL_SHORT.get(m, m)} {grid}: {os.path.relpath(path, ROOT)}")
        surfaces.append((m, t, Surface(path)))
    if not surfaces:
        sys.exit(f"no {level} {AOA_TAG} case with surface output yet for {', '.join(models)}")
    fluent = [m for m in models if any(k[1] == m for k in paper)]

    setup()
    fig, axes = plt.subplots(2, 4, figsize=(12.5, 6.4), sharey=True)
    axes = axes.ravel()
    for ax, xl in zip(axes, STATIONS):
        style(ax)
        for m in fluent:                                  # paper points first, OpenFOAM lines on top
            pts = paper.get((xl, m))
            if pts is not None:
                ax.plot(pts[:, 0], pts[:, 1], ls="none", marker="o", ms=2.6, mfc="none", mew=0.6,
                        color=MODEL_COLOURS.get(m, INK), alpha=0.8, zorder=1)
        for m, _, s in surfaces:
            Y, C, up = s.cut(xl * L_BODY)
            if not len(Y):
                continue
            eta = Y / Y.max()
            for mask, lw in ((up, 1.3), (~up, 1.3)):
                segs = np.stack([np.stack([eta[mask, 0], C[mask, 0]], -1),
                                 np.stack([eta[mask, 1], C[mask, 1]], -1)], axis=1)
                ax.add_collection(LineCollection(segs, colors=MODEL_COLOURS.get(m, INK), linewidths=lw,
                                                 capstyle="round", zorder=2))
        ax.set_xlim(0, 1.02)
        ax.set_ylim(1.2, -4)                          # inverted (negative up): suction side on top
        ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
        ax.text(0.03, 0.96, f"X/L = {xl:.3f}", transform=ax.transAxes, fontsize=9.5, fontweight="bold",
                color=INK, va="top")
        if ax in axes[4:]:
            ax.set_xlabel("Normalized span, y / y$_{local}$", color=INK)
        if ax in (axes[0], axes[4]):
            ax.set_ylabel("$C_p$", color=INK)
    for ax in axes[3:4]:
        ax.tick_params(labelbottom=True)

    # last panel: planform with the stations, and the key
    key = axes[7]
    for sp in key.spines.values():
        sp.set_visible(False)
    key.set_xticks([])
    key.tick_params(left=False, labelleft=False)
    xs, ym = surfaces[0][2].planform()
    k = key.inset_axes([0.05, 0.36, 0.9, 0.62])
    k.fill_between(xs / L_BODY, -ym, ym, color="#d9d9d9", lw=0)
    h = ym.max()
    for xl in STATIONS:                     # lines stop short of their labels so the numbers stay clear
        k.plot([xl, xl], [-1.05 * h, 1.05 * h], color=INK2, lw=0.8, solid_capstyle="butt")
        k.text(xl, 1.12 * h, f"{xl:.3f}"[1:], ha="center", va="bottom", fontsize=6.5, color=INK2,
               rotation=90)
    k.set_xlim(-0.02, 1.02)
    k.set_ylim(-ym.max() * 1.05, ym.max() * 1.45)
    k.set_aspect("equal", adjustable="box")
    k.axis("off")
    handles = [Line2D([], [], color=MODEL_COLOURS.get(m, INK), lw=1.6,
                      label=f"OpenFOAM {MODEL_SHORT.get(m, m)}") for m, _, _ in surfaces]
    handles += [Line2D([], [], color=MODEL_COLOURS.get(m, INK), ls="none", marker="o", ms=4, mfc="none",
                       label=f"Fluent {MODEL_SHORT.get(m, m)} (Giannelis et al.)") for m in fluent]
    key.legend(handles=handles, loc="lower left", bbox_to_anchor=(0.0, 0.0), frameon=False, fontsize=9,
               handlelength=1.8)

    times = ", ".join(f"{MODEL_SHORT.get(m, m)} it. {t}" for m, t, _ in surfaces)
    top = header(fig, f"Spanwise $C_p$ at streamwise stations, {level} grid, α = 30°",
                 f"$C_p$ axis inverted: upper surface (suction) is the upper curve, lower surface the lower one{SEP}"
                 f"instantaneous surface: {times}")
    fig.tight_layout(rect=(0, 0, 1, top), h_pad=1.2, w_pad=0.6)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print("  wrote", os.path.relpath(out, ROOT))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--grid", default="medium", help="coarse | medium | fine (default medium)")
    ap.add_argument("--models", nargs="+", default=["SA", "SST"], help="SA, SST, or case folder names")
    ap.add_argument("--out", help="figure path; default figures/cpStreamwiseStations/cp_stations_<grid>_a30.png")
    a = ap.parse_args()
    models = [model_folder(m) for m in a.models]
    paper = load_paper()
    if not paper:
        print(f"no {os.path.relpath(PAPER_CSV, ROOT)}: run extract_paper_fig12.py for the paper overlay")
    print(f"{a.grid} grid, 30 deg")
    plot(a.grid, models, paper, a.out or os.path.join(OUTDIR, f"cp_stations_{a.grid.lower()}_{AOA_TAG}.png"))


if __name__ == "__main__":
    main()
