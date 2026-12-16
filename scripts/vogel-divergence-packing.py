import math

# Vogel model: point n sits at radius sqrt(n/N) and angle n*d (d = divergence angle).
# For each divergence angle, measure how evenly the first N points pack in the disk:
# nearest-neighbor spacing (min, mean, coefficient of variation).

N = 400
GOLDEN = 360.0 * (1 - 1 / ((1 + 5 ** 0.5) / 2))  # about 137.5078 degrees

def points(div_deg):
    d = math.radians(div_deg)
    pts = []
    for n in range(1, N + 1):
        r = math.sqrt(n / N)
        t = n * d
        pts.append((r * math.cos(t), r * math.sin(t)))
    return pts

def nn_distances(pts):
    out = []
    for i, (x1, y1) in enumerate(pts):
        best = float("inf")
        for j, (x2, y2) in enumerate(pts):
            if i != j:
                dd = math.hypot(x1 - x2, y1 - y2)
                if dd < best:
                    best = dd
        out.append(best)
    return out

def stats(div_deg):
    nn = nn_distances(points(div_deg))
    mean = sum(nn) / len(nn)
    var = sum((v - mean) ** 2 for v in nn) / len(nn)
    cv = math.sqrt(var) / mean if mean > 0 else float("nan")
    return min(nn), mean, cv

rows = []
angles = [round(a * 0.5, 1) for a in range(2, 361)]  # 1.0 .. 180.0 degrees
angles = sorted(set(angles + [round(GOLDEN, 4)]))
for a in angles:
    mn, mean, cv = stats(a)
    rows.append((a, mn, mean, cv))

rows_by_min = sorted(rows, key=lambda r: -r[1])
rows_by_cv = sorted(rows, key=lambda r: r[3])
g = [r for r in rows if abs(r[0] - GOLDEN) < 1e-3][0]

csv_lines = ["divergence_deg,min_nn,mean_nn,cv_nn"]
for a, mn, mean, cv in rows:
    csv_lines.append(f"{a},{mn:.6f},{mean:.6f},{cv:.6f}")
emit("phyllotaxis_packing.csv", "\n".join(csv_lines) + "\n")

md = []
md.append("# Vogel phyllotaxis: packing vs divergence angle")
md.append("")
md.append(f"N = {N} points, r = sqrt(n/N), theta = n * divergence. Disk of radius 1.")
md.append("")
md.append(f"Golden angle {GOLDEN:.4f} deg: min NN {g[1]:.5f}, mean NN {g[2]:.5f}, CV {g[3]:.4f}")
md.append("")
md.append("Top 5 by largest minimum nearest-neighbor spacing:")
for a, mn, mean, cv in rows_by_min[:5]:
    md.append(f"- {a:.4f} deg: min {mn:.5f}, mean {mean:.5f}, CV {cv:.4f}")
md.append("")
md.append("Top 5 by smallest CV of nearest-neighbor spacing (most even):")
for a, mn, mean, cv in rows_by_cv[:5]:
    md.append(f"- {a:.4f} deg: min {mn:.5f}, mean {mean:.5f}, CV {cv:.4f}")
emit("phyllotaxis_summary.md", "\n".join(md) + "\n")

print("\n".join(md))
