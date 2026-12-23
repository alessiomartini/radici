"""Figure di content/*/cft-stringhe.yaml. Uso: python tools/figure_cft-stringhe.py"""
from fig import *


def radiale():
    """Piano in quantizzazione radiale (sinistra) e cilindro (destra): stesso colore, stesso tempo."""
    fig, ax = new(6.4, 3.0, blank=True)
    t = np.linspace(0, 2 * np.pi, 200)
    for r, c in ((0.45, C1), (0.9, C2), (1.35, C3)):
        ax.plot(r * np.cos(t), r * np.sin(t), color=c)
    ax.plot(0, 0, "o", color=INK, ms=6)
    arrow(ax, (0, 0), (1.55 * np.cos(0.7), 1.55 * np.sin(0.7)))
    ax.text(1.4, 1.1, r"$r$")
    ax.text(0.02, -0.32, r"$0$", ha="center")
    arrow(ax, (1.85, 0), (2.6, 0), SOFT)
    ax.text(2.22, 0.2, r"$\tau=\ln r$", ha="center", fontsize=11)
    x0, a, b = 3.75, 0.7, 0.18
    for x in (x0 - a, x0 + a):
        ax.plot([x, x], [-1.3, 1.3], color=INK, lw=1.2)
    for y, c in ((-0.75, C1), (0.0, C2), (0.75, C3)):
        front = np.linspace(np.pi, 2 * np.pi, 100)
        ax.plot(x0 + a * np.cos(front), y + b * np.sin(front), color=c)
        ax.plot(x0 + a * np.cos(front - np.pi), y + b * np.sin(front - np.pi), color=c, ls=":", lw=1.4)
    arrow(ax, (x0 + a + 0.3, -1.1), (x0 + a + 0.3, 1.1))
    ax.text(x0 + a + 0.45, 0.9, r"$\tau$")
    ax.text(x0, -1.5, r"$\mathbb{R}\times S^{1}$", ha="center")
    ax.set(xlim=(-1.6, 5.1), ylim=(-1.7, 1.6))
    save(fig, "cf-ope-r")


def modelli_minimali():
    fig, ax = new(5.2, 3.3)
    for m in range(3, 12):
        c = 1 - 6 / (m * (m + 1))
        hs = {((( m + 1) * r - m * s) ** 2 - 1) / (4 * m * (m + 1)) for r in range(1, m) for s in range(1, m + 1)}
        hs = sorted(h for h in hs if h <= 1.0)
        ax.plot([c] * len(hs), hs, "o", color=C3 if m == 3 else C2, ms=6 if m == 3 else 3.5)
    ax.axvline(1, color=SOFT, ls="--", lw=1.2)
    for y, s in ((0, r"$0$"), (0.105, r"$\frac{1}{16}$"), (0.5, r"$\frac{1}{2}$")):  # 1/16 alzata per non toccare lo 0
        ax.text(0.475, y, s, ha="right", va="center", color=C3, fontsize=14 if y else 12)
    ax.set(xlim=(0.42, 1.03), ylim=(-0.04, 1.02), xlabel=r"$c$", ylabel=r"$h$")
    ax.set_xticks([0.5, 0.7, 0.8, 1.0])
    save(fig, "cf-unitarieta-r")


def t_dualita():
    """alpha' M^2 = n^2/r^2 + w^2 r^2 + 2(N + Nt - 2), r = R/sqrt(alpha'), N - Nt + nw = 0 (minimo di N)."""
    fig, ax = new(5.4, 3.4)
    r = np.linspace(-1.1, 1.1, 800)
    R = np.exp(r)
    styles = {(0, 0): (INK, "-"), (1, 0): (C2, "-"), (0, 1): (C2, "--"), (2, 0): (C4, "-"), (0, 2): (C4, "--"), (1, 1): (C3, "-")}
    labels = {(0, 0): r"$(0,0)$", (1, 0): r"$(1,0)$", (0, 1): r"$(0,1)$", (2, 0): r"$(2,0)$", (0, 2): r"$(0,2)$", (1, 1): r"$(1,1)$"}
    for (n, w), (c, ls) in styles.items():
        level = max(n * w, 0) if (n or w) else 0  # N + Nt minimo = |nw|
        y = (n / R) ** 2 + (w * R) ** 2 + 2 * (level - 2)
        ax.plot(r, y, color=c, ls=ls, label=labels[(n, w)])
    ax.axhline(0, color=SOFT, lw=1)
    ax.axvline(0, color=SOFT, lw=1, ls=":")
    ax.plot(0, 0, "o", color=C3, ms=7)
    ax.set(xlim=(-1.1, 1.1), ylim=(-4.4, 4.5), xlabel=r"$\ln(R/\sqrt{\alpha'})$", ylabel=r"$\alpha' M^2$")
    ax.legend(title=r"$(n,w)$", frameon=False, loc="center left", bbox_to_anchor=(1.0, 0.5), fontsize=11)
    save(fig, "cf-t-dualita-r")


def geodetica():
    fig, ax = new(5.0, 2.9, blank=True)
    ax.plot([-1.7, 1.7], [0, 0], color=INK, lw=1.4)
    ax.plot([-1, 1], [0, 0], color=C2, lw=4)
    eps = 0.09
    t = np.linspace(np.arcsin(eps), np.pi - np.arcsin(eps), 200)
    ax.plot(np.cos(t), np.sin(t), color=C3)
    ax.plot([-1.7, 1.7], [eps, eps], color=SOFT, ls="--", lw=1.2)
    arrow(ax, (-1.55, eps), (-1.55, 0.95))
    ax.text(-1.45, 0.82, r"$z$")
    ax.text(0, -0.2, r"$A,\ \ell$", ha="center")
    ax.text(0.0, 1.1, r"$\gamma_A$", ha="center", color=C3)
    ax.text(1.62, 0.17, r"$z=\epsilon$", ha="right", fontsize=11)
    ax.set(xlim=(-1.8, 1.8), ylim=(-0.35, 1.3))
    save(fig, "cf-ads-r")


radiale()
modelli_minimali()
t_dualita()
geodetica()
