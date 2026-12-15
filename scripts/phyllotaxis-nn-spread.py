import math, statistics

# Sunflower-style spiral: point k at radius sqrt(k), angle k * a (a in turns).
# Compare nearest-neighbor distance spread for the golden angle vs rational turns.
N = 300
PHI = (1 + 5 ** 0.5) / 2
GOLDEN = 1 - 1 / PHI  # golden angle as a fraction of a turn (~0.381966)

def pts(frac, n=N):
    out = []
    for k in range(1, n + 1):
        r = math.sqrt(k)
        t = 2 * math.pi * ((k * frac) % 1.0)
        out.append((r * math.cos(t), r * math.sin(t)))
    return out

def nn_dists(p):
    d = []
    for i, (x, y) in enumerate(p):
        best = float("inf")
        for j, (u, v) in enumerate(p):
            if i != j:
                dd = math.hypot(x - u, y - v)
                if dd < best:
                    best = dd
        d.append(best)
    return d

cases = [
    ("golden angle", GOLDEN),
    ("1/3 turn", 1 / 3),
    ("1/5 turn", 1 / 5),
    ("2/5 turn", 2 / 5),
    ("1/2 turn", 1 / 2),
]

print(f"n = {N} points, radius sqrt(k), nearest-neighbor distances (middle 2/3 of points, skipping the sparse center and edge)")
print(f"{'angle':<14}{'mean':>8}{'stdev':>8}{'CV':>8}{'min':>8}{'max':>8}")
for name, frac in cases:
    p = pts(frac)
    d = nn_dists(p)
    lo = len(d) // 6
    hi = len(d) - len(d) // 6
    inner = d[lo:hi]
    m = statistics.mean(inner)
    s = statistics.pstdev(inner)
    print(f"{name:<14}{m:8.3f}{s:8.3f}{s/m:8.3f}{min(inner):8.3f}{max(inner):8.3f}")

print()
print("CV = stdev / mean; smaller CV means nearest neighbors are more evenly spaced.")
print("Rational turns put points on a few exact rays, so some neighbors sit at very different distances.")
