import math, random, statistics

def spiral(n, angle):
    # Vogel model: seed k sits at radius sqrt(k), turned by k * angle
    pts = []
    for k in range(1, n + 1):
        r = math.sqrt(k)
        t = k * angle
        pts.append((r * math.cos(t), r * math.sin(t)))
    return pts

def random_disk(n, seed=1):
    random.seed(seed)
    R = math.sqrt(n)
    pts = []
    for _ in range(n):
        r = R * math.sqrt(random.random())
        t = random.uniform(0, 2 * math.pi)
        pts.append((r * math.cos(t), r * math.sin(t)))
    return pts

def nn_distances(pts):
    out = []
    for i, (x, y) in enumerate(pts):
        best = float("inf")
        for j, (u, v) in enumerate(pts):
            if i != j:
                d = (x - u) ** 2 + (y - v) ** 2
                if d < best:
                    best = d
        out.append(math.sqrt(best))
    return out

def summary(name, pts):
    d = nn_distances(pts)
    m = statistics.mean(d)
    s = statistics.pstdev(d)
    print(f"{name}: n={len(pts)} mean_nn={m:.3f} min_nn={min(d):.3f} "
          f"max_nn={max(d):.3f} cv={s / m:.3f}")
    return d

golden = math.pi * (3 - math.sqrt(5))  # about 2.39996 rad = 137.508 deg
n = 300
print(f"golden angle = {golden:.5f} rad = {math.degrees(golden):.3f} deg")
summary("golden 137.508", spiral(n, golden))
summary("rounded 137", spiral(n, math.radians(137)))
summary("120 deg (3 arms)", spiral(n, 2 * math.pi / 3))
summary("random disk", random_disk(n))

pts = spiral(n, golden)
parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="-220 -220 440 440" width="440" height="440">',
         '<rect x="-220" y="-220" width="440" height="440" fill="white"/>']
for k, (x, y) in enumerate(pts, 1):
    parts.append(f'<circle cx="{12*x:.2f}" cy="{12*y:.2f}" r="5" fill="hsl({(k*137.508)%360:.0f},55%,45%)"/>')
parts.append('</svg>')
emit("vogel_golden.svg", "\n".join(parts))
