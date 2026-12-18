import math
import collections

# Vogel model: seed i sits at radius c*sqrt(i), angle i * golden angle.
N = 500
R = 300.0
c = R / math.sqrt(N)
GA = math.pi * (3 - math.sqrt(5))  # about 137.5 degrees

pts = []
for i in range(N):
    r = c * math.sqrt(i)
    t = i * GA
    pts.append((r * math.cos(t), r * math.sin(t), r))

# Contact check: for seeds well inside the head, find the 6 nearest
# neighbours and record how far apart their indices are. Neighbours on the
# same parastichy differ by a Fibonacci-like index step.
counts = collections.Counter()
for i in range(N):
    xi, yi, ri = pts[i]
    if ri > 0.7 * R:
        continue
    near = []
    for j in range(N):
        if j == i:
            continue
        xj, yj, _ = pts[j]
        near.append((math.hypot(xi - xj, yi - yj), j))
    near.sort()
    for _, j in near[:6]:
        counts[abs(j - i)] += 1

print("index steps between nearest neighbours (step: count), inner seeds:")
for step, k in sorted(counts.items(), key=lambda kv: -kv[1])[:10]:
    print(step, k)

# SVG picture: seeds coloured by index so the spirals show as bands.
parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="640" height="640" viewBox="-320 -320 640 640">',
         '<rect x="-320" y="-320" width="640" height="640" fill="#fbfaf6"/>']
for i, (x, y, _) in enumerate(pts):
    rr = int(127 + 120 * math.sin(i * 0.031))
    gg = int(127 + 120 * math.sin(i * 0.017 + 2))
    bb = int(127 + 120 * math.sin(i * 0.023 + 4))
    parts.append('<circle cx="%.2f" cy="%.2f" r="4" fill="#%02x%02x%02x"/>' % (x, y, rr, gg, bb))
parts.append('</svg>')
emit("phyllotaxis.svg", "\n".join(parts))
