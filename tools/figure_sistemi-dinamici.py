"""Figure di content/*/sistemi-dinamici.yaml. Uso: python tools/figure_sistemi-dinamici.py"""
from fig import *
from scipy.integrate import solve_ivp


def pendolo():
    g = 0.25
    f = lambda t, u: [u[1], -np.sin(u[0]) - g * u[1]]
    fig, ax = new(6.2, 3.6)
    xs, vs = np.linspace(-6.5, 6.5, 40), np.linspace(-3.2, 3.2, 30)
    X, V = np.meshgrid(xs, vs)
    ax.streamplot(X, V, V, -np.sin(X) - g * V, color=C2, density=0.9, linewidth=0.8, arrowsize=0.9)
    lam = (-g - np.sqrt(g * g + 4)) / 2  # direzione stabile della sella
    out = lambda t, u: abs(u[1]) - 3.2
    out.terminal = True
    for x0 in (-np.pi, np.pi):
        for s in (1, -1):
            sol = solve_ivp(f, (0, -20), [x0 + s * 1e-4, s * 1e-4 * lam], rtol=1e-9, events=out, max_step=0.05)
            ax.plot(*sol.y, color=C3, ls="--", lw=1.6)
    ax.plot([-2 * np.pi, 0, 2 * np.pi], [0, 0, 0], "o", color=INK, ms=6)
    ax.plot([-np.pi, np.pi], [0, 0], "o", mfc="white", color=INK, ms=6)
    ax.set(xlim=(-6.5, 6.5), ylim=(-3.2, 3.2), xlabel="$x$", ylabel="$v$")
    ax.set_xticks([-2 * np.pi, -np.pi, 0, np.pi, 2 * np.pi], [r"$-2\pi$", r"$-\pi$", "$0$", r"$\pi$", r"$2\pi$"])
    save(fig, "sd-ex-pendolo-r")


def biforcazioni():
    fig, axs = plt.subplots(1, 4, figsize=(8.4, 2.3))
    m = np.linspace(-1, 1, 201); p = m[m >= 0]; n = m[m <= 0]
    a, b, c, d = axs
    a.plot(p, np.sqrt(p), color=C1); a.plot(p, -np.sqrt(p), color=C3, ls="--")
    b.plot(n, 0 * n, color=C1); b.plot(p, 0 * p, color=C3, ls="--"); b.plot(p, p, color=C1); b.plot(n, n, color=C3, ls="--")
    for ax in (c, d):
        ax.plot(n, 0 * n, color=C1); ax.plot(p, 0 * p, color=C3, ls="--")
    c.plot(p, np.sqrt(p), color=C1); c.plot(p, -np.sqrt(p), color=C1)
    d.plot(p, np.sqrt(p), color=C2)
    for ax, y in zip(axs, ("$x$", "$x$", "$x$", "$r$")):
        ax.set(xlim=(-1, 1), ylim=(-1.15, 1.15), xticks=[0], yticks=[0])
        ax.set_xlabel(r"$\mu$", labelpad=0); ax.set_title(y, loc="left", fontsize=13)
    fig.tight_layout()
    save(fig, "sd-biforcazioni-r")


def feigenbaum():
    r = np.linspace(2.8, 4, 1400)
    x = np.full_like(r, 0.4)
    for _ in range(1000):
        x = r * x * (1 - x)
    pts, lyap = [], 0
    for k in range(1500):
        x = r * x * (1 - x)
        lyap = lyap + np.log(np.abs(r * (1 - 2 * x)) + 1e-12)
        if k < 150:
            pts.append(x)
    fig, (a, b) = plt.subplots(2, 1, figsize=(5.8, 4.6), sharex=True, gridspec_kw={"height_ratios": [2.2, 1]})
    a.plot(np.tile(r, len(pts)), np.concatenate(pts), ",", color=C1, alpha=0.5, rasterized=True)
    b.plot(r, lyap / 1500, color=C2, lw=0.8); b.axhline(0, color=INK, lw=0.8)
    for ax in (a, b):
        ax.axvline(3.569946, color=C3, ls="--", lw=1)
    a.text(3.56, 0.05, r"$r_\infty$", color=C3, ha="right")
    a.set(ylabel="$x$", xlim=(2.8, 4), ylim=(0, 1)); b.set(ylabel=r"$\lambda$", xlabel="$r$", ylim=(-1.5, 0.8))
    fig.set_dpi(200)
    fig.savefig(IMG / "sd-feigenbaum-r.svg", transparent=True, bbox_inches="tight", dpi=200, metadata={"Date": None})
    plt.close(fig)


