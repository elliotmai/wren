import math, statistics

def points(n, angle_deg, c=10.0):
    a = math.radians(angle_deg)
    return [(c * math.sqrt(k) * math.cos(k * a), c * math.sqrt(k) * math.sin(k * a)) for k in range(1, n + 1)]

def nn_stats(pts):
    d = []
    for i, (x, y) in enumerate(pts):
        best = min(math.hypot(x - u, y - v) for j, (u, v) in enumerate(pts) if j != i)
        d.append(best)
    m = statistics.mean(d)
    return m, statistics.pstdev(d) / m

def svg(pts, size=600):
    s = size / 2
    scale = (size / 2 - 10) / max(math.hypot(x, y) for x, y in pts)
    dots = "".join(
        f'<circle cx="{s + x*scale:.2f}" cy="{s - y*scale:.2f}" r="2.2" fill="#345"/>'
        for x, y in pts)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}"><rect width="100%" height="100%" fill="#fbfaf6"/>{dots}</svg>'

def sector_counts(p, n, bins=12):
    counts = [0] * bins
    for x, y in p[n // 2:]:
        t = math.degrees(math.atan2(y, x)) % 360
        counts[int(t / (360 / bins)) % bins] += 1
    return counts

n = 500
golden = 360 * (3 - math.sqrt(5)) / 2
gp = points(n, golden)
qp = points(n, 90)

for name, p in (("golden", gp), ("quarter", qp)):
    m, cv = nn_stats(p[:200])
    print(f"{name}: first 200 pts, mean nn dist {m:.2f}, cv {cv:.3f}")

print("golden outer-ring sectors:", sector_counts(gp, n))
print("quarter outer-ring sectors:", sector_counts(qp, n))
print("golden angle used:", round(golden, 3))

emit("golden.svg", svg(gp))
emit("quarter-control.svg", svg(qp))
