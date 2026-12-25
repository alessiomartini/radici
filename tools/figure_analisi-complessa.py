"""Figure di content/*/analisi-complessa.yaml. Uso: python tools/figure_analisi-complessa.py"""
from fig import *


def path(ax, z, color, at=(0.25,), lw=2):
    """Curva nel piano complesso con punte di freccia nel verso di percorrenza, alle frazioni `at`."""
    ax.plot(z.real, z.imag, color=color, lw=lw)
    for f in at:
        k = int(f * (len(z) - 1))
        a, b = z[k], z[k + 4]
        arrow(ax, (a.real, a.imag), (b.real, b.imag), color, lw=lw)


def axes(ax, x0, x1, y0, y1, xl=r"$\mathrm{Re}\,z$", yl=r"$\mathrm{Im}\,z$"):
    arrow(ax, (x0, 0), (x1, 0), lw=0.9); arrow(ax, (0, y0), (0, y1), lw=0.9)
    ax.text(x1, -0.12, xl, ha="right", va="top", fontsize=11); ax.text(0.1, y1, yl, va="top", fontsize=11)


def deformazione():
    fig, ax = new(4.6, 4, blank=True)
    axes(ax, -2.4, 2.8, -2.1, 2.3)
    t = np.linspace(0, 2 * np.pi, 600)
    g0 = np.exp(1j * t)
    g1 = (1.75 + 0.3 * np.cos(3 * t) + 0.15 * np.sin(2 * t)) * np.exp(1j * t)
    assert np.all(np.abs(g1) > 1)
    ax.fill(np.r_[g1.real, g0.real[::-1]], np.r_[g1.imag, g0.imag[::-1]], color=SOFT, alpha=0.4, lw=0)
    path(ax, g1, C2, at=(0.1, 0.45, 0.8)); path(ax, g0, C1, at=(0.15, 0.65))
    ax.plot(0, 0, "x", color=C3, ms=10, mew=2.5)
    ax.text(-0.62, 0.28, r"$\gamma_0$", color=C1); ax.text(1.45, 1.35, r"$\gamma_1$", color=C2)
    ax.text(-1.45, -0.5, "$D$")
    ax.set(xlim=(-2.6, 3.0), ylim=(-2.3, 2.5))
    save(fig, "ca-deformazione-r")


def ieps():
    fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.2))
    R = 2.0
    for ax, sign, lab in zip(axs, (-1, 1), ("$t>0$", "$t<0$")):
        ax.axis("off"); ax.set_aspect("equal")
        axes(ax, -2.5, 2.8, -2.3, 2.3, r"$\mathrm{Re}\,k_0$", r"$\mathrm{Im}\,k_0$")
        t = np.linspace(0, np.pi, 400)
        arc = R * np.cos(t) + sign * 1j * R * np.sin(t)  # da +R a -R nel semipiano sign
        line = np.linspace(-R, R, 400) + 0j
        path(ax, line, C2, at=(0.25, 0.75)); path(ax, arc, C2, at=(0.3, 0.7))
        for x, y, name, inside in ((1.0, -0.4, r"$+\omega-i\epsilon'$", sign < 0), (-1.0, 0.4, r"$-\omega+i\epsilon'$", sign > 0)):
            ax.plot(x, y, "x", color=C3 if inside else INK, ms=9, mew=2.4)
            ax.text(x, y + (0.25 if y > 0 else -0.25), name, ha="center", va="bottom" if y > 0 else "top", fontsize=11)
        ax.text(-2.4, 2.0, lab, fontsize=14, va="center")
        ax.set(xlim=(-2.6, 3.0), ylim=(-2.4, 2.4))
    save(fig, "ca-ieps-r")


def cilindro():
    from matplotlib.patches import Circle
    fig, ax = new(5.4, 3.4, blank=True)
    x, y = np.meshgrid(np.linspace(-3, 3, 600), np.linspace(-2, 2, 400))
    r2 = x**2 + y**2
    psi = np.ma.masked_where(r2 < 1, y * (1 - 1 / np.where(r2 == 0, 1, r2)))
    lv = [-1.5, -1.1, -0.75, -0.45, -0.2, 0.2, 0.45, 0.75, 1.1, 1.5]
    ax.contour(x, y, psi, levels=lv, colors=C2, linewidths=1.4, linestyles="solid")
    ax.plot([-3, -1], [0, 0], color=C2, lw=1.4); ax.plot([1, 3], [0, 0], color=C2, lw=1.4)
    for px in (-2.4, 2.2):
        for py in (-1.25, 0, 1.25):
            arrow(ax, (px, py), (px + 0.3, py), C2, lw=1.4)
    ax.add_patch(Circle((0, 0), 1, fill=False, ec=INK, lw=2))
    ax.plot([-1, 1], [0, 0], "o", color=C3, ms=7)
    for s in (1, -1):
        arrow(ax, (-0.45, s), (0.55, s), C1, lw=2.6)
    ax.text(0, 0.72, "$2U$", color=C1, ha="center"); ax.text(0, -0.82, "$2U$", color=C1, ha="center")
    ax.text(-0.82, 0, "$0$", color=C3, va="center"); ax.text(0.82, 0, "$0$", color=C3, va="center", ha="right")
    ax.set(xlim=(-3, 3), ylim=(-2, 2))
    save(fig, "ca-ex-cilindro-r")


deformazione(); ieps(); cilindro()


def conforme():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.2))
    f = lambda z: (z - 1j) / (z + 1j)
    t = np.linspace(-1, 1, 1001)
    righe = [(np.tan(t * np.pi / 2 * 0.999) + 1j * y, C1) for y in (0.3, 1, 2.5)]
    righe += [(x + 1j * np.tan((t + 1) * np.pi / 4 * 0.999), C2) for x in (-2, -0.7, 0, 0.7, 2)]
    for z, c in righe:
        a.plot(z.real, z.imag, color=c, lw=1.4)
        b.plot(f(z).real, f(z).imag, color=c, lw=1.4)
    a.axhline(0, color=INK, lw=1.6)
    b.add_patch(plt.Circle((0, 0), 1, fill=False, color=INK, lw=1.6))
    a.plot([0], [1], "o", color=C3); b.plot([0], [0], "o", color=C3)
    a.text(0.12, 1.12, "$i$", color=C3); b.text(0.07, 0.07, "$0$", color=C3)
    a.set(xlim=(-3, 3), ylim=(-0.2, 3.8)); b.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1))
    for ax, lab in ((a, "$z$"), (b, "$w$")):
        ax.set_aspect("equal"); ax.axis("off"); ax.set_title(lab)
    save(fig, "ca-conforme-r")


conforme()
