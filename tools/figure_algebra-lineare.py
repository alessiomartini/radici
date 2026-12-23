"""Figure di content/*/algebra-lineare.yaml. Uso: python tools/figure_algebra-lineare.py"""
from fig import *

T = np.linspace(0, 2 * np.pi, 400)
CIRCLE = np.array([np.cos(T), np.sin(T)])


def axes(ax, lx, ly, names=("$x$", "$y$")):
    arrow(ax, (-lx, 0), (lx, 0), SOFT, lw=1); arrow(ax, (0, -ly), (0, ly), SOFT, lw=1)
    ax.text(lx, -0.04 * ly, names[0], ha="right", va="top"); ax.text(0.04 * lx, ly, names[1], va="top")


def ellisse():
    fig, ax = new(4, 4.6, blank=True)
    axes(ax, 2.4, 2.8)
    short, long_ = np.array([2, -1]) / 5**0.5, np.array([1, 2]) / 5**0.5 * 6**0.5
    e = np.outer(short, np.cos(T)) + np.outer(long_, np.sin(T))
    ax.plot(*e, color=C1)
    arrow(ax, (0, 0), short, C3); arrow(ax, (0, 0), long_, C2)
    ax.text(*(short + [0.12, -0.14]), "$1$", color=C3, va="top")
    ax.text(*(long_ / 2 + [-0.12, 0.05]), r"$\sqrt{6}$", color=C2, ha="right")
    ax.set(xlim=(-2.5, 2.6), ylim=(-2.9, 2.9))
    save(fig, "al-ex-ellisse-r")


def svd():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.8), gridspec_kw=dict(width_ratios=[1, 2.2]))
    A = np.array([[3, 0], [4, 5.]])
    v = [np.array([1, 1]) / 2**0.5, np.array([1, -1]) / 2**0.5]
    for ax, l in ((a, 1.6), (b, 7)):
        ax.axis("off"); ax.set_aspect("equal"); ax.set(xlim=(-l * .75, l * .75), ylim=(-l, l))
        axes(ax, l * .72, l * .95, ("", ""))
    a.plot(*CIRCLE, color=C1); b.plot(*(A @ CIRCLE), color=C1)
    for i, c in enumerate((C2, C3)):
        arrow(a, (0, 0), v[i], c); arrow(b, (0, 0), A @ v[i], c)
        a.text(*(v[i] * 1.3), f"$v_{i + 1}$", color=c, ha="center", va="center")
    b.text(0.9, 2.2, r"$\sigma_1u_1$", color=C2, ha="left"); b.text(2.3, -1.2, r"$\sigma_2u_2$", color=C3, va="top")
    fig.text(0.375, 0.55, r"$\overset{A}{\longrightarrow}$", fontsize=18, ha="center")
    save(fig, "al-svd-r")


def proiezione():
    fig, ax = new(5.2, 3, blank=True)
    d = np.array([1, 0.3]) / np.hypot(1, 0.3); n = np.array([-d[1], d[0]])
    p = 3.2 * d; b = p + 1.7 * n; q = 1.4 * d
    ax.plot(*np.array([-0.6 * d, 4.8 * d]).T, color=C1, lw=2.4)
    arrow(ax, (0, 0), b, C2); arrow(ax, (0, 0), p, INK); arrow(ax, p, b, C3)
    ax.plot(*np.array([q, b]).T, ":", color=INK, lw=1.2); ax.plot(*q, "o", color=INK, ms=4)
    s = 0.22
    ax.plot(*np.array([p - s * d, p - s * d + s * n, p + s * n]).T, color=C3, lw=1)
    ax.text(*(b + [0, 0.12]), "$b$", color=C2, ha="center")
    ax.text(*(p - 0.3 * n), "$Ax$", ha="center", va="top")
    ax.text(*(p + 0.85 * n + 0.15 * d), "$b-Ax$", color=C3)
    ax.text(*(q - 0.25 * n), "$Ay$", ha="center", va="top")
    ax.text(*(4.8 * d), r"$\mathrm{Im}\,A$", color=C1, va="bottom", ha="right")
    ax.set(xlim=(-0.8, 5), ylim=(-0.6, 3))
    save(fig, "al-minimi-quadrati-r")


def pca():
    fig, ax = new(4.4, 4.4, blank=True)
    axes(ax, 6, 6, ("$x_1$", "$x_2$"))
    v1, v2 = np.array([1, 1]) / 2**0.5, np.array([1, -1]) / 2**0.5
    pts = np.random.default_rng(1).multivariate_normal([0, 0], [[5, 3], [3, 5]], 150)
    ax.plot(*pts.T, ".", color=SOFT, ms=4)
    ax.plot(*(np.outer(v1 * 8**0.5, np.cos(T)) + np.outer(v2 * 2**0.5, np.sin(T))), color=C1)
    arrow(ax, (0, 0), v1 * 8**0.5, C2); arrow(ax, (0, 0), v2 * 2**0.5, C3)
    ax.plot(3, 1, "o", color=INK); ax.plot(2, 2, "o", color=C2); ax.plot([3, 2], [1, 2], ":", color=INK)
    ax.text(3.15, 0.8, "$(3,1)$", va="top"); ax.text(1.8, 2.9, "$(2,2)$", color=C2, ha="right")
    ax.set(xlim=(-6, 6.2), ylim=(-6, 6.2))
    save(fig, "al-ex-pca-r")


def spirale():
    fig, ax = new(4.4, 4.2, blank=True)
    axes(ax, 1.5, 1.4, ("$x$", r"$\dot{x}$"))
    g = 0.15; w = (1 - g * g)**0.5
    t = np.linspace(0, 22, 1200)
    c, s = np.cos(w * t), np.sin(w * t) / w
    x = np.exp(-g * t) * (c + g * s); y = -np.exp(-g * t) * s  # e^{tA} (1, 0)
    ax.plot(*CIRCLE, "--", color=SOFT, lw=1.2)
    ax.plot(x, y, color=C1)
    for i in (60, 250, 500):
        arrow(ax, (x[i], y[i]), (x[i + 8], y[i + 8]), C1, lw=1.2)
    ax.plot(1, 0, "o", color=C2); ax.text(1.06, 0.07, "$x_0$", color=C2)
    ax.set(xlim=(-1.5, 1.55), ylim=(-1.4, 1.45))
    save(fig, "al-ex-smorzato-r")


ellisse(); svd(); proiezione(); pca(); spirale()
