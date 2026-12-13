"""Check whether nearest-neighbor spacing levels off in the Vogel (sunflower) model.

Seed n sits at radius c*sqrt(n) and angle n*golden_angle. For n = 1..300 we take
each seed's distance to its nearest other seed among the 300, then print only the
mean and spread (standard deviation) for two windows: n = 51..150 and n = 151..300.
If spacing levels off, the later window should have a similar mean and a smaller spread.
"""
import math
import statistics

N = 300
C = 1.0
GOLDEN_ANGLE = math.pi * (3 - math.sqrt(5))

pts = []
for n in range(1, N + 1):
    r = C * math.sqrt(n)
    t = n * GOLDEN_ANGLE
    pts.append((r * math.cos(t), r * math.sin(t)))

nn = {}
for i, (x, y) in enumerate(pts):
    nn[i + 1] = min(math.hypot(x - u, y - v) for j, (u, v) in enumerate(pts) if j != i)

for lo, hi in [(51, 150), (151, 300)]:
    vals = [nn[n] for n in range(lo, hi + 1)]
    print(f"n={lo}-{hi}: mean={statistics.mean(vals):.5f}  spread(sd)={statistics.stdev(vals):.5f}")
