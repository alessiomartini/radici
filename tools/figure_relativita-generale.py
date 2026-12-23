"""Figure di content/*/relativita-generale.yaml. Uso: python tools/figure_relativita-generale.py"""
from matplotlib.patches import Circle
from fig import *


def maree():
    """Accelerazione di marea di una massa sferica su un anello: allunga lungo il raggio, schiaccia di traverso."""
    fig, ax = new(6, 3.2, blank=True)
    ax.add_patch(Circle((-3.4, 0), 0.55, color=C1, alpha=0.35, lw=0)); ax.text(-3.4, 0, "$M$", ha="center", va="center")
    for t in np.linspace(0, 2 * np.pi, 12, endpoint=False):
        x, y = np.cos(t), np.sin(t)
        ax.plot(x, y, "o", color=INK, ms=4.5)
        dx, dy = 0.55 * x, -0.275 * y  # (2, -1) GM/r^3
        arrow(ax, (x, y), (x + dx, y + dy), C3, lw=1.5)
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(t), np.sin(t), color=SOFT, lw=1, ls="--")
    arrow(ax, (-2.75, 0), (-1.9, 0), INK, lw=1.2); ax.text(-2.35, 0.14, r"$r$", ha="center")
    ax.set(xlim=(-4.1, 2.1), ylim=(-1.4, 1.4))
    save(fig, "rg-equivalenza-r")


def potenziale():
    """V/c^2 = (1 - 1/x)(1 + l^2/x^2), x = r/r_s, l in unità r_s c."""
    fig, ax = new(5.8, 3.4)
    x = np.linspace(1, 16, 600)
    for l, c in ((np.sqrt(3), C3), (2.0, C1), (2.3, C2)):
        V = lambda x: (1 - 1 / x) * (1 + l**2 / x**2)
        ax.plot(x, V(x), color=c, label={2.0: r"$\ell/r_sc=2$", 2.3: r"$2.3$"}.get(l, r"$\sqrt{3}$"))
        if l**2 > 3.01:
            for s, m in ((-1, "o"), (1, "s")):
                r = l * (l + s * np.sqrt(l**2 - 3))
                ax.plot(r, V(r), m, color=c, ms=6)
        else:
            ax.plot(3, V(3), "*", color=c, ms=11)
    assert np.isclose((1 - 1 / 3) * (1 + 3 / 9), 8 / 9)
    ax.axvline(3, color=SOFT, lw=1, ls="--")
    ax.legend(frameon=False, loc="upper right", ncol=3, fontsize=11)
    ax.set(xlim=(1, 16), ylim=(0.75, 1.24), xlabel=r"$r/r_s$", ylabel=r"$V/c^2$", xticks=[1, 3, 6, 9, 12, 15])
    save(fig, "rg-ex-isco-r")


def coni():
    """Eddington-Finkelstein entrante, t* = v - r (c = 1, r_s = 1): entrante dt*/dr = -1, uscente dt*/dr = (r+1)/(r-1)."""
    fig, ax = new(5.6, 3.8)
    r = np.linspace(0.02, 3.2, 400)
    for k in np.arange(-3, 6, 1.0):
        ax.plot(r, k - r, color=SOFT, lw=0.8)
    for k in np.arange(-4, 6, 1.5):
        for rr in (np.linspace(0.02, 0.985, 300), np.linspace(1.015, 3.2, 300)):
            ax.plot(rr, rr + 2 * np.log(np.abs(rr - 1)) + k, color=C2, lw=0.8, alpha=0.55)
    ax.axvline(1, color=C1, lw=2, ls="--")
    ax.plot([0, 0], [-1, 4], color=C3, lw=3)
    for x in (0.55, 1.0, 1.6, 2.6):
        y, L = 1.4, 0.34
        # direzioni future (dr, dt*): entrante (-1, 1); uscente (r - 1, r + 1), che per r < r_s ha r decrescente
        ends = [np.array([-1.0, 1.0]), np.array([x - 1, x + 1])]
        pts = [np.array([x, y]) + L * e / np.linalg.norm(e) for e in ends]
        ax.fill(*zip((x, y), *pts), color=C3, alpha=0.3, lw=0)
        for p in pts:
            arrow(ax, (x, y), tuple(p), C3, lw=1.7)
        ax.plot(x, y, "o", color=INK, ms=4)
    ax.text(1.04, 3.75, r"$r=r_s$", color=C1)
    ax.set(xlim=(0, 3.2), ylim=(-1, 4), xlabel=r"$r/r_s$", ylabel=r"$ct^*/r_s$", xticks=[0, 1, 2, 3])
    save(fig, "rg-orizzonte-r")


