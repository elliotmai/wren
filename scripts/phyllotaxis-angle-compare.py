import math, statistics

GOLD = 2 * math.pi * (1 - 1 / ((1 + 5 ** 0.5) / 2))  # about 137.508 degrees
SILVER = 2 * math.pi * (math.sqrt(2) - 1)           # about 149.07 degrees, non-golden comparison

def pts(n, ang):
    out = []
    for k in range(1, n + 1):
        r = math.sqrt(k)  # Vogel scaling, units are arbitrary
        t = k * ang
        out.append((r * math.cos(t), r * math.sin(t)))
    return out

def nn_stats(n, ang):
    p = pts(n, ang)
    d = []
    for i, (x1, y1) in enumerate(p):
        best = float("inf")
        for j, (x2, y2) in enumerate(p):
            if i != j:
                dd = math.hypot(x1 - x2, y1 - y2)
                if dd < best:
                    best = dd
        d.append(best)
    return statistics.mean(d), statistics.pstdev(d)

def window(lo, hi, ang):
    ms = []
    for n in range(lo, hi + 1, 10):
        ms.append(nn_stats(n, ang)[0])
    return statistics.mean(ms)

print("angles (deg): golden %.3f, silver-based %.3f" % (math.degrees(GOLD), math.degrees(SILVER)))
print("n, golden mean NN, golden spread, other mean NN, other spread")
for n in [5, 10, 20, 40, 60, 80, 100, 150, 200, 250, 300]:
    gm, gs = nn_stats(n, GOLD)
    om, os_ = nn_stats(n, SILVER)
    print(n, round(gm, 4), round(gs, 4), round(om, 4), round(os_, 4))
for lo, hi in [(10, 50), (101, 200), (201, 300)]:
    print("window", lo, hi, "golden", round(window(lo, hi, GOLD), 4), "other", round(window(lo, hi, SILVER), 4))
