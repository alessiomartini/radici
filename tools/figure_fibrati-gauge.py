"""Figure di content/*/fibrati-gauge.yaml. Uso: python tools/figure_fibrati-gauge.py"""
from matplotlib.patches import Ellipse, Polygon
from fig import *


def fibrato():
    """Cilindro e nastro di Möbius, con le fibre."""
    fig = plt.figure(figsize=(7.4, 3.2))
    u = np.linspace(0, 2 * np.pi, 200)
    for k, half in enumerate((0, 1)):
        ax = fig.add_subplot(1, 2, k + 1, projection="3d", computed_zorder=False)
        ax.set_axis_off(); ax.view_init(elev=32, azim=-62)

        def pt(t, w):
            a = half * t / 2
            r = 1 + w * np.sin(a)
            return r * np.cos(t), r * np.sin(t), w * np.cos(a)

        T, W = np.meshgrid(u, np.linspace(-0.4, 0.4, 2))
        ax.plot_surface(*pt(T, W), color=SOFT, alpha=0.3, lw=0, shade=False)
        for t in np.linspace(0, 2 * np.pi, 22, endpoint=False):
            ax.plot(*pt(t, np.array([-0.4, 0.4])), color=C2, lw=1)
        ax.plot(*pt(u, 0 * u), color=INK, lw=1.4)
        x, y, z = pt(0.0, np.linspace(-0.4, 0.4, 2))
        ax.plot(x, y, z, color=C3, lw=3)
        ax.set(xlim=(-1, 1), ylim=(-1, 1), zlim=(-0.75, 0.75)); ax.set_box_aspect((1, 1, 0.75), zoom=1.15)
        ax.text2D(0.5, 0.06, (r"$S^1\times[-1,1]$", r"$t_{ij}=-1$")[k], transform=ax.transAxes, ha="center")
    fig.subplots_adjust(0, 0, 1, 1, 0, 0)
    save(fig, "fg-fibrato-r")


def connessione():
    """Sollevamento orizzontale di un cammino chiuso: lo scarto nella fibra è l'olonomia."""
    fig, ax = new(5.2, 4.2, blank=True)
    ax.add_patch(Polygon([(-2.9, -0.8), (2.0, -0.8), (3.0, 0.8), (-1.9, 0.8)], color=SOFT, alpha=0.3, lw=0))
    ax.text(2.35, -0.75, "$M$")
    t = np.linspace(0, 2 * np.pi, 300)
    bx, by = 1.7 * np.cos(t - np.pi / 2), 0.5 * np.sin(t - np.pi / 2)
    ax.plot(bx, by, color=INK, lw=1.6)
    arrow(ax, (bx[70], by[70]), (bx[76], by[76]))
    lift = by + 2.2 + 1.2 * t / (2 * np.pi)
    ax.plot(bx, lift, color=C1, lw=2.4)
    arrow(ax, (bx[70], lift[70]), (bx[76], lift[76]), C1, lw=2.4)
    x0, y0 = bx[0], by[0]
    ax.plot([x0, x0], [y0, 4.5], color=C2, lw=1.4)
    for k in (100, 200):
        ax.plot([bx[k], bx[k]], [by[k], lift[k] + 0.55], color=SOFT, lw=1, ls="--")
    ax.plot(x0, y0, "o", color=INK, ms=6)
    ax.plot([x0, x0], [lift[0], lift[-1]], color=C3, lw=4)
    ax.plot([x0, x0], [lift[0], lift[-1]], "o", color=C3, ms=6, ls="none")
    ax.text(x0 + 0.15, lift[0] - 0.28, "$p$"); ax.text(x0 + 0.15, lift[-1] - 0.38, r"$p\cdot g$", color=C3)
    ax.text(x0 + 0.15, 4.3, r"$\pi^{-1}(x)$", color=C2)
    ax.text(x0, y0 - 0.38, "$x$", ha="center"); ax.text(1.75, -0.35, r"$\gamma$")
    # decomposizione dello spazio tangente in un punto del sollevamento
    k = 232
    p = np.array([bx[k], lift[k]])
    d = np.array([bx[k + 3] - bx[k - 3], lift[k + 3] - lift[k - 3]]); d /= np.linalg.norm(d)
    arrow(ax, p, p + 0.75 * d, C4, lw=2.4); arrow(ax, p, p + [0, 0.75], C2, lw=2.4)
    ax.plot(*p, "o", color=INK, ms=4)
    ax.text(*(p + 0.75 * d + [0.02, -0.3]), "$H$", color=C4); ax.text(*(p + [-0.3, 0.6]), "$V$", color=C2)
    ax.set(xlim=(-3.0, 3.1), ylim=(-1.0, 4.7))
    save(fig, "fg-connessione-r")


