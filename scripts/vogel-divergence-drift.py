import math

GOLDEN = 137.50776405003785  # degrees

def points(n, angle_deg):
    a = math.radians(angle_deg)
    pts = []
    for k in range(1, n + 1):
        r = math.sqrt(k)          # simple radial rule: r = c * sqrt(k)
        t = k * a
        pts.append((r * math.cos(t), r * math.sin(t), k))
    return pts

def nn_distances(pts):
    out = []
    for i, (x, y, _) in enumerate(pts):
        best = float("inf")
        for j, (u, v, _) in enumerate(pts):
            if i != j:
                d = math.hypot(x - u, y - v)
                if d < best:
                    best = d
        out.append(best)
    return out

def main():
    n = 400
    offsets = [0.0, 0.001, 0.01, 0.05, 0.1, 0.5, 1.0, 2.0]
    print("offset_deg  angle_deg  median_nn  cv_nn  frac_dev30  frac_overlap  worst_ratio")
    for off in offsets:
        angle = GOLDEN + off
        pts = points(n, angle)
        d = nn_distances(pts)
        ds = sorted(d)
        med = ds[len(ds) // 2]
        mean = sum(d) / len(d)
        var = sum((x - mean) ** 2 for x in d) / len(d)
        cv = math.sqrt(var) / mean
        dev = sum(1 for x in d if abs(x - med) > 0.3 * med) / len(d)
        overlap = sum(1 for x in d if x < 0.5 * med) / len(d)
        worst = ds[0] / med
        print(f"{off:9.3f}  {angle:9.4f}  {med:9.4f}  {cv:5.3f}  {dev:10.3f}  {overlap:12.3f}  {worst:11.3f}")
    # where along the sequence does the spacing first break for the tilted angle 0.5 deg
    pts = points(n, GOLDEN + 0.5)
    d = nn_distances(pts)
    med = sorted(d)[len(d) // 2]
    first = None
    for k in range(20, n + 1, 20):
        sub = pts[:k]
        dd = nn_distances(sub)
        m = sorted(dd)[len(dd) // 2]
        bad = sum(1 for x in dd if abs(x - m) > 0.3 * m) / len(dd)
        if bad > 0.1 and first is None:
            first = k
    print("first n (step 20) where >10% of points deviate 30% from local median, offset 0.5 deg:", first)

main()
