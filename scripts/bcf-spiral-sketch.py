import math

# Sketch of the Burton-Cabrera-Frank screw-dislocation spiral.
# Simplified assumption: critical radius r_c = gamma/sigma (normalized units),
# and adjacent spiral turns sit about 2*r_c apart. The full 1951 treatment
# is more detailed; this only shows the trend and the shape.

GAMMA = 1.0
TURNS = 4
SIGMAS = [0.05, 0.1, 0.2, 0.4]


def spacing(sigma):
    return 2.0 * GAMMA / sigma


def spiral(lam, turns=TURNS, n=300):
    a = lam / (2 * math.pi)  # Archimedean spiral r = a*theta
    pts = []
    for i in range(n + 1):
        th = turns * 2 * math.pi * i / n
        r = a * th
        pts.append((r * math.cos(th), r * math.sin(th)))
    return pts


print("sigma  spacing  spacing*sigma")
for s in SIGMAS:
    lam = spacing(s)
    print(f"{s:5.2f}  {lam:7.2f}  {lam * s:6.2f}")

# Common scale so panels can be compared directly.
rmax = max(max(math.hypot(x, y) for x, y in spiral(spacing(s))) for s in SIGMAS)
scale = 95.0 / rmax

parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="460" height="460" viewBox="0 0 460 460">',
         '<rect width="460" height="460" fill="#fdfdf8"/>']
for k, s in enumerate(SIGMAS):
    cx = 115 + (k % 2) * 230
    cy = 115 + (k // 2) * 230
    pts = " ".join(f"{cx + x * scale:.1f},{cy + y * scale:.1f}" for x, y in spiral(spacing(s)))
    parts.append(f'<polyline points="{pts}" fill="none" stroke="#2a4d69" stroke-width="1.5"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="3" fill="#c0392b"/>')
    parts.append(f'<text x="{cx - 100}" y="{cy - 98}" font-family="sans-serif" font-size="13">sigma = {s}  spacing = {spacing(s):.0f}</text>')
parts.append('</svg>')

emit("bcf_spiral.svg", "\n".join(parts))
