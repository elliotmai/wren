import math
from collections import Counter

# Vogel (sunflower) model: seed k at radius sqrt(k), angle k*a.
# Compare the exact golden angle with slightly detuned angles, and count
# how often the local nearest-neighbor index offsets are Fibonacci numbers
# (the simple parastichy count). Interior seeds only, to avoid the rim.

GOLD = math.pi * (3 - math.sqrt(5))
FIB = {1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144}
WIN = 150
RMAX = 0.6   # use seeds with radius below 0.6 of the outer radius
RMIN = 0.1   # skip the crowded center


def seeds(n, angle):
    return [(math.sqrt(k) * math.cos(k * angle), math.sqrt(k) * math.sin(k * angle))
            for k in range(n + 1)]


def neighbor_offsets(n, angle):
    P = seeds(n, angle)
    R = math.sqrt(n)
    offs = []
    for k in range(1, n + 1):
        if k < RMIN * n or math.sqrt(k) > RMAX * R:
            continue
        xk, yk = P[k]
        cand = []
        for j in range(max(0, k - WIN), min(n, k + WIN) + 1):
            if j != k:
                d = (P[j][0] - xk) ** 2 + (P[j][1] - yk) ** 2
                cand.append((d, abs(j - k)))
        cand.sort()
        offs.extend(o for _, o in cand[:6])
    return offs


def summarize(n, eps):
    angle = GOLD * (1 + eps)
    offs = neighbor_offsets(n, angle)
    c = Counter(offs)
    top = [m for m, _ in c.most_common(2)]
    share = sum(1 for o in offs if o in FIB) / len(offs)
    return top, share, len(offs)


rows = ["n,eps,top1,top2,fib_share,samples"]
print("n     eps       top offsets   fib_share  samples")
for n in (300, 600, 900):
    for eps in (0.0, 1e-4, 1e-3, 1e-2, 5e-2):
        top, share, m = summarize(n, eps)
        t1 = top[0] if len(top) > 0 else -1
        t2 = top[1] if len(top) > 1 else -1
        print(f"{n:<5} {eps:<9g} {t1:>4} {t2:<6} {share:>10.3f} {m:>8}")
        rows.append(f"{n},{eps},{t1},{t2},{share:.4f},{m}")

print()
print("Reading: at eps=0 the offsets should sit on Fibonacci pairs;")
print("the fib_share drop shows where the spiral pattern breaks.")
emit("vogel_parastichy.csv", "\n".join(rows) + "\n")
