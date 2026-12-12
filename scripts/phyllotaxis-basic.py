import math

# Basic phyllotaxis placement only: no spiral check yet.
# Point i sits at radius sqrt(i/n) (so points fill the disk evenly by area)
# and at angle i * 137.508 degrees (the golden angle).

GOLDEN_DEG = 137.508

raw = input().strip() if True else ""
n = int(raw) if raw.isdigit() else 500

points = []
for i in range(n):
    theta = math.radians(i * GOLDEN_DEG)
    r = math.sqrt((i + 0.5) / n)
    points.append((r * math.cos(theta), r * math.sin(theta)))

inside = all(x * x + y * y <= 1.0 + 1e-12 for x, y in points)
print("points placed:", len(points))
print("all inside unit disk:", inside)
