import math

N = 200
PHI = (1 + 5 ** 0.5) / 2
GOLDEN = 360 * (1 - 1 / PHI)

def vogel(theta_deg):
    g = math.radians(theta_deg)
    pts = []
    for i in range(1, N + 1):
        r = math.sqrt(i / N)
        a = i * g
        pts.append((r * math.cos(a), r * math.sin(a)))
    return pts

def nn_stats(pts):
    d = []
    for i, (x, y) in enumerate(pts):
        best = float("inf")
        for j, (u, v) in enumerate(pts):
            if i != j:
                e = (x - u) ** 2 + (y - v) ** 2
                if e < best:
                    best = e
        d.append(math.sqrt(best))
    m = sum(d) / len(d)
    sd = (sum((t - m) ** 2 for t in d) / len(d)) ** 0.5
    return m, sd / m

rows = []
for k in range(100, 181):
    m, cv = nn_stats(vogel(k))
    rows.append((k, m, cv))

gm, gcv = nn_stats(vogel(GOLDEN))
print("N =", N, "golden angle =", round(GOLDEN, 4))
print("golden: mean NN dist =", round(gm, 5), " NN CV =", round(gcv, 5))
best = sorted(rows, key=lambda r: r[2])[:5]
print("five most regular integer angles (angle, mean NN, CV):")
for r in best:
    print("  ", r[0], round(r[1], 5), round(r[2], 5))
for r in rows:
    if r[0] in (90, 120, 137, 138, 150, 180):
        print("angle", r[0], "mean NN", round(r[1], 5), "CV", round(r[2], 5))

csv = "angle_deg,mean_nn,nn_cv\n" + "\n".join(
    "%d,%.6f,%.6f" % r for r in rows) + "\n"
emit("density.csv", csv)