def penrose():
    fig, ax = new(7, 3.6, blank=True)
    P = np.pi / 2
    # Minkowski: triangolo r = 0, scri+, scri-
    ax.plot([0, 0], [-P, P], color=INK, lw=1.6)
    ax.plot([0, P, 0], [P, 0, -P], color=C2, lw=2)
    for p, lab, off, ha in (((0, P), "$i^+$", (0, 0.1), "center"), ((0, -P), "$i^-$", (0, -0.28), "center"), ((P, 0), "$i^0$", (0.1, -0.05), "left")):
        ax.plot(*p, "o", color=INK, ms=4); ax.text(p[0] + off[0], p[1] + off[1], lab, ha=ha)
    ax.text(0.95, 0.95, r"$\mathscr{I}^+$" if False else r"$\mathcal{I}^+$", color=C2)
    ax.text(0.95, -1.1, r"$\mathcal{I}^-$", color=C2)
    ax.text(-0.12, 0, "$r=0$", rotation=90, ha="right", va="center")
    # Schwarzschild esteso
    x0 = 4.6
    w = h = P / 2
    TL, TR, BL, BR = (x0 - w, h), (x0 + w, h), (x0 - w, -h), (x0 + w, -h)
    R, L = (x0 + 2 * w, 0), (x0 - 2 * w, 0)
    for a_, b_ in ((TL, L), (L, BL), (TR, R), (R, BR)):
        ax.plot(*zip(a_, b_), color=C2, lw=2)
    for a_, b_ in ((TL, BR), (TR, BL)):
        ax.plot(*zip(a_, b_), color=C1, lw=1.6, ls="--")
    xs = np.linspace(x0 - w, x0 + w, 33)
    zig = 0.05 * (-1) ** np.arange(33); zig[0] = zig[-1] = 0
    for s in (1, -1):
        ax.plot(xs, s * h + zig, color=C3, lw=1.6)
        ax.text(x0, s * (h + 0.22), "$r=0$", color=C3, ha="center", va="center")
    for p, lab, off in ((R, "$i^0$", (0.22, 0)), (L, "$i^0$", (-0.22, 0)), (TR, "$i^+$", (0.18, 0.14)), (TL, "$i^+$", (-0.18, 0.14)), (BR, "$i^-$", (0.18, -0.14)), (BL, "$i^-$", (-0.18, -0.14))):
        ax.plot(*p, "o", color=INK, ms=4); ax.text(p[0] + off[0], p[1] + off[1], lab, ha="center", va="center")
    for s, t in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        ax.text(x0 + s * (1.5 * w + 0.2), t * (w / 2 + 0.2), r"$\mathcal{I}^+$" if t > 0 else r"$\mathcal{I}^-$", color=C2, ha="center", va="center")
    ax.text(x0 + 0.95 * w, 0, "I", ha="center", va="center"); ax.text(x0, 0.55 * h, "II", ha="center", va="center")
    ax.text(x0 - 0.95 * w, 0, "III", ha="center", va="center"); ax.text(x0, -0.55 * h, "IV", ha="center", va="center")
    ax.set(xlim=(-0.55, x0 + 2 * w + 0.45), ylim=(-P - 0.45, P + 0.4))
    save(fig, "rg-penrose-r")


def onde():
    fig, ax = new(7, 3.4, blank=True)
    t = np.linspace(0, 2 * np.pi, 16, endpoint=False); tt = np.linspace(0, 2 * np.pi, 200)
    A = 0.35
    for row, (name, y0, c) in enumerate(((r"$+$", 1.5, C1), (r"$\times$", -1.5, C2))):
        ax.text(-1.9, y0, name, color=c, fontsize=18, ha="center", va="center")
        for k, s in enumerate((0, 1, 0, -1)):
            x0 = 3.0 * k
            def M(a):
                x, y = np.cos(a), np.sin(a)
                h = A * s
                if row == 0:
                    return x0 + x * (1 + h / 2), y0 + y * (1 - h / 2)
                return x0 + x + h / 2 * y, y0 + y + h / 2 * x
            ax.plot(x0 + np.cos(tt), y0 + np.sin(tt), color=SOFT, lw=0.9, ls="--")
            ax.plot(*M(tt), color=c, lw=1.2)
            ax.plot(*M(t), "o", color=INK, ms=3.5, ls="none")
    for k, lab in enumerate((r"$\omega t=0$", r"$\pi/2$", r"$\pi$", r"$3\pi/2$")):
        ax.text(3.0 * k, -3.2, lab, ha="center")
    ax.set(xlim=(-2.3, 10.4), ylim=(-3.4, 2.8))
    save(fig, "rg-onde-r")


def universo():
    """a(t) piatto: Omega_m = 0.31 con Lambda, e sola materia; tempo in unità 1/H0, oggi in tau = 0."""
    fig, ax = new(5.8, 3.4)
    Om, OL = 0.31, 0.69
    a_l = lambda t: (Om / OL) ** (1 / 3) * np.sinh(1.5 * np.sqrt(OL) * t) ** (2 / 3)
    t0 = 2 / (3 * np.sqrt(OL)) * np.arcsinh(np.sqrt(OL / Om))
    assert np.isclose(a_l(t0), 1) and abs(t0 - 0.955) < 2e-3
    t = np.linspace(1e-4, 1.6, 500); ax.plot(t - t0, a_l(t), color=C1, label=r"$\Omega_\Lambda=0.69$")
    t = np.linspace(1e-4, 1.3, 500); ax.plot(t - 2 / 3, (1.5 * t) ** (2 / 3), color=C2, label=r"$\Omega_m=1$")
    aa = (Om / (2 * OL)) ** (1 / 3); ta = 2 / (3 * np.sqrt(OL)) * np.arcsinh(np.sqrt(OL / Om) * aa**1.5)
    ax.plot(ta - t0, aa, "o", color=C3)
    ax.plot(0, 1, "o", color=INK)
    ax.axvline(0, color=SOFT, lw=1, ls="--"); ax.axhline(1, color=SOFT, lw=1, ls="--")
    ax.legend(frameon=False, loc="upper left")
    ax.set(xlim=(-1.02, 0.65), ylim=(0, 1.9), xlabel=r"$H_0(t-t_0)$", ylabel=r"$a$")
    save(fig, "rg-ex-universo-r")


if __name__ == "__main__":
    maree(); potenziale(); coni(); penrose(); onde(); universo()
