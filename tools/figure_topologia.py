"""Figure di content/*/topologia.yaml. Uso: python tools/figure_topologia.py"""
from matplotlib.patches import Arc, Polygon, Wedge
from fig import *


def quadrati():
    """Toro, bottiglia di Klein e piano proiettivo come quadrati con i lati da incollare."""
    fig, axes = plt.subplots(1, 3, figsize=(7.6, 2.7))
    # per ogni lato: lettera, verso (+1 lungo x o y crescenti)
    casi = (("$T^2$", (("a", 1), ("a", 1), ("b", 1), ("b", 1))),
            ("$K$", (("a", 1), ("a", -1), ("b", 1), ("b", 1))),
            (r"$\mathbb{R}P^2$", (("a", 1), ("a", -1), ("b", 1), ("b", -1))))
    # lati: basso, alto, sinistra, destra
    lati = (((0, 0), (1, 0), (0, -0.17)), ((0, 1), (1, 1), (0, 0.17)), ((0, 0), (0, 1), (-0.15, 0)), ((1, 0), (1, 1), (0.15, 0)))
    for ax, (nome, segni) in zip(axes, casi):
        ax.axis("off"); ax.set_aspect("equal"); ax.set(xlim=(-0.35, 1.35), ylim=(-0.62, 1.35))
        ax.add_patch(Polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color=SOFT, alpha=0.25, lw=0))
        for (a, b, off), (lettera, verso) in zip(lati, segni):
            a, b = np.array(a, float), np.array(b, float)
            colore = C2 if lettera == "a" else C3
            ax.plot(*zip(a, b), color=colore, lw=2)
            m, d = (a + b) / 2, (b - a) * verso
            arrow(ax, m - 0.08 * d, m + 0.08 * d, colore, lw=2.2)
            ax.text(*(m + off), f"${lettera}$", ha="center", va="center", color=colore)
        ax.text(0.5, -0.5, nome, ha="center")
    fig.subplots_adjust(0, 0, 1, 1, 0.02, 0)
    save(fig, "to-quoziente-r")


def elica():
    """R sopra S^1: un cappio con due giri si solleva in un cammino che sale di due fogli."""
    fig, ax = new(4.4, 4.4, blank=True)
    t = np.linspace(-0.4, 2.6, 900)
    x, y = 1.3 * np.cos(2 * np.pi * t), 0.38 * np.sin(2 * np.pi * t) + 1.05 * t + 1.1
    ax.plot(x, y, color=SOFT, lw=1.6)
    m = (t >= 0) & (t <= 2)
    ax.plot(x[m], y[m], color=C1, lw=2.6)
    for k in (330, 630):
        arrow(ax, (x[k], y[k]), (x[k + 6], y[k + 6]), C1, lw=2.4)
    for n in (0, 1, 2):
        ax.plot(1.3, 1.1 + 1.05 * n, "o", color=C3 if n != 1 else SOFT, ms=7)
        ax.text(1.55, 1.1 + 1.05 * n, f"${n}$", va="center")
    u = np.linspace(0, 2 * np.pi, 300)
    ax.plot(1.3 * np.cos(u), 0.38 * np.sin(u) - 1.1, color=INK, lw=1.8)
    ax.plot(1.3, -1.1, "o", color=C3, ms=7)
    ax.text(1.55, -1.1, "$1$", va="center")
    arrow(ax, (-1.85, 1.0), (-1.85, -0.8))
    ax.text(-2.05, 0.1, "$p$", ha="right", va="center")
    ax.text(-1.85, 3.75, r"$\mathbb{R}$")
    ax.text(-1.75, -1.55, "$S^1$")
    ax.set(xlim=(-2.4, 1.9), ylim=(-1.7, 4.0))
    save(fig, "to-pi1-r")


