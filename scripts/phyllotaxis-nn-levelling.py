import math, statistics

GOLDEN = math.pi * (3 - math.sqrt(5))  # golden angle in radians, about 137.508 degrees

def vogel(n, c=1.0):
    pts = []
    for k in range(1, n + 1):
        r = c * math.sqrt(k)
        t = k * GOLDEN
        pts.append((r * math.cos(t), r * math.sin(t)))
    return pts

def nn_distances(pts):
    out = []
    for i, (x1, y1) in enumerate(pts):
        best = None
        for j, (x2, y2) in enumerate(pts):
            if i == j:
                continue
            d = math.hypot(x1 - x2, y1 - y2)
            if best is None or d < best:
                best = d
        out.append(best)
    return out

rows = []
for n in range(2, 301):  # n = 1 has no neighbor
    d = nn_distances(vogel(n))
    m = statistics.fmean(d)
    s = statistics.pstdev(d)
    rows.append((n, m, s))
    print(f"{n} mean={m:.5f} spread={s:.5f}")

def window_mean(lo, hi):
    vals = [m for (n, m, s) in rows if lo <= n <= hi]
    return statistics.fmean(vals)

w = [(10, 50), (51, 100), (101, 200), (201, 300)]
print("window means of per-n mean NN distance:")
for lo, hi in w:
    print(f"  n={lo}-{hi}: {window_mean(lo, hi):.5f}")
last = [m for (n, m, s) in rows if n >= 201]
print(f"last-100 range of mean: min={min(last):.5f} max={max(last):.5f}")
print(f"final n=300 mean={rows[-1][1]:.5f} spread={rows[-1][2]:.5f}")
