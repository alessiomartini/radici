"""Figure di content/*/meccanica-classica.yaml. Uso: python tools/figure_meccanica-classica.py"""
from fig import *


def legendre():
    fig, ax = new(5.2, 3.6)
    v = np.linspace(-0.6, 2.6, 200)
    f = lambda x: 0.5 * x**2 + 0.6
    for a in np.linspace(-0.3, 2.3, 9):
        ax.plot(v, f(a) + a * (v - a), color=SOFT, lw=0.8)
    ax.plot(v, f(v), color=C1, lw=2.6)
    a = 1.7
    ax.plot(v, f(a) + a * (v - a), color=C2)
    ax.plot([a], [f(a)], "o", color=C2)
    h = a * a - f(a)
    arrow(ax, (-0.12, 0), (-0.12, -h), C3); arrow(ax, (-0.12, -h), (-0.12, 0), C3)
    ax.text(-0.2, -h / 2, "$h(p)$", color=C3, ha="right", va="center")
    ax.text(2.45, f(2.45) + .1, "$f(v)$", color=C1, ha="right"); ax.text(2.62, f(a) + a * .9 - .25, "$p$", color=C2)
    ax.plot([a, a], [0, f(a)], ":", color=INK, lw=1); ax.text(a, -0.12, "$v(p)$", ha="center", va="top")
    ax.spines["left"].set_position("zero"); ax.spines["bottom"].set_position("zero")
    ax.set(xticks=[], yticks=[], xlim=(-0.7, 2.8), ylim=(-1.3, 4))
    save(fig, "cm-legendre-geometria-r")


legendre()


def poisson_flusso():
    fig, ax = new(4.6, 4.2, blank=True)
    g = lambda q, p: q**2 / 4 + p**2  # curve di livello: ellissi
    t = np.linspace(0, 2 * np.pi, 300)
    for r in (0.5, 1.0, 1.5):
        ax.plot(2 * r * np.cos(t), r * np.sin(t), color=SOFT, lw=1.2)
    r, a = 1.0, 0.9
    q, p = 2 * r * np.cos(a), r * np.sin(a)
    grad = np.array([q / 2, 2 * p]); grad = 0.8 * grad / np.linalg.norm(grad)
    X = np.array([grad[1], -grad[0]])  # (dg/dp, -dg/dq): gradiente ruotato di 90 gradi in senso orario
    P = np.array([q, p])
    arrow(ax, P, P + grad, C3); arrow(ax, P, P + X, C2)
    u, v, s = grad / 8, X / 8, P  # angolo retto
    ax.plot(*zip(s + u, s + u + v, s + v), color=INK, lw=0.9)
    ax.plot(*P, "o", color=INK, ms=5)
    ax.text(*(P + grad * 1.2), r"$\nabla g$", color=C3, ha="center", va="bottom")
    ax.text(*(P + X * 1.1 + [0.05, 0]), "$X_g$", color=C2, ha="left", va="center")
    for r in (0.5, 1.0, 1.5):  # verso del flusso (orario)
        for a in (np.pi * 1.25, np.pi * 1.75) if r == 1.0 else (np.pi * 1.5,):
            pt = lambda b: (2 * r * np.cos(b), r * np.sin(b))
            arrow(ax, pt(a + 0.06), pt(a - 0.06), C1, lw=1.5)
    arrow(ax, (-3.4, 0), (3.5, 0), lw=0.9); arrow(ax, (0, -1.8), (0, 2.0), lw=0.9)
    ax.text(3.55, 0, "$q$", va="center"); ax.text(0, 2.05, "$p$", ha="center", va="bottom")
    ax.text(-3.0, -1.45, "$g=c$")
    ax.set(xlim=(-3.6, 3.9), ylim=(-2.0, 2.4))
    save(fig, "cm-poisson-flusso-r")


def liouville():
    fig, ax = new(5.6, 3.6, blank=True)
    # pendolo H = p^2/2 - cos q
    Q, Pm = np.meshgrid(np.linspace(-np.pi, np.pi, 300), np.linspace(-2.4, 2.4, 300))
    H = Pm**2 / 2 - np.cos(Q)
    ax.contour(Q, Pm, H, levels=[-0.6, -0.1, 0.5, 1.8], colors=SOFT, linewidths=1, linestyles="solid")
    ax.contour(Q, Pm, H, levels=[1.0], colors=INK, linewidths=1, linestyles="dashed")
    t = np.linspace(0, 2 * np.pi, 2000)
    z = np.array([1.8 + 0.45 * np.cos(t), 0.45 * np.sin(t)])
    area = lambda z: 0.5 * abs(np.dot(z[0], np.roll(z[1], 1)) - np.dot(z[1], np.roll(z[0], 1)))
    a0, dt = area(z), 0.01
    for n in range(3):
        ax.fill(*z, color=[C1, C2, C3][n], alpha=0.45, lw=0)
        ax.plot(*np.c_[z, z[:, :1]], color=[C1, C2, C3][n], lw=1.6)
        c = z.mean(axis=1)
        ax.text(*(c + c / np.linalg.norm(c) * 0.85 + [0, 0.3 if n == 0 else 0]), f"$t_{n}$", color=[C1, C2, C3][n], ha="center", va="center")
        for _ in range(150):  # leapfrog (simplettico)
            z[1] -= 0.5 * dt * np.sin(z[0]); z[0] += dt * z[1]; z[1] -= 0.5 * dt * np.sin(z[0])
        assert abs(area(z) / a0 - 1) < 1e-2
    arrow(ax, (-3.4, 0), (3.5, 0), lw=0.9); arrow(ax, (0, -2.5), (0, 2.6), lw=0.9)
    ax.text(3.55, 0, "$q$", va="center"); ax.text(0, 2.65, "$p$", ha="center", va="bottom")
    ax.set(xlim=(-3.6, 3.9), ylim=(-2.7, 3.0))
    save(fig, "cm-liouville-r")


