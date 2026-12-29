import math, statistics
from collections import Counter

PHI = (1 + 5 ** 0.5) / 2
GA = 2 * math.pi / PHI ** 2  # golden angle, about 137.5078 degrees

def golden(n):
    # Vogel model: radius ~ sqrt(i), angle = i * golden angle
    pts = []
    for i in range(1, n + 1):
        r = math.sqrt(i)
        t = (i * GA) % (2 * math.pi)
        pts.append((r * math.cos(t), r * math.sin(t)))
    return pts

def rings(n):
    # Simple radial rule: a centre point, then concentric rings at radius j
    # holding round(2*pi*j) evenly spaced points each, starting at angle 0.
    pts = [(0.0, 0.0)]
    j = 1
    while len(pts) < n:
        m = max(1, round(2 * math.pi * j))
        for k in range(m):
            t = 2 * math.pi * k / m
            pts.append((j * math.cos(t), j * math.sin(t)))
        j += 1
    return pts[:n]

def analyse(pts):
    rmax = max(math.hypot(x, y) for x, y in pts)
    inner = [i for i, (x, y) in enumerate(pts) if math.hypot(x, y) <= 0.7 * rmax]
    d1 = {}
    for i in inner:
        xi, yi = pts[i]
        d1[i] = min(math.hypot(xi - x, yi - y) for j, (x, y) in enumerate(pts) if j != i)
    vals = list(d1.values())
    d0 = statistics.median(vals)
    cv = statistics.pstdev(vals) / statistics.mean(vals)
    contacts = []
    for i in inner:
        xi, yi = pts[i]
        c = sum(1 for j, (x, y) in enumerate(pts) if j != i and math.hypot(xi - x, yi - y) <= 1.25 * d0)
        contacts.append(c)
    hist = Counter(contacts)
    frac6 = hist.get(6, 0) / len(contacts)
    return {"n_inner": len(inner), "nn_cv": round(cv, 3), "d0": round(d0, 3),
            "frac_6_contacts": round(frac6, 3),
            "contact_hist": dict(sorted(hist.items()))}

def svg_block(pts, ox, label, scale):
    out = [f'<text x="{ox+10}" y="20" font-size="14">{label}</text>']
    for x, y in pts:
        out.append(f'<circle cx="{ox+200+x*scale:.1f}" cy="{200-y*scale:.1f}" r="2.5" fill="#345"/>')
    return "\n".join(out)

N = 400
g = golden(N)
r = rings(N)
ga = analyse(g)
ra = analyse(r)
print("golden:", ga)
print("rings :", ra)
print("ring counts (first 8 rings):", [round(2*math.pi*j) for j in range(1, 9)])

scale = 190 / max(math.hypot(x, y) for x, y in g)
body = svg_block(g, 0, "golden angle (Vogel)", scale) + "\n" + svg_block(r, 420, "concentric rings", 190 / max(math.hypot(x, y) for x, y in r))
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="840" height="410" viewBox="0 0 840 410"><rect width="840" height="410" fill="white"/>\n{body}\n</svg>'
emit("phyllotaxis_packing.svg", svg)
