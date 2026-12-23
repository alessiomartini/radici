"""Figure di content/*/elettromagnetismo.yaml. Uso: python tools/figure_elettromagnetismo.py"""
from fig import *


def gemelli():
    fig, ax = new(4, 5, blank=True)
    arrow(ax, (-0.3, 0), (6, 0), SOFT, lw=1); arrow(ax, (0, -0.3), (0, 11.2), SOFT, lw=1)
    ax.text(6, -0.2, "$x$", ha="right", va="top"); ax.text(0.15, 11.2, "$ct$", va="top")
    ax.plot([0, 0], [0, 10], color=C2, lw=2.4); ax.plot([0, 4, 0], [0, 5, 10], color=C1, lw=2.4)
    for t in (1.8, 8.2):
        ax.plot([0, 4], [t, 5], "--", color=C3, lw=1.3); ax.plot(0, t, "o", color=C3, ms=5)
        ax.text(-0.15, t, f"${t}$", ha="right", va="center", color=C3)
    for t in (0, 10):
        ax.plot(0, t, "o", color=INK, ms=5)
    ax.text(-0.15, 10, "$10$", ha="right", va="center")
    ax.text(4.2, 5, r"$(4,\,5)$", va="center")
    ax.text(2.45, 2.3, r"$\tau=3$", color=C1, va="center"); ax.text(2.45, 7.7, r"$\tau=3$", color=C1, va="center")
    ax.set(xlim=(-1, 6.2), ylim=(-0.6, 11.4))
    save(fig, "em-minkowski-r")


def carica_moto():
    fig, axes_ = plt.subplots(1, 2, figsize=(6.4, 3.2))
    for ax, b in zip(axes_, (0, 0.9)):
        ax.axis("off"); ax.set_aspect("equal"); ax.set(xlim=(-1.3, 1.3), ylim=(-1.35, 1.25))
        for th0 in (np.arange(16) + 0.5) * 2 * np.pi / 16:
            th = np.arctan2(np.sin(th0) / np.sqrt(1 - b * b), np.cos(th0))  # flux-preserving directions
            arrow(ax, (0, 0), (1.15 * np.cos(th), 1.15 * np.sin(th)), C1, lw=1.2)
        ax.plot(0, 0, "o", color=C3, ms=9)
        ax.text(0, -1.3, rf"$\beta={b}$", ha="center", va="top")
    arrow(axes_[1], (0.1, 0), (0.75, 0), C2, lw=2.4); axes_[1].text(0.8, 0, r"$v$", color=C2, va="center")
    save(fig, "em-ex-carica-moto-r")


def immagini():
    fig, ax = new(4.8, 3.6, blank=True)
    pos, neg = np.array([1.0, 0]), np.array([-1.0, 0])

    def E(p):
        a, b = p - pos, p - neg
        return a / np.linalg.norm(a)**3 - b / np.linalg.norm(b)**3

    for th in (np.arange(12) + 0.5) * 2 * np.pi / 12:
        p = pos + 0.07 * np.array([np.cos(th), np.sin(th)])
        line = [p]
        for _ in range(3000):
            e = E(p); mid = p + 0.005 * e / np.linalg.norm(e); e = E(mid); p = p + 0.01 * e / np.linalg.norm(e)
            line.append(p)
            if np.linalg.norm(p - neg) < 0.06 or abs(p[0]) > 3 or abs(p[1]) > 2.4:
                break
        x, y = np.array(line).T  # x: distance from the plane
        ax.plot(np.where(x >= 0, x, np.nan), y, color=C1, lw=1.4)
        ax.plot(np.where(x <= 0, x, np.nan), y, "--", color=SOFT, lw=1.1)
        k = min(60, len(x) - 3)
        if x[k] > 0:
            arrow(ax, (x[k], y[k]), (x[k + 2], y[k + 2]), C1, lw=1)
    ax.plot([0, 0], [-2.2, 2.2], color=INK, lw=3)
    ax.plot(*pos, "o", color=C3, ms=9); ax.plot(*neg, "o", color="none", mec=C2, mew=1.8, ms=9)
    ax.text(1.9, 0, "$q$", color=C3, va="center", ha="center"); ax.text(-1.45, 0, "$-q$", color=C2, va="center", ha="center")
    ax.set(xlim=(-2.2, 2.8), ylim=(-2.2, 2.2))
    save(fig, "em-immagini-r")


def multipoli():
    fig, axes_ = plt.subplots(1, 3, figsize=(7.8, 2.8))
    X, Z = np.meshgrid(np.linspace(-1, 1, 320), np.linspace(-1, 1, 320))
    R = np.hypot(X, Z); R[R < 0.12] = np.nan; c = Z / R
    fields = (1 / R, c / R**2, (3 * c**2 - 1) / 2 / R**3)
    levels = ([1.2, 1.6, 2.4, 4], [1, 2.5, 7], [1.5, 5, 18])
    for ax, f, lv, name in zip(axes_, fields, levels, (r"$q/r$", r"$\cos\theta/r^2$", r"$P_2(\cos\theta)/r^3$")):
        ax.axis("off"); ax.set_aspect("equal")
        ax.contour(X, Z, f, levels=lv, colors=C3, linewidths=1.4)
        ax.contour(X, Z, f, levels=[-v for v in lv[::-1]], colors=C2, linewidths=1.4, linestyles="solid")
        ax.plot(0, 0, "o", color=INK, ms=4); ax.set_title(name, fontsize=13)
    save(fig, "em-multipoli-r")


def dispersione():
    fig, ax = new(5.4, 3.4)
    k = np.linspace(0, 20, 300)  # f in GHz, k in units of 2 pi GHz / c
    for f, c, name in ((6.56, C1, r"$\mathrm{TE}_{10}$"), (13.11, C2, r"$\mathrm{TE}_{20}$"), (14.75, C3, r"$\mathrm{TE}_{01}$")):
        ax.plot(k, np.hypot(k, f), color=c)
        ax.text(20.3, np.hypot(20, f) + {13.11: -0.6, 14.75: 0.7}.get(f, 0.4), name, color=c, va="center")
    ax.plot([0, 20], [0, 20], "--", color=INK, lw=1.2); ax.text(20.3, 19.3, r"$\omega=ck$", va="center")
    ax.axhspan(0, 6.56, color=SOFT, alpha=0.3, lw=0)
    ax.set_yticks([6.56, 13.11, 14.75], [r"$6.6$", r"$13.1$", r"$14.8$"]); ax.set_xticks([])
    ax.set(xlim=(0, 20), ylim=(0, 26), xlabel=r"$ck/2\pi$ (GHz)", ylabel=r"$\omega/2\pi$ (GHz)")
    save(fig, "em-onde-r")


gemelli(); carica_moto(); immagini(); multipoli(); dispersione()
