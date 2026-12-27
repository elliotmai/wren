import math

GOLD = (3 - math.sqrt(5)) / 2  # golden angle as a fraction of a turn, about 0.381966
FRACS = [("golden 0.381966", GOLD), ("3/8 = 0.375", 3 / 8)]

print("point n | " + " | ".join(f"{name}: turns so far, angle mod 1, distinct rays" for name, _ in FRACS))
for n in range(1, 17):
    cells = []
    for name, f in FRACS:
        turns = n * f
        ang = turns % 1.0
        rays = len({round((k * f) % 1.0, 9) for k in range(n)})
        cells.append(f"{turns:9.4f}  {ang:8.4f}  {rays:3d}")
    print(f"{n:7d} | " + " | ".join(cells))
