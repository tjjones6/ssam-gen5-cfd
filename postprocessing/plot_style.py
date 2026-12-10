"""Shared figure style for the report plots (plot_openfoam_convergence.py, grid_convergence.py).

    from plot_style import INK, INK2, SERIES, setup, style, header

setup()           matplotlib fonts / mathtext (call after choosing the backend)
style(ax)         recessive grid and axes, no top/right spines
header(fig, ...)  bold left-aligned title with a grey one-line subtitle; returns the top of the
                  free area, for fig.tight_layout(rect=(0, 0, 1, top))
"""

INK, INK2, GRID, WINDOW = "#1f1f1f", "#6b6b6b", "#e4e4e4", "#eef2f7"
# categorical colours in fixed order (blue, orange, aqua, violet, magenta, green, yellow, red)
SERIES = ["#257de0", "#f47230", "#00b894", "#6a4ce2", "#ee7fac", "#008a17", "#f2a600", "#ec4647"]
COEF_LABELS = {"CL": "$C_L$", "CD": "$C_D$", "CM": "$C_M$"}
MODEL_NAMES = {"spalartAllmaras": "Spalart–Allmaras", "kOmegaSST": "k–ω SST",
               "kEpsilon": "k–ε", "realizableKE": "Realizable k–ε"}
# make_case.sh short names <-> folders under simulations/cases
MODEL_SHORT = {"spalartAllmaras": "SA", "kOmegaSST": "SST", "realizableKE": "RKE", "kOmegaSSTLM": "SST-LM"}
MODEL_ALIASES = {"SA": "spalartAllmaras", "SST": "kOmegaSST", "RKE": "realizableKE", "SSTLM": "kOmegaSSTLM",
                 "SST-LM": "kOmegaSSTLM"}
SEP = "   |   "


def model_folder(name):
    """'SA' / 'sst' / 'kOmegaSST' -> the folder name under simulations/cases ('kOmegaSST')."""
    return MODEL_ALIASES.get(name.upper(), name)


def setup():
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans",
                         "axes.titleweight": "bold"})


def style(ax):
    ax.grid(True, which="major", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(INK2)
    ax.tick_params(colors=INK2, labelcolor=INK)


def legend(ax, title, **kw):
    """Key to the right of the axes, bold title, no frame."""
    opts = dict(loc="upper left", bbox_to_anchor=(1.01, 1.0), frameon=False, fontsize=9.5,
                handlelength=1.6, title=title, title_fontsize=9.5, alignment="left")
    opts.update(kw)
    leg = ax.legend(**opts)
    leg.get_title().set_fontweight("bold")
    return leg


def header(fig, title, subtitle):
    h = fig.get_figheight()
    fig.text(0.02, 1 - 0.12 / h, title, ha="left", va="top", fontsize=13, fontweight="bold", color=INK)
    fig.text(0.02, 1 - 0.45 / h, subtitle, ha="left", va="top", fontsize=10, color=INK2)
    return 1 - 0.75 / h
