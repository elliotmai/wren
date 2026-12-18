import math, csv, io

phi = (1 + 5 ** 0.5) / 2
ga = 2 * math.pi * (1 - 1 / phi)  # golden angle, radians

fib = [1, 2]
while fib[-1] < 10000:
    fib.append(fib[-1] + fib[-2])
consec = set((fib[k], fib[k + 1]) for k in range(len(fib) - 1))

def pts(n):
    return [(math.sqrt(i + 0.5) * math.cos(i * ga), math.sqrt(i + 0.5) * math.sin(i * ga)) for i in range(n)]

def match_rate(n):
    P = pts(n)
    lo, hi = int(0.25 * n), int(0.5 * n)
    step = max(1, (hi - lo) // 40)
    sample = range(lo, hi, step)
    ok = tot = 0
    for i in sample:
        x, y = P[i]
        nb = sorted((math.hypot(P[j][0] - x, P[j][1] - y), abs(j - i)) for j in range(n) if j != i)[:6]
        offs = set(o for _, o in nb)
        tot += 1
        if any(a in offs and b in offs for a, b in consec):
            ok += 1
    return ok / tot if tot else 0.0

rows = [("n", "match_rate")]
marker = None
for n in range(20, 401, 10):
    r = match_rate(n)
    rows.append((n, round(r, 3)))
    if marker is None and r < 0.5:
        marker = n

buf = io.StringIO()
w = csv.writer(buf)
for row in rows:
    w.writerow(row)
emit("match_by_n.csv", buf.getvalue())

d = dict(rows[1:])
print("points checked:", len(rows) - 1)
print("first n with match rate below 0.5:", marker)
print("rate at n=100:", d.get(100))
print("rate at n=400:", rows[-1][1])
