import math

# Vogel-style sunflower: point i at radius sqrt(i+0.5), angle = i * turn (in revolutions).
# Compare the golden turn (irrational) with rational near-golden turns p/q.

def points(n, turn):
    out = []
    for i in range(n):
        r = math.sqrt(i + 0.5)
        t = 2 * math.pi * ((i * turn) % 1.0)
        out.append((r * math.cos(t), r * math.sin(t)))
    return out

def close_pairs(P, eps):
    c = 0
    for i in range(len(P)):
        xi, yi = P[i]
        for j in range(i + 1, len(P)):
            dx = xi - P[j][0]
            dy = yi - P[j][1]
            if dx * dx + dy * dy < eps * eps:
                c += 1
    return c

phi = (1 + 5 ** 0.5) / 2
golden = 1 - 1 / phi
cases = [("golden", golden), ("21/55", 21 / 55), ("34/89", 34 / 89), ("55/144", 55 / 144), ("89/233", 89 / 233)]
N = 400
for name, turn in cases:
    print(name, close_pairs(points(N, turn), 0.35))
