"""Figure di content/*/meccanica-classica.yaml. Uso: python tools/figure_meccanica-classica.py"""
from fig import *


def legendre():
    fig, ax = new(5.2, 3.6)
    v = np.linspace(-0.6, 2.6, 200)
    f = lambda x: 0.5 * x**2 + 0.6
    for a in np.linspace(-0.3, 2.3, 9):
        ax.plot(v, f(a) + a * (v - a), color=SOFT, lw=0.8)
    ax.plot(v, f(v), color=C1, lw=2.6)
    a = 1.7
    ax.plot(v, f(a) + a * (v - a), color=C2)
    ax.plot([a], [f(a)], "o", color=C2)
    h = a * a - f(a)
    arrow(ax, (-0.12, 0), (-0.12, -h), C3); arrow(ax, (-0.12, -h), (-0.12, 0), C3)
    ax.text(-0.2, -h / 2, "$h(p)$", color=C3, ha="right", va="center")
    ax.text(2.45, f(2.45) + .1, "$f(v)$", color=C1, ha="right"); ax.text(2.62, f(a) + a * .9 - .25, "$p$", color=C2)
    ax.plot([a, a], [0, f(a)], ":", color=INK, lw=1); ax.text(a, -0.12, "$v(p)$", ha="center", va="top")
    ax.spines["left"].set_position("zero"); ax.spines["bottom"].set_position("zero")
    ax.set(xticks=[], yticks=[], xlim=(-0.7, 2.8), ylim=(-1.3, 4))
    save(fig, "cm-legendre-geometria-r")


legendre()
