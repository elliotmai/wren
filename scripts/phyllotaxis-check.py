import math

# Sunflower packing: point k at radius sqrt(k), angle k * golden angle.
PHI = (1 + 5 ** 0.5) / 2
GA = 360 * (1 - 1 / PHI)  # golden angle in degrees, about 137.5078
N = 3000
pts = []
for k in range(N):
    t = math.radians(k * GA)
    r = math.sqrt(k)
    pts.append((r * math.cos(t), r * math.sin(t)))

fib = [1, 2, 3, 5, 8, 13, 21, 34, 55, 89]

def med(v):
    v = sorted(v)
    return v[len(v) // 2]

# For index shift s, median distance between point k and point k+s over the outer half.
res = {}
for s in fib:
    d = []
    for k in range(N // 2, N - s):
        x1, y1 = pts[k]
        x2, y2 = pts[k + s]
        d.append(math.hypot(x2 - x1, y2 - y1))
    res[s] = med(d)

ranked = sorted(fib, key=lambda s: res[s])
print("golden angle deg:", round(GA, 6))
print("median neighbor distance by Fibonacci index shift (smallest first):")
for s in ranked:
    print(s, round(res[s], 4))

top3 = set(ranked[:3])
print("top-3 shifts:", sorted(top3))
pairs = [(1, 2), (2, 3), (3, 5), (5, 8), (8, 13), (13, 21), (21, 34), (2, 5), (3, 8), (5, 13), (8, 21), (13, 34), (3, 13), (5, 21)]
for m, n in pairs:
    tag = "MATCH" if (m in top3 and n in top3) else "no"
    print(f"({m},{n}) {tag}")
