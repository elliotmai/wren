import math

# Vogel model: seed n sits at r = c*sqrt(n), angle = n * golden angle.
c = 1.0
N = 400
GA = math.pi * (3 - math.sqrt(5))  # golden angle, about 137.508 degrees

pts = []
for n in range(1, N + 1):
    r = c * math.sqrt(n)
    t = n * GA
    pts.append((r * math.cos(t), r * math.sin(t)))

def nearest(i):
    x, y = pts[i]
    best = float("inf")
    for j, (u, v) in enumerate(pts):
        if j != i:
            d = (x - u) ** 2 + (y - v) ** 2
            if d < best:
                best = d
    return math.sqrt(best)

# Simple radial-distance rule: successive seeds are separated by the
# radial step dr = dr/dn = c/(2*sqrt(n)), so that is the predicted spacing.
rows = []
for n in range(1, N + 1):
    actual = nearest(n - 1)
    predicted = c / (2 * math.sqrt(n))
    rows.append((n, actual, predicted, actual / predicted))

# Packing (hexagonal-limit) expectation: area per seed = pi*c^2
hex_spacing = math.sqrt(2 * math.pi * c * c / math.sqrt(3))

print("n, nearest_actual, radial_rule, ratio")
for n, a, p, q in rows:
    if n in (2, 5, 10, 25, 50, 100, 200, 300, 400):
        print(f"{n}, {a:.3f}, {p:.4f}, {q:.1f}")

late = sorted(a for n, a, _, _ in rows if n > 200)
median_late = late[len(late) // 2]
print(f"median nearest spacing for n>200: {median_late:.3f}")
print(f"hex-packing expectation sqrt(2*pi*c^2/sqrt3): {hex_spacing:.3f}")

# CSV of the comparison
lines = ["n,nearest_actual,radial_rule,ratio"]
for n, a, p, q in rows:
    lines.append(f"{n},{a:.5f},{p:.5f},{q:.3f}")
emit("phyllotaxis_packing.csv", "\n".join(lines) + "\n")

# SVG of the spiral, colored by actual/radial-rule ratio (log-ish scale)
S = 11.0
W = 560
cx = cy = W / 2
maxq = max(q for _, _, _, q in rows)
out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{W}" viewBox="0 0 {W} {W}">',
       f'<rect width="{W}" height="{W}" fill="#fbfbf7"/>']
for (x, y), (n, a, p, q) in zip(pts, rows):
    px = cx + S * x
    py = cy + S * y
    k = min(q / maxq, 1.0)
    rr = int(40 + 180 * k)
    bb = int(200 - 120 * k)
    rad = 3.2 * (c * 0.5)
    out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{rad:.1f}" fill="rgb({rr},90,{bb})"/>')
out.append(f'<text x="12" y="22" font-family="sans-serif" font-size="14">Vogel seeds N={N}; color = actual spacing / radial rule</text>')
out.append('</svg>')
emit("phyllotaxis_packing.svg", "\n".join(out))
