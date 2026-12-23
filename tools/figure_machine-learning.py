"""Figure di content/*/machine-learning.yaml. Uso: python tools/figure_machine-learning.py"""
from fig import *


def doppia_discesa():
    rng = np.random.default_rng(1)
    n, r, s = 40, 1.0, 0.5

    def formula(p):
        return np.where(p < n, s**2 * p / (n - p - 1.0), r**2 * (1 - n / np.maximum(p, 1)) + s**2 * n / (p - n - 1.0))

    def simula(p, prove=300):
        b = np.full(p, r / np.sqrt(p))
        err = 0.0
        for _ in range(prove):
            X = rng.standard_normal((n, p))
            w = np.linalg.lstsq(X, X @ b + s * rng.standard_normal(n), rcond=None)[0]
            err += ((w - b) ** 2).sum()
        return err / prove

    fig, ax = new(5.6, 3.3)
    for p in (np.linspace(1, n - 2, 300), np.linspace(n + 2, 200, 600)):
        ax.plot(p / n, formula(p), color=C1)
    ps = np.array([4, 12, 20, 28, 33, 50, 60, 80, 120, 160, 200])
    ax.plot(ps / n, [simula(p) for p in ps], "o", color=C2, ms=4.5)
    ax.axvline(1, color=INK, ls="--", lw=1)
    ax.axhline(r**2, color=SOFT, lw=1.2)
    ax.text(5.05, r**2, "$r^2$", va="center")
    ax.set(xlabel="$p/n$", ylabel=r"$E\,\|\hat w-\beta\|^2$", xlim=(0, 5), ylim=(0, 3.5))
    save(fig, "ml-bias-varianza-r")


def discesa():
    A = np.diag([1.0, 25.0])
    mu, L = 1.0, 25.0

    def percorso(eta, beta, passi=30):
        x = [np.array([-4.5, 0.35])]
        prec = x[0]
        for _ in range(passi):
            cur = x[-1]
            x.append(cur - eta * A @ cur + beta * (cur - prec))
            prec = cur
        return np.array(x)

    k = np.sqrt(L / mu)
    fig, ax = new(5.6, 3.0)
    X, Y = np.meshgrid(np.linspace(-5, 2, 300), np.linspace(-1.2, 1.2, 200))
    ax.contour(X, Y, 0.5 * (mu * X**2 + L * Y**2), levels=[0.5, 2, 4.5, 8, 12.5, 18], colors=SOFT, linewidths=1)
    for path, color, label in ((percorso(2 / (L + mu), 0), C3, r"$\beta=0$"),
                               (percorso(4 / (np.sqrt(L) + np.sqrt(mu))**2, ((k - 1) / (k + 1))**2), C2, r"$\beta=4/9$")):
        ax.plot(*path.T, "-o", color=color, ms=3, lw=1.4, label=label)
    ax.plot(0, 0, "+", color=INK, ms=10)
    ax.legend(frameon=False, fontsize=11, loc="lower right")
    ax.set(xlabel=r"$\theta_1$", ylabel=r"$\theta_2$", xlim=(-5, 2), ylim=(-1.2, 1.2))
    save(fig, "ml-discesa-gradiente-r")


def inizializzazione():
    rng = np.random.default_rng(2)
    m, depth = 500, 50
    fig, ax = new(5.6, 3.3)
    for s2, color in ((3, C3), (2, C1), (1, C2)):
        a = rng.standard_normal(m)
        q = []
        for _ in range(depth):
            h = rng.standard_normal((m, m)) @ a * np.sqrt(s2 / m)
            q.append((h**2).mean())
            a = np.maximum(h, 0)
        ax.semilogy(np.arange(1, depth + 1), q, color=color, label=rf"$\sigma_w^2={s2}$")
    ax.legend(frameon=False, fontsize=11, loc="lower left")
    ax.set(xlabel="$l$", ylabel="$q_l$", xlim=(1, depth))
    save(fig, "ml-inizializzazione-r")


def gaussiano():
    x = np.array([-3.0, -2.2, -1.1, 0.2, 2.6])
    y = np.array([-0.6, -1.0, 0.3, 1.1, -0.2])
    k = lambda a, b: np.exp(-(a[:, None] - b[None, :])**2 / 2)
    t = np.linspace(-4.5, 5.5, 500)
    G = k(x, x) + 0.01 * np.eye(len(x))
    ks = k(x, t)
    mean = ks.T @ np.linalg.solve(G, y)
    std = np.sqrt(np.clip(1 - (ks * np.linalg.solve(G, ks)).sum(0), 0, None))
    fig, ax = new(5.6, 3.3)
    ax.fill_between(t, mean - 2 * std, mean + 2 * std, color=SOFT, alpha=0.45, lw=0)
    ax.plot(t, mean, color=C1)
    ax.plot(x, y, "o", color=INK, ms=5)
    ax.set(xlabel="$x$", ylabel="$f(x)$", xlim=(-4.5, 5.5))
    save(fig, "ml-kernel-r")


def diffusione():
    # dX = -X dt + sqrt(2) dW, dati = due gaussiane strette: p_t e score sono esatti
    medie, s0, T = np.array([-1.5, 1.5]), 0.25, 2.5

    def componenti(x, t):
        a = np.exp(-t)
        v = a**2 * s0**2 + 1 - a**2
        d = x[..., None] - a * medie
        w = 0.5 * np.exp(-d**2 / (2 * v)) / np.sqrt(2 * np.pi * v)
        return w, d, v

    def velocita(x, t):
        w, d, v = componenti(x, t)
        score = -(w * d).sum(-1) / w.sum(-1) / v
        return -x - score

    ts = np.linspace(0, T, 300)
    xs = np.linspace(-3.2, 3.2, 300)
    dens = np.array([componenti(xs, t)[0].sum(-1) for t in ts]).T
    fig, ax = new(5.6, 3.3)
    levels = np.linspace(0.03, 0.8, 12)
    ax.contourf(ts, xs, np.clip(dens, 0, 0.8), levels=levels, cmap=matplotlib.colors.LinearSegmentedColormap.from_list("p", ["#ece7da", C1]))
    x = np.linspace(-2.2, 2.2, 10)
    path = [x]
    h = -T / 2000
    t = T
    for _ in range(2000):  # RK2 all'indietro nel tempo
        mid = x + 0.5 * h * velocita(x, t)
        x = x + h * velocita(mid, t + 0.5 * h)
        t += h
        path.append(x)
    ax.plot(np.linspace(T, 0, 2001), np.array(path), color=INK, lw=1)
    ax.set(xlabel="$t$", ylabel="$x$", xlim=(0, T), ylim=(-3.2, 3.2))
    save(fig, "ml-diffusione-r")


if __name__ == "__main__":
    doppia_discesa(); discesa(); inizializzazione(); gaussiano(); diffusione()
