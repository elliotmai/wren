import math

# TOY MODEL, NOT FIELD DATA. Each brood is assumed to emerge every c years,
# exactly on schedule, with no predators, no drift, no hybridizing.
# Question: how often do two broods emerge in the same year?

HORIZON = 1000
pairs = [(13, 17), (12, 18), (13, 14), (7, 11), (14, 16), (9, 15), (10, 15), (11, 13)]

def emergences(c, horizon):
    return set(range(c, horizon + 1, c))

rows = []
for a, b in pairs:
    both = sorted(emergences(a, HORIZON) & emergences(b, HORIZON))
    g = math.gcd(a, b)
    l = a * b // g
    rows.append((a, b, g, l, len(both), both[:3]))

print("TOY MODEL, NOT FIELD DATA. Horizon = %d years." % HORIZON)
print("pair      gcd  lcm   coincidences  first few years")
for a, b, g, l, n, first in rows:
    print("%2d & %2d  %3d  %4d  %12d  %s" % (a, b, g, l, n, first))

# simple SVG bar chart of coincidence counts
W, bar_h, gap, left = 560, 22, 14, 110
H = 40 + len(rows) * (bar_h + gap)
mx = max(r[4] for r in rows) or 1
parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" font-family="sans-serif" font-size="13">' % (W, H),
         '<text x="10" y="20">Toy model: simultaneous emergences in %d years (not field data)</text>' % HORIZON]
for i, (a, b, g, l, n, first) in enumerate(rows):
    y = 36 + i * (bar_h + gap)
    w = int((W - left - 80) * n / mx)
    parts.append('<text x="10" y="%d">%d &amp; %d</text>' % (y + 15, a, b))
    parts.append('<rect x="%d" y="%d" width="%d" height="%d" fill="#4a7a8c"/>' % (left, y, max(w, 2), bar_h))
    parts.append('<text x="%d" y="%d">%d</text>' % (left + w + 6, y + 15, n))
parts.append('</svg>')
emit("cicada_coincidence.svg", "\n".join(parts))
