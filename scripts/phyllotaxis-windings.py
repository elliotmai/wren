import math

# Phyllotaxis model: disc i sits at radius c*sqrt(i), angle i*turn (in turns).
# Compare golden turn with 137.5 degrees and the literal fractions 21/34 and 55/89.
N = 400
phi = (1 + 5 ** 0.5) / 2
models = [
    ("golden 1-1/phi", 1 - 1 / phi),
    ("137.5 deg", 137.5 / 360),
    ("21/34 turn", 21 / 34),
    ("55/89 turn", 55 / 89),
]

def pts(turn):
    out = []
    for i in range(N):
        r = math.sqrt(i)
        a = 2 * math.pi * turn * i
        out.append((r * math.cos(a), r * math.sin(a)))
    return out

def visible_counts(p, lo=100, hi=300, kmax=89):
    scores = []
    for k in range(1, kmax + 1):
        d = 0.0
        n = 0
        for i in range(lo, hi):
            x1, y1 = p[i]
            x2, y2 = p[i + k]
            d += math.hypot(x2 - x1, y2 - y1)
            n += 1
        scores.append((d / n, k))
    scores.sort()
    return [k for _, k in scores[:4]]

def svg_panel(p, ox, oy, title, scale=2.6):
    s = [f'<g transform="translate({ox},{oy})">',
         f'<text x="10" y="18" font-size="14" font-family="sans-serif">{title}</text>']
    cx, cy = 150, 170
    for x, y in p:
        s.append(f'<circle cx="{cx + x*scale:.2f}" cy="{cy + y*scale:.2f}" r="3" fill="#345"/>')
    s.append('</g>')
    return "\n".join(s)

parts = []
lines = []
for idx, (name, turn) in enumerate(models):
    p = pts(turn)
    top = visible_counts(p)
    lines.append(f"{name}: turn={turn:.6f}, best offsets={top}")
    parts.append(svg_panel(p, (idx % 2) * 310, (idx // 2) * 340, name))

svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="620" height="680" '
       'viewBox="0 0 620 680"><rect width="620" height="680" fill="#fdfcf8"/>\n'
       + "\n".join(parts) + "\n</svg>")
emit("phyllotaxis_windings.svg", svg)
print("\n".join(lines))
