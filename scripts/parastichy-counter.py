import math

GA = math.pi * (3 - math.sqrt(5))  # golden angle, radians

def points(n):
    pts = []
    for k in range(n):
        r = math.sqrt(k + 0.5)
        t = k * GA
        pts.append((r * math.cos(t), r * math.sin(t)))
    return pts

def neighbors(pts, i, count=6):
    x, y = pts[i]
    d = []
    for j, (u, v) in enumerate(pts):
        if j != i:
            d.append(((u - x) ** 2 + (v - y) ** 2, j))
    d.sort()
    return [j for _, j in d[:count]]

def fib_set(limit):
    s, a, b = set(), 1, 2
    while a <= limit:
        s.add(a)
        a, b = b, a + b
    return s

def analyze(n):
    pts = points(n)
    freq = {}
    for i in range(n):
        for j in neighbors(pts, i):
            diff = (j - i) % n
            diff = min(diff, n - diff)
            freq[diff] = freq.get(diff, 0) + 1
    # keep differences that show up as contacts for a meaningful share of points
    total = n * 6
    dominant = sorted(d for d, c in freq.items() if d > 0 and c >= 0.05 * total)
    return dominant

fibs = fib_set(200)
for n in [89, 144, 233, 377, 500, 610, 987]:
    dom = analyze(n)
    fibhits = [d for d in dom if d in fibs]
    print(f"N={n} dominant={dom} fibonacci={fibhits}")
    # consecutive pairs in the dominant list
    pairs = [(a, b) for a, b in zip(dom, dom[1:])]
    print(f"  pairs={pairs[:4]}")
