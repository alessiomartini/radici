"""Figure di content/*/gruppi.yaml. Uso: python tools/figure_gruppi.py"""
from fig import *


def so3():
    fig, ax = new(4.2, 4.2, blank=True)
    t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(np.cos(t), np.sin(t), color=INK, lw=1.5)
    ax.plot(np.cos(t), 0.3 * np.sin(t), color=SOFT, lw=1, ls="--")
    n = np.array([np.cos(0.75), np.sin(0.75)])
    arrow(ax, (0, 0), 0.6 * n, C1)
    ax.plot(*zip(-n, n), color=SOFT, lw=1, zorder=0)
    ax.plot(*n, "o", color=C3, ms=9); ax.plot(*(-n), "o", color=C3, ms=9); ax.plot(0, 0, "o", color=INK, ms=5)
    ax.text(*(0.6 * n + (0.04, -0.14)), r"$\theta\,\mathbf{n}$", color=C1)
    ax.text(*(1.1 * n), r"$\pi\,\mathbf{n}$", color=C3, va="bottom")
    ax.text(*(-1.1 * n), r"$-\pi\,\mathbf{n}\;\sim\;\pi\,\mathbf{n}$", color=C3, ha="right", va="top")
    ax.text(0.04, -0.12, "$1$")
    ax.set(xlim=(-1.3, 1.3), ylim=(-1.25, 1.2))
    save(fig, "gr-su2-so3-r")


def roots(a, b):
    out = [a, b, -a, -b]
    while True:
        add = []
        for v in [v - 2 * (v @ u) / (u @ u) * u for u in out for v in out]:
            if not any(np.allclose(v, x) for x in out + add):
                add.append(v)
        if not add:
            return out
        out += add


def radici():
    fig, axs = plt.subplots(1, 3, figsize=(8.4, 3.6))
    pol = lambda r, d: r * np.array([np.cos(np.radians(d)), np.sin(np.radians(d))])
    # radici semplici e linee del diagramma; con lunghezze diverse il primo nodo è il più lungo
    data = [("$A_2$", pol(1, 0), pol(1, 120), 1), ("$B_2$", pol(2**.5, 0), pol(1, 135), 2), ("$G_2$", pol(3**.5, 0), pol(1, 150), 3)]
    for ax, (name, a, b, bonds) in zip(axs, data):
        ax.axis("off"); ax.set_aspect("equal")
        rs = roots(a, b)
        s = 1 / max(np.linalg.norm(r) for r in rs)
        for r in rs:
            color = C1 if np.allclose(r, a) else C2 if np.allclose(r, b) else INK
            arrow(ax, (0, 0), s * r, color, 2.4 if color != INK else 1.2)
        ax.text(*(1.15 * s * a), r"$\alpha_1$", color=C1, ha="center", va="center")
        ax.text(*(1.18 * s * b), r"$\alpha_2$", color=C2, ha="center", va="center")
        y = -1.45
        for dy in np.linspace(-0.06, 0.06, bonds) if bonds > 1 else [0]:
            ax.plot([-0.4, 0.4], [y + dy] * 2, color=INK, lw=1.3)
        if bonds > 1:  # punta verso la radice corta
            ax.plot([-0.08, 0.1, -0.08], [y + 0.16, y, y - 0.16], color=INK, lw=1.3)
        for x, c in ((-0.4, C1), (0.4, C2)):
            ax.plot(x, y, "o", ms=11, mfc="white", mec=c, mew=2, zorder=3)
        ax.text(0, 1.33, name, ha="center", fontsize=16)
        ax.set(xlim=(-1.3, 1.3), ylim=(-1.7, 1.55))
    save(fig, "gr-radici-r")


def pesi():
    fig, ax = new(6.4, 2.2, blank=True)
    xs = [3, 1, -1, -3]
    ax.plot([-3.6, 3.6], [0, 0], color=SOFT, lw=1)
    for k, x in enumerate(xs):
        ax.plot(x, 0, "o", color=C1, ms=10)
        ax.text(x, -0.3, f"$v_{k}$", ha="center", va="top")
        ax.text(x, -0.78, f"${x:+d}$", ha="center", va="top", color=C1)
    for k in range(3):
        hi, lo = xs[k], xs[k + 1]
        arrow(ax, (hi - 0.15, 0.15), (lo + 0.15, 0.15), C2, connectionstyle="arc3,rad=0.45")
        arrow(ax, (lo + 0.15, -0.12), (hi - 0.15, -0.12), C3, connectionstyle="arc3,rad=0.25")
        ax.text((hi + lo) / 2, 0.75, "$F$", color=C2, ha="center")
        ax.text((hi + lo) / 2, -0.72, f"$E:\\,{(k + 1) * (3 - k)}$", color=C3, ha="center", va="top")
    ax.text(3.75, -0.78, "$H$", color=C1, va="top")
    ax.set(xlim=(-3.8, 4.1), ylim=(-1.2, 1.05))
    save(fig, "gr-sl2-r")


def molecola():
    fig, axs = plt.subplots(1, 3, figsize=(8.4, 3.0))
    pos = np.array([[np.cos(a), np.sin(a)] for a in np.pi / 2 + 2 * np.pi * np.arange(3) / 3])
    # respiro (radiale) e due combinazioni ortogonali del doppietto
    rad = pos.copy()
    e1 = np.array([[np.cos(a), np.sin(a)] for a in (-np.pi / 2, 5 * np.pi / 6, np.pi / 6)])
    e2 = np.array([[np.cos(a), np.sin(a)] for a in (0, -2 * np.pi / 3, -4 * np.pi / 3)])
    for ax, d, title in zip(axs, (rad, e1, e2), (r"$\omega^2=3k/m$", r"$\omega^2=3k/2m$", r"$\omega^2=3k/2m$")):
        ax.axis("off"); ax.set_aspect("equal")
        ax.plot(*np.vstack([pos, pos[:1]]).T, color=SOFT, lw=1.5)
        for p, v in zip(pos, d):
            ax.plot(*p, "o", color=C1, ms=13)
            arrow(ax, p, p + 0.5 * v, C3, 2.2)
        ax.text(0, -1.35, title, ha="center")
        ax.set(xlim=(-1.6, 1.6), ylim=(-1.5, 1.7))
    save(fig, "gr-ex-s3-r")


so3()
radici()
pesi()
molecola()
