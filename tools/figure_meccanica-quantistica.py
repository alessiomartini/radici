"""Figure di Meccanica quantistica. Uso: python tools/figure_meccanica-quantistica.py"""
from fig import *


def doppia_fenditura():
    x = np.linspace(-4, 4, 900)
    a1, a2 = (np.exp(-(x - s)**2 / 8) * np.exp(1j * s * 6 * x) for s in (0.5, -0.5))
    fig, ax = new()
    ax.plot(x, abs(a1 + a2)**2, color=C1, label=r"$|a_1+a_2|^2$")
    ax.plot(x, abs(a1)**2 + abs(a2)**2, "--", color=C2, label=r"$|a_1|^2+|a_2|^2$")
    ax.set_xlabel(r"$x$"); ax.set_yticks([]); ax.set_xticks([0]); ax.set_ylim(0, 5.4)
    ax.legend(frameon=False, ncol=2, loc="upper center")
    save(fig, "qm-doppia-fenditura-r")


def rabi():
    s = np.linspace(0, 4 * np.pi, 600)
    fig, ax = new()
    for d, c, ls in ((0, C1, "-"), (1, C2, "--"), (2, C3, "-.")):
        w = np.hypot(1, d)
        ax.plot(s, np.sin(w * s / 2)**2 / w**2, ls, color=c, label=rf"$\Delta={d if d != 1 else ''}\Omega$" if d else r"$\Delta=0$")
    ax.set_xlabel(r"$\Omega t$"); ax.set_ylabel(r"$P(t)$"); ax.set_ylim(0, 1.3)
    ax.set_xticks(np.pi * np.arange(5), ["0", r"$\pi$", r"$2\pi$", r"$3\pi$", r"$4\pi$"]); ax.set_yticks([0, .5, 1])
    ax.legend(frameon=False, ncol=3, loc="upper center")
    save(fig, "qm-ex-rabi-r")


def momento_angolare():
    fig, ax = new(4.2, 4.2, blank=True)
    r = np.sqrt(6)
    t = np.linspace(-np.pi / 2, np.pi / 2, 200)
    ax.plot(r * np.cos(t), r * np.sin(t), color=SOFT, lw=1)
    arrow(ax, (0, -2.9), (0, 3.0))
    ax.text(0.1, 3.0, r"$J_3$")
    for m in range(-2, 3):
        x = np.sqrt(6 - m * m)
        ax.plot([0, x], [m, m], ":", color=SOFT, lw=1.2)
        arrow(ax, (0, 0), (x, m), color=C1)
        ax.text(-0.15, m, rf"${m}\,\hbar$" if m else "$0$", ha="right", va="center")
    ax.text(1.9, 2.0, r"$\hbar\sqrt{6}$", color=C1)
    ax.set_xlim(-0.9, 3.1); ax.set_ylim(-2.9, 3.2)
    save(fig, "qm-momento-angolare-r")


def idrogeno():
    fig, ax = new(5.2, 3.6)
    for n in range(1, 5):
        for l in range(n):
            ax.plot([l - .35, l + .35], [-13.6 / n**2] * 2, color=C1)
    for n in (1, 2, 3, 4):
        ax.text(3.55, {3: -2.05, 4: -0.55}.get(n, -13.6 / n**2), rf"$n={n}$", va="center")
    ax.axhline(0, color=SOFT, lw=1, ls="--")
    ax.set_xticks(range(4), [rf"$l={l}$" for l in range(4)]); ax.set_ylabel(r"$E_n\ (\mathrm{eV})$")
    ax.set_yticks([-13.6, -3.4, -1.5, 0]); ax.set_xlim(-.5, 4.1); ax.set_ylim(-14.5, .8)
    save(fig, "qm-idrogeno-r")


def banda():
    k = np.linspace(-np.pi, np.pi, 400)
    fig, ax = new()
    ax.plot(k, -2 * np.cos(k), color=C1)
    q = np.linspace(-1.9, 1.9, 200)
    ax.plot(q, -2 + q**2, "--", color=C2)
    ax.set_xticks([-np.pi, 0, np.pi], [r"$-\pi/a$", "0", r"$\pi/a$"])
    ax.set_yticks([-2, 0, 2], [r"$\varepsilon_0-2t$", r"$\varepsilon_0$", r"$\varepsilon_0+2t$"])
    ax.set_xlabel(r"$k$"); ax.set_ylabel(r"$E(k)$")
    save(fig, "qm-ex-tight-binding-r")


def barriera():
    # hbar = m = 1, E = 1/2 -> k = 1, V0 = 2E -> kappa = 1; barriera in [0, L]
    L, k, q = 2.0, 1.0, 1.0
    # incognite r, A, B, t: continuita' di psi e psi' in 0 e L
    e, E = np.exp(q * L), np.exp(1j * k * L)
    M = np.array([[-1, 1, 1, 0], [1j * k, q, -q, 0], [0, e, 1 / e, -E], [0, q * e, -q / e, -1j * k * E]])
    r, A, B, t = np.linalg.solve(M, np.array([1, 1j * k, 0, 0]))
    assert abs(abs(r)**2 + abs(t)**2 - 1) < 1e-9 and abs(abs(t)**2 - 1 / np.cosh(q * L)**2) < 1e-9
    fig, ax = new(5.6, 3.0)
    ax.axvspan(0, L, color=SOFT, alpha=.35, lw=0)
    for x, f in ((np.linspace(-10, 0, 500), lambda x: np.exp(1j * k * x) + r * np.exp(-1j * k * x)),
                 (np.linspace(0, L, 100), lambda x: A * np.exp(q * x) + B * np.exp(-q * x)),
                 (np.linspace(L, 12, 500), lambda x: t * np.exp(1j * k * x))):
        ax.plot(x, f(x).real, color=C1)
        ax.plot(x, abs(f(x)), "--", color=C2, lw=1.4)
    ax.set_xticks([0, L], ["0", "$L$"]); ax.set_yticks([0]); ax.set_xlabel(r"$x$")
    ax.text(-9.8, 2.15, r"$\mathrm{Re}\,\psi$", color=C1); ax.text(-6.6, 2.15, r"$|\psi|$", color=C2); ax.set_ylim(-2, 2.5)
    save(fig, "qm-ex-barriera-r")


if __name__ == "__main__":
    for f in (doppia_fenditura, rabi, momento_angolare, idrogeno, banda, barriera):
        f()
