import math
from collections import Counter

GA = math.pi * (3 - math.sqrt(5))  # golden angle, about 137.508 degrees

def seeds(N):
    # Vogel model: seed n sits at radius sqrt(n), angle n * golden angle
    return [(math.sqrt(n) * math.cos(n * GA), math.sqrt(n) * math.sin(n * GA)) for n in range(N)]

def parastichies(P):
    # For each seed, take its 6 nearest neighbours; the index gaps |j-i| to them
    # cluster on the two visible spiral counts. Report the two most common gaps.
    cnt = Counter()
    for i, (x, y) in enumerate(P):
        near = sorted(((x - u) ** 2 + (y - v) ** 2, j) for j, (u, v) in enumerate(P) if j != i)[:6]
        for _, j in near:
            cnt[abs(j - i)] += 1
    top = cnt.most_common(4)
    return sorted(k for k, _ in top[:2]), top

def hexcolor(n):
    # hue from the seed's angle, fixed saturation and value (HSV to RGB by hand)
    h = (n * GA / (2 * math.pi)) % 1.0
    s, v = 0.6, 0.9
    i = int(h * 6) % 6
    f = h * 6 - int(h * 6)
    p, q, t = v * (1 - s), v * (1 - s * f), v * (1 - s * (1 - f))
    r, g, b = [(v, t, p), (q, v, p), (p, v, t), (p, q, v), (t, p, v), (v, p, q)][i]
    return "#%02x%02x%02x" % (int(r * 255), int(g * 255), int(b * 255))

Ns = [34, 55, 89, 144]
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="660" height="660" viewBox="0 0 660 660">',
       '<rect width="660" height="660" fill="#fdfcf7"/>']

for k, N in enumerate(Ns):
    P = seeds(N)
    pair, top = parastichies(P)
    print("N=%d  top gaps=%s  parastichy pair=%s" % (N, top, pair))
    ox = 165 + 330 * (k % 2)
    oy = 165 + 330 * (k // 2)
    s = 130.0 / math.sqrt(N)  # pixels per unit, so the outer seed reaches radius 130
    dr = max(1.5, 0.4 * s)
    svg.append('<text x="%d" y="%d" font-family="sans-serif" font-size="14" text-anchor="middle">N=%d  parastichies %d and %d</text>'
               % (ox, oy - 145, N, pair[0], pair[1]))
    for n, (x, y) in enumerate(P):
        svg.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="%s"/>'
                   % (ox + x * s, oy + y * s, dr, hexcolor(n)))

svg.append('</svg>')
emit("packings.svg", "\n".join(svg))
