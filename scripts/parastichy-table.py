import math

# Vogel (sunflower) packing: point k at radius sqrt(k), angle k * golden angle.
# Heuristic: a parastichy of count m links point k to point k+m (mod n).
# Offsets whose mean link length is shortest are the visible spiral families.

G = math.radians(137.50776405)
FIBS = [1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610]
COUNTS = [50, 100, 200, 300, 500, 800, 1000, 1500]

def vogel(n):
    return [(math.sqrt(k) * math.cos(k * G), math.sqrt(k) * math.sin(k * G)) for k in range(n)]

lines = []
lines.append("Parastichy pairs in a Vogel packing (heuristic, numbers only)")
lines.append("n      pair      consecutive Fibonacci?  mean link lengths (a, b)")
for n in COUNTS:
    P = vogel(n)
    cands = []
    for m in FIBS:
        if m > n // 2:
            break
        d = sum(math.dist(P[k], P[(k + m) % n]) for k in range(n)) / n
        cands.append((d, m))
    cands.sort()
    a, b = sorted([cands[0][1], cands[1][1]])
    idx = FIBS.index(a)
    consec = "yes" if idx + 1 < len(FIBS) and FIBS[idx + 1] == b else "no"
    da = dict((m, d) for d, m in cands)[a]
    db = dict((m, d) for d, m in cands)[b]
    lines.append("%-6d %-9s %-23s %.3f, %.3f" % (n, "(%d,%d)" % (a, b), consec, da, db))
text = "\n".join(lines) + "\n"
emit("parastichy_table.txt", text)
print(text)
