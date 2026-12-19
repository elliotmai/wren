import math
import collections

# Vogel model: seed k at radius c*sqrt(k), angle k * golden angle.
GOLDEN = math.pi * (3 - math.sqrt(5))
C = 1.0
N = 500

def pos(k):
    r = C * math.sqrt(k)
    t = k * GOLDEN
    return (r * math.cos(t), r * math.sin(t))

P = [pos(k) for k in range(N + 1)]

rows = ["n,nearest6_offsets,pair_a,pair_b"]
by_range = collections.defaultdict(collections.Counter)
fib = [1, 2, 3, 5, 8, 13, 21, 34, 55, 89]

for n in range(20, N + 1):
    xn, yn = P[n]
    d = []
    for j in range(N + 1):
        if j == n:
            continue
        dx = P[j][0] - xn
        dy = P[j][1] - yn
        d.append((dx * dx + dy * dy, j))
    d.sort()
    offs = sorted(set(abs(j - n) for _, j in d[:6]))
    a = offs[0]
    b = offs[1] if len(offs) > 1 else -1
    rows.append("%d,%s,%d,%d" % (n, " ".join(str(o) for o in offs), a, b))
    lo = (n // 100) * 100
    by_range[lo][(a, b)] += 1

summary = []
for lo in sorted(by_range):
    top = by_range[lo].most_common(3)
    summary.append("n %d-%d: " % (lo, lo + 99) + ", ".join("(%d,%d) x%d" % (a, b, c) for (a, b), c in top))
fib_hits = sum(1 for r in rows[1:] if int(r.split(",")[2]) in fib)
summary.append("rows with smallest offset a Fibonacci number: %d of %d" % (fib_hits, len(rows) - 1))

emit("parastichies.csv", "\n".join(rows) + "\n")
emit("summary.txt", "\n".join(summary) + "\n")
print("\n".join(summary))
