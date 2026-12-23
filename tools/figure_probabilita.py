"""Figure di content/*/probabilita.yaml. Uso: python tools/figure_probabilita.py"""
from fig import *


def condizionata():
    fig, ax = new(5.2, 3.4, blank=True)
    ax.fill([0, 4.2, 5.6, 1.4], [0, 0, 1.5, 1.5], color=SOFT, alpha=0.35, lw=0)
    o, x, h = (1.0, 0.45), (3.7, 3.1), (3.7, 0.85)
    arrow(ax, o, x, C1, 2.4); arrow(ax, o, h, C2, 2.4)
    ax.plot([h[0], x[0]], [h[1], x[1]], "--", color=C3)
    u = np.subtract(o, h); u = 0.25 * u / np.linalg.norm(u)
    ax.plot(*np.array([h + u, h + u + (0, 0.25), np.add(h, (0, 0.25))]).T, color=INK, lw=1)
    ax.text(2.0, 2.0, "$X$", color=C1, ha="right")
    ax.text(3.85, 0.7, r"$E[X\mid\mathcal{G}]$", color=C2, va="center")
    ax.text(3.85, 2.0, r"$X-E[X\mid\mathcal{G}]$", color=C3, va="center")
    ax.text(0.55, 0.15, r"$L^2(\mathcal{G})$")
    ax.set(xlim=(-0.1, 6.0), ylim=(-0.1, 3.3))
    save(fig, "pr-condizionata-r")


def code_pesanti():
    rng = np.random.default_rng(7)
    n = np.arange(1, 10001)
    show = np.unique(np.geomspace(1, 10000, 500).astype(int)) - 1
    fig, ax = new(5.6, 3.3)
    for draw, color in ((rng.standard_normal, C2), (rng.standard_cauchy, C3)):
        for k in range(3):
            ax.plot(n[show], (np.cumsum(draw(len(n))) / n)[show], color=color, lw=1.2, alpha=0.85)
    ax.plot([], [], color=C2, label=r"$\mathcal{N}(0,1)$"); ax.plot([], [], color=C3, label=r"$1/\pi(1+x^2)$")
    ax.legend(frameon=False, fontsize=11)
    ax.set_xscale("log"); ax.set(xlabel="$n$", ylabel=r"$\bar X_n$", xlim=(1, 10000))
    ax.set_yscale("symlog", linthresh=2); ax.set_ylim(-60, 60); ax.set_yticks([-20, -5, -2, 0, 2, 5, 20], ["-20", "-5", "-2", "0", "2", "5", "20"]); ax.minorticks_off()
    save(fig, "pr-code-pesanti-r")


def browniano():
    rng = np.random.default_rng(3)
    n, T = 600, 4.0
    t = np.linspace(0, T, n + 1)
    fig, ax = new(5.6, 3.3)
    for k in range(4):
        ax.plot(t, np.r_[0, np.cumsum(np.sqrt(T / n) * rng.standard_normal(n))], lw=1)
    for s in (1, -1):
        ax.plot(t, s * np.sqrt(t), color=INK, ls="--", lw=1.4)
    ax.text(T + 0.05, 2, r"$+\sqrt{t}$", va="center"); ax.text(T + 0.05, -2, r"$-\sqrt{t}$", va="center")
    ax.set(xlabel="$t$", ylabel="$B_t$", xlim=(0, T))
    save(fig, "pr-browniano-r")


def ou():
    rng = np.random.default_rng(5)
    theta, sigma, x0, n, T = 1.0, 0.6, 2.5, 500, 6.0
    t = np.linspace(0, T, n + 1); dt = T / n
    phi = np.exp(-theta * dt); sd = sigma * np.sqrt((1 - phi**2) / (2 * theta))  # passo esatto
    mean = x0 * np.exp(-theta * t)
    std = sigma * np.sqrt((1 - np.exp(-2 * theta * t)) / (2 * theta))
    fig, ax = new(5.6, 3.3)
    ax.fill_between(t, mean - std, mean + std, color=SOFT, alpha=0.45, lw=0)
    for k in range(3):
        x = [x0]
        for z in rng.standard_normal(n):
            x.append(x[-1] * phi + sd * z)
        ax.plot(t, x, color=[C1, C2, C4][k], lw=1)
    ax.plot(t, mean, color=INK)
    ax.axhline(0, color=INK, lw=0.8, ls=":")
    ax.text(T + 0.05, 0, "$m$", va="center")
    ax.set(xlabel="$t$", ylabel="$X_t$", xlim=(0, T))
    save(fig, "pr-ou-r")


def gbm():
    rng = np.random.default_rng(11)
    mu, sigma, n, T = 0.05, 0.4, 400, 10.0
    t = np.linspace(0, T, n + 1)
    fig, ax = new(5.6, 3.3)
    for k in range(7):
        b = np.r_[0, np.cumsum(np.sqrt(T / n) * rng.standard_normal(n))]
        ax.plot(t, np.exp((mu - sigma**2 / 2) * t + sigma * b), color=SOFT, lw=1)
    ax.plot(t, np.exp(mu * t), color=C1, lw=2.6)
    ax.plot(t, np.exp((mu - sigma**2 / 2) * t), color=C3, lw=2.6, ls="--")
    ax.text(T + 0.1, np.exp(mu * T), r"$e^{\mu t}$", color=C1, va="center")
    ax.text(T + 0.1, np.exp((mu - sigma**2 / 2) * T), r"$e^{(\mu-\sigma^2/2)t}$", color=C3, va="center")
    ax.set_yscale("log"); ax.set(xlabel="$t$", ylabel="$S_t/S_0$", xlim=(0, T))
    ax.set_yticks([0.2, 0.5, 1, 2, 5], ["0.2", "0.5", "1", "2", "5"]); ax.minorticks_off()
    save(fig, "pr-ex-gbm-r")


for f in (condizionata, code_pesanti, browniano, ou, gbm):
    f()