def placchetta():
    fig, ax = new(4.8, 4.0, blank=True)
    c = [np.array(v, float) for v in ((-1.5, -1.5), (1.5, -1.5), (1.5, 1.5), (-1.5, 1.5))]
    for v in c:  # accenni degli altri legami del reticolo
        for d in (np.array([np.sign(v[0]) * 0.5, 0]), np.array([0, np.sign(v[1]) * 0.5])):
            ax.plot(*zip(v, v + d), color=SOFT, lw=1.2)
    labels = (r"$U_x(n)$", r"$U_y(n+a\hat{x})$", r"$U_x(n+a\hat{y})^{-1}$", r"$U_y(n)^{-1}$")
    pos = ((0, -1.7), (1.7, 0), (0, 1.7), (-1.7, 0))
    al = (("center", "top"), ("left", "center"), ("center", "bottom"), ("right", "center"))
    for k in range(4):
        a, b = c[k], c[(k + 1) % 4]
        ax.plot(*zip(a, b), color=C1, lw=2.6)
        arrow(ax, a + 0.44 * (b - a), a + 0.58 * (b - a), C1, lw=2.6)
        ax.text(*pos[k], labels[k], color=C1, ha=al[k][0], va=al[k][1])
    for v in c:
        ax.plot(*v, "o", color=INK, ms=7)
    ax.text(-1.65, -1.65, "$n$", ha="right", va="top")
    ax.text(0, 0, r"$U_P$", ha="center", va="center")
    ax.set(xlim=(-3.2, 3.6), ylim=(-2.2, 2.2))
    save(fig, "fg-ex-placchetta")


def monopolo():
    fig, ax = new(4.2, 4.2, blank=True)
    t = np.linspace(0, 2 * np.pi, 300)
    ax.fill_between(np.cos(t[t <= np.pi]), 0.28 * np.sin(t[t <= np.pi]) * -1, np.sin(t[t <= np.pi]), color=C1, alpha=0.18, lw=0)
    ax.fill_between(np.cos(t[t <= np.pi]), -np.sin(t[t <= np.pi]), -0.28 * np.sin(t[t <= np.pi]), color=C2, alpha=0.18, lw=0)
    ax.plot(np.cos(t), np.sin(t), color=INK, lw=1.4)
    front, back = t[t >= np.pi], t[t <= np.pi]
    ax.plot(np.cos(front), 0.28 * np.sin(front), color=C3, lw=2.6)
    ax.plot(np.cos(back), 0.28 * np.sin(back), color=C3, lw=1.4, ls="--")
    arrow(ax, (np.cos(4.6), 0.28 * np.sin(4.6)), (np.cos(4.85), 0.28 * np.sin(4.85)), C3, lw=2.6)
    for a in np.linspace(0, 2 * np.pi, 8, endpoint=False) + np.pi / 8:
        d = np.array([np.cos(a), np.sin(a)])
        arrow(ax, 1.08 * d, 1.42 * d, SOFT, lw=1.6)
    ax.plot(0, 0, "o", color=INK, ms=8)
    ax.text(0, 0.6, "$A_N$", color=C1, ha="center"); ax.text(0, -0.72, "$A_S$", color=C2, ha="center")
    ax.text(1.12, 0, r"$e^{in\varphi}$", color=C3, va="center")
    ax.set(xlim=(-1.6, 1.8), ylim=(-1.55, 1.55))
    save(fig, "fg-ex-monopolo-r")


fibrato(); connessione(); placchetta(); monopolo()
