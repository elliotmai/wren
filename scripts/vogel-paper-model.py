import math, random

# Vogel model: disc n sits at angle n * golden angle, distance c*sqrt(n) from the center.
random.seed(7)
N = 300
c = 16.0
ga = math.pi * (3 - math.sqrt(5))  # golden angle, about 137.508 degrees
W = H = 700
cx = cy = 350.0
disc_r = 9.0

out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
out.append('<rect width="100%" height="100%" fill="#f6f1e4"/>')
out.append('<text x="20" y="34" font-family="Georgia,serif" font-size="20" fill="#4a3f33">Vogel packing, n = 1 to 300 (paper sketch)</text>')
for n in range(1, N + 1):
    r = c * math.sqrt(n)
    th = n * ga
    x = cx + r * math.cos(th) + random.uniform(-0.7, 0.7)
    y = cy + r * math.sin(th) + random.uniform(-0.7, 0.7)
    shade = 0.80 + 0.2 * (n / N)
    fill = f"rgb({int(233*shade)},{int(220*shade)},{int(192*shade)})"
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{disc_r}" fill="{fill}" stroke="#5b4a3a" stroke-width="1.1"/>')
    if n <= 40:
        out.append(f'<text x="{x:.1f}" y="{y+3.5:.1f}" text-anchor="middle" font-family="sans-serif" font-size="8" fill="#3a2f25">{n}</text>')
out.append('</svg>')
emit("vogel-packing.svg", "\n".join(out))
print("discs:", N, "max radius:", round(c * math.sqrt(N) + disc_r, 1), "golden angle deg:", round(math.degrees(ga), 3))
