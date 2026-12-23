"""Figure di content/*/geometria-differenziale.yaml. Uso: python tools/figure_geometria-differenziale.py"""
from matplotlib.patches import Ellipse, Polygon
from fig import *


def varieta():
    fig, ax = new(6, 4.4, blank=True)
    t = np.linspace(0, 2 * np.pi, 400)
    r = 1 + 0.07 * np.sin(3 * t) + 0.04 * np.cos(2 * t)
    ax.plot(3.2 * r * np.cos(t), 1.35 * r * np.sin(t) + 3.0, color=INK, lw=1.6)
    for x, c in ((-0.7, C1), (0.7, C2)):
        ax.add_patch(Ellipse((x, 3.0), 2.6, 1.7, color=c, alpha=0.28, lw=0))
        ax.add_patch(Ellipse((x, 3.0), 2.6, 1.7, fill=False, ec=c, lw=1.8))
    ax.text(-1.5, 3.1, "$U$", color=C1); ax.text(1.3, 3.1, "$V$", color=C2); ax.text(3.0, 4.2, "$M$")
    # le due carte: immagini in R^d, con la regione corrispondente a U ∩ V
    for x0, c, s in ((-3.6, C1, 1), (1.0, C2, -1)):
        ax.add_patch(Polygon([(x0, -1.1), (x0 + 2.6, -1.1), (x0 + 2.6, 0.5), (x0, 0.5)], fill=False, ec=SOFT, lw=1.2))
        cx = x0 + 1.3
        ax.add_patch(Ellipse((cx, -0.3), 2.0, 1.2, color=c, alpha=0.18, lw=0))
        ax.add_patch(Ellipse((cx, -0.3), 2.0, 1.2, fill=False, ec=c, lw=1.6))
        ax.add_patch(Ellipse((cx + s * 0.5, -0.3), 0.75, 0.75, color=INK, alpha=0.3, lw=0))
    arrow(ax, (-1.6, 2.0), (-2.4, 0.65), C1); ax.text(-2.3, 1.45, "$x$", color=C1, ha="right")
    arrow(ax, (1.6, 2.0), (2.4, 0.65), C2); ax.text(2.3, 1.45, "$y$", color=C2)
    arrow(ax, (-1.8, -0.68), (1.8, -0.68), INK, connectionstyle="arc3,rad=0.22")
    ax.text(0, -1.4, r"$y\circ x^{-1}$", ha="center", va="top")
    ax.text(-3.55, -1.2, r"$\mathbb{R}^d$", va="top"); ax.text(3.55, -1.2, r"$\mathbb{R}^d$", ha="right", va="top")
    ax.set(xlim=(-3.8, 3.8), ylim=(-1.9, 4.7))
    save(fig, "dg-varieta-r")


def commutatore():
    fig, ax = new(5, 3.4, blank=True)
    x0, e = 1.0, 1.0  # X = d_x, Y = x d_y
    p = [np.array([x0, 0.0])]
    p.append(p[-1] + [e, 0]); p.append(p[-1] + [0, e * p[-1][0]])
    p.append(p[-1] - [e, 0]); p.append(p[-1] - [0, e * p[-1][0]])
    assert np.allclose(p[-1] - p[0], [0, e * e])  # eps^2 [X, Y]
    for x in np.arange(0.4, 2.9, 0.4):  # il campo Y cresce con x
        arrow(ax, (x, -0.75), (x, -0.75 + 0.22 * x), SOFT, lw=1.4)
    ax.text(3.0, -0.45, "$Y$", color=INK)
    for k, (lab, c, off) in enumerate((("$X$", C1, (0, -0.17)), ("$Y$", C2, (0.18, 0)), ("$-X$", C1, (0, 0.17)), ("$-Y$", C2, (-0.22, 0)))):
        arrow(ax, p[k], p[k + 1], c, lw=2.2)
        ax.text(*((p[k] + p[k + 1]) / 2 + off), lab, color=c, ha="center", va="center")
    arrow(ax, p[0], p[4], C3, lw=2.6)
    ax.text(*((p[0] + p[4]) / 2 - [0.12, 0]), r"$\epsilon^2[X,Y]$", color=C3, ha="right", va="center")
    ax.plot(*p[0], "o", color=INK, ms=6); ax.plot(*p[4], "o", color=C3, ms=6)
    ax.set(xlim=(-0.1, 3.2), ylim=(-0.85, 2.35))
    save(fig, "dg-commutatore-r")


