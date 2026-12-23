"""Figure di content/*/meccanica-statistica.yaml. Uso: python tools/figure_meccanica-statistica.py"""
from fig import *


def due_livelli():
    t = np.linspace(0.02, 3, 500)
    x = 1 / t
    fig, ax = new(5.6, 3.3)
    ax.plot(t, 1 / (np.exp(x) + 1), color=C2, label=r"$U/N\Delta$")
    ax.plot(t, x**2 * np.exp(x) / (np.exp(x) + 1) ** 2, color=C1, label=r"$C/N$")
    ax.axhline(0.5, color=C2, lw=1, ls=":")
    ax.plot([0.417, 0.417], [0, 0.439], "--", color=C3, lw=1.2)
    ax.legend(frameon=False, loc="center right")
    ax.set(xlabel=r"$T/\Delta$", xlim=(0, 3), ylim=(0, 0.55))
    save(fig, "sm-ex-due-livelli-r")


def bec():
    l = np.arange(1, 200001, dtype=float)
    g = lambda s, z: np.sum(z**l / l**s) + (z**l[-1]) * l[-1] ** (1 - s) / (s - 1)  # coda della serie
    z32 = 2.6123753
    below = np.linspace(0, 1, 60)
    c_below = 15 / 4 * 1.3414873 / z32 * below**1.5
    zs = 1 - np.geomspace(1e-3, 0.85, 60)
    t_above = np.array([(z32 / g(1.5, z)) ** (2 / 3) for z in zs])
    c_above = np.array([15 / 4 * g(2.5, z) / g(1.5, z) - 9 / 4 * g(1.5, z) / g(0.5, z) for z in zs])
    fig, ax = new(5.6, 3.3)
    ax.plot(np.r_[below, 1, 2.6], np.r_[1 - below**1.5, 0, 0], color=C2, label=r"$N_0/N$")
    ax.plot(np.r_[below, t_above], np.r_[c_below, c_above], color=C1, label=r"$C/N$")
    ax.axhline(1.5, color=C1, lw=1, ls=":")
    ax.axvline(1, color=INK, lw=0.8, ls="--")
    ax.legend(frameon=False, loc="upper right")
    ax.set(xlabel=r"$T/T_c$", xlim=(0, 2.6), ylim=(0, 2.4))
    save(fig, "sm-bec-r")


def landau():
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.6, 2.9))
    m = np.linspace(-1.35, 1.35, 400)
    for r, c in ((0.6, C2), (0.0, INK), (-0.8, C3)):
        a.plot(m, r * m**2 / 2 + m**4 / 4, color=c)
    a.set(ylim=(-0.25, 0.6), xlabel="$m$", ylabel="$f-f_0$", title="$u>0$")
    u, v = -1.0, 1.0
    for r, c in ((0.27, C2), (3 / 16, INK), (0.1, C3)):
        b.plot(m, r * m**2 / 2 + u * m**4 / 4 + v * m**6 / 6, color=c)
    b.set(ylim=(-0.025, 0.06), xlim=(-1.25, 1.25), xlabel="$m$", title="$u<0$")
    for ax in (a, b):
        ax.set_yticks([0])
        ax.axhline(0, color=INK, lw=0.6, ls=":")
    fig.tight_layout()
    save(fig, "sm-landau-r")


def decimazione():
    fig, ax = new(4.2, 3.8)
    t = np.linspace(0, 1, 200)
    ax.plot(t, t**2, color=C1); ax.plot(t, t, color=INK, lw=1)
    x = 0.93
    for _ in range(5):
        arrow(ax, (x, x), (x, x**2), C3, 1.2)
        if x - x**2 > 0.01:
            arrow(ax, (x, x**2), (x**2, x**2), C3, 1.2)
        x = x**2
    ax.plot([0, 1], [0, 1], "o", color=INK, ms=6, clip_on=False)
    ax.text(0.57, 0.22, "$t'=t^2$", color=C1)
    ax.text(0.30, 0.38, "$t'=t$")
    ax.set(xlabel=r"$t=\tanh K$", ylabel="$t'$", xlim=(0, 1), ylim=(0, 1))
    ax.set_aspect("equal")
    save(fig, "sm-ex-decimazione-r")


def lee_yang():
    N = 24
    fig, axes = plt.subplots(1, 2, figsize=(5.8, 3.0))
    phi = np.linspace(0, 2 * np.pi, 300)
    for ax, K, c in zip(axes, (0.25, 0.9), (C2, C3)):
        theta = np.arccos(np.sqrt(1 - np.exp(-4 * K)) * np.cos((2 * np.arange(1, N + 1) - 1) * np.pi / (2 * N)))
        z = np.exp(-2j * theta)
        ax.plot(np.cos(phi), np.sin(phi), color=SOFT, lw=1)
        ax.plot(z.real, z.imag, "o", color=c, ms=4)
        ax.axhline(0, color=INK, lw=0.6); ax.axvline(0, color=INK, lw=0.6)
        ax.plot(1, 0, "x", color=INK, ms=8, mew=2)
        ax.axis("off"); ax.set_aspect("equal"); ax.set(xlim=(-1.2, 1.2), ylim=(-1.2, 1.3))
        ax.set_title(rf"$J/T={K}$", fontsize=12)
    fig.tight_layout()
    save(fig, "sm-lee-yang-r")


for f in (due_livelli, bec, landau, decimazione, lee_yang):
    f()
