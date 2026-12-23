"""Figure del campo Giochi, economia, moneta. Uso: python tools/figure_giochi-economia.py"""
from fig import *
from scipy.integrate import solve_ivp


def best_response():
    fig, ax = new(3.8, 3.6)
    s = 2 / 3
    ax.plot([0, 0, 1, 1], [0, s, s, 1], color=C1, lw=2.6, label=r"$p\in BR_1(q)$")
    ax.plot([0, s, s, 1], [0, 0, 1, 1], color=C2, lw=2, ls="--", label=r"$q\in BR_2(p)$")
    ax.plot([0, s, 1], [0, s, 1], "o", color=C3, ms=9, zorder=5)
    ax.set_xlim(-0.05, 1.05); ax.set_ylim(-0.05, 1.05); ax.set_aspect("equal")
    ax.set_xticks([0, s, 1], ["0", "2/3", "1"]); ax.set_yticks([0, s, 1], ["0", "2/3", "1"])
    ax.set_xlabel("$p$"); ax.set_ylabel("$q$", rotation=0)
    ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.02), ncol=2)
    save(fig, "ge-esistenza-r")


def hawk_dove():
    fig, ax = new(5, 2.8)
    p = np.linspace(0, 1, 300)
    f = lambda x: 3 * x * (1 - x) * (2 / 3 - x)
    ax.plot(p, f(p)); ax.axhline(0, color=SOFT, lw=1)
    for a, b in ((0.22, 0.34), (0.42, 0.54), (0.95, 0.84)):
        arrow(ax, (a, 0), (b, 0), color=C3)
    ax.plot([2 / 3], [0], "o", color=INK, ms=9, zorder=5)
    ax.plot([0, 1], [0, 0], "o", mfc="white", mec=INK, ms=9, zorder=5, clip_on=False)
    ax.set_xlim(0, 1); ax.set_xticks([0, 2 / 3, 1], ["0", "2/3", "1"])
    ax.set_xlabel("$p$"); ax.set_ylabel(r"$\dot p$", rotation=0, labelpad=10)
    save(fig, "ge-ex-falco-colomba-r")


CORN = np.array([[0.5, np.sqrt(3) / 2], [0, 0], [1, 0]])


def flow(ax, A, x0, T, color, at):
    f = lambda t, x: x * (A @ x - x @ A @ x)
    s = solve_ivp(f, (0, T), x0, rtol=1e-9, atol=1e-11, dense_output=True)
    t = np.linspace(0, T, 3000)
    xy = s.sol(t).T @ CORN
    ax.plot(*xy.T, color=color, lw=1.4)
    i = int(at * len(t))
    arrow(ax, xy[i], xy[i + 8], color=color, lw=1.4)


def simplex():
    fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.4))
    rps = np.array([[0, -1, 1], [1, 0, -1], [-1, 1, 0]], float)
    zee = np.array([[0, 6, -4], [-3, 0, 5], [-1, 3, 0]], float)
    for ax in axs:
        ax.axis("off"); ax.set_aspect("equal")
        ax.plot(*np.vstack([CORN, CORN[:1]]).T, color=INK, lw=1)
        for k, (dx, dy, ha) in enumerate(((0, 0.05, "center"), (-0.04, -0.06, "right"), (0.04, -0.06, "left"))):
            ax.text(CORN[k][0] + dx, CORN[k][1] + dy, f"${k + 1}$", ha=ha, va="center")
        ax.plot(*(np.ones(3) / 3 @ CORN), "o", color=INK, ms=7, zorder=5)
    for k, a in enumerate((0.45, 0.55, 0.68)):
        x0 = np.array([a, (1 - a) / 2, (1 - a) / 2])
        flow(axs[0], rps, x0, {0: 11.5, 1: 12, 2: 13}[k], (C2, C1, C4)[k], 0.1)
    for x0, c, at in (([0.33, 0.55, 0.12], C2, 0.03), ([0.12, 0.33, 0.55], C1, 0.02), ([0.45, 0.12, 0.43], C4, 0.02)):
        flow(axs[1], zee, np.array(x0), 25, c, at)
    flow(axs[1], zee, np.array([0.55, 0.4, 0.05]), 12, C3, 0.04)
    axs[1].plot(*CORN[0], "o", color=C3, ms=8, zorder=5)
    save(fig, "ge-ess-stabilita-r")


def surplus():
    fig, ax = new(4.8, 3.2)
    q = np.linspace(0, 6, 200)
    d, s = 5 - 0.7 * q, 1 + 0.3 * q
    qs, ps = 4, 2.2
    ax.fill_between(q[q <= qs], ps, d[q <= qs], color=C1, alpha=0.25, lw=0)
    ax.fill_between(q[q <= qs], s[q <= qs], ps, color=C2, alpha=0.25, lw=0)
    ax.plot(q, d, color=C1); ax.plot(q, s, color=C2)
    ax.plot([0, qs, qs], [ps, ps, 0], color=INK, lw=1, ls=":")
    ax.plot([qs], [ps], "o", color=INK, ms=7)
    ax.text(6.1, d[-1], "$u'(q)$", va="center"); ax.text(6.1, s[-1], "$c'(q)$", va="center")
    ax.set_xlim(0, 6); ax.set_ylim(0, 5.3)
    ax.set_xticks([qs], ["$q^*$"]); ax.set_yticks([ps], ["$p^*$"])
    ax.set_xlabel("$q$")
    save(fig, "ge-prezzi-r")


if __name__ == "__main__":
    best_response(); hawk_dove(); simplex(); surplus()
