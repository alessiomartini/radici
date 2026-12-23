"""Figure di content/*/equazioni-differenziali.yaml. Uso: python tools/figure_equazioni-differenziali.py"""
from fig import *


def gibbs():
    x = np.linspace(-1.2, 1.2, 4000)
    fig, ax = new(5.6, 3.3)
    ax.plot([x[0], 0, 0, x[-1]], [-1, -1, 1, 1], color=SOFT, lw=2)
    for N, color in ((7, C2), (23, C4), (79, C1)):
        k = np.arange(1, N + 1, 2)
        ax.plot(x, 4 / np.pi * (np.sin(np.outer(x, k)) / k).sum(1), color=color, lw=1.3, label=f"$N={N}$")
    ax.axhline(1.179, color=C3, ls="--", lw=1.2)
    ax.text(-1.05, 1.24, "$1.179$", color=C3)
    ax.legend(frameon=False, fontsize=11, loc="lower right")
    ax.set(xlabel="$x$", ylabel="$S_N$", ylim=(-1.4, 1.45), xlim=(-1.2, 1.2))
    save(fig, "ed-serie-fourier-r")


def green():
    x = np.linspace(0, 1, 401)
    fig, ax = new(5.4, 3.1)
    for y, color in ((0.2, C2), (0.5, C1), (0.8, C4)):
        ax.plot(x, np.minimum(x, y) * (1 - np.maximum(x, y)), color=color)
        ax.plot([y, y], [0, y * (1 - y)], color=color, lw=0.9, ls=":")
        ax.text(y, y * (1 - y) + 0.012, f"$y={y}$", color=color, ha="center")
    ax.set(xlabel="$x$", ylabel="$G(x,y)$", xlim=(0, 1), ylim=(0, 0.29))
    save(fig, "ed-ex-green-intervallo-r")


def sbarra():
    x = np.linspace(0, 1, 600)
    k = np.arange(1, 800, 2)
    fig, ax = new(5.6, 3.3)
    for s, color in ((0.01, C2), (0.1, C4), (0.5, C1), (np.log(400 / (10 * np.pi)), C3)):
        u = (400 / (np.pi * k) * np.sin(np.pi * np.outer(x, k)) * np.exp(-k**2 * s)).sum(1)
        ax.plot(x, u, color=color)
        label = r"$t/\tau=%s$" % (f"{s:.2f}" if s < 1 else f"{s:.1f}")
        i = 48 if s == 0.01 else 300
        ax.text(x[i], u[i] + 3 if i == 300 else 104, label, color=color, ha="center", va="bottom", fontsize=11)
    ax.set(xlabel="$x/L$", ylabel="$u$ (°C)", xlim=(0, 1), ylim=(0, 112))
    save(fig, "ed-ex-sbarra-r")


def burgers():
    ts = np.sqrt(np.e / 2)
    fig, ax = new(5.6, 3.5)
    for xi in np.linspace(-2, 3, 26):
        t = np.array([0, 2.0])
        ax.plot(xi + np.exp(-xi**2) * t, t, color=C2, lw=1)
    ax.plot(np.sqrt(2), ts, "o", color=C3, ms=8, zorder=5)
    ax.axhline(ts, color=C3, lw=1, ls="--")
    ax.text(3.2, ts + 0.05, "$t^*$", color=C3)
    ax.set(xlabel="$x$", ylabel="$t$", xlim=(-2, 3.4), ylim=(0, 2))
    save(fig, "ed-ex-burgers-r")


def fft():
    fs, N = 1000, 200
    t = np.arange(N) / fs
    s = np.sin(2 * np.pi * 102.5 * t) + 0.01 * np.sin(2 * np.pi * 140 * t)
    fig, ax = new(5.6, 3.3)
    for w, color, label in ((np.ones(N), C2, "rect"), (0.5 - 0.5 * np.cos(2 * np.pi * np.arange(N) / N), C1, "Hann")):
        A = 2 * np.abs(np.fft.rfft(s * w)) / w.sum()
        ax.semilogy(np.fft.rfftfreq(N, 1 / fs), A, "o-", color=color, ms=4, lw=1.2, label=label)
    ax.axvline(140, color=C3, lw=1, ls=":")
    ax.text(141, 0.5, "$140$", color=C3)
    ax.legend(frameon=False, fontsize=11)
    ax.set(xlabel=r"$f$ (Hz)", ylabel="$A$", xlim=(60, 200), ylim=(1e-4, 2))
    ax.minorticks_off()
    save(fig, "ed-ex-fft-r")


for f in (gibbs, green, sbarra, burgers, fft):
    f()
