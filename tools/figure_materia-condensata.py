"""Figure di content/*/materia-condensata.yaml. Uso: python tools/figure_materia-condensata.py"""
from fig import *
from matplotlib.patches import Polygon, Rectangle


def punto(ax, p, pieno=True, color=INK, ms=8):
    ax.plot(*p, "o", ms=ms, color=color, mfc=color if pieno else "white", zorder=3)


def bande():
    fig, ax = new(4.6, 3.6)
    n = np.arange(-6, 7)
    k = np.linspace(-1, 1, 401)  # k in unità di pi/a, energie in unità di hbar^2 (pi/a)^2 / 2m
    E = []
    for x in k:
        h = np.diag((x + 2 * n) ** 2.0) + 0.35 * (np.eye(13, k=1) + np.eye(13, k=-1))
        E.append(np.linalg.eigvalsh(h)[:3])
    for m in (-2, 0, 2):
        ax.plot(k, (k + m) ** 2, "--", color=SOFT, lw=1.2)
    ax.plot(k, np.array(E), color=C1)
    ax.set(xlim=(-1, 1), ylim=(-0.3, 7))
    ax.set_xticks([-1, 0, 1], [r"$-\pi/a$", "0", r"$\pi/a$"])
    ax.set_yticks([])
    ax.set_ylabel(r"$E$", rotation=0, labelpad=10)
    lo, hi = E[-1][0], E[-1][1]
    arrow(ax, (0.8, lo), (0.8, hi), C3, 1.2)
    arrow(ax, (0.8, hi), (0.8, lo), C3, 1.2)
    ax.text(0.76, (lo + hi) / 2, r"$2|V_G|$", ha="right", va="center", fontsize=11)
    save(fig, "mc-bande-r")


def grafene():
    fig, ax = new(4.4, 3.6, blank=True)
    d = [np.array([1, 0]), np.array([-0.5, 3**0.5 / 2]), np.array([-0.5, -(3**0.5) / 2])]
    a1, a2 = d[0] - d[1], d[0] - d[2]
    celle = [i * a1 + j * a2 for i in range(-2, 3) for j in range(-2, 3)]
    visibile = lambda p: -2.7 < p[0] < 3.2 and abs(p[1]) < 2.3
    for A in celle:
        for x in d:
            if visibile(A) and visibile(A + x):
                ax.plot(*zip(A, A + x), color=SOFT, lw=1.5)
        if visibile(A):
            punto(ax, A)
        for x in d:
            if visibile(A + x):
                punto(ax, A + x, pieno=False)
    for x, s, off in zip(d, (r"$\delta_1$", r"$\delta_2$", r"$\delta_3$"), ((0, 0.24), (0.3, 0.08), (0.3, -0.08))):
        arrow(ax, (0, 0), x * 0.9, C3, 2)
        m = x * 0.5 + np.array(off)
        ax.text(*m, s, ha="center", va="center", color=C3, zorder=4)
    save(fig, "mc-ex-grafene")


def fononi():
    fig, ax = new(4.8, 3.2)
    K, M1, M2 = 1.0, 1.0, 2.0
    k = np.linspace(-np.pi, np.pi, 401)
    s = 1 / M1 + 1 / M2
    r = np.sqrt(s**2 - 4 * np.sin(k / 2) ** 2 / (M1 * M2))
    ax.plot(k, np.sqrt(K * (s + r)), color=C3)
    ax.plot(k, np.sqrt(K * (s - r)), color=C1)
    m = 2 / (1 / M1 + 1 / M2)  # massa di confronto: catena monoatomica
    for segno in (1, -1):
        ax.plot(k, np.sqrt(2 * K / m * (1 + segno * np.cos(k / 2))), "--", color=SOFT, lw=1.2)
    ax.set(xlim=(-np.pi, np.pi), ylim=(0, 2.1))
    ax.set_xticks([-np.pi, 0, np.pi], [r"$-\pi/a$", "0", r"$\pi/a$"])
    ax.set_yticks([np.sqrt(2 * K / M2), np.sqrt(2 * K / M1), np.sqrt(2 * K * s)],
                  [r"$\sqrt{2K/M_2}$", r"$\sqrt{2K/M_1}$", r"$\omega_+(0)$"])
    ax.tick_params(labelsize=11)
    ax.set_title(r"$\omega(k),\ \ M_2=2M_1$", fontsize=12)
    save(fig, "mc-ex-fononi-r")


