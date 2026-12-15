import math

def points(n_pts, angle_deg):
    a = math.radians(angle_deg)
    pts = []
    for n in range(1, n_pts + 1):
        r = math.sqrt(n)
        t = n * a
        pts.append((r * math.cos(t), r * math.sin(t)))
    return pts

def nn_stats(pts, skip=20):
    # nearest-neighbour distance for each point, ignoring the innermost points
    d = []
    for i, (x, y) in enumerate(pts):
        if i < skip:
            continue
        best = min(math.hypot(x - u, y - v) for j, (u, v) in enumerate(pts) if j != i)
        d.append(best)
    m = sum(d) / len(d)
    var = sum((v - m) ** 2 for v in d) / len(d)
    return m, math.sqrt(var), math.sqrt(var) / m

golden = 360 * (1 - 2 / (1 + math.sqrt(5)))  # 137.5077...
angles = [("golden", golden), ("137.0", 137.0), ("138.0", 138.0)]
print("golden angle = %.4f deg" % golden)
for name, ang in angles:
    m, s, cv = nn_stats(points(400, ang))
    print("%-7s angle=%.4f  mean_nn=%.4f  sd_nn=%.4f  cv=%.4f" % (name, ang, m, s, cv))