def lorenz():
    f = lambda t, u: [10 * (u[1] - u[0]), 28 * u[0] - u[1] - u[0] * u[2], u[0] * u[1] - 8 / 3 * u[2]]
    t = np.linspace(0, 60, 9000)
    sol = solve_ivp(f, (0, 60), [1, 1, 1], t_eval=t, rtol=1e-9, atol=1e-9)
    fig, ax = new(5.0, 3.8)
    ax.plot(sol.y[0][500:], sol.y[2][500:], color=C2, lw=0.45)
    c = np.sqrt(72)
    ax.plot([c, -c], [27, 27], "o", color=C3, ms=6)
    ax.text(c, 29.5, "$C_+$", color=C3, ha="center", bbox=dict(fc="white", ec="none", pad=1))
    ax.text(-c, 29.5, "$C_-$", color=C3, ha="center", bbox=dict(fc="white", ec="none", pad=1))
    ax.set(xlabel="$x$", ylabel="$z$")
    save(fig, "sd-lorenz-r")


def standard():
    rng = np.random.default_rng(2)
    fig, axs = plt.subplots(1, 3, figsize=(8.4, 2.9), sharey=True)
    for ax, K in zip(axs, (0.5, 0.97, 2.5)):
        x = np.r_[np.full(24, np.pi), rng.random(16) * 2 * np.pi]
        p = np.r_[np.linspace(0, 2 * np.pi, 24, endpoint=False) + 0.01, rng.random(16) * 2 * np.pi]
        X, P = [], []
        for _ in range(500):
            p = (p + K * np.sin(x)) % (2 * np.pi); x = (x + p) % (2 * np.pi)
            X.append(x); P.append(p)
        X, P = np.array(X), np.array(P)
        for i in range(X.shape[1]):
            ax.plot(X[:, i], P[:, i], ".", ms=0.7, color=(C1, C2, C3, C4)[i % 4], rasterized=True)
        ax.set(xlim=(0, 2 * np.pi), ylim=(0, 2 * np.pi), title=f"$K={K}$", xlabel="$x$")
        ax.set_aspect("equal")
        ax.set_xticks([0, np.pi, 2 * np.pi], ["$0$", r"$\pi$", r"$2\pi$"])
    axs[0].set_yticks([0, np.pi, 2 * np.pi], ["$0$", r"$\pi$", r"$2\pi$"]); axs[0].set_ylabel("$p$")
    fig.savefig(IMG / "sd-hamiltoniano-r.svg", transparent=True, bbox_inches="tight", dpi=110, metadata={"Date": None})
    plt.close(fig)


def spaziature():
    s = np.linspace(0, 3.2, 300)
    fig, ax = new(5.2, 3.1)
    ax.plot(s, np.exp(-s), label=r"$e^{-s}$")
    ax.plot(s, np.pi * s / 2 * np.exp(-np.pi * s**2 / 4), label=r"$\beta=1$")
    ax.plot(s, 32 / np.pi**2 * s**2 * np.exp(-4 * s**2 / np.pi), label=r"$\beta=2$")
    ax.legend(frameon=False, fontsize=11)
    ax.set(xlabel="$s$", ylabel="$P(s)$", xlim=(0, 3.2), ylim=(0, 1.05))
    save(fig, "sd-ripulsione-r")


def marchenko():
    rng = np.random.default_rng(4)
    N, T = 500, 2000
    X = rng.standard_normal((N, T))
    lam = np.linalg.eigvalsh(X @ X.T / T)
    a, b = 0.25, 2.25
    l = np.linspace(a, b, 400)
    fig, ax = new(5.2, 3.1)
    ax.hist(lam, bins=30, density=True, color=SOFT)
    ax.plot(l, np.sqrt((b - l) * (l - a)) / (2 * np.pi * 0.25 * l), color=C1)
    ax.set(xlabel=r"$\lambda$", ylabel=r"$\rho(\lambda)$", xlim=(0, 2.5))
    ax.set_xticks([0.25, 1, 2.25], ["$1/4$", "$1$", "$9/4$"])
    save(fig, "sd-marchenko-pastur-r")


for figure in (pendolo, biforcazioni, feigenbaum, lorenz, standard, spaziature, marchenko):
    figure()
