"""Figure di content/*/qft.yaml. Uso: python tools/figure_qft.py"""
from fig import *


def linea(ax, a, b, verso=False, color=INK):
    """Linea fermionica o scalare; verso=True mette la freccia a metà, da a verso b."""
    a, b = np.array(a, float), np.array(b, float)
    ax.plot(*zip(a, b), color=color, lw=1.8)
    if verso:
        d = (b - a) / np.linalg.norm(b - a)
        m = (a + b) / 2
        arrow(ax, m - 0.08 * d, m + 0.08 * d, color)


def fotone(ax, a, b, onde=6):
    a, b = np.array(a, float), np.array(b, float)
    t = np.linspace(0, 1, 300)
    d = b - a
    n = np.array([-d[1], d[0]]) / np.linalg.norm(d)
    p = a + np.outer(t, d) + np.outer(0.09 * np.sin(2 * np.pi * onde * t), n)
    ax.plot(p[:, 0], p[:, 1], color=C1, lw=1.8)


def punto(ax, p):
    ax.plot(*p, "o", color=INK, ms=6)


def mumu():
    fig, ax = new(5.0, 2.9, blank=True)
    v, w = (-0.7, 0), (0.7, 0)
    linea(ax, (-1.8, -1), v, True, C2)
    linea(ax, v, (-1.8, 1), True, C2)
    fotone(ax, v, w)
    linea(ax, w, (1.8, 1), True, C3)
    linea(ax, (1.8, -1), w, True, C3)
    punto(ax, v); punto(ax, w)
    for x, y, s in ((-2.05, -1, r"$e^-$"), (-2.05, 1, r"$e^+$"), (2.1, 1, r"$\mu^-$"), (2.1, -1, r"$\mu^+$")):
        ax.text(x, y, s, ha="center", va="center")
    ax.text(0, 0.32, r"$\gamma$", ha="center")
    ax.text(-1.25, -0.25, r"$p$", ha="center"); ax.text(-1.25, 0.15, r"$p'$", ha="center")
    ax.text(1.25, 0.12, r"$k$", ha="center"); ax.text(1.25, -0.25, r"$k'$", ha="center")
    ax.set(xlim=(-2.35, 2.4), ylim=(-1.25, 1.25))
    save(fig, "qf-ex-mumu-r")


def bolle():
    fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.5))
    t = np.linspace(0, 2 * np.pi, 200)
    r = 0.55
    for ax, nome in zip(axes, "stu"):
        ax.axis("off"); ax.set_aspect("equal")
        ax.plot(r * np.cos(t), r * np.sin(t), color=C1, lw=1.8)
        ax.text(0, -1.55, f"${nome}$", ha="center")
        ax.set(xlim=(-1.45, 1.45), ylim=(-1.7, 1.25))
    # 1 e 2 entranti (a sinistra), 3 e 4 uscenti (a destra)
    a1, a2, a3, a4 = (-1.15, 0.9), (-1.15, -0.9), (1.15, 0.9), (1.15, -0.9)
    ax = axes[0]
    for q, v in ((a1, (-r, 0)), (a2, (-r, 0)), (a3, (r, 0)), (a4, (r, 0))):
        linea(ax, q, v)
    punto(ax, (-r, 0)); punto(ax, (r, 0))
    ax = axes[1]
    for q, v in ((a1, (0, r)), (a3, (0, r)), (a2, (0, -r)), (a4, (0, -r))):
        linea(ax, q, v)
    punto(ax, (0, r)); punto(ax, (0, -r))
    ax = axes[2]
    linea(ax, a1, (0, r)); linea(ax, a2, (0, -r))
    # gambe uscenti incrociate: 3 parte dal basso, 4 dall'alto
    for q, v in ((a3, (0, -r)), (a4, (0, r))):
        c = np.array([1.05, v[1] * 0.9])
        s = np.linspace(0, 1, 100)[:, None]
        p = (1 - s) ** 2 * np.array(v) + 2 * s * (1 - s) * c + s**2 * np.array(q)
        ax.plot(p[:, 0], p[:, 1], color=INK, lw=1.8)
    punto(ax, (0, r)); punto(ax, (0, -r))
    for ax in axes:
        for (x, y), s in zip((a1, a2, a3, a4), "1234"):
            ax.text(x * 1.18, y * 1.12, s, ha="center", va="center", fontsize=11)
    save(fig, "qf-rinormalizzazione-r")


