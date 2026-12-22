"""Stile comune delle figure. Ogni campo ha uno script tools/figure_<campo>.py che salva img/<id>.svg (domanda) o img/<id>-r.svg (risposta).

Regole: sfondo trasparente, colori C1-C4 (in tema scuro il sito inverte la luminosità), nella figura solo simboli matematici e
niente parole, perché è la stessa per tutte le lingue: le parole stanno nella didascalia (figure / figure_answer nel YAML).
"""
from pathlib import Path

import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
import numpy as np

INK, C1, C2, C3, C4, SOFT = "#1d1d1f", "#8a5a14", "#2a6b8f", "#a33b3b", "#4d7a3a", "#b9b4a8"
plt.rcParams.update({
    "svg.hashsalt": "radici", "mathtext.fontset": "cm", "font.size": 13, "axes.edgecolor": INK, "axes.labelcolor": INK,
    "text.color": INK, "xtick.color": INK, "ytick.color": INK, "axes.linewidth": 1, "lines.linewidth": 2,
    "axes.spines.top": False, "axes.spines.right": False, "axes.prop_cycle": plt.cycler(color=[C1, C2, C3, C4]),
})
IMG = Path(__file__).parent.parent / "img"


def new(w=5.2, h=3.2, blank=False):
    """Figura con un solo asse; blank=True toglie gli assi e fissa le proporzioni (disegni)."""
    fig, ax = plt.subplots(figsize=(w, h))
    if blank:
        ax.axis("off"); ax.set_aspect("equal")
    return fig, ax


def arrow(ax, a, b, color=INK, lw=1.8, **kw):
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, shrinkA=0, shrinkB=0, mutation_scale=14, **kw))


def save(fig, name):
    fig.savefig(IMG / f"{name}.svg", transparent=True, bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)
