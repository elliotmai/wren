import math
from collections import Counter

PHI = (1 + math.sqrt(5)) / 2
GOLDEN = 2 * math.pi * (1 - 1 / PHI)
THIRD = 2 * math.pi / 3

FIBS = {1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377}

def points(n, step):
    return [(math.sqrt(k) * math.cos(k * step), math.sqrt(k) * math.sin(k * step))
            for k in range(1, n + 1)]

def nn_offsets(P):
    out = []
    for i, (x, y) in enumerate(P):
        best, bj = None, None
        for j, (u, v) in enumerate(P):
            if j == i:
                continue
            d = (x - u) ** 2 + (y - v) ** 2
            if best is None or d < best:
                best, bj = d, j
        out.append(abs(bj - i))
    return Counter(out)

lines = []
lines.append("n    rule     top offsets (offset:count)            fib-share  arms-est")
for n in [34, 55, 89, 144, 233]:
    for name, step in [("golden", GOLDEN), ("third", THIRD)]:
        c = nn_offsets(points(n, step))
        top = c.most_common(3)
        total = sum(c.values())
        fib_share = sum(v for k, v in c.items() if k in FIBS) / total
        fibs_top = [k for k, _ in c.most_common() if k in FIBS]
        arms = fibs_top[0] if fibs_top else None
        tops = " ".join(f"{k}:{v}" for k, v in top)
        lines.append(f"{n:<4} {name:<8} {tops:<36} {fib_share:.2f}      {arms}")

lines.append("")
lines.append("Reading: golden-angle sets should show nearest-neighbour offsets that are")
lines.append("consecutive Fibonacci numbers (fib-share near 1). The 1/3-turn rule puts")
lines.append("points on 3 rays, so its offsets collapse to multiples of 3 and fib-share is low.")
text = "\n".join(lines)
print(text)
emit("arm_check.txt", text + "\n")
