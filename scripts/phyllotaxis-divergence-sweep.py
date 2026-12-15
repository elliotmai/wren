import math

# Vogel model: point n sits at angle n*a and radius c*sqrt(n).
# Sweep the divergence angle a away from the golden angle and measure
# how evenly nearest-neighbor distances stay spread out.

GOLDEN = 360.0 * (1 - 1 / ((1 + 5 ** 0.5) / 2))  # about 137.5078 degrees
C = 1.0
N = 300
SKIP = N // 4  # ignore the crowded center, measure the outer region

def points(div_deg):
    a = math.radians(div_deg)
    pts = []
    for n in range(1, N + 1):
        r = C * math.sqrt(n)
        t = n * a
        pts.append((r * math.cos(t), r * math.sin(t)))
    return pts

def nn_stats(div_deg):
    pts = points(div_deg)
    d = []
    for i in range(SKIP, N):
        xi, yi = pts[i]
        best = float("inf")
        for j in range(N):
            if j == i:
                continue
            xj, yj = pts[j]
            dist = math.hypot(xi - xj, yi - yj)
            if dist < best:
                best = dist
        d.append(best)
    mean = sum(d) / len(d)
    var = sum((x - mean) ** 2 for x in d) / len(d)
    cv = math.sqrt(var) / mean
    return mean, cv

print(f"golden angle = {GOLDEN:.4f} deg, N={N}, measuring points {SKIP+1}..{N}")
print("offset_deg  angle_deg   mean_nn    cv_nn")
best = None
for k in range(-12, 13):
    off = k * 0.25  # steps of a quarter degree, from -3 to +3
    mean, cv = nn_stats(GOLDEN + off)
    print(f"{off:9.2f}  {GOLDEN+off:9.4f}  {mean:8.4f}  {cv:8.4f}")
    if best is None or cv < best[1]:
        best = (off, cv)
print(f"most even in this sweep: offset {best[0]:+.2f} deg (cv {best[1]:.4f})")

# Coarse look at wider offsets, to see where packing breaks down.
print("wide sweep:")
for off in [-10, -5, -2, -1, 0, 1, 2, 5, 10]:
    mean, cv = nn_stats(GOLDEN + off)
    print(f"{off:+6.1f} deg  cv_nn={cv:.4f}")
