"""Figure del campo Argomenti di ricerca di Schuller."""
from fig import *

# struttura di Dirac con accumulo, resistenza e porta
fig, ax = new(5.2, 3.0, blank=True)


def box(x, y, s, color):
    ax.text(x, y, s, ha="center", va="center", fontsize=17, color=color,
            bbox=dict(boxstyle="round,pad=0.5", fc="none", ec=color, lw=1.8))


box(0, 1, "$H$", C1); box(3, 1, r"$\mathcal{D}$", INK); box(6, 1, "$R$", C3); box(3, -1.2, "$P$", C2)
for a, b in [((0.55, 1), (2.45, 1)), ((3.55, 1), (5.45, 1)), ((3, 0.45), (3, -0.65))]:
    ax.plot(*zip(a, b), color=INK, lw=1.8)
ax.text(1.5, 1.25, "$e_S$", ha="center"); ax.text(1.5, 0.6, "$f_S$", ha="center")
ax.text(4.5, 1.25, "$e_R$", ha="center"); ax.text(4.5, 0.6, "$f_R$", ha="center")
ax.text(2.65, -0.15, "$e_P$", ha="center"); ax.text(3.4, -0.15, "$f_P$", ha="center")
ax.set_xlim(-0.8, 6.8); ax.set_ylim(-1.9, 1.8)
save(fig, "rs-ph-sistema-r")

# linea di trasmissione
fig, ax = new(5.6, 2.4, blank=True)
for y in (0, 1.4):
    ax.plot([0, 6], [y, y], color=INK, lw=2.2)
    for x in (0, 6):
        ax.plot(x, y, "o", color=INK, ms=5)
ax.text(3, 0.7, r"$q(z,t),\ \ \varphi(z,t)$", ha="center", va="center")
for x, lab in [(0, "0"), (6, r"\ell")]:
    arrow(ax, (x, 0.18), (x, 1.22), color=C2)
    ax.text(x + (-0.2 if x == 0 else 0.2), 0.7, f"$V({lab})$", ha="right" if x == 0 else "left", va="center", color=C2)
    arrow(ax, (x + 0.2 if x == 0 else x - 1.0, 1.65), (x + 1.0 if x == 0 else x - 0.2, 1.65), color=C3)
    ax.text(x + (0.6 if x == 0 else -0.6), 1.9, f"$I({lab})$", ha="center", color=C3)
    ax.text(x, -0.4, f"$z={lab}$", ha="center")
ax.set_xlim(-1.3, 7.3); ax.set_ylim(-0.6, 2.3)
save(fig, "rs-stokes-dirac-r")

# superfici omega = 1 del cristallo uniassiale (anisotropia esagerata)
eo, ee = 2.75, 1.5
fig, ax = new(4.6, 4.0, blank=True)
t = np.linspace(0, 2 * np.pi, 400)
ax.plot(np.sqrt(eo) * np.cos(t), np.sqrt(eo) * np.sin(t), color=C2)
ax.plot(np.sqrt(ee) * np.cos(t), np.sqrt(eo) * np.sin(t), color=C1)
arrow(ax, (0, 0), (2.25, 0), lw=1.1); ax.text(2.35, 0, r"$k_\perp$", va="center")
arrow(ax, (0, 0), (0, 2.25), lw=1.1); ax.text(0, 2.35, "$k_z$", ha="center")
th = np.radians(48)
kmod = 1 / np.sqrt(np.sin(th) ** 2 / ee + np.cos(th) ** 2 / eo)
k = kmod * np.array([np.sin(th), np.cos(th)])
arrow(ax, (0, 0), tuple(k), color=C3); ax.text(k[0] * 0.45 - 0.2, k[1] * 0.45 + 0.1, "$k$", color=C3)
n = np.array([k[0] / ee, k[1] / eo]); n /= np.linalg.norm(n)
arrow(ax, tuple(k), tuple(k + 0.9 * n), color=C4); ax.text(*(k + 1.08 * n), r"$\partial\omega/\partial k$", color=C4, va="center")
ax.text(-1.45, -1.55, "$o$", color=C2, fontsize=15); ax.text(-0.75, -0.75, "$e$", color=C1, fontsize=15)
ax.set_xlim(-2.0, 2.9); ax.set_ylim(-2.0, 2.6)
save(fig, "rs-ex-birifrangenza-r")
