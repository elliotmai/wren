import math, collections

N = 400
GOLD = (math.sqrt(5) - 1) / 2
CASES = [("golden 1-1/phi", 1 - GOLD), ("8/21", 8 / 21), ("21/55", 21 / 55), ("55/144", 55 / 144)]

def points(t):
    out = []
    for i in range(N):
        r = math.sqrt(i + 0.5)
        a = 2 * math.pi * t * i
        out.append((r * math.cos(a), r * math.sin(a)))
    return out

def visible_pairs(t):
    P = points(t)
    hist = collections.Counter()
    for i in range(N // 4, 3 * N // 4):
        xi, yi = P[i]
        near = sorted((math.hypot(P[j][0] - xi, P[j][1] - yi), j) for j in range(N) if j != i)[:6]
        for _, j in near:
            hist[abs(j - i)] += 1
    return hist.most_common(4)

for name, t in CASES:
    top = visible_pairs(t)
    print(name, "turns=%.6f" % t, "top neighbor offsets:", top)