def binet():
    fig, ax = new(5.2, 3.8, blank=True)
    t = np.linspace(-np.pi, np.pi, 4000)
    for e, c, lab, pos in ((0, SOFT, "$e=0$", (-1.3, 0.2)), (0.6, C1, "$e<1$", (-2.5, 1.15)),
                           (1.0, C2, "$e=1$", (-2.6, 2.05)), (1.5, C3, "$e>1$", (0.05, 2.25))):
        d = 1 + e * np.cos(t)
        r = np.where(d > 0.05, 1 / np.where(d > 0.05, d, 1), np.nan)
        x, y = r * np.cos(t), r * np.sin(t)
        x[(x < -3.2) | (np.abs(y) > 2.3)] = np.nan
        ax.plot(x, y, color=c)
        ax.text(*pos, lab, color=INK if c == SOFT else c, ha="center")
    ax.plot(0, 0, "o", color=INK, ms=8)
    arrow(ax, (0, 0), (np.cos(1.2) / (1 + 0.6 * np.cos(1.2)), np.sin(1.2) / (1 + 0.6 * np.cos(1.2))))
    ax.text(0.04, 0.45, "$r$"); ax.plot([0, 0.45], [0, 0], color=INK, lw=0.8, ls=":")
    ax.text(0.2, 0.07, r"$\theta$", fontsize=11)
    ax.set(xlim=(-3.3, 1.4), ylim=(-2.35, 2.5))
    save(fig, "cm-binet-r")


def legendre_gd():
    fig, ax = new(5.2, 3.2)
    a = np.linspace(0.08, 3.6, 400)
    ax.plot(a, a - 1 - np.log(a), color=C1)
    ax.plot(a, (a - 1)**2 / 2, color=C2, ls="--")
    ax.plot(1, 0, "o", color=INK, ms=5)
    ax.text(3.75, 0.3, "$I(a)=a-1-\\ln a$", color=C1, ha="right", va="center")
    ax.text(2.9, 2.25, r"$\frac{(a-1)^2}{2}$", color=C2, ha="right", fontsize=15)
    ax.set(xticks=[1], xticklabels=[r"$\mu=1$"], yticks=[], xlim=(0, 3.8), ylim=(0, 2.8), xlabel="$a$")
    save(fig, "cm-legendre-gd-r")


def doppia_buca():
    fig, ax = new(5.2, 3.2)
    v = np.linspace(-1.65, 1.65, 400)
    f = (v**2 - 1)**2
    ax.plot(v, f, color=C1)
    ax.plot(v, np.where(np.abs(v) < 1, 0, f), color=C2, ls="--", lw=2.4)
    ax.plot([-1, 1], [0, 0], "o", color=C2, ms=6)
    ax.text(0, 1.08, "$f(v)$", color=C1, ha="center"); ax.text(0, 0.1, "$f^{**}(v)$", color=C2, ha="center")
    ax.spines["bottom"].set_position("zero")
    ax.set(xticks=[-1, 1], yticks=[], xlim=(-1.75, 1.75), ylim=(-0.3, 2.6))
    ax.spines["left"].set_visible(False)
    save(fig, "cm-ex-doppia-buca-r")


def spring(ax, x0, x1, y, n=6, h=0.16):
    xs = np.linspace(x0 + 0.15, x1 - 0.15, 2 * n + 1)
    ys = [y] + [y + h * (-1)**k for k in range(2 * n - 1)] + [y]
    ax.plot([x0, *xs, x1], [y, *ys, y], color=INK, lw=1.3)


