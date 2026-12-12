import math

# Sunflower (Vogel) placement: point n sits at angle n * golden angle,
# radius sqrt(n / N), so points fill the unit disk evenly by area.
N = 500
GOLDEN_ANGLE = math.pi * (3 - math.sqrt(5))  # about 2.39996 rad, 137.5 degrees

points = []
for n in range(1, N + 1):
    r = math.sqrt(n / N)
    theta = n * GOLDEN_ANGLE
    points.append((r * math.cos(theta), r * math.sin(theta)))

print("first 20 points (n, x, y, r):")
for n, (x, y) in enumerate(points[:20], start=1):
    print(f"{n:3d}  x={x:+.6f}  y={y:+.6f}  r={math.hypot(x, y):.6f}")

max_r = max(math.hypot(x, y) for x, y in points)
inside = all(math.hypot(x, y) <= 1.0 + 1e-12 for x, y in points)
print(f"max radius over {N} points: {max_r:.6f}")
print("all points inside unit disk:", inside)
