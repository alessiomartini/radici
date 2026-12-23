"""Figure del campo Logica e insiemi."""
from fig import *

# quoziente: f = fbar o pi
fig, ax = new(3.6, 2.6, blank=True)
for x, y, s in [(0, 2, "$M$"), (3, 2, "$N$"), (0, 0, r"$M/\!\sim$")]:
    ax.text(x, y, s, ha="center", va="center", fontsize=18)
arrow(ax, (0.45, 2), (2.55, 2)); ax.text(1.5, 2.22, "$f$", ha="center", fontsize=15)
arrow(ax, (0, 1.6), (0, 0.4)); ax.text(-0.28, 1.0, r"$\pi$", ha="center", fontsize=15)
arrow(ax, (0.45, 0.35), (2.7, 1.7), color=C1); ax.text(1.85, 0.75, r"$\bar f$", ha="center", fontsize=15, color=C1)
ax.set_xlim(-0.8, 3.5); ax.set_ylim(-0.5, 2.6)
save(fig, "lo-quozienti-r")

# diagonale di Cantor
fig, ax = new(4.2, 3.6, blank=True)
rows = ["14159", "71828", "41421", "73205", "23606"]
for n, digits in enumerate(rows):
    y = 5 - n
    ax.text(0, y, f"$r_{n + 1} = 0.$", ha="right", va="center")
    for j, d in enumerate(digits):
        diag = j == n
        ax.text(0.35 + 0.6 * j, y, d, ha="center", va="center", color=C3 if diag else INK)
        if diag:
            ax.add_patch(plt.Circle((0.35 + 0.6 * j, y), 0.27, fill=False, color=C3, lw=1.3))
    ax.text(0.35 + 0.6 * 5, y, "...", ha="center", va="center")
ax.plot([-1.3, 3.6], [0.35, 0.35], color=SOFT, lw=1.2)
ax.text(0, -0.3, "$y = 0.$", ha="right", va="center", color=C2)
for j, row in enumerate(rows):
    ax.text(0.35 + 0.6 * j, -0.3, "5" if row[j] == "4" else "4", ha="center", va="center", color=C2)
ax.text(0.35 + 0.6 * 5, -0.3, "...", ha="center", va="center", color=C2)
ax.set_xlim(-1.4, 3.7); ax.set_ylim(-0.8, 5.5)
save(fig, "lo-cantor-r")