def carrello():
    from matplotlib.patches import Arc, Circle, Rectangle
    fig, ax = new(4.6, 3.2, blank=True)
    ax.plot([-2, 2.6], [0, 0], color=INK, lw=1.2)
    for x in np.linspace(-1.9, 2.5, 23):
        ax.plot([x, x - 0.14], [0, -0.14], color=INK, lw=0.7)
    ax.add_patch(Rectangle((-0.7, 0.2), 1.4, 0.6, fill=False, ec=C2, lw=2))
    for x in (-0.4, 0.4):
        ax.add_patch(Circle((x, 0.1), 0.1, fill=False, ec=C2, lw=1.6))
    th, l = 0.6, 2.0
    O = np.array([0, 0.5]); P = O + l * np.array([np.sin(th), -np.cos(th)])
    ax.plot(*zip(O, P), color=INK, lw=1.6); ax.plot(*O, "o", color=INK, ms=4)
    ax.add_patch(Circle(P, 0.17, color=C1))
    ax.plot([0, 0], [0.5, -1.4], ":", color=INK, lw=1)
    ax.add_patch(Arc(O, 1.9, 1.9, theta1=270, theta2=270 + np.degrees(th), color=C3, lw=1.4))
    ax.text(0.2, -0.75, r"$\theta$", color=C3)
    ax.text(*((O + P) / 2 + [0.18, 0.05]), r"$\ell$")
    ax.text(*(P + [0.28, -0.05]), "$m$", color=C1); ax.text(-0.45, 0.45, "$M$", color=C2, ha="center")
    ax.plot([-1.6, -1.6], [0.05, 1.25], color=INK, lw=0.8, ls=":"); ax.plot([0, 0], [0.8, 1.25], color=INK, lw=0.8, ls=":")
    arrow(ax, (-1.6, 1.1), (0, 1.1), lw=1.2); ax.text(-0.8, 1.18, "$x$", ha="center", va="bottom")
    ax.set(xlim=(-2.2, 2.7), ylim=(-1.6, 1.6))
    save(fig, "cm-ex-carrello")


def modi():
    from matplotlib.patches import Circle
    fig, ax = new(5.6, 1.5, blank=True)
    for x in (0, 6):
        ax.plot([x, x], [-0.6, 0.6], color=INK, lw=2.5)
        for y in np.linspace(-0.55, 0.45, 6):
            d = -0.18 if x == 0 else 0.18
            ax.plot([x, x + d], [y, y + 0.1], color=INK, lw=0.7)
    for a, b, lab in ((0, 1.75, "$k$"), (2.25, 3.75, "$k'$"), (4.25, 6, "$k$")):
        spring(ax, a, b, 0); ax.text((a + b) / 2, 0.3, lab, ha="center", va="bottom")
    for x, i in ((2, 1), (4, 2)):
        ax.add_patch(Circle((x, 0), 0.25, color=C1))
        ax.text(x, -0.38, "$m$", ha="center", va="top", color=C1)
        ax.plot([x, x], [0.3, 0.8], ":", color=INK, lw=0.8)
        arrow(ax, (x, 0.7), (x + 0.6, 0.7), C2, lw=1.4); ax.text(x + 0.3, 0.76, f"$x_{i}$", color=C2, ha="center", va="bottom")
    ax.set(xlim=(-0.3, 6.3), ylim=(-0.8, 1.15))
    save(fig, "cm-ex-modi")


def rigido():
    fig, ax = new(4.4, 4.4, blank=True)
    I = np.array([1.0, 2.0, 3.0])
    d = np.array([0.45, 0.8, 0.4]); d /= np.linalg.norm(d)  # verso l'osservatore
    ex = np.cross([0, 0, 1], d); ex /= np.linalg.norm(ex); ey = np.cross(d, ex)
    a = np.linspace(0, 2 * np.pi, 200)
    ax.plot(np.cos(a), np.sin(a), color=SOFT, lw=1)
    f = lambda L: np.cross(L, L / I)  # equazioni di Eulero sulle componenti del corpo

    def curva(L0, color, T=40, dt=0.02):
        L = [np.array(L0, float) / np.linalg.norm(L0)]
        for _ in range(int(T / dt)):
            x = L[-1]; k1 = f(x); k2 = f(x + dt / 2 * k1); k3 = f(x + dt / 2 * k2); k4 = f(x + dt * k3)
            L.append(x + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4))
        L = np.array(L)
        u, v, w = L @ ex, L @ ey, L @ d
        ax.plot(np.where(w >= 0, u, np.nan), np.where(w >= 0, v, np.nan), color=color, lw=1.5)

    for s in (1, -1):
        for t in (0.25, 0.5, 0.75):
            curva([s * np.cos(t), 0, np.sin(t)], C1)
        for t in (0.2, 0.45):
            curva([np.sin(t), 0, s * np.cos(t)], C2)
    r = np.sqrt((1 / 2 - 1 / 3) / (1 - 1 / 2))  # separatrici: L1 = r L3
    for s in (1, -1):
        for u in (1, -1):
            for k in (0.02, -0.02):
                curva([s * r * k, u, k], C3)
    for i, lab in enumerate(("$L_1$", "$L_2$", "$L_3$")):
        e = np.eye(3)[i]
        x, y = e @ ex, e @ ey
        ax.plot([x], [y], "o", color=INK, ms=4)
        ax.text(x + (0.02, 0.11, -0.13)[i], y + (-0.1, 0.1, 0)[i], lab, ha="center", va="center")
    save(fig, "cm-rigido-r")


poisson_flusso(); liouville(); binet(); legendre_gd(); doppia_buca(); carrello(); modi(); rigido()
