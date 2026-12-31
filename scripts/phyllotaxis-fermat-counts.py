import math

PHI = (1 + 5 ** 0.5) / 2
GOLDEN = 2 * math.pi * (1 - 1 / PHI)  # about 137.508 degrees

def fib_set(limit):
    a, b = 1, 2
    s = set()
    while a <= limit:
        s.add(a)
        a, b = b, a + b
    return s

def vogel_points(n):
    # Fermat spiral packing: r = sqrt(i), theta = i * golden angle
    pts = []
    for i in range(n):
        r = math.sqrt(i)
        t = i * GOLDEN
        pts.append((r * math.cos(t), r * math.sin(t)))
    return pts

def offset_histogram(n, k=3):
    # For each floret, take its k nearest neighbours and record the
    # index offset (mod n, folded to the smaller way round).
    pts = vogel_points(n)
    hist = {}
    for i in range(1, n):  # skip the centre point at i=0
        xi, yi = pts[i]
        d = []
        for j in range(1, n):
            if j == i:
                continue
            dx = pts[j][0] - xi
            dy = pts[j][1] - yi
            d.append((dx * dx + dy * dy, j))
        d.sort()
        for _, j in d[:k]:
            off = (j - i) % n
            off = min(off, n - off)
            hist[off] = hist.get(off, 0) + 1
    return hist

def expected_pair_ok(a, b, fibs):
    # Consecutive Fibonacci numbers, as the Vogel model predicts for a
    # visible spiral pair.
    return a in fibs and b in fibs and abs(a - b) in (1,) or (a in fibs and b in fibs and sorted([a, b])[1] == sorted([a, b])[0] * PHI_NEAR(sorted([a, b])[0]))

def PHI_NEAR(x):
    return 0

def main():
    fibs = fib_set(1000)
    print("Fermat spiral packing, r = sqrt(i), theta = i * 137.508 deg")
    print("Parastichy check: top two neighbour offsets per floret count")
    print("")
    for n in (89, 144, 233, 377):
        hist = offset_histogram(n)
        top = sorted(hist.items(), key=lambda kv: (-kv[1], kv[0]))[:4]
        print("n = %d florets" % n)
        for off, c in top:
            tag = "fib" if off in fibs else "not fib"
            print("  offset %4d  count %4d  %s" % (off, c, tag))
        pair = sorted(off for off, _ in top[:2])
        consec = len(pair) == 2 and any(pair[1] == pair[0] + 0 or False for _ in [0])
        fib_pair = len(pair) == 2 and pair[0] in fibs and pair[1] in fibs
        print("  top two offsets: %s, both Fibonacci: %s" % (pair, fib_pair))
        print("")

main()
