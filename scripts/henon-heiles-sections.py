import math, random

def rhs(s):
    x, y, px, py = s
    return [px, py, -(x + 2 * x * y), -(y + x * x - y * y)]

def rk4(s, h):
    k1 = rhs(s)
    k2 = rhs([s[i] + h / 2 * k1[i] for i in range(4)])
    k3 = rhs([s[i] + h / 2 * k2[i] for i in range(4)])
    k4 = rhs([s[i] + h * k3[i] for i in range(4)])
    return [s[i] + h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) for i in range(4)]

def orbit_points(E, rnd, h=0.02, steps=6000, cap=40):
    while True:
        x = rnd.uniform(-1, 1)
        p = rnd.uniform(-1, 1)
        r = 2 * E - x * x - p * p
        if r > 0:
            break
    s = [x, 0.0, p, math.sqrt(r)]
    out = []
    for _ in range(steps):
        n = rk4(s, h)
        if s[1] < 0 <= n[1] and n[3] > 0:
            t = -s[1] / (n[1] - s[1])
            out.append((s[0] + t * (n[0] - s[0]), s[2] + t * (n[2] - s[2])))
            if len(out) >= cap:
                break
        s = n
        if abs(s[0]) > 6 or abs(s[1]) > 6:
            break
    return out

energies = [(1 / 12, "E = 1/12"), (1 / 8, "E = 1/8"), (1 / 6, "E = 1/6")]
rnd = random.Random(7)
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="360" viewBox="0 0 1000 360">',
       '<rect width="1000" height="360" fill="white"/>']
for i, (E, label) in enumerate(energies):
    ox = 30 + i * 330
    svg.append('<rect x="%d" y="20" width="300" height="300" fill="none" stroke="#999"/>' % ox)
    svg.append('<text x="%d" y="14" font-size="13">%s</text>' % (ox, label))
    counts = []
    for k in range(20):
        pts = orbit_points(E, rnd)
        counts.append(len(pts))
        col = "hsl(%d,70%%,40%%)" % (k * 18)
        for (x, p) in pts:
            X = ox + (x + 1) / 2 * 300
            Y = 20 + (1 - (p + 1) / 2) * 300
            svg.append('<circle cx="%.1f" cy="%.1f" r="0.9" fill="%s"/>' % (X, Y, col))
    print(label, "orbits", len(counts), "points", sum(counts), "orbits with no crossings", counts.count(0))
svg.append('</svg>')
emit("henon-heiles-sections.svg", "\n".join(svg))
