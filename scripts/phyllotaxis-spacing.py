import math

# Vogel model: point n sits at radius sqrt(n) and angle n * golden angle.
PHI = math.pi * (3 - math.sqrt(5))  # golden angle, about 2.39996 rad
N = 300

pts = []
for n in range(1, N + 1):
    r = math.sqrt(n)
    t = n * PHI
    pts.append((r * math.cos(t), r * math.sin(t)))

# Nearest-neighbor distance for each point, from its coordinates alone.
nn = []
for i, (x, y) in enumerate(pts):
    best = min(math.hypot(x - u, y - v) for j, (u, v) in enumerate(pts) if j != i)
    nn.append(best)

mean = sum(nn) / len(nn)
sd = math.sqrt(sum((d - mean) ** 2 for d in nn) / len(nn))
print(f"points: {N}")
print(f"nearest-neighbor distance: mean {mean:.4f}, sd {sd:.4f}")
print(f"min {min(nn):.4f}, max {max(nn):.4f}")

# Inner-disc check: the spacing should settle as n grows.
inner = nn[99:]  # n = 100..300
m2 = sum(inner) / len(inner)
sd2 = math.sqrt(sum((d - m2) ** 2 for d in inner) / len(inner))
print(f"n = 100..300: mean {m2:.4f}, sd {sd2:.4f}")
print(f"relative sd (n>=100): {sd2 / m2:.3f}")