def bogoliubov():
    fig, ax = new(4.6, 3.2)
    k = np.linspace(0, 3, 300)  # k in unità di sqrt(m gn)/hbar, energie in unità di gn
    e = k**2 / 2
    ax.plot(k, np.sqrt(e * (e + 2)), color=C1, label=r"$E_k$")
    ax.plot(k, k, "--", color=C3, lw=1.5, label=r"$\hbar ck$")
    ax.plot(k, e + 1, ":", color=C2, lw=1.8, label=r"$\varepsilon_k+gn$")
    ax.set(xlim=(0, 3), ylim=(0, 5.5))
    ax.set_xticks([0, 1, 2, 3])
    ax.set_yticks([0, 1], ["0", r"$gn$"])
    ax.set_xlabel(r"$\hbar k/\sqrt{mgn}$")
    ax.legend(frameon=False, loc="upper left")
    save(fig, "mc-ex-bogoliubov-r")


def ssh():
    fig, ax = new(6.0, 1.3, blank=True)
    x = np.array([0, 0.7, 1.9, 2.6, 3.8, 4.5, 5.7, 6.4])
    for i in range(7):
        ax.plot(x[i:i + 2], [0, 0], color=INK if i % 2 == 0 else C1, lw=1.5 if i % 2 == 0 else 5)
    for i, p in enumerate(x):
        punto(ax, (p, 0), pieno=i % 2 == 0)
        ax.text(p, -0.38, "$A$" if i % 2 == 0 else "$B$", ha="center", va="center", fontsize=11)
    ax.add_patch(Rectangle((1.65, -0.18), 1.2, 0.36, fill=False, ec=C2, lw=1.2))
    ax.text(2.25, 0.32, "$v$", ha="center")
    ax.text(3.2, 0.32, "$w$", ha="center")
    for p in (-0.55, 6.95):
        ax.text(p, 0, " ", ha="center")
    ax.set(xlim=(-0.4, 6.8), ylim=(-0.6, 0.6))
    save(fig, "mc-ex-ssh")

    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 3.0), gridspec_kw={"wspace": 0.35})
    N = 20

    def diag(v, w=1.0):
        t = [v if i % 2 == 0 else w for i in range(2 * N - 1)]
        return np.linalg.eigh(np.diag(t, 1) + np.diag(t, -1))

    r = np.linspace(0, 2, 201)
    E = np.array([diag(v)[0] for v in r])
    a.plot(r, E, color=SOFT, lw=0.7)
    a.plot(r, E[:, N - 1:N + 1], color=C3, lw=1.8)
    a.axvline(1, color=INK, lw=0.8, ls=":")
    a.set(xlim=(0, 2), xlabel=r"$v/w$")
    a.set_ylabel(r"$E/w$")
    n = np.arange(8)
    psi = 0.5 ** n * np.sqrt(1 - 0.25)
    b.bar(n + 1, psi, color=C1, width=0.6)
    b.set(xlabel=r"$n$", xlim=(0.4, 8.6), xticks=range(1, 9))
    b.set_title(r"$|\psi_{nA}|,\ v/w=1/2$", fontsize=12)
    save(fig, "mc-ex-ssh-r")


def torico():
    fig, ax = new(3.8, 3.6, blank=True)
    for i in range(5):
        ax.plot([-0.4, 4.4], [i, i], color=SOFT, lw=1.2)
        ax.plot([i, i], [-0.4, 4.4], color=SOFT, lw=1.2)
    for i in range(4):
        for j in range(5):
            punto(ax, (i + 0.5, j), ms=5)
            punto(ax, (j, i + 0.5), ms=5)
    s = (1, 3)
    for dx, dy in ((0.5, 0), (-0.5, 0), (0, 0.5), (0, -0.5)):
        ax.plot([s[0], s[0] + 2 * dx], [s[1], s[1] + 2 * dy], color=C3, lw=3)
        punto(ax, (s[0] + dx, s[1] + dy), color=C3, ms=8)
    ax.add_patch(Polygon([(2, 1), (3, 1), (3, 2), (2, 2)], fill=False, ec=C2, lw=3, zorder=2))
    for p in ((2.5, 1), (3, 1.5), (2.5, 2), (2, 1.5)):
        punto(ax, p, color=C2, ms=8)
    ax.text(1.28, 3.3, r"$A_s$", color=C3)
    ax.text(2.5, 1.5, r"$B_p$", color=C2, ha="center", va="center")
    save(fig, "mc-ex-toric")


if __name__ == "__main__":
    bande()
    grafene()
    fononi()
    bogoliubov()
    ssh()
    torico()
