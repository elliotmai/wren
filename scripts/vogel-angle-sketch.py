import math

# Side-by-side Vogel spirals at the golden angle and nearby divergence angles.
# Each panel places N points at r = c*sqrt(i), theta = i*angle.
N = 200
GOLDEN = 137.50776405003785
ANGLES = [137.0, 137.3, GOLDEN, 137.7, 138.0, 139.0]
CELL = 260
W = 3 * CELL
H = 2 * CELL

def points(angle, cx, cy, scale):
    pts = []
    for i in range(1, N + 1):
        r = scale * math.sqrt(i)
        t = math.radians(i * angle)
        pts.append((i, cx + r * math.cos(t), cy + r * math.sin(t)))
    return pts

def mean_nn(pts):
    # mean nearest-neighbour distance over the outer 50 points, against all points
    total = 0.0
    sample = pts[-50:]
    for i, x, y in sample:
        best = 1e18
        for j, u, v in pts:
            if j == i:
                continue
            d = (x - u) ** 2 + (y - v) ** 2
            if d < best:
                best = d
        total += math.sqrt(best)
    return total / len(sample)

out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       f'<rect width="{W}" height="{H}" fill="#fbfaf5"/>']

for k, a in enumerate(ANGLES):
    ox = (k % 3) * CELL
    oy = (k // 3) * CELL
    cx = ox + CELL / 2
    cy = oy + CELL / 2 + 8
    scale = (CELL / 2 - 30) / math.sqrt(N)
    pts = points(a, cx, cy, scale)
    hue = 200 if a != GOLDEN else 20
    out.append(f'<g fill="hsl({hue},55%,42%)">')
    for i, x, y in pts:
        rad = 1.5 + 1.5 * math.sqrt(i / N)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad:.1f}"/>')
    out.append('</g>')
    tag = " (golden)" if a == GOLDEN else ""
    out.append(f'<text x="{ox + 10}" y="{oy + 20}" font-family="sans-serif" font-size="14" fill="#333">{a:.4f} deg{tag}</text>')
    print(f"{a:.4f} deg  mean outer nearest-neighbour distance {mean_nn(pts) / scale:.3f} (in units of scale)")

out.append('</svg>')
emit("vogel_angle_sketch.svg", "\n".join(out))
