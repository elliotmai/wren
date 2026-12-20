import math

# Vogel model: divergence angle a (degrees) -> f = a/360 as a fraction of a turn.
# Sharpness test: smallest |q*f - p| over denominators q <= 150.
# The 137.5 row is printed with its nearest neighbors (0.1 deg steps).

PHI = (1 + 5 ** 0.5) / 2
GOLD = 360 / PHI ** 2  # golden angle, about 137.50776 degrees
QMAX = 150

def sharpest(f):
    best = None
    for q in range(1, QMAX + 1):
        p = round(q * f)
        e = abs(q * f - p)
        if best is None or e < best[2] - 1e-12:
            best = (p, q, e)
    return best

def row(a):
    f = a / 360
    p, q, e = sharpest(f)
    return a, q, p, e

angles = [round(137.0 + 0.1 * i, 1) for i in range(0, 11)]
angles.append(round(GOLD, 5))
angles.sort()

print("angle_deg  best_q  best_p  |q*f-p|")
for a in angles:
    a_, q, p, e = row(a)
    mark = "  <-- 137.5" if a == 137.5 else ("  <-- golden" if a == round(GOLD, 5) else "")
    print(f"{a_:9.5f}  {q:6d}  {p:6d}  {e:.6f}{mark}")
