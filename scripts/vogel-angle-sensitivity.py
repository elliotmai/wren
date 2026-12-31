import math, collections

GOLD = 137.50776405003785
N = 600

def points(angle_deg, n):
    a = math.radians(angle_deg)
    return [(math.sqrt(i) * math.cos(i * a), math.sqrt(i) * math.sin(i * a)) for i in range(n)]

def neighbor_diffs(angle_deg, n=N):
    p = points(angle_deg, n)
    diffs = collections.Counter()
    for i in range(n // 4, n // 2):
        xi, yi = p[i]
        near = sorted(
            (((p[j][0] - xi) ** 2 + (p[j][1] - yi) ** 2), j)
            for j in range(n) if j != i
        )[:6]
        for _, j in near:
            diffs[abs(i - j)] += 1
    total = sum(diffs.values())
    return diffs, total

rows = []
for off in [-2.0, -1.0, -0.5, -0.1, 0.0, 0.1, 0.5, 1.0, 2.0]:
    ang = GOLD + off
    diffs, total = neighbor_diffs(ang)
    common, cnt = diffs.most_common(1)[0]
    spread = sum(1 for k, v in diffs.items() if v / total >= 0.05)
    rows.append((off, round(ang, 3), common, round(cnt / total, 3), spread))

print("offset_deg  angle  dominant_index_gap  share  gaps_over_5pct")
for r in rows:
    print("%+.1f  %.3f  %d  %.3f  %d" % (r[0], r[1], r[2], r[3], r[4]))

csv = ["offset_deg,angle_deg,dominant_gap,dominant_share,gaps_over_5pct"]
for r in rows:
    csv.append("%.1f,%.3f,%d,%.3f,%d" % r)
emit("vogel_angle_sensitivity.csv", "\n".join(csv) + "\n")
