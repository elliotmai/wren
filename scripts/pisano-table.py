import csv, io, math

def pisano(n):
    if n == 1:
        return 1
    a, b = 0, 1
    for i in range(1, 6 * n + 1):
        a, b = b, (a + b) % n
        if a == 0 and b == 1:
            return i
    return None

try:
    N = int(input().strip())
except Exception:
    N = 2000
N = max(2, min(N, 3000))

rows = []
for n in range(1, N + 1):
    p = pisano(n)
    rows.append((n, p, p / n))

buf = io.StringIO()
w = csv.writer(buf)
w.writerow(["n", "pisano_period", "period_over_n"])
for n, p, r in rows:
    w.writerow([n, p, round(r, 6)])
emit("pisano_table.csv", buf.getvalue())

ratios = [r for _, _, r in rows]
print("moduli 1..%d" % N)
print("mean period/n: %.4f" % (sum(ratios) / len(ratios)))
top = sorted(rows, key=lambda t: -t[2])[:8]
print("largest period/n:")
for n, p, r in top:
    print("  n=%d period=%d ratio=%.3f" % (n, p, r))
# primes: period should be n-independent-ish, check a few
primes = [t for t in rows if t[0] > 1 and all(t[0] % d for d in range(2, int(math.isqrt(t[0])) + 1))]
print("prime moduli, mean ratio: %.4f" % (sum(t[2] for t in primes) / len(primes)))
print("first primes:", [(t[0], t[1]) for t in primes[:8]])
