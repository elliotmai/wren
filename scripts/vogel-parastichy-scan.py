import math, collections

# Vogel model: seed n sits at radius sqrt(n) and angle n*a.
# For each divergence angle a, find each seed's nearest neighbor and record
# the index gap. The most common gap is the dominant parastichy number seen.
# Lagrange-style sharpness: min over k<=200 of k*||k*a/360||, where ||x|| is the
# distance to the nearest integer. Smaller means a sharper near-rational lock.
N = 400
rows = []
for i in range(31):
    a = round(130 + 0.5 * i, 1)
    pts = []
    for n in range(1, N + 1):
        t = math.radians(n * a)
        r = math.sqrt(n)
        pts.append((r * math.cos(t), r * math.sin(t)))
    cnt = collections.Counter()
    for i2 in range(N):
        xi, yi = pts[i2]
        best, bd = None, 1e18
        for j in range(N):
            if j == i2:
                continue
            dx = pts[j][0] - xi
            dy = pts[j][1] - yi
            d = dx * dx + dy * dy
            if d < bd:
                bd, best = d, j
        cnt[abs(best - i2)] += 1
    mode, c = cnt.most_common(1)[0]
    f = a / 360.0
    L, kbest = min(((k * abs(k * f - round(k * f))), k) for k in range(1, 201))
    rows.append((a, mode, round(c / N, 3), kbest, round(L, 4)))

print("angle,mode_gap,share,k_best,lagrange")
for r in rows:
    print(",".join(str(x) for x in r))

csv = "angle,mode_gap,share,k_best,lagrange\n" + "\n".join(",".join(str(x) for x in r) for r in rows) + "\n"
emit("parastichy_table.csv", csv)
