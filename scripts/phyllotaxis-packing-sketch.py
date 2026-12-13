import math

# Vogel model: point k sits at radius c*sqrt(k) and angle k*golden_angle.
phi = (1 + 5 ** 0.5) / 2
ga = 2 * math.pi * (2 - phi)  # golden angle in radians, derived from phi
ga_deg = 360 * (2 - phi)

# Derived prediction: each point owns area pi*c^2 (disk of n points has area pi*c^2*n).
# If locally packed like a hexagonal lattice, cell area = (sqrt(3)/2)*d^2.
# So d = c*sqrt(2*pi/sqrt(3)).
d_pred = math.sqrt(2 * math.pi / math.sqrt(3))

def points(n, c=1.0):
    return [(c * math.sqrt(k) * math.cos(k * ga), c * math.sqrt(k) * math.sin(k * ga))
            for k in range(1, n + 1)]

print(f"golden angle = {ga_deg:.4f} deg (exact 360*(2-phi))")
print(f"predicted nearest-neighbor spacing (hex packing) = {d_pred:.4f} * c")
print()
print(" n     mean_nn   min_nn   max_nn   mean/pred")
for n in (200, 500, 1000, 2000):
    P = points(n)
    inner = range(n // 4, n)  # skip the crowded center and ragged edge
    nn = []
    for k in inner:
        xk, yk = P[k]
        best = float("inf")
        for j in range(n):
            if j == k:
                continue
            dx = P[j][0] - xk
            dy = P[j][1] - yk
            d2 = dx * dx + dy * dy
            if d2 < best:
                best = d2
        nn.append(math.sqrt(best))
    m = sum(nn) / len(nn)
    print(f"{n:5d}  {m:.4f}   {min(nn):.4f}   {max(nn):.4f}   {m / d_pred:.4f}")
