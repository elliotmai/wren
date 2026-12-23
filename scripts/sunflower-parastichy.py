import math
from collections import Counter

PHI = (1 + 5 ** 0.5) / 2
GOLDEN = 1 - 1 / PHI  # golden-angle fraction of a turn, about 0.381966

def points(n, frac):
    out = []
    for k in range(n):
        r = math.sqrt(k + 0.5)
        a = 2 * math.pi * ((k * frac) % 1.0)
        out.append((r * math.cos(a), r * math.sin(a)))
    return out

def parastichy_counts(pts, k_nn=6):
    n = len(pts)
    c = Counter()
    for i, (x, y) in enumerate(pts):
        ds = []
        for j, (u, v) in enumerate(pts):
            if j != i:
                ds.append(((x - u) ** 2 + (y - v) ** 2, j))
        ds.sort()
        for _, j in ds[:k_nn]:
            d = abs(j - i)
            d = min(d, n - d)
            c[d] += 1
    return c

def report(label, n, frac):
    pts = points(n, frac)
    c = parastichy_counts(pts)
    top = c.most_common(4)
    print(label, "n=%d frac=%.6f" % (n, frac), "top index gaps:", top)
    return pts

fib = [1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144]
print("fibonacci reference:", fib)
report("golden", 300, GOLDEN)
report("21/55", 300, 21 / 55)
report("34/89", 300, 34 / 89)
report("55/144", 300, 55 / 144)

pts = points(300, GOLDEN)
svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="-19 -19 38 38" width="600" height="600">']
svg.append('<rect x="-19" y="-19" width="38" height="38" fill="white"/>')
for x, y in pts:
    svg.append('<circle cx="%.3f" cy="%.3f" r="0.25" fill="#234"/>' % (x, -y))
svg.append('</svg>')
emit("sunflower_golden_300.svg", "\n".join(svg))
