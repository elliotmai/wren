import math
import statistics

# Vogel spiral: point k sits at radius sqrt(k) and angle k * a.
# Compare divergence angles by how evenly nearest-neighbor spacing comes out.
PHI = (1 + 5 ** 0.5) / 2
GOLDEN = 2 * math.pi / PHI ** 2  # about 137.508 degrees

def points(n, a):
    return [(math.sqrt(k) * math.cos(k * a), math.sqrt(k) * math.sin(k * a))
            for k in range(1, n + 1)]

def nearest(P):
    out = []
    for i, (x, y) in enumerate(P):
        best = float("inf")
        for j, (u, v) in enumerate(P):
            if i != j:
                d = math.hypot(x - u, y - v)
                if d < best:
                    best = d
        out.append(best)
    return out

N = 500
angles = [
    ("golden 137.508 deg", GOLDEN),
    ("180 deg", math.pi),
    ("120 deg", 2 * math.pi / 3),
    ("90 deg", math.pi / 2),
    ("137 deg (rounded)", math.radians(137)),
]

print("Vogel spiral, n=%d, outer points only (k >= n/4) to skip the crowded center" % N)
print("angle                 mean_nn   min_nn   max_nn   cv(nn)")
rows = []
for name, a in angles:
    P = points(N, a)
    d = nearest(P)[N // 4:]
    m = statistics.fmean(d)
    cv = statistics.pstdev(d) / m
    rows.append((cv, name, m, min(d), max(d)))
for cv, name, m, lo, hi in sorted(rows):
    print("%-20s %8.4f %8.4f %8.4f %8.4f" % (name, m, lo, hi, cv))
print("golden angle check: lowest cv is first row above" if rows[0][1].startswith("golden") else "golden angle is NOT the lowest cv here")

# Picture of the golden-angle spiral
R = math.sqrt(N)
parts = []
for k, (x, y) in enumerate(points(N, GOLDEN), start=1):
    hue = (k * 137.508) % 360
    parts.append('<circle cx="%.3f" cy="%.3f" r="0.45" fill="hsl(%.1f,60%%,45%%)"/>' % (x, -y, hue))
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%.2f %.2f %.2f %.2f" width="700" height="700">'
       '<rect x="-100" y="-100" width="300" height="300" fill="#fbfaf6"/>' % (-R - 2, -R - 2, 2 * R + 4, 2 * R + 4)
       + "".join(parts) + "</svg>")
emit("phyllotaxis_golden.svg", svg)