def albero():
    """Rivestimento universale della figura a otto: l'albero a quattro rami."""
    fig, ax = new(4.2, 4.2, blank=True)

    def ramo(p, d, passo, livello):
        q = p + passo * d
        colore = C2 if d[0] != 0 else C3
        ax.plot(*zip(p, q), color=colore, lw=2.2 - 0.35 * (4 - livello))
        ax.plot(*q, "o", color=INK, ms=1 + livello)
        if livello > 1:
            for e in (d, np.array([-d[1], d[0]]), np.array([d[1], -d[0]])):
                ramo(q, e, passo * 0.47, livello - 1)

    o = np.zeros(2)
    for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        ramo(o, np.array(d, float), 1.0, 4)
    ax.plot(0, 0, "o", color=INK, ms=7)
    ax.text(0.5, 0.09, "$a$", color=C2, ha="center")
    ax.text(0.09, 0.5, "$b$", color=C3)
    save(fig, "to-ex-pi1-r")


def difetto_angolare():
    """Le tre facce di un cubo attorno a un vertice, aperte sul piano."""
    fig, ax = new(3.6, 3.6, blank=True)
    for x0, y0 in ((0, 0), (-1, 0), (-1, -1)):
        ax.add_patch(Polygon([(x0, y0), (x0 + 1, y0), (x0 + 1, y0 + 1), (x0, y0 + 1)], fc=SOFT + "55", ec=INK, lw=1.4))
    ax.add_patch(Wedge((0, 0), 0.34, -90, 0, color=C3, alpha=0.35, lw=0))
    ax.plot([0, 1], [0, 0], color=C3, lw=3)
    ax.plot([0, 0], [-1, 0], color=C3, lw=3)
    ax.add_patch(Arc((0, 0), 0.68, 0.68, theta1=-90, theta2=0, color=C3, lw=2))
    ax.plot(0, 0, "o", color=INK, ms=7)
    ax.text(0.47, -0.45, r"$\delta_v=\pi/2$", color=C3, ha="center")
    ax.set(xlim=(-1.1, 1.15), ylim=(-1.1, 1.1))
    save(fig, "to-ex-gauss-bonnet-r")


def skyrmione():
    """n nel piano (frecce) e componente z (colore): centro in giù, sfondo in su."""
    fig, ax = new(4.4, 4.4, blank=True)
    pts = [(0, 0)] + [(r * np.cos(a), r * np.sin(a)) for r, k in ((0.55, 8), (1.0, 12), (1.6, 18), (2.4, 24))
                      for a in np.linspace(0, 2 * np.pi, k, endpoint=False)]
    for x, y in pts:
        r, phi = np.hypot(x, y), np.arctan2(y, x)
        f = 2 * np.arctan2(1.0, r)
        nz, l = np.cos(f), 0.36 * np.sin(f)
        colore = plt.cm.RdBu((nz + 1) / 2 * 0.9 + 0.05)
        ax.add_patch(plt.Circle((x, y), 0.13, color=colore, alpha=0.9, lw=0))
        if l > 0.03:
            d = np.array([np.cos(phi), np.sin(phi)]) * l / 2
            arrow(ax, np.array([x, y]) - d, np.array([x, y]) + d, lw=1.5)
    ax.set(xlim=(-2.7, 2.7), ylim=(-2.7, 2.7))
    save(fig, "to-ex-skyrmione-r")


def difetti():
    """Direttori di un nematico piano attorno a difetti di carica +1/2, -1/2, +1 (angolo k*phi)."""
    fig, axes = plt.subplots(1, 3, figsize=(7.6, 2.8))
    for ax, k, nome, colore in zip(axes, (0.5, -0.5, 1.0), ("$k=+1/2$", "$k=-1/2$", "$k=+1$"), (C2, C3, C1)):
        ax.axis("off"); ax.set_aspect("equal"); ax.set(xlim=(-1.15, 1.15), ylim=(-1.4, 1.15))
        g = np.linspace(-1, 1, 8)
        for x in g:
            for y in g:
                t = k * np.arctan2(y, x)
                d = 0.11 * np.array([np.cos(t), np.sin(t)])
                ax.plot(*zip((x - d[0], y - d[1]), (x + d[0], y + d[1])), color=colore, lw=1.8, solid_capstyle="round")
        ax.plot(0, 0, "o", color=INK, ms=5)
        ax.text(0, -1.38, nome, ha="center")
    fig.subplots_adjust(0, 0, 1, 1, 0.05, 0)
    save(fig, "to-ex-difetti-r")


for f in (quadrati, elica, albero, difetto_angolare, skyrmione, difetti):
    f()
