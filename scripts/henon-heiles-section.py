import math, random

# Henon-Heiles: H = 1/2(px^2+py^2) + 1/2(x^2+y^2) + x^2*y - y^3/3
# Poincare section: crossings of x = 0 with px > 0, plotted as (y, py).
# Two energies are shown side by side. No claim about any escape energy here.

DT = 0.04
STEPS = 6250          # about 250 time units per trajectory
N_TRAJ = 30
ENERGIES = [0.08, 0.12]
random.seed(7)

def deriv(s):
    x, y, px, py = s
    return (px, py, -(x + 2 * x * y), -(y + x * x - y * y))

def rk4(s, h):
    k1 = deriv(s)
    k2 = deriv([s[i] + 0.5 * h * k1[i] for i in range(4)])
    k3 = deriv([s[i] + 0.5 * h * k2[i] for i in range(4)])
    k4 = deriv([s[i] + h * k3[i] for i in range(4)])
    return [s[i] + h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) for i in range(4)]

def initial(E):
    while True:
        y = random.uniform(-1.0, 1.0)
        py = random.uniform(-0.7, 0.7)
        px2 = 2 * (E - 0.5 * y * y + y ** 3 / 3) - py * py
        if px2 > 0:
            return [0.0, y, math.sqrt(px2), py]

def section(E):
    pts = []
    for t in range(N_TRAJ):
        s = initial(E)
        prev_x = s[0]
        for _ in range(STEPS):
            n = rk4(s, DT)
            if abs(n[0]) > 8 or abs(n[1]) > 8:
                break  # trajectory left the region; stop it
            if prev_x < 0 <= n[0] and n[2] > 0:
                f = -prev_x / (n[0] - prev_x)
                yc = s[1] + f * (n[1] - s[1])
                pyc = s[3] + f * (n[3] - s[3])
                pts.append((yc, pyc, t))
            prev_x = n[0]
            s = n
    return pts

def hue(i):
    return int(360 * i / N_TRAJ)

W, H, PAD = 340, 340, 30
def to_svg(pts, ox, title):
    out = []
    out.append('<g transform="translate(%d,0)">' % ox)
    out.append('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="#999"/>' % (PAD, PAD, W - 2 * PAD, H - 2 * PAD))
    out.append('<text x="%d" y="20" font-size="13" font-family="sans-serif">%s</text>' % (PAD, title))
    for y, py, t in pts:
        cx = PAD + (y + 1.2) / 2.4 * (W - 2 * PAD)
        cy = PAD + (1.0 - py) / 2.0 * (H - 2 * PAD)
        out.append('<circle cx="%.2f" cy="%.2f" r="1.2" fill="hsl(%d,70%%,40%%)"/>' % (cx, cy, hue(t)))
    out.append('</g>')
    return "\n".join(out)

parts = []
for k, E in enumerate(ENERGIES):
    pts = section(E)
    print("E=%.2f crossings=%d" % (E, len(pts)))
    parts.append(to_svg(pts, k * W, "E = %.2f (y horizontal, p_y vertical)" % E))

svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">\n'
       '<rect width="100%%" height="100%%" fill="white"/>\n%s\n</svg>\n') % (2 * W, H, 2 * W, H, "\n".join(parts))
emit("henon_heiles_section.svg", svg)
