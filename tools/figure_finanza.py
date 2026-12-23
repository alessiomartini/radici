"""Figure di content/*/finanza.yaml. Uso: python tools/figure_finanza.py"""
from math import erf, gamma, pi

from fig import *

N = np.vectorize(lambda x: 0.5 * (1 + erf(x / 2**0.5)))


def call(S, K, T, r, s):
    d1 = (np.log(S / K) + (r + s * s / 2) * T) / (s * np.sqrt(T))
    return S * N(d1) - K * np.exp(-r * T) * N(d1 - s * np.sqrt(T))


def binomiale():
    S, K, T, r, s = 100, 100, 0.5, 0.04, 0.2
    exact = call(S, K, T, r, s)
    Ms = np.arange(5, 101)
    err = []
    for M in Ms:
        dt = T / M; u = np.exp(s * np.sqrt(dt)); q = (np.exp(r * dt) - 1 / u) / (u - 1 / u)
        V = np.maximum(S * u ** (M - 2.0 * np.arange(M + 1)) - K, 0)
        for _ in range(M):
            V = np.exp(-r * dt) * (q * V[:-1] + (1 - q) * V[1:])
        err.append(V[0] - exact)
    err = np.array(err)
    fig, ax = new(5.6, 3.2)
    for parity, color in ((0, C2), (1, C3)):
        m = Ms % 2 == parity
        ax.plot(Ms[m], err[m], ".", color=color, ms=5)
    ax.plot([], [], ".", color=C2, label="$N=2k$"); ax.plot([], [], ".", color=C3, label="$N=2k+1$")
    ax.legend(frameon=False, fontsize=11)
    ax.axhline(0, color=INK, lw=0.8, ls=":")
    ax.set(xlabel="$N$", ylabel=r"$C_N-C_{BS}$", xlim=(0, 100))
    save(fig, "fi-binomiale-r")


def smile():
    S, T, r = 100.0, 0.5, 0.0
    w, F, s = (0.85, 0.15), (103.0, 83.0), (0.15, 0.30)  # media 0.85*103 + 0.15*83 = 100
    x = np.linspace(55, 145, 400)
    ln = lambda x, f, v: np.exp(-(np.log(x / f) + v * v * T / 2) ** 2 / (2 * v * v * T)) / (x * v * np.sqrt(2 * pi * T))
    dens = sum(a * ln(x, f, v) for a, f, v in zip(w, F, s))
    K = np.linspace(75, 125, 101)
    price = sum(a * call(f, K, T, r, v) for a, f, v in zip(w, F, s))
    lo, hi = np.full_like(K, 0.01), np.full_like(K, 1.0)
    for _ in range(50):  # bisezione
        mid = (lo + hi) / 2; below = call(S, K, T, r, mid) < price
        lo, hi = np.where(below, mid, lo), np.where(below, hi, mid)
    atm = lo[50]
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.4, 3.0))
    a.plot(x, dens, color=C1); a.plot(x, ln(x, S, atm), "--", color=C2)
    a.set(xlabel="$S_T$", ylabel="$q_T$", xlim=(55, 145), yticks=[])
    b.plot(K, lo, color=C3)
    b.set(xlabel="$K$", ylabel=r"$\sigma_{\mathrm{imp}}$", xlim=(75, 125))
    fig.tight_layout(w_pad=2)
    save(fig, "fi-smile-r")


def markowitz():
    m1 = np.linspace(0.04, 0.06, 50); m2 = 0.06; s1, s2 = 0.2, 0.22
    fig, ax = new(5.6, 3.2)
    for rho, color in ((0.9, C3), (0.0, C2)):
        a = m1 / s1**2 - rho * m2 / (s1 * s2); b = m2 / s2**2 - rho * m1 / (s1 * s2)
        ax.plot(m1, a / (a + b), color=color, label=rf"$\rho={rho:g}$")
    for y in (0, 1):
        ax.axhline(y, color=INK, lw=0.8, ls=":")
    ax.legend(frameon=False, fontsize=11)
    ax.set(xlabel=r"$\mu_1$", ylabel="$w_1$", xlim=(0.04, 0.06), xticks=[0.04, 0.045, 0.05, 0.055, 0.06])
    save(fig, "fi-ex-markowitz-r")


def kelly():
    p = 0.6
    f = np.linspace(0, 0.55, 300)
    g = lambda f: p * np.log(1 + f) + (1 - p) * np.log(1 - f)
    fig, ax = new(5.6, 3.2)
    ax.plot(f, g(f), color=C1)
    ax.axhline(0, color=INK, lw=0.8, ls=":")
    for x, label, color in ((0.2, "$f^*$", C4), (0.4, "$2f^*$", C3)):
        ax.plot([x, x], [0, g(x)], "--", color=color, lw=1.2); ax.plot(x, g(x), "o", color=color, ms=6)
        ax.text(x + 0.008, g(x) + 0.0065, label, ha="left", color=color)
    ax.set(xlabel="$f$", ylabel="$g(f)$", xlim=(0, 0.55), ylim=(-0.055, 0.032))
    save(fig, "fi-ex-kelly-r")


def var_code():
    x = np.linspace(-6, 6, 600)
    nu = 4; sc = np.sqrt((nu - 2) / nu)
    t = gamma((nu + 1) / 2) / (np.sqrt(nu * pi) * gamma(nu / 2)) * (1 + (x / sc) ** 2 / nu) ** (-(nu + 1) / 2) / sc
    fig, ax = new(5.6, 3.3)
    ax.plot(x, np.exp(-x * x / 2) / np.sqrt(2 * pi), color=C2, label=r"$\mathcal{N}(0,1)$")
    ax.plot(x, t, color=C3, label=r"$t_4/\sqrt{2}$")
    ax.axvline(2.326, color=C2, ls="--", lw=1.2); ax.axvline(2.649, color=C3, ls="--", lw=1.2)
    ax.set_yscale("log"); ax.set(xlabel=r"$L/\sigma$", xlim=(-6, 6), ylim=(1e-5, 1.5))
    ax.legend(frameon=False, fontsize=11, loc="upper left")
    save(fig, "fi-ex-var-r")


binomiale(); smile(); markowitz(); kelly(); var_code()
