import math

def vogel(n):
    # Vogel (sunflower) packing: point k at radius sqrt(k), angle k * golden angle
    g = math.pi * (3 - math.sqrt(5))
    return [(math.sqrt(k) * math.cos(k * g), math.sqrt(k) * math.sin(k * g)) for k in range(n)]

fibs = [1, 2]
while fibs[-1] < 5000:
    fibs.append(fibs[-1] + fibs[-2])
fibset = set(fibs)

def analyze(n, win=150, k=6):
    P = vogel(n)
    offs = set()
    contacts = 0
    fib_contacts = 0
    interior = 0
    for i in range(n // 5, n - n // 5):
        x, y = P[i]
        cand = []
        for j in range(max(0, i - win), min(n, i + win + 1)):
            if j == i:
                continue
            dx = P[j][0] - x
            dy = P[j][1] - y
            cand.append((dx * dx + dy * dy, j))
        cand.sort()
        for _, j in cand[:k]:
            d = abs(j - i)
            offs.add(d)
            contacts += 1
            if d in fibset:
                fib_contacts += 1
        interior += 1
    # consecutive Fibonacci pairs (F_k, F_k+1) that both appear as contact offsets
    pairs = sum(1 for a, b in zip(fibs, fibs[1:]) if a in offs and b in offs)
    return interior, len(offs), len(offs & fibset), pairs, fib_contacts / contacts

lines = []
lines.append("| points | interior pts | distinct offsets | Fibonacci offsets | consecutive Fib pairs | share of contacts at Fib offset |")
lines.append("|---|---|---|---|---|---|")
for n in [100, 200, 400, 800]:
    interior, nd, nf, pairs, share = analyze(n)
    lines.append("| %d | %d | %d | %d | %d | %.3f |" % (n, interior, nd, nf, pairs, share))
text = "\n".join(lines) + "\n"
emit("parastichy_table.md", "# Parastichy pairs in Vogel packings\n\n"
     "Six nearest contacts per interior point, index offsets |j-i| counted.\n"
     "Window of +/-150 indices around each point.\n\n" + text)
print(text)
