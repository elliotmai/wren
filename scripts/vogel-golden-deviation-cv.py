import math, statistics

N = 300
GOLD = 137.50776405003785

def points(angle_deg, n=N):
    a = math.radians(angle_deg)
    return [(math.sqrt(k) * math.cos(k * a), math.sqrt(k) * math.sin(k * a)) for k in range(1, n + 1)]

def nn_cv(pts):
    d = []
    for i, (x1, y1) in enumerate(pts):
        best = float("inf")
        for j, (x2, y2) in enumerate(pts):
            if i != j:
                dd = (x1 - x2) ** 2 + (y1 - y2) ** 2
                if dd < best:
                    best = dd
        d.append(math.sqrt(best))
    d = d[len(d) // 4:]  # skip the crowded center
    return statistics.pstdev(d) / statistics.mean(d)

rows = []
step = 0.1
for i in range(-30, 31):
    dev = i * step
    cv = nn_cv(points(GOLD + dev))
    rows.append((dev, cv))

base = min(rows, key=lambda r: r[1])
print("N =", N, "golden angle =", round(GOLD, 4))
print("lowest CV at deviation", round(base[0], 2), "deg, CV", round(base[1], 4))
for dev, cv in rows[::3]:
    print(f"{dev:+.1f} deg  CV {cv:.4f}")

# threshold: first deviation where CV exceeds 1.5x the golden value
g_cv = [cv for dev, cv in rows if abs(dev) < 1e-9][0]
edge = [dev for dev, cv in rows if dev > 0 and cv > 1.5 * g_cv]
print("golden-angle CV", round(g_cv, 4))
print("first positive deviation with CV > 1.5x golden:", round(edge[0], 2) if edge else "none in range")

W, H, pad = 640, 360, 50
xs = [r[0] for r in rows]; ys = [r[1] for r in rows]
ymax = max(ys) * 1.1
def sx(v): return pad + (v - min(xs)) / (max(xs) - min(xs)) * (W - 2 * pad)
def sy(v): return H - pad - v / ymax * (H - 2 * pad)
pl = " ".join(f"{sx(x):.1f},{sy(y):.1f}" for x, y in rows)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">
<rect width="100%" height="100%" fill="white"/>
<line x1="{pad}" y1="{H-pad}" x2="{W-pad}" y2="{H-pad}" stroke="black"/>
<line x1="{pad}" y1="{pad}" x2="{pad}" y2="{H-pad}" stroke="black"/>
<line x1="{sx(0):.1f}" y1="{pad}" x2="{sx(0):.1f}" y2="{H-pad}" stroke="#999" stroke-dasharray="4"/>
<polyline points="{pl}" fill="none" stroke="#1a5276" stroke-width="2"/>
<text x="{W/2-80}" y="{H-12}" font-size="13">divergence angle minus golden angle (deg)</text>
<text x="8" y="{pad-12}" font-size="13">nearest-neighbor CV</text>
<text x="{pad}" y="{pad-28}" font-size="14">Vogel packing, N={N}: regularity vs divergence angle</text>
</svg>'''
emit("deviation_cv.svg", svg)
