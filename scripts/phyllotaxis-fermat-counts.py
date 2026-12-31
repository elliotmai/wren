import math

PHI = (1 + 5 ** 0.5) / 2
GOLDEN = 2 * math.pi * (1 - 1 / PHI)  # about 137.508 degrees

def fib_list(limit):
    seq = [1, 2]
    while seq[-1] <= limit:
        seq.append(seq[-1] + seq[-2])
    return seq

def fermat_points(n):
    # Fermat spiral packing: r = sqrt(i), theta = i * golden angle
    pts = []
    for i in range(n):
        r = math.sqrt(i)
        t = i * GOLDEN
        pts.append((r * math.cos(t), r * math.sin(t)))
    return pts

def offset_histogram(n, k=3):
    # For each floret (skipping the centre), take its k nearest neighbours
    # and record the index offset, folded to the shorter way round the cycle.
    pts = fermat_points(n)
    hist = {}
    for i in range(1, n):
        xi, yi = pts[i]
        d = []
        for j in range(1, n):
            if j != i:
                dx = pts[j][0] - xi
                dy = pts[j][1] - yi
                d.append((dx * dx + dy * dy, j))
        d.sort()
        for _, j in d[:k]:
            off = (j - i) % n
            off = min(off, n - off)
            hist[off] = hist.get(off, 0) + 1
    return hist

def consecutive_fib(a, b, seq):
    # True if a and b are neighbours in the Fibonacci sequence.
    lo, hi = sorted((a, b))
    for x, y in zip(seq, seq[1:]):
        if x == lo and y == hi:
            return True
    return False

def main():
    seq = fib_list(1000)
    print("Fermat spiral packing, r = sqrt(i), theta = i * 137.508 deg")
    print("Parastichy check: most common neighbour index offsets")
    print("Vogel model expectation: top two offsets are consecutive Fibonacci numbers")
    print("")
    for n in (89, 144, 233, 377):
        hist = offset_histogram(n)
        top = sorted(hist.items(), key=lambda kv: (-kv[1], kv[0]))[:4]
        print("n = %d florets" % n)
        for off, c in top:
            tag = "fibonacci" if off in seq else "not fibonacci"
            print("  offset %4d  count %4d  %s" % (off, c, tag))
        pair = sorted(off for off, _ in top[:2])
        ok = len(pair) == 2 and consecutive_fib(pair[0], pair[1], seq)
        print("  top two offsets %s: consecutive Fibonacci pair = %s" % (pair, ok))
        print("")

main()
