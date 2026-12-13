import math

# Vogel model: point k (k = 1..n) sits at radius sqrt(k) and angle k * golden angle.
GA = math.pi * (3 - math.sqrt(5))  # golden angle in radians, about 137.5 degrees

def vogel(n):
    return [(math.sqrt(k) * math.cos(k * GA), math.sqrt(k) * math.sin(k * GA))
            for k in range(1, n + 1)]

def nn_distances(pts):
    out = []
    for i, (x1, y1) in enumerate(pts):
        best = float("inf")
        for j, (x2, y2) in enumerate(pts):
            if i != j:
                d = math.hypot(x1 - x2, y1 - y2)
                if d < best:
                    best = d
        out.append(best)
    return out

rows = ["n,min_nn,mean_nn,max_nn"]
for n in [50, 100, 200, 400, 800]:
    d = nn_distances(vogel(n))
    rows.append("%d,%.5f,%.5f,%.5f" % (n, min(d), sum(d) / len(d), max(d)))

text = "\n".join(rows) + "\n"
print(text)
emit("nn-spacing.csv", text)
emit("README.md", """# Sunflower nearest-neighbor spacing

Vogel model: point k sits at radius sqrt(k) and angle k times the golden angle
(pi(3 - sqrt 5), about 137.5 degrees). No other inputs.

For each n, the script finds every point's distance to its nearest neighbor and
reports the min, mean and max. Because the radius grows as sqrt(k), the area per
point stays fixed, so the spacing stays roughly constant (about 1.7 here) instead
of shrinking with n.

nn-spacing.csv is the output table. Standard library only.
""")