def serie():
    from math import factorial
    from scipy.integrate import quad
    fig, ax = new(5.6, 3.3)
    for lam, color in ((0.1, C2), (0.3, C3)):
        esatto = quad(lambda x: np.exp(-x * x / 2 - lam * x**4 / 24), -np.inf, np.inf, epsabs=1e-15, epsrel=1e-15)[0] / np.sqrt(2 * np.pi)
        somma, errori = 0.0, []
        for n in range(31):
            doppio = factorial(4 * n) // (2 ** (2 * n) * factorial(2 * n))  # (4n-1)!!
            somma += (-lam / 24) ** n * (doppio / factorial(n))
            errori.append(abs(somma - esatto))
        ax.semilogy(range(31), errori, "o-", ms=3.5, lw=1.2, color=color)
        ax.axvline(1.5 / lam, color=color, lw=0.9, ls=":")
    ax.text(21, 1e-6, r"$\lambda=0.1$", color=C2)
    ax.text(10.5, 1.0, r"$\lambda=0.3$", color=C3)
    ax.set(xlabel="$n$", ylabel=r"$|Z_n-Z|$", xlim=(0, 30), ylim=(1e-9, 1e4))
    save(fig, "qf-ex-zerodim-r")


def running():
    mz, mt, a0 = 91.19, 172.7, 0.118
    inv = lambda mu, start, mu0, nf: start + (11 - 2 * nf / 3) / (2 * np.pi) * np.log(mu / mu0)
    basso = np.geomspace(4.18, mt, 200)
    alto = np.geomspace(mt, 1000, 100)
    it = inv(mt, 1 / a0, mz, 5)
    fig, ax = new(5.6, 3.3)
    ax.semilogx(basso, inv(basso, 1 / a0, mz, 5), color=C2)
    ax.semilogx(alto, inv(alto, it, mt, 6), color=C3)
    for mu, y in ((4.18, inv(4.18, 1 / a0, mz, 5)), (mz, 1 / a0), (1000, inv(1000, it, mt, 6))):
        ax.plot(mu, y, "o", color=INK, ms=5)
    ax.axvline(mt, color=SOFT, lw=1, ls="--")
    ax.text(4.6, 4.5, r"$m_b$"); ax.text(mz * 0.62, 1 / a0 + 0.4, r"$m_Z$"); ax.text(mt * 1.08, 4.5, r"$m_t$")
    ax.set(xlabel=r"$\mu\ [\mathrm{GeV}]$", ylabel=r"$1/\alpha_s$", xlim=(3.5, 1300), ylim=(4, 12.5))
    save(fig, "qf-ex-running-r")


def higgs():
    fig, ax = new(4.8, 3.6, blank=True)
    az, el = np.radians(-25), np.radians(28)

    def p(x, y, z):  # proiezione sul piano: rotazione attorno a V, poi vista dall'alto
        x, y, z = np.broadcast_arrays(x, y, z)
        return x * np.cos(az) - y * np.sin(az), z * np.cos(el) + (x * np.sin(az) + y * np.cos(az)) * np.sin(el)

    V = lambda r: (r**2 - 1) ** 2
    t, s = np.linspace(0, 2 * np.pi, 200), np.linspace(0, 1.35, 100)
    for r in np.linspace(0.25, 1.35, 9):
        ax.plot(*p(r * np.cos(t), r * np.sin(t), V(r)), color=SOFT, lw=0.6)
    for a in np.linspace(0, 2 * np.pi, 25)[:-1]:
        ax.plot(*p(s * np.cos(a), s * np.sin(a), V(s)), color=SOFT, lw=0.6)
    ax.plot(*p(np.cos(t), np.sin(t), 0), color=C2, lw=2.2)
    a, s = -np.pi / 2 - 0.35, np.linspace(0.55, 1.32, 60)
    ax.plot(*p(s * np.cos(a), s * np.sin(a), V(s)), color=C3, lw=2.6)
    ax.plot(*p(np.cos(a), np.sin(a), 0), "o", color=INK, ms=6)
    # assi solo fuori dalla superficie, con l'etichetta oltre l'estremità
    for inizio, fine, testo, nome in (((1.6, 0, 0), (2.1, 0, 0), (2.42, 0, 0), r"$\mathrm{Re}\,\phi$"),
                                      ((0, 2.5, 0), (0, 3.2, 0), (0, 3.65, 0), r"$\mathrm{Im}\,\phi$"),
                                      ((0, 0, 1.25), (0, 0, 2.0), (0, 0, 2.25), r"$V$")):
        arrow(ax, p(*inizio), p(*fine), lw=1.2)
        ax.text(*p(*testo), nome, ha="center", va="center")
    ax.set(xlim=(-1.6, 2.6), ylim=(-0.75, 2.15))
    save(fig, "qf-ex-higgs-r")


mumu(); bolle(); serie(); running(); higgs()
