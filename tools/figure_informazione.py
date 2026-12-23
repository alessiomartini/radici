"""Figure di content/*/informazione.yaml. Uso: python tools/figure_informazione.py"""
from matplotlib.patches import Circle

from fig import *


def mutua():
    fig, ax = new(5.0, 3.2, blank=True)
    for x, color in ((0, C1), (1.5, C2)):
        ax.add_patch(Circle((x, 0), 1.2, fc=color, alpha=0.18, ec="none"))
        ax.add_patch(Circle((x, 0), 1.2, fc="none", ec=color, lw=2))
    ax.text(-0.5, 0, r"$H(X\mid Y)$", ha="center", va="center", fontsize=12)
    ax.text(0.75, 0, r"$I$", ha="center", va="center", fontsize=15)
    ax.text(2.0, 0, r"$H(Y\mid X)$", ha="center", va="center", fontsize=12)
    ax.text(-0.6, 1.3, r"$H(X)$", color=C1, ha="center")
    ax.text(2.1, 1.3, r"$H(Y)$", color=C2, ha="center")
    ax.set(xlim=(-1.35, 2.85), ylim=(-1.3, 1.6))
    save(fig, "in-mutua-r")


def huffman():
    fig, ax = new(5.6, 3.8, blank=True)
    node = {"1": (2.2, 4), "a": (0.6, 3), ".62": (3.4, 3), "b": (2.2, 2), ".35": (4.4, 2),
            "c": (3.4, 1), ".18": (5.4, 1), "d": (4.6, 0), "e": (6.2, 0)}
    label = {"1": "$1$", "a": "$a$\n$0.38$", ".62": "$0.62$", "b": "$b$\n$0.27$", ".35": "$0.35$",
             "c": "$c$\n$0.17$", ".18": "$0.18$", "d": "$d$\n$0.12$", "e": "$e$\n$0.06$"}
    for parent, left, right in (("1", "a", ".62"), (".62", "b", ".35"), (".35", "c", ".18"), (".18", "d", "e")):
        for bit, child, dx in ((0, left, -0.17), (1, right, 0.17)):
            a, b = np.array(node[parent]), np.array(node[child])
            u = (b - a) / np.linalg.norm(b - a)
            ax.plot(*np.array([a + 0.36 * u, b - 0.42 * u]).T, color=SOFT, lw=1.8)
            ax.text(*((a + b) / 2 + (dx, 0.08)), f"${bit}$", color=C3, ha="center", va="center", fontsize=12)
    for k, p in node.items():
        ax.text(*p, label[k], ha="center", va="center", color=C1 if k in "abcde" else INK, fontsize=12, linespacing=1.3)
    ax.set(xlim=(0, 6.8), ylim=(-0.45, 4.3))
    save(fig, "in-ex-huffman-r")


def bsc():
    f = np.linspace(1e-9, 1 - 1e-9, 400)
    C = 1 + f * np.log2(f) + (1 - f) * np.log2(1 - f)
    fig, ax = new(5.4, 3.2)
    ax.plot(f, C, color=C1)
    ax.plot([0.11, 0.11], [0, 0.5], ls=":", color=INK, lw=1.2); ax.plot([0, 0.11], [0.5, 0.5], ls=":", color=INK, lw=1.2)
    ax.plot(0.11, 0.5, "o", color=C3)
    ax.set(xlabel="$f$", ylabel="$C$", xlim=(0, 1), ylim=(0, 1.05))
    ax.set_xticks([0, 0.11, 0.5, 1], ["0", "0.11", "0.5", "1"])
    save(fig, "in-ex-bsc-r")


def stima():
    rng = np.random.default_rng(1)
    K, T = 8, 200000
    N = np.array([30, 50, 80, 120, 200, 320, 500, 800])
    bias = []
    for n in N:
        q = rng.multinomial(n, np.ones(K) / K, size=T) / n
        bias.append(-np.where(q > 0, q * np.log(np.where(q > 0, q, 1)), 0).sum(1).mean() - np.log(K))
    x = np.geomspace(N[0], N[-1], 200)
    fig, ax = new(5.4, 3.2)
    ax.plot(x, -(K - 1) / (2 * x), ls="--", color=INK, lw=1.4, label=r"$-(K-1)/2N$")
    ax.plot(N, bias, "o", color=C3, label=r"$E[\hat H]-H$")
    ax.axhline(0, color=INK, lw=0.8, ls=":")
    ax.set_xscale("log"); ax.set(xlabel="$N$", xlim=(27, 900))
    ax.set_xticks([30, 100, 300, 800], ["30", "100", "300", "800"]); ax.minorticks_off()
    ax.legend(frameon=False, fontsize=11, loc="lower right")
    save(fig, "in-ex-stima-r")


def chsh():
    th = np.linspace(0, np.pi / 2, 300)
    fig, ax = new(5.4, 3.2)
    ax.plot(th, 2 * np.sqrt(1 + np.sin(2 * th) ** 2), color=C1)
    ax.axhline(2, color=INK, lw=1.2, ls=":"); ax.axhline(2 * np.sqrt(2), color=C3, lw=1.2, ls="--")
    ax.set(xlabel=r"$\theta$", ylabel=r"$S_{\max}$", xlim=(0, np.pi / 2), ylim=(1.8, 3.0))
    ax.set_xticks([0, np.pi / 4, np.pi / 2], ["0", r"$\pi/4$", r"$\pi/2$"])
    ax.set_yticks([2, 2.4, 2 * np.sqrt(2)], ["2", "2.4", r"$2\sqrt{2}$"])
    save(fig, "in-ex-chsh-r")


def tre_qubit():
    p = np.linspace(0, 0.65, 300)
    L = lambda q: 3 * q**2 - 2 * q**3
    fig, ax = new(5.4, 3.3)
    ax.plot(p, p, ls="--", color=INK, lw=1.4, label="$p$")
    ax.plot(p, L(p), color=C1, label="$p_L^{(1)}$")
    ax.plot(p, L(L(p)), color=C2, label="$p_L^{(2)}$")
    ax.plot(0.5, 0.5, "o", color=C3)
    ax.set(xlabel="$p$", xlim=(0, 0.65), ylim=(0, 0.75))
    ax.legend(frameon=False, fontsize=11)
    save(fig, "in-ex-tre-qubit-r")


for draw in (mutua, huffman, bsc, stima, chsh, tre_qubit):
    draw()