def stokes():
    fig, ax = new(4.2, 4.2, blank=True)
    for i in range(3):
        for j in range(3):
            c = [(i + 0.12, j + 0.12), (i + 0.88, j + 0.12), (i + 0.88, j + 0.88), (i + 0.12, j + 0.88)]
            for a, b in zip(c, c[1:] + c[:1]):  # ogni cella in senso antiorario
                a, b = np.array(a), np.array(b)
                ax.plot(*zip(a, b), color=C2, lw=1.3)
                arrow(ax, a + 0.4 * (b - a), a + 0.62 * (b - a), C2, lw=1.3)
    for k in (1, 2):
        ax.plot([k, k], [0, 3], color=SOFT, lw=1, ls="--"); ax.plot([0, 3], [k, k], color=SOFT, lw=1, ls="--")
    c = [np.array(v) for v in ((-0.15, -0.15), (3.15, -0.15), (3.15, 3.15), (-0.15, 3.15))]
    for a, b in zip(c, c[1:] + c[:1]):
        ax.plot(*zip(a, b), color=C1, lw=2.6)
        arrow(ax, a + 0.47 * (b - a), a + 0.55 * (b - a), C1, lw=2.6)
    ax.text(3.3, 1.5, r"$\partial D$", color=C1, va="center")
    ax.set(xlim=(-0.3, 3.7), ylim=(-0.3, 3.3))
    save(fig, "dg-stokes-r")


def foucault():
    fig, ax = new(4.4, 4.4, blank=True)
    th0, tilt = np.radians(50), np.radians(58)  # colatitudine del parallelo; inclinazione della vista (tilt > th0: parallelo tutto visibile)
    view = np.array([0, -np.cos(tilt), np.sin(tilt)]); up = np.array([0, np.sin(tilt), np.cos(tilt)])
    proj = lambda v: np.array([v[0], v @ up])

    def sphere(th, ph):
        return np.array([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)])

    def curve(pts, color, lw=1, front_only=False):
        vis = np.array([p @ view >= 0 for p in pts])
        xy = np.array([proj(p) for p in pts])
        for mask, style in ((vis, "-"), (~vis, ":")):
            if front_only and style == ":":
                continue
            z = np.where(mask[:, None], xy, np.nan)
            ax.plot(z[:, 0], z[:, 1], style, color=color, lw=lw)

    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(np.cos(t), np.sin(t), color=INK, lw=1.4)
    curve([sphere(np.pi / 2, f) for f in t], SOFT)
    curve([sphere(th0, f) for f in t], C2, lw=2)
    ph_start = -np.pi / 2  # punto di partenza davanti
    for k in range(9):  # un giro: k = 0..8
        dph = 2 * np.pi * k / 8
        ph = ph_start + dph
        P = sphere(th0, ph)
        e_th = np.array([np.cos(th0) * np.cos(ph), np.cos(th0) * np.sin(ph), -np.sin(th0)])
        e_ph = np.array([-np.sin(ph), np.cos(ph), 0])
        ang = dph * np.cos(th0)
        V = np.cos(ang) * e_th - np.sin(ang) * e_ph  # soluzione di da/dphi = cos(th0) b, db/dphi = -cos(th0) a
        c = C1 if k == 0 else C3 if k == 8 else INK
        if P @ view >= -0.05:
            arrow(ax, proj(P), proj(P + 0.3 * V), c, lw=2.2 if k in (0, 8) else 1.2)
    ax.plot(*proj(sphere(th0, ph_start)), "o", color=INK, ms=5)
    ax.plot(*proj(np.array([0, 0, 1])), "o", color=INK, ms=3)
    ax.set(xlim=(-1.25, 1.25), ylim=(-1.15, 1.15))
    save(fig, "dg-ex-foucault-r")


varieta(); commutatore(); stokes(); foucault()
