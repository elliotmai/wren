import math
import statistics

N = 300
GOLDEN = 137.50776405003785
NEARBY = 138.0
W, H, PANEL = 820, 460, 380

def points(n, ang_deg):
    a = math.radians(ang_deg)
    c = (PANEL / 2 - 14) / math.sqrt(n)
    pts = []
    for i in range(n):
        r = c * math.sqrt(i)
        t = i * a
        pts.append((r * math.cos(t), r * math.sin(t)))
    return pts

def nn_stats(pts):
    d = []
    for i, (x1, y1) in enumerate(pts):
        best = None
        for j, (x2, y2) in enumerate(pts):
            if i != j:
                v = math.hypot(x1 - x2, y1 - y2)
                if best is None or v < best:
                    best = v
        d.append(best)
    m = statistics.mean(d)
    return m, statistics.pstdev(d) / m

def panel(pts, ox, oy, label, color_shift):
    cx, cy = ox + PANEL / 2, oy + PANEL / 2 + 10
    out = [f'<rect x="{ox}" y="{oy}" width="{PANEL}" height="{PANEL}" fill="#fbfaf6" stroke="#999"/>']
    for i, (x, y) in enumerate(pts):
        hue = (i * 360 / N + color_shift) % 360
        out.append(f'<circle cx="{cx + x:.2f}" cy="{cy + y:.2f}" r="3.2" fill="hsl({hue:.0f},55%,42%)"/>')
    out.append(f'<text x="{ox + 10}" y="{oy + 22}" font-family="sans-serif" font-size="15" fill="#222">{label}</text>')
    return out

golden_pts = points(N, GOLDEN)
nearby_pts = points(N, NEARBY)
g_mean, g_cv = nn_stats(golden_pts)
n_mean, n_cv = nn_stats(nearby_pts)

svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
       f'<rect width="{W}" height="{H}" fill="#ffffff"/>']
svg += panel(golden_pts, 10, 40, f"golden angle {GOLDEN:.4f} deg, n={N}", 0)
svg += panel(nearby_pts, 430, 40, f"nearby angle {NEARBY:.1f} deg, n={N}", 0)
svg.append(f'<text x="10" y="446" font-family="sans-serif" font-size="13" fill="#444">nearest-neighbor spacing: golden mean {g_mean:.3f}, CV {g_cv:.3f}; nearby mean {n_mean:.3f}, CV {n_cv:.3f}</text>')
svg.append('</svg>')

emit("phyllotaxis_comparison.svg", "\n".join(svg))
print(f"golden: mean NN {g_mean:.4f}, CV {g_cv:.4f}")
print(f"nearby {NEARBY}: mean NN {n_mean:.4f}, CV {n_cv:.4f}")
