import math

# Vogel model: seed k sits at radius c*sqrt(k), angle k*golden angle.
# Parastichies are drawn by joining seed k to seed k+m for two neighbouring
# Fibonacci offsets m, which trace the two families of visible spirals.
GA = math.pi * (3 - math.sqrt(5))  # golden angle, about 137.508 degrees
FIB = [1, 1]
while FIB[-1] < 1000:
    FIB.append(FIB[-1] + FIB[-2])

COUNTS = [21, 55, 144]  # fixed seed counts, chosen once and not random

def pair_for(n):
    # the two consecutive Fibonacci numbers that bracket the visible count
    r = math.sqrt(n)
    lo = max(f for f in FIB if f <= r)
    hi = min(f for f in FIB if f > lo)
    return lo, hi

def panel(n, ox, oy, size):
    lo, hi = pair_for(n)
    scale = size / 2.0 / math.sqrt(n + 1)
    pts = []
    for k in range(n):
        r = scale * math.sqrt(k)
        a = k * GA
        pts.append((ox + size / 2 + r * math.cos(a), oy + size / 2 + r * math.sin(a), r))
    out = []
    for m, col in ((lo, "#2a6fdb"), (hi, "#d9472b")):
        for k in range(n - m):
            x1, y1, _ = pts[k]
            x2, y2, _ = pts[k + m]
            out.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="%s" stroke-width="0.8" opacity="0.7"/>'
                       % (x1, y1, x2, y2, col))
    for x, y, r in pts:
        rad = max(1.6, 0.22 * scale * math.sqrt(n) / math.sqrt(n) * 4)
        out.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="#333"/>' % (x, y, rad))
    out.append('<text x="%.1f" y="%.1f" font-size="13" font-family="sans-serif">n=%d  offsets %d (blue), %d (red)</text>'
               % (ox + 8, oy + 18, n, lo, hi))
    return "".join(out), (lo, hi)

W, H, S = 1000, 380, 320
body = []
report = []
for i, n in enumerate(COUNTS):
    svg, pr = panel(n, 10 + i * 330, 40, S)
    body.append(svg)
    report.append((n, pr))

svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'
       '<rect width="100%%" height="100%%" fill="white"/>%s</svg>' % (W, H, W, H, "".join(body)))
emit("vogel_seed_counts.svg", svg)

for n, (lo, hi) in report:
    print("n=%d  sqrt=%.2f  offsets=%d,%d  (%d+%d=%d)" % (n, math.sqrt(n), lo, hi, lo, hi, lo + hi))
